from manim import *

config.tex_template.add_to_preamble(
    r"\usepackage{helvet}"
    r"\renewcommand{\familydefault}{\sfdefault}"
    r"\usepackage{sansmath}"
    r"\sansmath"
    r"\usepackage{xcolor}"
)

class Scene1(MovingCameraScene):
    def construct(self):
        self.camera.background_color = WHITE

        eq1 = Tex(
            r"$x^2 - 6x - 2y = -10$", 
            substrings_to_isolate=["x", "y"]
        )
        eq2 = Tex(
            r"$x^2 - 6x + 10 = 2y$", 
            substrings_to_isolate=["x", "y"]
        )
        eq3 = Tex(
            r"$y = \LARGE \frac{x^2 - 6x + 10}{2}$", 
            substrings_to_isolate=["x", "y"]
        )
        
        # 3. Apply the colors to both equations using a loop
        for eq in [eq1, eq2, eq3]:
            eq.set_color(BLACK)
            eq.set_color_by_tex("x", GREEN)
            eq.set_color_by_tex("y", RED)
            eq.scale(1.5) # Scale them equally
            
        # 4. Group them and arrange them vertically (eq2 below eq1)
        # 'buff' sets the spacing distance between the two lines
        equations = VGroup(eq1, eq2, eq3).arrange(DOWN, buff=0.6, aligned_edge=LEFT)
        
        # 5. Play the animations sequentially
        self.play(Write(eq1))
        self.wait(1)
        
        self.play(Write(eq2))
        self.wait(2)

        self.play(Write(eq3))
        self.wait(3)

        self.play(
            equations.animate.scale(0.6).to_corner(UL, buff=0.8),
            run_time=2
        )
        self.wait(2)

        # ==========================================
        # DISPLAY THE GOAL AS TEXT
        # ==========================================
        ft = Text(
            "\"To find the minimum value of y with respect to x\"", 
            t2w={'x': BOLD, 'y': BOLD},
            t2c={"x": GREEN, 'y': RED},
            color=BLUE_D, 
            font_size=24, 
            slant=ITALIC,
        )
        self.play(Write(ft), runtime=3)
        self.wait(7)

        self.play(
            FadeOut(ft),
            run_time=1.5,
            rate_func=smooth
        )
        self.wait(0.5)


        # ==========================================
        # CREATE AND POSITION THE GRAPH GRID & AXES
        # ==========================================
        number_plane_scaled = NumberPlane(
            x_range=(0, 31, 1),
            y_range=(0, 31, 1),
            x_length=8,
            y_length=8,
            background_line_style={
                "stroke_color": LIGHT_GRAY,
                "stroke_width": 1,
                "stroke_opacity": 1
            },
            axis_config={
                "stroke_color": BLACK,
                "stroke_width": 3,
                "include_tip": True,
                "tip_width": 0.4,
                "tip_length": 0.3,
            },
            x_axis_config={
                "line_to_number_buff": 0.1, # Increases spacing away from axis lines
                "label_direction": DOWN
            },
            y_axis_config={
                "label_direction": LEFT,     # Forces Y labels strictly to the left of the axis
            }
        )#move_to(RIGHT*3)

        # Scale down slightly if needed and align to right screen edge
        number_plane_scaled.scale(0.9)
        number_plane_scaled.to_edge(RIGHT, buff=0.6)

        number_plane_scaled.add_coordinates(
            font_size = 14,     
            color = BLACK      
        )

        # self.add(number_plane_scaled)

        self.play(
            Write(number_plane_scaled),
            run_time=4
        )
        self.wait(5)

        # ==========================================
        # CREATE AND POSITION THE PLUS SYMBOL / TABLE
        # ==========================================
        line_length = 4.0
        half_length = line_length / 2.0
        
        # Left-to-right horizontal line
        horiz_line = Line(
            start=[-half_length, line_length - 1, 0], 
            end=[half_length, line_length - 1, 0], 
            stroke_width=3, 
            color=BLACK
        )
        
        # Top-to-bottom vertical line
        vert_line = Line(
            start=[0, line_length, 0], 
            end=[0, -line_length, 0], 
            stroke_width=3, 
            color=BLACK
        )
        
        crosshair = VGroup(horiz_line, vert_line)
        
        # Position the entire crosshair structure BELOW the equations, aligned to their left edge
        crosshair.next_to(equations, DOWN, aligned_edge=LEFT)

        # ==========================================
        # ANIMATE DRAWING THE T SHAPE
        # ==========================================
        # Draw the horizontal line first
        self.play(Create(horiz_line), run_time=1.2)
        self.wait(0.2)
        
        # Draw the vertical line cutting directly through its midpoint
        self.play(Create(vert_line), run_time=1.2)
        self.wait(2)

        # ==========================================
        # ADD HEADERS IN TOP SECTIONS
        # ==========================================
        # Create text matching your font and colors
        label_x = Tex(r"$x$", color=GREEN).scale(0.8)
        label_y = Tex(r"$y$", color=RED).scale(0.8)
        
        # Position 'x' above the horizontal line, shifted into the top-left area
        label_x.next_to(horiz_line, UP, buff=0.2)
        label_x.shift(LEFT * 1.0)
        
        # Position 'y' above the horizontal line, shifted into the top-right area
        label_y.next_to(horiz_line, UP, buff=0.2)
        label_y.shift(RIGHT * 1.0)

        # 2. NumberPlane Axis Labels
        # Uses plane_coordinate_to_point or get_axis_labels for precise alignment
        plane_label_x = Tex(r"$x$", color=GREEN).scale(0.8)
        plane_label_y = Tex(r"$y$", color=RED).scale(0.8)

        # Position 'x' label at the end of the X axis tip
        plane_label_x.next_to(
            number_plane_scaled.get_x_axis().get_end(), RIGHT
        )
        # Position 'y' label above the Y axis tip
        plane_label_y.next_to(
            number_plane_scaled.get_y_axis().get_end(), UP
        )

        # 3. Write all headers simultaneously across both table and grid
        self.play(
            Write(label_x), 
            Write(label_y),
            Write(plane_label_x),
            Write(plane_label_y),
            run_time=1.0
        )
        self.wait(2)

        # ==========================================
        # ADD MULTIPLE ROWS OF (X, Y) VALUES
        # ==========================================
        # List of (x, y) pairs to display sequentially
        data_points = [
            (0, 5),
            (1, 2.5),
            (2, 1),
            (3, 0.5),
            (4, 1),
            (5, 2.5),
            (6, 5)
        ]

        # Lists to keep track of created text objects for positioning the next row
        x_val_mobjects = []
        y_val_mobjects = []
        # Store dots if you want to draw a curve through them later
        plotted_dots = []

        for i, (x_val, y_val) in enumerate(data_points):
            # Create LaTeX text for x and y
            val_x = Tex(rf"${x_val}$", color=GREEN).scale(0.8)
            val_y = Tex(rf"${y_val}$", color=RED).scale(0.8)

            if i == 0:
                # First row positions directly below the horizontal line
                val_x.next_to(horiz_line, DOWN, buff=0.2).match_x(label_x)
                val_y.next_to(horiz_line, DOWN, buff=0.2).match_x(label_y)
            else:
                # Subsequent rows position below the previous row's numbers
                val_x.next_to(x_val_mobjects[-1], DOWN, buff=0.2)
                val_y.next_to(y_val_mobjects[-1], DOWN, buff=0.2)

            # Keep track of created objects
            x_val_mobjects.append(val_x)
            y_val_mobjects.append(val_y)

            # Create corresponding point on the NumberPlane
            point_location = number_plane_scaled.c2p(x_val, y_val)
            dot = Dot(point=point_location, color=BLUE, radius=0.08)
            plotted_dots.append(dot)

            # Animate x value
            self.play(Write(val_x), run_time=0.6)
            
            # Wait 1 second before revealing the corresponding y value
            self.wait(1)
            
            # Animate y value
            self.play(Write(val_y), Create(dot), run_time=0.6)
            
            # Brief pause before moving to the next row
            self.wait(0.5)

        # ==========================================
        # DRAW PARABOLA THROUGH PLOTTED POINTS
        # ==========================================
        # Define the parabola function from your equation: y = (x^2 - 6x + 10) / 2
        def parabola_func(x):
            return (x**2 - 6*x + 10) / 2

        # Create the curve mapped onto your NumberPlane from x=0 to x=6
        parabola = number_plane_scaled.plot(
            parabola_func,
            x_range=[0, 6],
            color=BLACK,
            stroke_width=4
        )

        # Ensure layer ordering: Grid < Parabola < Dots
        # Setting z_index guarantees the parabola stays below the dots
        parabola.set_z_index(1)
        for dot in plotted_dots:
            dot.set_z_index(2)

        # Animate tracing the parabola from start (0, 5) to end (6, 5)
        self.play(Create(parabola), run_time=3.0)
        self.wait(2)

        # ==========================================
        # HIGHLIGHT VERTEX / MINIMUM VALUE (3, 0.5)
        # ==========================================
        # 1. Box around the minimum row in the table (x = 3, y = 0.5)
        min_x_mob = x_val_mobjects[3]
        min_y_mob = y_val_mobjects[3]
        row_group = VGroup(min_x_mob, min_y_mob)
        
        table_box = SurroundingRectangle(
            row_group, 
            color=YELLOW, 
            buff=0.15, 
            corner_radius=0.1,
            stroke_width=2
        )

        # --- ANIMATION SEQUENCE ---

        vertex_dot = plotted_dots[3]

        # A. Create table highlight box
        self.play(Create(table_box), run_time=0.6)
        
        # Pulse cycle 1: Expand then shrink back
        self.play(vertex_dot.animate.scale(1.8), run_time=0.4, rate_func=there_and_back)
        # Pulse cycle 2: Brief second pulse for emphasis
        self.play(vertex_dot.animate.scale(1.8), run_time=0.4, rate_func=there_and_back)

        self.wait(2)

        # ==========================================================
        # CINEMATIC CAMERA ZOOM (Extended Left Margin)
        # ==========================================================
        # 1. Gather all objects located on the left side into a single VGroup
        left_side_objects = VGroup(
                    equations,
                    horiz_line,
                    vert_line,
                    label_x,
                    label_y,
                    *x_val_mobjects,
                    *y_val_mobjects,
                    table_box
                )

        # Focus center at x=0.5 pushes the Y-axis to the middle-right,
        # creating a spacious left column for text.
        target_center = number_plane_scaled.c2p(0.5, 2.0)

        self.play(
            # Width=5.2 gives plenty of breathing room on the left
            # while keeping x > 6 cut off on the right
            self.camera.frame.animate.move_to(target_center).set(width=5.2),
            FadeOut(left_side_objects, shift=LEFT * 0.5),
            run_time=2.5,
            rate_func=smooth
        )
        self.wait(1)


        # ==========================================
        # HOW TO COMPUTERIZE (Multi-level Bullet List)
        # ==========================================
        # 1. Main bullet
        main_item_1 = Tex(
            r"\ttfamily \textbf{\textit{$\bullet$ Iterate}}", 
            font_size=12,
            color="#090949"
        )
        
        # 2. Level 1 sub-bullet
        sub_item_1 = Tex(
            r"\ttfamily \textit{- Update \textcolor{green}{x} until \textcolor{red}{y} becomes minimum}", 
            font_size=10,
            color="#090949"
        )

        # 3. Level 1 sub-bullet
        sub_item_2 = Tex(
            r"\ttfamily \textit{- We Need}", 
            font_size=10,
            color="#090949"
        )

        # 4. Level 2 nested sub-bullets
        sub_item_2_1 = Tex(
            r"\ttfamily \textit{* Direction - Which direction to move}", 
            font_size=9,
            color="#090949"
        )

        sub_item_2_2 = Tex(
            r"\ttfamily \textit{* Magnitude - How much to move}", 
            font_size=9,
            color="#090949"
        )

        # --- LAYOUT SETUP ---
        # A. Group all elements and arrange vertically
        list_group = VGroup(
            main_item_1,
            sub_item_1,
            sub_item_2,
            sub_item_2_1,
            sub_item_2_2
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.1)

        # B. Apply horizontal indentations AFTER vertical arrangement
        sub_item_1.shift(RIGHT * 0.18)
        sub_item_2.shift(RIGHT * 0.18)
        sub_item_2_1.shift(RIGHT * 0.30)
        sub_item_2_2.shift(RIGHT * 0.30)

        # C. Position the entire group inside the upper-left of the zoomed frame
        camera_ul = self.camera.frame.get_corner(UL)
        list_group.move_to(
            camera_ul + RIGHT * 0.15 + DOWN * 0.75,
            aligned_edge=UL
        )

        # --- ANIMATIONS ---
        self.play(Write(main_item_1), run_time=0.8)
        self.wait(1)

        self.play(Write(sub_item_1), run_time=1.0)
        self.wait(1)

        self.play(Write(sub_item_2), run_time=0.8)
        self.wait(1)

        # self.play(
        #     Write(sub_item_2_1),
        #     Write(sub_item_2_2),
        #     run_time=1.2
        # )
        # self.wait(2)

        # ==========================================================
        # 1. DIRECTION ANIMATION
        # ==========================================================
        # Define start point at (0, 5) on the NumberPlane
        start_pt = number_plane_scaled.c2p(0, 5)
        # End point extending rightward initially
        end_pt = number_plane_scaled.c2p(1.5, 5)

        direction_arrow = Arrow(
            start=start_pt,
            end=end_pt,
            buff=0,
            color=BLUE_C,
            stroke_width=3,
            max_tip_length_to_length_ratio=0.25
        )

        # Reveal "Direction" text while creating arrow at (0, 5)
        self.play(
            Write(sub_item_2_1),
            GrowArrow(direction_arrow),
            run_time=0.8
        )

        # Rotate arrow 360 degrees around its tail (0, 5) to signify direction scanning
        self.play(
            Rotate(
                direction_arrow,
                angle=2 * PI,
                about_point=start_pt
            ),
            run_time=2.0,
            rate_func=linear
        )
        self.wait(0.5)

        # ==========================================================
        # 2. MAGNITUDE ANIMATION (Length stretching & shrinking)
        # ==========================================================
        # Reveal "Magnitude" sub-bullet while stopping rotation and resetting rightward arrow
        right_arrow = Arrow(
            start=start_pt,
            end=number_plane_scaled.c2p(1.5, 5),
            buff=0,
            color=BLUE_C,
            stroke_width=3,
            max_tip_length_to_length_ratio=0.25
        )
        self.play(
            Write(sub_item_2_2),
            Transform(direction_arrow, right_arrow),
            run_time=0.8
        )
        self.wait(0.3)

        # A. Stretch horizontally along positive X and shrink back to (0, 5)
        stretched_horiz = Arrow(
            start=start_pt,
            end=number_plane_scaled.c2p(3.0, 5),
            buff=0,
            color=BLUE_C,
            stroke_width=3,
            max_tip_length_to_length_ratio=0.25
        )
        self.play(
            Transform(direction_arrow, stretched_horiz),
            run_time=0.8,
            rate_func=there_and_back
        )
        self.wait(0.3)

        # B. Orient arrow upward along positive Y
        up_arrow = Arrow(
            start=start_pt,
            end=number_plane_scaled.c2p(0, 6.0),
            buff=0,
            color=BLUE_C,
            stroke_width=3,
            max_tip_length_to_length_ratio=0.25
        )
        self.play(Transform(direction_arrow, up_arrow), run_time=0.4)

        # C. Stretch vertically along positive Y and shrink back to (0, 5)
        stretched_vert = Arrow(
            start=start_pt,
            end=number_plane_scaled.c2p(0, 7.5),
            buff=0,
            color=BLUE_C,
            stroke_width=3,
            max_tip_length_to_length_ratio=0.25
        )
        self.play(
            Transform(direction_arrow, stretched_vert),
            run_time=0.8,
            rate_func=there_and_back
        )
        self.wait(2)

        self.play(
            FadeOut(direction_arrow),
            run_time=0.8,
            rate_func=smooth
        )
        self.wait(2)

        # ==========================================================
        # ZOOM OUT & FADE OUT ALL OBJECTS
        # ==========================================================
        # 1. Gather all currently active objects into a single group
        all_remaining_objects = VGroup(
            number_plane_scaled,
            parabola,
            *plotted_dots,
            plane_label_x,
            plane_label_y,
            list_group,
        )

        # 2. Reset camera frame to default scene view while fading out everything
        self.play(
            # Moves camera back to default center (0, 0) and full width (14)
            self.camera.frame.animate.move_to(ORIGIN).set(width=14.0),
            FadeOut(all_remaining_objects, scale=0.9),
            run_time=2.5,
            rate_func=smooth
        )
        self.wait(1)

        # ==========================================================
        # TRANSITION TEASER: SLOPE + EMERGING ARROW
        # ==========================================================
        # 1. Create the main teaser text (Clean LaTeX syntax)
        slope_title = Tex(
            r"\textbf{\textit{Slope}}",
            font_size=42,
            color="#090949"
        )
        slope_title.move_to(ORIGIN + LEFT * 1.5)

        # 2. Define arrow starting behind the text and extending rightward
        arrow_start = slope_title.get_right() + LEFT * 0.5
        arrow_end = arrow_start + RIGHT * 3.5

        slope_arrow = Arrow(
            start=arrow_start,
            end=arrow_end,
            buff=0,
            color=YELLOW,
            stroke_width=5,
            max_tip_length_to_length_ratio=0.15
        )

        # 3. Layer the text in FRONT of the arrow so it emerges from behind
        slope_title.set_z_index(2)
        slope_arrow.set_z_index(1)

        # --- ANIMATION SEQUENCE ---
        # A. Write the title text
        self.play(
            Write(slope_title),
            run_time=1.0,
            rate_func=smooth
        )
        self.wait(0.3)

        # B. Grow the arrow emerging outward from behind the text
        self.play(
            GrowArrow(slope_arrow),
            run_time=1.2,
            rate_func=smooth
        )
        self.wait(2)

class Scene2(Scene):
    def construct(self):
        self.camera.background_color = WHITE

        # ==========================================
        # DISPLAY THE GOAL AS TEXT
        # ==========================================
        ft1 = Text(
            "\"Rate of change of y with respect to x\"", 
            t2w={'x': BOLD, 'y': BOLD},
            t2c={"x": GREEN, 'y': RED},
            color=BLUE_D, 
            font_size=24, 
            slant=ITALIC,
        )

        ft2 = Text(
            "\"Where do we go vertically when we move horizontally?\"", 
            color=BLUE_D, 
            font_size=24, 
            slant=ITALIC,
        )

        slope_def = VGroup(ft1, ft2).arrange(DOWN, buff=0.6)

        self.play(Write(ft1), run_time=3)
        self.wait(2)
        
        self.play(Write(ft2), run_time=3)
        self.wait(2)

        self.play(
            FadeOut(slope_def),
            run_time=1.5,
            rate_func=smooth
        )
        self.wait(0.5)

        LINE_STROKE_WIDTH = 6
        STICKMAN_COLOR = BLACK

        # ==========================================================
        # 1. INITIAL DOT (Zero-length line matching stroke width)
        # ==========================================================
        center_dot = Line(
            start=ORIGIN,
            end=ORIGIN,
            stroke_width=LINE_STROKE_WIDTH,
            color=BLACK,
            cap_style=CapStyleType.ROUND
        )

        self.play(
            FadeIn(center_dot),
            run_time=0.8
        )
        self.wait(0.5)

        # ==========================================================
        # 2. TRANSFORM DOT INTO STRETCHING HORIZONTAL LINE
        # ==========================================================
        horizontal_line = Line(
            start=LEFT * 4,
            end=RIGHT * 4,
            stroke_width=LINE_STROKE_WIDTH,
            color=BLACK,
            cap_style=CapStyleType.ROUND
        ).move_to(ORIGIN)

        self.play(
            ReplacementTransform(center_dot, horizontal_line),
            run_time=1.8,
            rate_func=smooth
        )
        self.remove(center_dot)  # Ensures the round cap dot is completely purged
        self.wait(2)

        # ==========================================================
        # 3. CREATE SIDE-PROFILE STICKMAN FACING RIGHT
        # ==========================================================
        head = Circle(radius=0.12, color=STICKMAN_COLOR, fill_opacity=1)
        body = Line(start=ORIGIN, end=DOWN * 0.4, stroke_width=3, color=STICKMAN_COLOR)
        head.next_to(body, UP, buff=0.04)

        arm = Line(
            start=body.get_start() + DOWN * 0.08,
            end=body.get_start() + DOWN * 0.3 + RIGHT * 0.06,
            stroke_width=3,
            color=STICKMAN_COLOR
        )

        leg_back = Line(
            start=body.get_end(),
            end=body.get_end() + DOWN * 0.35,
            stroke_width=3,
            color=STICKMAN_COLOR
        )

        stickman_facing_right = VGroup(head, body, arm, leg_back)

        standing_point = horizontal_line.get_start() + RIGHT * 0.5
        stickman_facing_right.move_to(standing_point, aligned_edge=DOWN)

        self.play(
            DrawBorderThenFill(stickman_facing_right),
            run_time=1.0
        )
        self.wait(2)

        self.remove(stickman_facing_right)

        # ==========================================
        # TEXT STATEMENTS FOR SLOPE = 0
        # ==========================================
        ft4 = Text(
            "So, when we move horizontally, we dont go vertically.", 
            color=XKCD.VIOLETBLUE, 
            font_size=24, 
            slant=ITALIC,
        )
        ft5 = Text(
            "Because there is no slope(m).", 
            color=XKCD.VIOLETRED,
            t2c={"m": XKCD.YELLOWBROWN},
            font_size=24, 
            slant=ITALIC,
        )
        ft6 = Text(
            "y = m(x)\ny = 0(x)\ny = 0", 
            color=BLACK,
            t2c={"x": GREEN, 'y': RED, "m": XKCD.YELLOWBROWN},
            font_size=24, 
            slant=ITALIC,
        )

        list_fts = VGroup(ft4, ft5, ft6).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        list_fts.to_corner(UL, buff=0.8)

        # ==========================================================
        # DYNAMIC WALKING STICKMAN SETUP
        # ==========================================================
        start_point = horizontal_line.get_start() + RIGHT * 0.5
        turn_point = horizontal_line.get_end() + LEFT * 1.2

        pos_tracker = ValueTracker(0)   # 0 = Start (Left), 1 = Turning Point (Right)
        step_tracker = ValueTracker(0)  # Controls leg/arm stride cycle
        facing_direction = ValueTracker(1) # 1 = Facing Right, -1 = Facing Left

        def get_walking_stickman():
            p_val = pos_tracker.get_value()
            step = step_tracker.get_value()
            direction = facing_direction.get_value()

            if direction > 0:
                current_x = interpolate(start_point[0], turn_point[0], p_val)
            else:
                current_x = interpolate(turn_point[0], start_point[0], p_val)

            base_pos = np.array([current_x, horizontal_line.get_start()[1], 0])

            walk_envelope = np.sin(np.clip(p_val, 0, 1) * PI)
            stride_angle = np.sin(step * 4 * PI) * 0.18 * walk_envelope
            leg_offset = direction * 0.05 * walk_envelope

            head = Circle(radius=0.12, color=STICKMAN_COLOR, fill_opacity=1)
            body = Line(start=ORIGIN, end=DOWN * 0.4, stroke_width=3, color=STICKMAN_COLOR)
            head.next_to(body, UP, buff=0.04)

            arm = Line(
                start=body.get_start() + DOWN * 0.08,
                end=body.get_start() + DOWN * 0.3 + RIGHT * (direction * 0.08 - stride_angle * 0.5),
                stroke_width=3,
                color=STICKMAN_COLOR
            )

            leg_1 = Line(
                start=body.get_end(),
                end=body.get_end() + DOWN * 0.35 + RIGHT * (leg_offset + stride_angle),
                stroke_width=3,
                color=STICKMAN_COLOR
            )
            leg_2 = Line(
                start=body.get_end(),
                end=body.get_end() + DOWN * 0.35 + RIGHT * (leg_offset - stride_angle),
                stroke_width=3,
                color=STICKMAN_COLOR
            )

            stickman = VGroup(head, body, arm, leg_1, leg_2)
            stickman.move_to(base_pos, aligned_edge=DOWN)
            return stickman

        dynamic_stickman = always_redraw(get_walking_stickman)

        self.add(dynamic_stickman)
        self.wait(0.5)

        # PHASE A: WALK FORWARD TO THE RIGHT
        self.play(
            Write(ft4),
            pos_tracker.animate.set_value(1.0),
            step_tracker.animate.set_value(2.5),
            run_time=3.0,
            rate_func=linear
        )
        self.wait(0.5)

        # PHASE B: TURN AROUND (FLIP DIRECTION)
        facing_direction.set_value(-1)
        pos_tracker.set_value(0)
        step_tracker.set_value(0)
        self.wait(0.3)

        # PHASE C: WALK BACK TO THE LEFT
        self.play(
            pos_tracker.animate.set_value(1.0),
            step_tracker.animate.set_value(2.5),
            run_time=3.0,
            rate_func=linear
        )
        self.wait(0.5)

        # PHASE D: TURN AROUND (FLIP DIRECTION)
        facing_direction.set_value(1)
        pos_tracker.set_value(0)
        step_tracker.set_value(0)

        # PHASE E: RESET
        self.play(
            pos_tracker.animate.set_value(0),
            step_tracker.animate.set_value(0), 
            run_time=0.3,
            rate_func=linear
        )
        self.wait(2)

        self.play(Write(ft5))
        self.wait(2) 

        self.play(Write(ft6))
        self.wait(5)

        self.play(FadeOut(list_fts), run_time=2)
        self.wait(1)

        ft7 = Text(
            "If, slope(m) is 1, then", 
            color=XKCD.VIOLETBLUE, 
            t2c={"m": XKCD.YELLOWBROWN},
            font_size=24, 
            slant=ITALIC,
        )

        ft8 = Text(
            "y = m(x)\ny = 1(x)\ny = x", 
            color=BLACK,
            t2c={"x": GREEN, 'y': RED, "m": XKCD.YELLOWBROWN},
            font_size=24, 
            slant=ITALIC,
        )

        list_fts2 = VGroup(ft7, ft8).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        list_fts2.to_corner(UL, buff=0.8)

        self.play(Write(ft7), run_time=2)
        self.wait(2)

        # ==========================================================
        # ROTATE BAR DIAGONALLY (y = x) WITH STICKMAN ANCHORED
        # ==========================================================
        tilt_angle_tracker = ValueTracker(0)

        def get_tilting_line():
            angle = tilt_angle_tracker.get_value()
            line = Line(
                start=LEFT * 4,
                end=RIGHT * 4,
                stroke_width=LINE_STROKE_WIDTH,
                color=BLACK,
                cap_style=CapStyleType.ROUND
            ).move_to(ORIGIN)
            line.rotate(angle, about_point=ORIGIN)
            return line

        dynamic_line = always_redraw(get_tilting_line)

        rel_x = start_point[0]

        def get_anchored_standing_stickman():
            angle = tilt_angle_tracker.get_value()
            foot_pos = np.array([
                rel_x * np.cos(angle),
                rel_x * np.sin(angle),
                0
            ])

            head = Circle(radius=0.12, color=STICKMAN_COLOR, fill_opacity=1)
            body = Line(start=ORIGIN, end=DOWN * 0.4, stroke_width=3, color=STICKMAN_COLOR)
            head.next_to(body, UP, buff=0.04)

            arm = Line(
                start=body.get_start() + DOWN * 0.08,
                end=body.get_start() + DOWN * 0.3 + RIGHT * 0.08,
                stroke_width=3,
                color=STICKMAN_COLOR
            )

            leg_1 = Line(
                start=body.get_end(),
                end=body.get_end() + DOWN * 0.35,
                stroke_width=3,
                color=STICKMAN_COLOR
            )
            leg_2 = leg_1.copy()

            stickman = VGroup(head, body, arm, leg_1, leg_2)
            stickman.move_to(foot_pos, aligned_edge=DOWN)
            return stickman

        anchored_stickman = always_redraw(get_anchored_standing_stickman)

        self.remove(horizontal_line, dynamic_stickman)
        self.add(dynamic_line, anchored_stickman)

        self.play(
            tilt_angle_tracker.animate.set_value(45 * DEGREES),
            run_time=2.5,
            rate_func=smooth
        )

        self.play(Write(ft8), run_time=2)
        self.wait(2)
        

        # ==========================================================
        # POSITIVE-ONLY NUMBER PLANE [0, 5] x [0, 5] & EXTENDED SLOPE LINE
        # ==========================================================
        UNIT_SIZE = 1.05  # Scale for screen visibility

        # 1. Calculate stickman's actual foot position after 45° rotation
        rel_x = start_point[0]  # -3.5
        actual_start_pos = np.array([
            rel_x * np.cos(45 * DEGREES),
            rel_x * np.sin(45 * DEGREES),
            0
        ])

        # 2. Positive-only NumberPlane [0, 5] x [0, 5]
        slope_number_plane = NumberPlane(
            x_range=[0, 5, 1],
            y_range=[0, 5, 1],
            x_length=5 * UNIT_SIZE,
            y_length=5 * UNIT_SIZE,
            axis_config={
                "color": BLUE_C,
                "stroke_width": 2,
                "include_numbers": True,
                "font_size": 20,
            },
            background_line_style={
                "stroke_color": TEAL,
                "stroke_width": 1,
                "stroke_opacity": 0.4,
            }
        )

        # 3. Anchor grid origin (0,0) EXACTLY at stickman's actual standing position
        grid_origin = slope_number_plane.c2p(0, 0, 0)
        slope_number_plane.shift(actual_start_pos - grid_origin)
        slope_number_plane.set_z_index(-1)

        # Grid coordinates for start (0,0) and end (5,5)
        pos_0_0 = slope_number_plane.c2p(0, 0, 0)  # Matches actual_start_pos exactly
        pos_5_5 = slope_number_plane.c2p(5, 5, 0)

        # Freeze current tilted line for smooth transform into extended slope line
        current_tilted_line = get_tilting_line()
        self.remove(dynamic_line, center_dot)  # Removes any leftover trace of center_dot
        self.add(current_tilted_line)

        self.play(
            Create(slope_number_plane),
            run_time=2.0,
            rate_func=smooth
        )
        self.wait(0.5)

        # Custom labels for axes
        label_horiz = Tex("Horizontally", color=GREEN).scale(0.6)
        label_vert = Tex("Vertically", color=RED).scale(0.6)

        # Align 'Horizontally' centered below the X-axis
        label_horiz.next_to(slope_number_plane.get_x_axis(), DOWN, buff=0.2)

        # Align 'Vertically' rotated along the Y-axis on the left
        label_vert.rotate(90 * DEGREES)
        label_vert.next_to(slope_number_plane.get_y_axis(), LEFT, buff=0.3)

        # Animate writing the axis labels
        self.play(
            Write(label_horiz),
            Write(label_vert),
            run_time=1.0
        )
         
        self.play(FadeOut(ft7), run_time=2)
        
        ft9 = Text(
            "Now, as we move horizontally, we also move\nvertically upward.", 
            color=XKCD.VIOLETBLUE, 
            font_size=24, 
            slant=ITALIC,
        )
        
        # Position ft9 slightly higher up to provide more room below
        ft9.move_to(list_fts2[0], aligned_edge=LEFT).shift(UP * 0.3)

        self.play(Write(ft9), run_time=2)
        
        # 1. DELAY BEFORE T-SHAPE ANIMATION BEGINS
        self.wait(4)

        # ==========================================================
        # CLIMBING STICKMAN FROM ACTUAL POSITION (0,0) TO (5,5)
        # ==========================================================
        slope_pos_tracker = ValueTracker(0)   # 0 = at (0,0), 1 = at (5,5)
        slope_step_tracker = ValueTracker(0)  # Controls walking stride

        # Color palette matching math text color system
        X_LINE_COLOR = GREEN_D   # Matching green x (horizontal segments)
        Y_LINE_COLOR = RED_D     # Matching red y (vertical segments)
        FLASH_COLOR = GOLD

        # ----------------------------------------------------------
        # 2. BORDERLESS T-TABLE SETUP WITH FIXED 0,0 ROW
        # ----------------------------------------------------------
        # Headers positioned below ft9 with extra spacing
        header_x = Text("x", color=GREEN, font_size=22, weight=BOLD)
        header_y = Text("y", color=RED, font_size=22, weight=BOLD)
        headers = VGroup(header_x, header_y).arrange(RIGHT, buff=0.8)
        headers.next_to(list_fts2, DOWN, buff=0.5, aligned_edge=LEFT)
        headers.shift(RIGHT * 0.3)  # Slight offset for clear visual hierarchy

        # T-Shape Lines (Cross)
        h_line = Line(
            start=headers.get_left() + LEFT * 0.3 + DOWN * 0.2,
            end=headers.get_right() + RIGHT * 0.3 + DOWN * 0.2,
            color=BLACK,
            stroke_width=2
        )

        v_line = Line(
            start=h_line.get_center() + UP * 0.45,
            end=h_line.get_center() + DOWN * 2.6,
            color=BLACK,
            stroke_width=2
        )

        # Dynamic T-Table Values Function (Includes row 0 for 0,0)
        def get_t_table_values():
            curr_val = slope_pos_tracker.get_value() * 5
            vals_group = VGroup()

            for i in range(5):
                row_y = h_line.get_y() - 0.35 - (i * 0.36)
                # x appears when green horizontal step completes (curr_val >= i - 0.5)
                if curr_val >= ((i + 1) - 0.5):
                    val_x = Text(str(i + 1), color=GREEN, font_size=18).move_to([header_x.get_x(), row_y, 0])
                    vals_group.add(val_x)

                # y appears when red vertical step completes (curr_val >= i)
                if curr_val >= (i + 1):
                    val_y = Text(str(i + 1), color=RED, font_size=18).move_to([header_y.get_x(), row_y, 0])
                    vals_group.add(val_y)

            return vals_group

        dynamic_table_vals = always_redraw(get_t_table_values)

        # ----------------------------------------------------------
        # 3. DYNAMIC ZIG-ZAG PATH & DIAGONAL-ONLY FLASH DOTS
        # ----------------------------------------------------------
        def get_zigzag_path():
            curr_val = slope_pos_tracker.get_value() * 5
            path_group = VGroup()

            for i in range(5):
                # Green horizontal step: (i, i) -> (i+1, i)
                if curr_val >= (i + 0.5):
                    start_p = slope_number_plane.c2p(i, i, 0)
                    end_p = slope_number_plane.c2p(i + 1, i, 0)
                    path_group.add(Line(start_p, end_p, color=X_LINE_COLOR, stroke_width=4))
                elif curr_val > i:
                    progress = (curr_val - i) * 2
                    start_p = slope_number_plane.c2p(i, i, 0)
                    end_p = slope_number_plane.c2p(i + progress, i, 0)
                    path_group.add(Line(start_p, end_p, color=X_LINE_COLOR, stroke_width=4))

                # Red vertical step: (i+1, i) -> (i+1, i+1)
                if curr_val >= (i + 1.0):
                    start_p = slope_number_plane.c2p(i + 1, i, 0)
                    end_p = slope_number_plane.c2p(i + 1, i + 1, 0)
                    path_group.add(Line(start_p, end_p, color=Y_LINE_COLOR, stroke_width=4))
                elif curr_val > (i + 0.5):
                    progress = (curr_val - (i + 0.5)) * 2
                    start_p = slope_number_plane.c2p(i + 1, i, 0)
                    end_p = slope_number_plane.c2p(i + 1, i + progress, 0)
                    path_group.add(Line(start_p, end_p, color=Y_LINE_COLOR, stroke_width=4))

            return path_group

        zigzag_path = always_redraw(get_zigzag_path)

        # Flash dots shown ONLY at meetup points on the diagonal line y = x
        def get_zigzag_dots():
            curr_val = slope_pos_tracker.get_value() * 5
            dots_group = VGroup()

            for i in range(1, 5):
                # Meetup point (i, i) on the diagonal
                if curr_val >= i:
                    pt_v = slope_number_plane.c2p(i, i, 0)
                    dots_group.add(Dot(point=pt_v, color=FLASH_COLOR, radius=0.07))

                    dist_v = curr_val - i
                    if 0 <= dist_v <= 0.4:
                        prog = dist_v / 0.4
                        dots_group.add(Dot(
                            point=pt_v, color=FLASH_COLOR, radius=0.07 + 0.2 * prog,
                            fill_opacity=0, stroke_width=3, stroke_color=FLASH_COLOR, stroke_opacity=1.0 - prog
                        ))

            return dots_group

        dynamic_dots = always_redraw(get_zigzag_dots)

        def get_slope_walking_stickman():
            p_val = slope_pos_tracker.get_value()
            step = slope_step_tracker.get_value()

            current_pos = interpolate(pos_0_0, pos_5_5, p_val)
            walk_envelope = np.sin(np.clip(p_val, 0, 1) * PI)

            stride_angle = np.sin(step * 4 * PI) * 0.18 * walk_envelope
            leg_offset = 0.05 * walk_envelope
            step_lift = abs(np.sin(step * 4 * PI)) * 0.06 * walk_envelope
            foot_pos = current_pos + UP * step_lift

            head = Circle(radius=0.12, color=STICKMAN_COLOR, fill_opacity=1)
            body = Line(start=ORIGIN, end=DOWN * 0.4, stroke_width=3, color=STICKMAN_COLOR)
            head.next_to(body, UP, buff=0.04)

            arm = Line(
                start=body.get_start() + DOWN * 0.08,
                end=body.get_start() + DOWN * 0.3 + RIGHT * (0.08 - stride_angle * 0.5),
                stroke_width=3,
                color=STICKMAN_COLOR
            )

            leg_1 = Line(
                start=body.get_end(),
                end=body.get_end() + DOWN * 0.35 + RIGHT * (leg_offset + stride_angle),
                stroke_width=3,
                color=STICKMAN_COLOR
            )
            leg_2 = Line(
                start=body.get_end(),
                end=body.get_end() + DOWN * 0.35 + RIGHT * (leg_offset - stride_angle),
                stroke_width=3,
                color=STICKMAN_COLOR
            )

            stickman = VGroup(head, body, arm, leg_1, leg_2)
            stickman.move_to(foot_pos, aligned_edge=DOWN)
            return stickman

        climbing_stickman = always_redraw(get_slope_walking_stickman)

        self.remove(anchored_stickman)
        self.add(zigzag_path, dynamic_dots, climbing_stickman)

        # ----------------------------------------------------------
        # 4. ANIMATION SEQUENCE
        # ----------------------------------------------------------
        # Step A: Draw horizontal line, then vertical line (T-shape cross)
        self.play(Create(h_line), run_time=0.6)
        self.play(Create(v_line), run_time=0.6)
        self.wait(0.3)

        # Step B: Write headers x and y
        self.play(Write(headers), run_time=0.8)
        self.wait(0.5)

        # Step C: Add dynamic table values overlay
        self.add(dynamic_table_vals)

        # Step D: Stickman climbing begins with synchronous table value population
        self.play(
            slope_pos_tracker.animate.set_value(1.0),
            slope_step_tracker.animate.set_value(3.5),
            run_time=6.0,
            rate_func=linear
        )
        self.wait(2)

class Scene3(Scene):
    def construct(self):
        self.camera.background_color = WHITE

        ft1 = Text(
            "y = m(x)", 
            color=BLACK,
            t2c={"x": GREEN, 'y': RED, "m": XKCD.YELLOWBROWN},
            font_size=24, 
            slant=ITALIC,
        )

        self.play(Write(ft1), run_time=1)
        self.wait(2.0)

        ft2 = Text(
            "Where did it come from?", 
            color=BLACK,
            font_size=24, 
            slant=ITALIC,
        )

        self.play(FadeOut(ft1), Write(ft2), run_time=2)
        self.wait(3.0)

        self.play(FadeOut(ft2), run_time=2)

        ## SIMPLE MATH

        eq1 = Tex(
            r"$y = m(x)$", 
            substrings_to_isolate=["x", "y", "m"],
            font_size = 24
        )
        eq2 = Tex(
            r"$\frac{y}{x} = m$", 
            substrings_to_isolate=["x", "y", "m"],
            font_size = 28
        )
        eq3 = Tex(
            r"$m = \frac{y}{x}$", 
            substrings_to_isolate=["x", "y", "m"],
            font_size = 24
        )

        for eq in [eq1, eq2, eq3]:
            eq.set_color(BLACK)
            eq.set_color_by_tex("x", GREEN)
            eq.set_color_by_tex("y", RED)
            eq.set_color_by_tex("m",  XKCD.YELLOWBROWN)
            eq.scale(1.5) # Scale them equally

        equations = VGroup(eq1, eq2, eq3).arrange(DOWN, buff=0.6, aligned_edge=LEFT)
        
        # Play the animations sequentially
        self.play(Write(eq1))
        self.wait(1)
        
        self.play(Write(eq2))
        self.wait(2)

        self.play(Write(eq3))
        self.wait(3)

        self.play(
            equations.animate.scale(0.8).to_corner(UL, buff=1.8),
            run_time=2
        )
        self.wait(3)

        ## BUT WHY? ANS: AVERAGE - REAL LIFE Example

        ft1 = Text(
            "Car travelled 120 miles for 2 hours", 
            color=BLACK,
            t2c={"hours": GREEN, "miles": RED},
            font_size=24, 
            slant=ITALIC,
        )

        ft2 = Text(
            "What is the average of the car travelled?", 
            t2c={"average": XKCD.YELLOWBROWN},
            color=BLACK,
            font_size=24, 
            slant=ITALIC,
        )

        ft3 = MathTex(
            r"\frac{120\text{ miles}}{2\text{ hours}} = 60_{\text{miles}/{\text{hour}}",
            substrings_to_isolate=["120\text{ miles}", "miles", "2\text{ hours}", "hours", "\text{ hour}", "hour"],
            font_size=28
        )

        # Apply colors directly via Manim
        ft3.set_color(BLACK)
        ft3.set_color_by_tex("120\text{ miles}", RED)
        ft3.set_color_by_tex("miles", RED)
        ft3.set_color_by_tex("2\text{ hours}", GREEN)
        ft3.set_color_by_tex("hours", GREEN)
        ft3.set_color_by_tex("\text{ hour}", GREEN)
        ft3.set_color_by_tex("hour", GREEN)

        equations = VGroup(ft1, ft2).arrange(DOWN, buff=0.6)

        self.play(Write(ft1))
        self.wait(3)

        self.play(Write(ft2))
        self.wait(3)

        self.play(FadeOut(ft1), FadeOut(ft2))

        self.play(Write(ft3))
        self.wait(3)

        self.play(
            ft3.animate.scale(0.8).to_corner(UR, buff=2),
            run_time=2
        )
        self.wait(2)

        ## SIMILARLY

        ft4 = Text(
            "\"Where do we go vertically when we move horizontally?\"", 
            t2c={"horizontally": GREEN, 'vertically': RED},
            color=BLUE_D, 
            font_size=24, 
            slant=ITALIC,
        )

        ft5 = Text(
            "Average", 
            t2c={"Average": XKCD.YELLOWBROWN},
            color=BLUE_D,
            font_size=24, 
            slant=ITALIC,
        )

        ft6 = Text(
            "\"y depends on x\"", 
            t2c={"x": GREEN, 'y': RED},
            color=BLUE_D, 
            font_size=24, 
            slant=ITALIC,
        )

        ft7 = Text(
            "\"y = x + 1 or y = 2x \"", 
            t2c={"x": GREEN, 'y': RED},
            color=BLUE_D, 
            font_size=24, 
            slant=ITALIC,
        )

        ft8 = Text(
            "\"y equals x ie., y = x\"", 
            t2c={"x": GREEN, 'y': RED},
            color=BLACK, 
            font_size=24, 
            slant=ITALIC,
        )

        ft9 = Text(
            "x = 5", 
            t2c={"x": GREEN},
            color=BLACK,
            font_size=24, 
            slant=ITALIC,
        )

        ft10 = MathTex(
            r"m = \frac{ {{5}} }{ {{5}} } = 1", 
            font_size=24,
        )
        ft10.set_color(BLACK)

        # Access the individual mobjects by index
        # [m, =, \frac, numerator 5, denominator 5, =, 1]
        # Index 3 is the numerator, Index 4 is the denominator
        ft10[0].set_color(XKCD.YELLOWBROWN)
        ft10[1].set_color(RED)
        ft10[3].set_color(GREEN)

        self.play(Write(ft4))
        self.wait(2)

        self.play(FadeOut(ft4), Write(ft5))
        self.wait(2)

        self.play(FadeOut(ft5), Write(ft6))
        self.wait(2)

        self.play(FadeOut(ft6), Write(ft7))
        self.wait(2)

        self.play(FadeOut(ft7), Write(ft8))
        self.wait(2)

        self.play(FadeOut(ft8), Write(ft9))
        self.wait(2)

        self.play(FadeOut(ft9), Write(ft10))
        self.wait(2)

        ## CONSTANT

        ft11 = Text(
            "Slope is constant throughout the line", 
            t2c={"Slope": XKCD.YELLOWBROWN,"constant": BLACK},
            color=BLUE_D,
            font_size=24, 
            slant=ITALIC,
        )
        

        self.play(FadeOut(ft10), Write(ft11), run_time=2)
        self.wait(1.0)

class Scene4(Scene):
    def construct(self):
        self.camera.background_color = WHITE

        LINE_STROKE_WIDTH = 6
        STICKMAN_COLOR = BLACK
        UNIT_SIZE = 1.05

        # ==========================================================
        # 1. SETUP BASE COORDINATES & NUMBER PLANE
        # ==========================================================
        start_point = LEFT * 4 + RIGHT * 0.5

        rel_x = start_point[0]  # -3.5
        actual_start_pos = np.array([
            rel_x * np.cos(45 * DEGREES),
            rel_x * np.sin(45 * DEGREES),
            0
        ])

        slope_number_plane = NumberPlane(
            x_range=[0, 5, 1],
            y_range=[0, 5, 1],
            x_length=5 * UNIT_SIZE,
            y_length=5 * UNIT_SIZE,
            axis_config={
                "color": BLUE_C,
                "stroke_width": 2,
                "include_numbers": True,
                "font_size": 20,
            },
            background_line_style={
                "stroke_color": TEAL,
                "stroke_width": 1,
                "stroke_opacity": 0.4,
            }
        )

        grid_origin = slope_number_plane.c2p(0, 0, 0)
        slope_number_plane.shift(actual_start_pos - grid_origin)
        slope_number_plane.set_z_index(-1)

        pos_0_0 = slope_number_plane.c2p(0, 0, 0)
        pos_5_5 = slope_number_plane.c2p(5, 5, 0)

        # Custom labels for axes
        label_horiz = Tex("Horizontally", color=GREEN).scale(0.6)
        label_vert = Tex("Vertically", color=RED).scale(0.6)

        # Align 'Horizontally' centered below the X-axis
        label_horiz.next_to(slope_number_plane.get_x_axis(), DOWN, buff=0.2)

        # Align 'Vertically' rotated along the Y-axis on the left
        label_vert.rotate(90 * DEGREES)
        label_vert.next_to(slope_number_plane.get_y_axis(), LEFT, buff=0.3)

        # ==========================================================
        # 2. 45° TILTED SLOPE LINE
        # ==========================================================
        tilted_line = Line(
            start=LEFT * 4,
            end=RIGHT * 4,
            stroke_width=LINE_STROKE_WIDTH,
            color=BLACK,
            cap_style=CapStyleType.ROUND
        ).move_to(ORIGIN)
        tilted_line.rotate(45 * DEGREES, about_point=ORIGIN)

        # ==========================================================
        # 3. TEXT & HEADERS SETUP
        # ==========================================================
        ft9 = Text(
            "When we move horizontally, we move\nvertically upward.", 
            color=XKCD.VIOLETBLUE, 
            font_size=24, 
            slant=ITALIC,
        )
        ft9.to_corner(UL, buff=0.8).shift(UP * 0.3)

        header_x = Text("x", color=GREEN, font_size=22, weight=BOLD)
        header_y = Text("y", color=RED, font_size=22, weight=BOLD)
        headers = VGroup(header_x, header_y).arrange(RIGHT, buff=0.8)
        headers.next_to(ft9, DOWN, buff=0.5, aligned_edge=LEFT)
        headers.shift(RIGHT * 0.3)

        h_line = Line(
            start=headers.get_left() + LEFT * 0.3 + DOWN * 0.2,
            end=headers.get_right() + RIGHT * 0.3 + DOWN * 0.2,
            color=BLACK,
            stroke_width=2
        )

        v_line = Line(
            start=h_line.get_center() + UP * 0.45,
            end=h_line.get_center() + DOWN * 1.1,
            color=BLACK,
            stroke_width=2
        )

        ft1 = Tex("m = 1", color=XKCD.YELLOWBROWN).scale(0.6)

        # ==========================================================
        # 4. TRACKERS & DYNAMIC UPDATERS
        # ==========================================================
        slope_pos_tracker = ValueTracker(0)   # Starts at 0.0 (0 to 5.0)
        slope_step_tracker = ValueTracker(0)

        X_LINE_COLOR = GREEN_D
        Y_LINE_COLOR = RED_D

        # Dynamic T-Table display showing the latest step value in increments of 0.1
        def get_t_table_values():
            curr_val = slope_pos_tracker.get_value()
            vals_group = VGroup()

            if curr_val > 0:
                row_y = h_line.get_y() - 0.45
                
                # Format to 1 decimal place (0.1, 0.2, ..., 4.9, 5.0)
                formatted_val = f"{curr_val:.1f}"
                
                # Green horizontal value
                val_x = Text(formatted_val, color=GREEN, font_size=18).move_to([header_x.get_x(), row_y, 0])
                vals_group.add(val_x)

                # Red vertical value (appears when vertical component meets diagonal)
                val_y = Text(formatted_val, color=RED, font_size=18).move_to([header_y.get_x(), row_y, 0])
                vals_group.add(val_y)

            return vals_group

        dynamic_table_vals = always_redraw(get_t_table_values)

        ft1.next_to(v_line, DOWN , buff=0.5)

        # Dynamic fine-grained stair path stepping by 0.1
        def get_zigzag_path():
            curr_val = slope_pos_tracker.get_value()
            path_group = VGroup()

            step_size = 0.1
            num_steps = int(curr_val / step_size)

            for k in range(num_steps + 1):
                x_start = k * step_size
                if x_start >= curr_val:
                    break

                x_end = min(x_start + step_size, curr_val)

                # Green horizontal step segment
                p1 = slope_number_plane.c2p(x_start, x_start, 0)
                p2 = slope_number_plane.c2p(x_end, x_start, 0)
                path_group.add(Line(p1, p2, color=X_LINE_COLOR, stroke_width=3))

                # Red vertical step segment
                p3 = slope_number_plane.c2p(x_end, x_end, 0)
                path_group.add(Line(p2, p3, color=Y_LINE_COLOR, stroke_width=3))

            return path_group

        zigzag_path = always_redraw(get_zigzag_path)

        def get_slope_walking_stickman():
            p_val = slope_pos_tracker.get_value() / 5.0
            step = slope_step_tracker.get_value()

            current_pos = interpolate(pos_0_0, pos_5_5, p_val)
            walk_envelope = np.sin(np.clip(p_val, 0, 1) * PI)

            stride_angle = np.sin(step * 4 * PI) * 0.18 * walk_envelope
            leg_offset = 0.05 * walk_envelope
            step_lift = abs(np.sin(step * 4 * PI)) * 0.06 * walk_envelope
            foot_pos = current_pos + UP * step_lift

            head = Circle(radius=0.12, color=STICKMAN_COLOR, fill_opacity=1)
            body = Line(start=ORIGIN, end=DOWN * 0.4, stroke_width=3, color=STICKMAN_COLOR)
            head.next_to(body, UP, buff=0.04)

            arm = Line(
                start=body.get_start() + DOWN * 0.08,
                end=body.get_start() + DOWN * 0.3 + RIGHT * (0.08 - stride_angle * 0.5),
                stroke_width=3,
                color=STICKMAN_COLOR
            )

            leg_1 = Line(
                start=body.get_end(),
                end=body.get_end() + DOWN * 0.35 + RIGHT * (leg_offset + stride_angle),
                stroke_width=3,
                color=STICKMAN_COLOR
            )
            leg_2 = Line(
                start=body.get_end(),
                end=body.get_end() + DOWN * 0.35 + RIGHT * (leg_offset - stride_angle),
                stroke_width=3,
                color=STICKMAN_COLOR
            )

            stickman = VGroup(head, body, arm, leg_1, leg_2)
            stickman.move_to(foot_pos, aligned_edge=DOWN)
            return stickman

        climbing_stickman = always_redraw(get_slope_walking_stickman)

        # ==========================================================
        # 5. INITIAL STATE & ANIMATION SEQUENCE
        # ==========================================================
        # Add initial scene state
        self.add(
            slope_number_plane,
            label_horiz,
            label_vert,
            tilted_line,
            ft9,
            headers,
            h_line,
            v_line,
            dynamic_table_vals,
            ft1,
            zigzag_path,
            climbing_stickman
        )

        # Pause at initial position before climbing
        self.wait(3.0)

        # Smooth climbing motion from 0.0 up to 5.0
        self.play(
            slope_pos_tracker.animate.set_value(5.0),
            slope_step_tracker.animate.set_value(10.0),
            run_time=10.0,
            rate_func=linear
        )
        self.wait(2.0)

        # ==========================================================
        # 6. TRANSITION TO NEGATIVE SLOPE (y = -x) WITH 3D SPIN
        # ==========================================================
        
        # 1. Reset ONLY step tracker to stop leg animation, keeping stickman at top (5, 5)
        #    The zigzag path is cleared manually without resetting position tracker.
        zigzag_path.clear_updaters()
        self.play(
            FadeOut(zigzag_path),
            FadeOut(ft9),
            slope_step_tracker.animate.set_value(0.0),
            run_time=1.0
        )
        self.wait(0.5)

        # 2. Shift horizontal X-axis to y = 5 and move label_horiz ABOVE the line
        shift_vec = slope_number_plane.c2p(0, 5, 0) - slope_number_plane.c2p(0, 0, 0)
        target_axis = slope_number_plane.get_x_axis().copy().shift(shift_vec)

        self.play(
            slope_number_plane.get_x_axis().animate.shift(shift_vec),
            # Shift label and position it UP (above the top axis) so it stays outside the plane
            label_horiz.animate.next_to(target_axis, UP, buff=0.2),
            run_time=1.5
        )
        self.wait(0.5)

        # 3. Lock stickman at top position and rotate line + stickman together
        new_ft1 = Tex("m = -1", color=XKCD.YELLOWBROWN).scale(0.6).move_to(ft1)

        climbing_stickman.clear_updaters()  # Freezes stickman at current top position

        # Target line representing y = -x across the grid (from (0,5) to (5,0))
        target_line = Line(
            start=slope_number_plane.c2p(0, 5, 0),
            end=slope_number_plane.c2p(5, 0, 0),
            stroke_width=LINE_STROKE_WIDTH,
            color=BLACK,
            cap_style=CapStyleType.ROUND
        )

        # Reposition stickman to sit on the top left corner (0, 5) facing downwards
        target_stickman = climbing_stickman.copy()
        target_stickman.move_to(slope_number_plane.c2p(0, 5, 0), aligned_edge=DOWN)

        self.play(
            Transform(tilted_line, target_line),
            Transform(climbing_stickman, target_stickman),
            Transform(ft1, new_ft1),
            run_time=2.0
        )
        self.wait(0.5)


        # ==========================================================
        # 7. NEGATIVE SLOPE DOWNWARD CLIMBING ANIMATION
        # ==========================================================
        
        # 1. Reset trackers for the downward movement (0.0 to 5.0)
        slope_pos_tracker.set_value(0.0)
        slope_step_tracker.set_value(0.0)

        # Remove the old positive table updater
        dynamic_table_vals.clear_updaters()
        self.remove(dynamic_table_vals)

        # 2. Dynamic T-Table showing negative y values (-0.1, -0.2, ..., -5.0)
        def get_neg_t_table_values():
            curr_val = slope_pos_tracker.get_value()
            vals_group = VGroup()

            if curr_val > 0:
                row_y = h_line.get_y() - 0.45
                
                # Positive x value (0.1, 0.2, ..., 5.0)
                formatted_x = f"{curr_val:.1f}"
                val_x = Text(formatted_x, color=GREEN, font_size=18).move_to([header_x.get_x(), row_y, 0])
                vals_group.add(val_x)

                # Negative y value (-0.1, -0.2, ..., -5.0)
                formatted_y = f"-{curr_val:.1f}"
                val_y = Text(formatted_y, color=RED, font_size=18).move_to([header_y.get_x(), row_y, 0])
                vals_group.add(val_y)

            return vals_group

        dynamic_table_vals = always_redraw(get_neg_t_table_values)
        self.add(dynamic_table_vals)

        # 3. Define negative slope zigzag path: horizontal right, then vertical down
        def get_neg_zigzag_path():
            curr_val = slope_pos_tracker.get_value()
            path_group = VGroup()

            step_size = 0.1
            num_steps = int(curr_val / step_size)

            for k in range(num_steps + 1):
                x_start = k * step_size
                if x_start >= curr_val:
                    break

                x_end = min(x_start + step_size, curr_val)

                # Horizontal segment along y = 5 - x_start
                p1 = slope_number_plane.c2p(x_start, 5 - x_start, 0)
                p2 = slope_number_plane.c2p(x_end, 5 - x_start, 0)
                path_group.add(Line(p1, p2, color=X_LINE_COLOR, stroke_width=3))

                # Vertical downward segment to y = 5 - x_end
                p3 = slope_number_plane.c2p(x_end, 5 - x_end, 0)
                path_group.add(Line(p2, p3, color=Y_LINE_COLOR, stroke_width=3))

            return path_group

        # 4. Define stickman walking along y = 5 - x
        pos_0_5 = slope_number_plane.c2p(0, 5, 0)
        pos_5_0 = slope_number_plane.c2p(5, 0, 0)

        def get_neg_slope_walking_stickman():
            p_val = slope_pos_tracker.get_value() / 5.0
            step = slope_step_tracker.get_value()

            current_pos = interpolate(pos_0_5, pos_5_0, p_val)
            walk_envelope = np.sin(np.clip(p_val, 0, 1) * PI)

            stride_angle = np.sin(step * 4 * PI) * 0.18 * walk_envelope
            leg_offset = 0.05 * walk_envelope
            step_lift = abs(np.sin(step * 4 * PI)) * 0.06 * walk_envelope
            foot_pos = current_pos + UP * step_lift

            head = Circle(radius=0.12, color=STICKMAN_COLOR, fill_opacity=1)
            body = Line(start=ORIGIN, end=DOWN * 0.4, stroke_width=3, color=STICKMAN_COLOR)
            head.next_to(body, UP, buff=0.04)

            arm = Line(
                start=body.get_start() + DOWN * 0.08,
                end=body.get_start() + DOWN * 0.3 + RIGHT * (0.08 - stride_angle * 0.5),
                stroke_width=3,
                color=STICKMAN_COLOR
            )

            leg_1 = Line(
                start=body.get_end(),
                end=body.get_end() + DOWN * 0.35 + RIGHT * (leg_offset + stride_angle),
                stroke_width=3,
                color=STICKMAN_COLOR
            )
            leg_2 = Line(
                start=body.get_end(),
                end=body.get_end() + DOWN * 0.35 + RIGHT * (leg_offset - stride_angle),
                stroke_width=3,
                color=STICKMAN_COLOR
            )

            stickman = VGroup(head, body, arm, leg_1, leg_2)
            stickman.move_to(foot_pos, aligned_edge=DOWN)
            return stickman

        # Remove static transformed stickman and attach active updaters
        self.remove(climbing_stickman)
        
        new_zigzag_path = always_redraw(get_neg_zigzag_path)
        neg_climbing_stickman = always_redraw(get_neg_slope_walking_stickman)
        
        self.add(new_zigzag_path, neg_climbing_stickman)

        # 5. Update header explanation
        new_ft9 = Text(
            "When we move horizontally, we move\nvertically downward.", 
            color=XKCD.VIOLETBLUE, 
            font_size=24, 
            slant=ITALIC,
        ).to_corner(UL, buff=0.8).shift(UP * 0.5)

        # 6. Animate stickman climbing down to (5,0)
        self.play(
            Write(new_ft9),
            slope_pos_tracker.animate.set_value(5.0),
            slope_step_tracker.animate.set_value(10.0),
            run_time=10.0,
            rate_func=linear
        )
        self.wait(2.0)

        # ==========================================================
        # 8. CLEANUP & FORMULA INTRODUCTION (y = mx)
        # ==========================================================

        # 1. Clear active updaters so dynamic redraws can fade out smoothly
        new_zigzag_path.clear_updaters()
        neg_climbing_stickman.clear_updaters()
        dynamic_table_vals.clear_updaters()

        # Group all elements designated for removal
        elements_to_remove = VGroup(
            new_zigzag_path,
            neg_climbing_stickman,
            dynamic_table_vals,
            headers,
            h_line,
            v_line,
            ft1,
            new_ft9,
            label_horiz,
            label_vert
        )

        # 2. Fade out clutter, leaving only the number plane and the line
        self.play(
            FadeOut(elements_to_remove),
            run_time=2
        )
        self.wait(0.5)

        # 3. Create and position the formula y = mx on the left side of the plane
        formula = Text(
            "y = m(x)\ny = -1(x)\ny = -x", 
            color=BLUE_C,
            t2c={"x": GREEN, 'y': RED, "m": XKCD.YELLOWBROWN},
            font_size=30, 
            slant=ITALIC,
        )
        
        # Position it to the left side of the number plane with clean margins
        formula.next_to(slope_number_plane, LEFT, buff=1.2)

        # 4. Animate the appearance of the formula
        self.play(
            Write(formula),
            run_time=1.5
        )
        self.wait(2.0)


        # ==========================================================
        # 9. SHRINK COLUMN 1, THEN DUPLICATE ONE BY ONE (COLS 2 & 3)
        # ==========================================================

        # Combine original plane and line so they move and scale as one unit
        plane_and_line = VGroup(slope_number_plane, tilted_line)

        # 1. Pre-calculate layout positions for the 3 columns
        target_col1 = plane_and_line.copy().scale(0.45)
        target_col2 = plane_and_line.copy().scale(0.45)
        target_col3 = plane_and_line.copy().scale(0.45)

        three_planes = VGroup(target_col1, target_col2, target_col3).arrange(RIGHT, buff=1.0)
        three_planes.to_edge(UP, buff=0.8)

        # 2. Setup the first column's formula and labels
        final_formula1 = Text(
            "y = -x",
            color=BLUE_C,
            t2c={"x": GREEN, "y": RED},
            font_size=20,
            slant=ITALIC,
        ).next_to(target_col1, DOWN, buff=0.35)

        text_linear1 = Text(
            "LINEAR POLYNOMIAL",
            color=XKCD.MEDIUMPURPLE,
            font_size=20,
            weight=MEDIUM,
        ).next_to(final_formula1, DOWN, buff=0.25)

        text_monomial = Text(
            "MONOMIAL",
            color=XKCD.MEDIUMBLUE,
            font_size=20,
        ).next_to(text_linear1, DOWN, buff=0.2)

        column1_texts = VGroup(text_linear1, text_monomial)
        final_formula1.shift(DOWN * 0.9)
        column1_texts.shift(DOWN * 0.9)

        # Step A: Shrink & move the original plane to Column 1, update formula
        self.play(
            Transform(plane_and_line, target_col1),
            Transform(formula, final_formula1),
            run_time=2.0,
            rate_func=smooth,
        )
        self.play(
            Write(column1_texts),
            run_time=4
        )
        self.wait(0.5)

        # Step B: Duplicate from Column 1 and move into Column 2
        # SHIFT or INTERCEPT
        col2_plane = plane_and_line.copy()
        self.play(
            TransformFromCopy(plane_and_line, target_col2),
            run_time=1.2,
            rate_func=smooth,
        )
        self.wait(0.3)

        final_formula2 = Text(
            "y = -x - 1",
            color=BLUE_C,
            t2c={"x": GREEN, "y": RED},
            font_size=20,
            slant=ITALIC,
        ).next_to(target_col2, DOWN, buff=0.35)

        text_linear2 = Text(
            "LINEAR POLYNOMIAL",
            color=XKCD.MEDIUMPURPLE,
            font_size=20,
            weight=MEDIUM,
        ).next_to(final_formula2, DOWN, buff=0.25)

        text_binomial = Text(
            "BINOMIAL",
            color=XKCD.MEDIUMBLUE,
            font_size=20,
        ).next_to(text_linear2, DOWN, buff=0.2)

        column2_texts = VGroup(final_formula2, text_linear2, text_binomial)
        column2_texts.shift(DOWN * 0.9)

        self.play(
            Write(column2_texts),
            run_time=4
        )
        self.wait(0.5)

        # ==========================================================
        # SHIFT LINE TO MATCH y = -x - 2
        # ==========================================================

        plane_2 = target_col2[0]
        line_2 = target_col2[1]

        # Calculate the exact distance of 2 units on the scaled plane
        shift_down_2_units = plane_2.c2p(0, 0, 0) - plane_2.c2p(0, 1, 0)

        # Shift the line downward smoothly to represent the y-intercept of -2
        self.play(
            line_2.animate.shift(shift_down_2_units),
            run_time=2.0,
            rate_func=smooth,
        )
        self.wait(0.5)

        intercept1 = Text(
            "INTERCEPT (0)",
            color=XKCD.ORANGEYELLOW,
            font_size=20,
        ).next_to(text_linear1, DOWN, buff=0.2)

        intercept1.next_to(column1_texts, DOWN, buff = 0.25)

        intercept2 = Text(
            "INTERCEPT (-1)",
            color=XKCD.ORANGEYELLOW,
            font_size=20,
        ).next_to(text_linear2, DOWN, buff=0.2)

        intercept2.next_to(column2_texts, DOWN, buff = 0.25)

        self.play(
            Write(intercept2),
            run_time=2
        )
        self.wait(1.5)

        self.play(
            Write(intercept1),
            run_time=2
        )
        self.wait(0.5)

        self.play(Unwrite(formula, run_time=1.5))
        self.wait(0.5)

        new_final_formula1 = Text(
            "y = -x + 0",
            color=BLUE_C,
            t2c={"x": GREEN, "y": RED},
            font_size=20,
            slant=ITALIC,
        ).move_to(final_formula1, DOWN)

        
        self.play(Write(new_final_formula1, run_time=1.5))
        self.wait(0.5)

        # ==========================================================
        # STEP C: DUPLICATE COLUMN 2 (WITH SHIFTED LINE) INTO COLUMN 3
        # ==========================================================

        # Create target_col3 using target_col2 so it retains the shifted line
        target_col3 = target_col2.copy()
        
        # Reposition it to the third column slot
        # (shifting right by the same horizontal gap between col1 and col2)
        col_gap = target_col2.get_x() - target_col1.get_x()
        target_col3.shift(RIGHT * col_gap)

        # Animate the duplication from Column 2 to Column 3
        self.play(
            TransformFromCopy(target_col2, target_col3),
            run_time=1.5,
            rate_func=smooth,
        )
        self.wait(0.5)

        final_formula3 = Text(
            "y = -2x - 1",
            color=BLUE_C,
            t2c={"x": GREEN, "y": RED},
            font_size=20,
            slant=ITALIC,
        ).next_to(target_col3, DOWN, buff=0.35)

        text_linear3 = Text(
            "LINEAR POLYNOMIAL",
            color=XKCD.MEDIUMPURPLE,
            font_size=20,
            weight=MEDIUM,
        ).next_to(final_formula3, DOWN, buff=0.25)

        text_binomial = Text(
            "BINOMIAL",
            color=XKCD.MEDIUMBLUE,
            font_size=20,
        ).next_to(text_linear3, DOWN, buff=0.2)

        intercept3 = Text(
            "INTERCEPT (-1)",
            color=XKCD.ORANGEYELLOW,
            font_size=20,
        ).next_to(text_binomial, DOWN, buff=0.2)

        column3_texts = VGroup(final_formula3, text_linear3, text_binomial, intercept3)
        column3_texts.shift(DOWN * 0.4)

        self.play(
            Write(column3_texts),
            run_time=4
        )
        self.wait(0.5)

        # ==========================================================
        # ROTATE LINE IN COLUMN 3 FOR y = -2x - 1 (SLOPE = -2)
        # ==========================================================

        line_3 = target_col3[1]

        # The line currently has slope -1 (angle = -45 deg).
        # A slope of -2 has an angle of np.arctan(-2) ≈ -63.43 deg.
        # We rotate by the difference around the top-left start point (x=0, y=-1):
        angle_diff = np.arctan(-2) - np.arctan(-1)  # ≈ -18.43 degrees

        self.play(
            Rotate(
                line_3,
                angle=angle_diff,
                about_point=line_3.get_start(),
                rate_func=smooth,
            ),
            run_time=2.0,
        )
        self.wait(1.0)

        slope1 = Text(
            "SLOPE (-1)",
            color=XKCD.REDBROWN,
            font_size=20,
        ).next_to(intercept1, DOWN, buff=0.2)

        slope2 = Text(
            "SLOPE (-1)",
            color=XKCD.REDBROWN,
            font_size=20,
        ).next_to(intercept2, DOWN, buff=0.2)
        
        slope3 = Text(
            "SLOPE (-2)",
            color=XKCD.REDBROWN,
            font_size=20,
        ).next_to(intercept3, DOWN, buff=0.2)

        self.play(
            Write(slope3),
            run_time=2
        )
        self.wait(0.5)

        self.play(
            Write(slope2),
            run_time=2
        )
        self.wait(0.5)

        self.play(Unwrite(final_formula2, run_time=1.5))
        self.wait(0.5)

        new_final_formula2 = Text(
            "y = -1x - 1",
            color=BLUE_C,
            t2c={"x": GREEN, "y": RED},
            font_size=20,
            slant=ITALIC,
        ).move_to(final_formula2, DOWN)

        self.play(Write(new_final_formula2, run_time=1.5))
        self.wait(0.5)

        self.play(
            Write(slope1),
            run_time=2
        )
        self.wait(0.5)

        self.play(Unwrite(new_final_formula1, run_time=1.5))
        self.wait(0.5)

        new_final_formula1_2 = Text(
            "y = -1x - 0",
            color=BLUE_C,
            t2c={"x": GREEN, "y": RED},
            font_size=20,
            slant=ITALIC,
        ).move_to(new_final_formula1, DOWN)

        self.play(Write(new_final_formula1_2, run_time=1.5))
        self.wait(0.5)


class Scene5(Scene):
    def construct(self):
        self.camera.background_color = WHITE

        LINE_STROKE_WIDTH = 5
        UNIT_SIZE = 1.05

        # 1. Coordinate Grid Setup
        slope_number_plane = NumberPlane(
            x_range=[0, 5, 1],
            y_range=[0, 5, 1],
            x_length=5 * UNIT_SIZE,
            y_length=5 * UNIT_SIZE,
            axis_config={
                "color": BLUE_C,
                "stroke_width": 2,
                "include_numbers": True,
                "font_size": 20,
                "numbers_to_include": range(0, 6),
                "decimal_number_config": {"color": BLACK, "num_decimal_places": 0,},
            },
            background_line_style={
                "stroke_color": TEAL,
                "stroke_width": 1,
                "stroke_opacity": 0.4,
            }
        )
        slope_number_plane.shift(RIGHT * 1.5)
        slope_number_plane.set_z_index(-1)

        # Shift all y-axis numbers to the left side of the axis ticks
        for num in slope_number_plane.y_axis.numbers:
            num.next_to(slope_number_plane.c2p(0, num.get_value(), 0), LEFT, buff=0.2)

        self.play(FadeIn(slope_number_plane), run_time = 2)
        self.wait(0.5)

        # 2. Text layout on the left side
        left_anchor = LEFT * 6.0 + UP * 2.2

        line1 = Text(
            "Input x, Output y = x", 
            color=BLUE_E,
            t2c={"x": GREEN, "y": RED},
            font_size=20,
            slant=ITALIC,
        )
        line1.move_to(left_anchor, aligned_edge=LEFT)

        line2 = Text(
            "(x, y) as Point",
            color=BLUE_E,
            t2c={"x": GREEN, "y": RED},
            font_size=20,
            slant=ITALIC
        )
        line2.next_to(line1, DOWN, buff=0.4, aligned_edge=LEFT)

        # Container row for side-by-side points
        points_row_1 = VGroup()
        points_row_2 = VGroup()

        self.play(Write(line1), run_time=1.5)
        self.wait(1)
        self.play(Write(line2), run_time=1.5)
        self.wait(1)

        # 3. Animate points side by side with commas and plot simultaneously on grid
        dots = VGroup()
        last_item = None

        for val in range(0, 6):
            pt_coords = slope_number_plane.c2p(val, val, 0)
            dot = Dot(point=pt_coords, radius=0.08, color=YELLOW_E).set_z_index(2)
            dots.add(dot)

            text_str = f"({val}, {val})," if val < 5 else f"({val}, {val})"
            coord_item = Text(text_str, color=BLUE_E, font_size=20, slant=ITALIC)

            if val == 0:
                coord_item.next_to(line2, DOWN, buff=0.6, aligned_edge=LEFT)
                points_row_1.add(coord_item)
            elif val <= 2:
                coord_item.next_to(last_item, RIGHT, buff=0.18)
                points_row_1.add(coord_item)
            elif val == 3:
                coord_item.next_to(points_row_1, DOWN, buff=0.35, aligned_edge=LEFT)
                points_row_2.add(coord_item)
            else:
                coord_item.next_to(last_item, RIGHT, buff=0.18)
                points_row_2.add(coord_item)

            last_item = coord_item

            # Add the dot directly to the scene so it persists permanently,
            # then write the text and animate the point appearance simultaneously
            self.add(dot)
            self.play(
                Write(coord_item),
                GrowFromCenter(dot),
                Flash(dot, color=RED, line_length=0.15, flash_radius=0.25),
                run_time=0.6
            )
            self.wait(0.15)

        
        self.wait(1.5)
        
        # 4. Draw connecting line y = x through the points
        line_y_equals_x = Line(
            start=slope_number_plane.c2p(0, 0, 0),
            end=slope_number_plane.c2p(5, 5, 0),
            stroke_width=3.5,
            color=BLACK,
            cap_style=CapStyleType.ROUND
        )

        self.play(
            Create(line_y_equals_x),
            run_time=2
        )
        self.wait(1.5)

        # 5. Clean up points and simplify text to y = x
        all_left_text = VGroup(line1, line2, points_row_1, points_row_2)

        # Target consolidated equation positioned where the explanation was
        final_formula = Text("y = x", color=BLUE_C, font_size=44, t2c={"x": GREEN, "y": RED}, slant=ITALIC)
        final_formula.move_to(all_left_text.get_center())

        self.play(
            # Fade out the discrete plotted dots
            FadeOut(dots),
            # Morph the explanatory text lines and point tokens into y = x
            ReplacementTransform(all_left_text, final_formula),
            run_time=1.5
        )
        self.wait(2.0)

        # 5a. Plot two colored points on y = x and calculate slope on the left side
        # Choose two points on y = x, e.g., (2, 2) and (3, 3)
        pt1_coords = slope_number_plane.c2p(2, 2, 0)
        pt2_coords = slope_number_plane.c2p(3, 3, 0)

        slope_dot1 = Dot(point=pt1_coords, radius=0.09, color=TEAL_E).set_z_index(4)
        slope_dot2 = Dot(point=pt2_coords, radius=0.09, color=TEAL_E).set_z_index(4)

        label_pt1 = Text("(2, 2)", color=PURPLE_E, font_size=20, weight=BOLD).next_to(slope_dot1, DOWN + RIGHT, buff=0.1)
        label_pt2 = Text("(3, 3)", color=PURPLE_E, font_size=20, weight=BOLD).next_to(slope_dot2, DOWN + RIGHT, buff=0.1)

        # Pop the two points and their labels onto the main line
        self.play(
            GrowFromCenter(slope_dot1),
            GrowFromCenter(slope_dot2),
            FadeIn(label_pt1),
            FadeIn(label_pt2),
            run_time=1.2
        )
        self.wait(0.8)

        # Shift "y = x" up slightly on the left side to make room for the slope calculation
        self.play(
            final_formula.animate.shift(UP * 1.4),
            run_time=0.8
        )

        # Write the slope formula below "y = x"
        slope_formula = MathTex(
            r"m = \frac{y_2 - y_1}{x_2 - x_1}",
            color=BLUE_E,
            font_size=34
        )
        slope_formula.next_to(final_formula, DOWN, buff=0.6)

        self.play(Write(slope_formula), run_time=1.5)
        self.wait(1.0)

        # Animate substituting the point coordinates (3, 3) and (2, 2) into the formula
        slope_substituted = MathTex(
            r"m = \frac{3 - 2}{3 - 2}",
            color=BLUE_E,
            font_size=34
        )
        slope_substituted.move_to(slope_formula.get_center())

        self.play(
            TransformMatchingShapes(slope_formula, slope_substituted),
            run_time=1.5
        )
        self.wait(1.0)

        # Animate simplifying to the final slope value (m = 1)
        slope_result = MathTex(
            r"m = 1",
            color=ORANGE,
            font_size=38
        )
        slope_result.move_to(slope_substituted.get_center())

        self.play(
            TransformMatchingShapes(slope_substituted, slope_result),
            run_time=1.2
        )
        self.wait(1.5)

        # Clean up the slope calculation and points, and return "y = x" to its center spot before 5b
        self.play(
            FadeOut(slope_dot1),
            FadeOut(slope_dot2),
            FadeOut(label_pt1),
            FadeOut(label_pt2),
            FadeOut(slope_result),
            final_formula.animate.shift(DOWN * 1.4),
            run_time=1.0
        )
        self.wait(0.5)

        # 5a_2. Appear a dot at a random point on y = x and blink
        import random
        rand_val = round(random.uniform(0.5, 4.5), 2)
        random_pt_coords = slope_number_plane.c2p(rand_val, rand_val, 0)

        random_dot = Dot(point=random_pt_coords, radius=0.09, color=RED_E).set_z_index(4)

        # Pop the random dot onto the line
        self.play(GrowFromCenter(random_dot), run_time=0.6)

        # Blink the dot a few times
        for _ in range(3):
            self.play(
                random_dot.animate.scale(1.4).set_opacity(0.2),
                run_time=0.25
            )
            self.play(
                random_dot.animate.scale(1 / 1.4).set_opacity(1.0),
                run_time=0.25
            )

        self.wait(0.5)
        self.play(FadeOut(random_dot), run_time=0.5)
        self.wait(0.5)

        # 5b. Highlight segment moving to and fro along y = x
        # Line segment spanning between (2, 2) and (3, 3) as the base segment
        seg_p1 = slope_number_plane.c2p(2, 2, 0)
        seg_p2 = slope_number_plane.c2p(3, 3, 0)

        moving_segment = Line(
            start=seg_p1,
            end=seg_p2,
            stroke_width=6.0,
            color=YELLOW_E,
            cap_style=CapStyleType.ROUND
        ).set_z_index(3)

        # Vector along y = x corresponding to a shift of +1.5 units in x and y
        shift_vector = slope_number_plane.c2p(1.5, 1.5, 0) - slope_number_plane.c2p(0, 0, 0)

        # 1. Pop the segment into view
        self.play(FadeIn(moving_segment, scale=0.8), run_time=0.8)

        # 2. Slide smoothly up-right, slide down-left, then return to center
        self.play(
            moving_segment.animate.shift(shift_vector),
            run_time=2.2,
            rate_func=smooth
        )
        self.play(
            moving_segment.animate.shift(-2 * shift_vector),
            run_time=3.5,
            rate_func=smooth
        )
        self.play(
            moving_segment.animate.shift(shift_vector),
            run_time=2.2,
            rate_func=smooth
        )

        # 3. Fade out the segment before continuing to the next step
        self.play(FadeOut(moving_segment), run_time=0.8)
        self.wait(1.0)

        # 6. Shift line to y = x + 1 and transform equation simultaneously
        # Target line: for x in [0, 4], y ranges from 1 to 5 (stays within grid bounds [0, 5])
        line_y_equals_x_plus_1 = Line(
            start=slope_number_plane.c2p(0, 1, 0),
            end=slope_number_plane.c2p(4, 5, 0),
            stroke_width=3.5,
            color=BLACK,
            cap_style=CapStyleType.ROUND
        )

        # Target equation text
        formula_plus_1 = Text(
            "y = x + 1",
            color=BLUE_C,
            font_size=44,
            t2c={"x": GREEN, "y": RED, "1": ORANGE},
            slant=ITALIC
        )
        formula_plus_1.move_to(final_formula.get_center())

        self.play(
            Transform(line_y_equals_x, line_y_equals_x_plus_1),
            TransformMatchingShapes(final_formula, formula_plus_1),
            run_time=2.0
        )
        self.wait(2.0)

        # 6b. Highlight segment moving to and fro along y = x + 1
        # Line segment spanning between (1.5, 2.5) and (2.5, 3.5) on y = x + 1
        seg_p1_plus1 = slope_number_plane.c2p(1.5, 2.5, 0)
        seg_p2_plus1 = slope_number_plane.c2p(2.5, 3.5, 0)

        moving_segment_plus1 = Line(
            start=seg_p1_plus1,
            end=seg_p2_plus1,
            stroke_width=6.0,
            color=YELLOW_E,
            cap_style=CapStyleType.ROUND
        ).set_z_index(3)

        # Shift vector along the line (same direction as y = x since slope m = 1)
        shift_vector_plus1 = slope_number_plane.c2p(1.0, 1.0, 0) - slope_number_plane.c2p(0, 0, 0)

        # 1. Pop the segment into view
        self.play(FadeIn(moving_segment_plus1, scale=0.8), run_time=0.8)

        # 2. Slide smoothly up-right, slide down-left, then return to center
        self.play(
            moving_segment_plus1.animate.shift(shift_vector_plus1),
            run_time=2.2,
            rate_func=smooth
        )
        self.play(
            moving_segment_plus1.animate.shift(-2 * shift_vector_plus1),
            run_time=3.5,
            rate_func=smooth
        )
        self.play(
            moving_segment_plus1.animate.shift(shift_vector_plus1),
            run_time=2.2,
            rate_func=smooth
        )

        # 3. Fade out the segment before continuing
        self.play(FadeOut(moving_segment_plus1), run_time=0.8)
        self.wait(1.0)

        # 7. Rotate/steepen line to y = 2x + 1 and transform equation simultaneously
        # Target line: starts at (0, 1), hits top edge at y = 5 when x = 2
        line_y_equals_2x_plus_1 = Line(
            start=slope_number_plane.c2p(0, 1, 0),
            end=slope_number_plane.c2p(2, 5, 0),
            stroke_width=3.5,
            color=BLACK,
            cap_style=CapStyleType.ROUND
        )

        # Target equation text
        formula_2x_plus_1 = Text(
            "y = 2x + 1",
            color=BLUE_C,
            font_size=44,
            t2c={"2": YELLOW_E, "x": GREEN, "y": RED, "1": ORANGE},
            slant=ITALIC
        )
        formula_2x_plus_1.move_to(formula_plus_1.get_center())

        self.play(
            Transform(line_y_equals_x, line_y_equals_2x_plus_1),
            TransformMatchingShapes(formula_plus_1, formula_2x_plus_1),
            run_time=2.0
        )
        self.wait(2.0)

        # 7b. Highlight segment moving to and fro along y = 2x + 1
        # Line segment spanning between (0.75, 2.5) and (1.25, 3.5) on y = 2x + 1
        seg_p1_2x1 = slope_number_plane.c2p(0.75, 2.5, 0)
        seg_p2_2x1 = slope_number_plane.c2p(1.25, 3.5, 0)

        moving_segment_2x1 = Line(
            start=seg_p1_2x1,
            end=seg_p2_2x1,
            stroke_width=6.0,
            color=YELLOW_E,
            cap_style=CapStyleType.ROUND
        ).set_z_index(3)

        # Shift vector along the line (slope m = 2 -> dx = 0.5, dy = 1.0)
        shift_vector_2x1 = slope_number_plane.c2p(0.5, 1.0, 0) - slope_number_plane.c2p(0, 0, 0)

        # 1. Pop the segment into view
        self.play(FadeIn(moving_segment_2x1, scale=0.8), run_time=0.8)

        # 2. Slide smoothly up-right, down-left, then return to center
        self.play(
            moving_segment_2x1.animate.shift(shift_vector_2x1),
            run_time=2.2,
            rate_func=smooth
        )
        self.play(
            moving_segment_2x1.animate.shift(-2 * shift_vector_2x1),
            run_time=3.5,
            rate_func=smooth
        )
        self.play(
            moving_segment_2x1.animate.shift(shift_vector_2x1),
            run_time=2.2,
            rate_func=smooth
        )

        # 3. Fade out the segment before continuing
        self.play(FadeOut(moving_segment_2x1), run_time=0.8)
        self.wait(1.0)

        # 8. Transform everything into the 3 equations centered on screen
        # Create the 3 target equations
        eq3 = Text(
            "y = x\ny = x + 1\ny = 2x + 1",
            color=BLUE_C,
            font_size=40,
            t2c={"2": YELLOW_E, "x": GREEN, "y": RED, "1": ORANGE},
            slant=ITALIC
        )

        eq3.move_to(UP * 1.1)

        self.play(
            # Clear the grid and the line from the scene
            FadeOut(slope_number_plane),
            FadeOut(line_y_equals_x),
            # Transform the active formula into the bottom equation of the list
            Transform(formula_2x_plus_1, eq3),
            run_time=2.0
        )
        self.wait(2.5)

        # 9. Transform the 3 equations into "Linear Polynomial"
        linear_poly_text = Text(
            "Linear Polynomial",
            color=BLUE_E,
            font_size=44,
            weight=BOLD
        )
        linear_poly_text.move_to(eq3.get_center())

        self.play(
            Transform(formula_2x_plus_1, linear_poly_text),
            run_time=1.8
        )
        self.wait(2.5)

        # 10. Transform "Linear Polynomial" into "Non Linear Polynomial"
        non_linear_poly_text = Text(
            "Non Linear Polynomials",
            color=BLUE_E,
            font_size=44,
            weight=BOLD
        )
        non_linear_poly_text.move_to(linear_poly_text.get_center())

        self.play(
            TransformMatchingShapes(formula_2x_plus_1, non_linear_poly_text),
            run_time=1.5
        )
        self.wait(2.5)


class Scene6(Scene):
    def construct(self):
        self.camera.background_color = WHITE

        UNIT_SIZE = 1.05

        # 1. Start with "y = x" in the center of the screen
        eq_linear = Text(
            "y = x",
            color=BLUE_C,
            font_size=48,
            t2c={"x": GREEN, "y": RED},
            slant=ITALIC
        ).move_to(ORIGIN)

        self.play(Write(eq_linear), run_time=1.2)
        self.wait(1.0)

        # 2. Transform into "y = x²" in the center
        eq_quadratic = Text(
            "y = x²",
            color=BLUE_C,
            font_size=48,
            t2c={"x": GREEN, "y": RED, "²": ORANGE},
            slant=ITALIC
        ).move_to(ORIGIN)

        self.play(TransformMatchingShapes(eq_linear, eq_quadratic), run_time=1.5)
        self.wait(1.0)

        # 3. Slide label left & fade in the 1-quadrant NumberPlane (x from 0 to 5, y from 0 to 10)
        left_anchor = LEFT * 6.0 + UP * 2.2

        first_quad_plane = NumberPlane(
            x_range=[0, 5, 1],
            y_range=[0, 10, 1],
            x_length=4 * UNIT_SIZE,
            y_length=5 * UNIT_SIZE,
            axis_config={
                "color": BLUE_C,
                "stroke_width": 2,
                "include_numbers": True,
                "font_size": 20,
                "decimal_number_config": {"color": BLACK, "num_decimal_places": 0},
            },
            y_axis_config={
                "numbers_to_include": range(1, 11),
            },
            background_line_style={
                "stroke_color": TEAL,
                "stroke_width": 1,
                "stroke_opacity": 0.4,
            }
        )
        first_quad_plane.shift(RIGHT * 2.2)
        first_quad_plane.set_z_index(-1)

        # Ensure y-axis labels sit on the left outside of the axis
        for num in first_quad_plane.y_axis.numbers:
            num.next_to(first_quad_plane.c2p(0, num.get_value(), 0), LEFT, buff=0.18)

        self.play(
            eq_quadratic.animate.scale(0.65).move_to(left_anchor, aligned_edge=LEFT),
            FadeIn(first_quad_plane),
            run_time=1.8
        )
        self.wait(0.8)

        # 4. Plot x from 0 to 3 sequentially
        points_row_1 = VGroup()
        dots = VGroup()
        last_item = None

        first_x_values = [0, 1, 2, 3]

        for idx, x_val in enumerate(first_x_values):
            y_val = x_val ** 2
            pt_coords = first_quad_plane.c2p(x_val, y_val, 0)

            dot = Dot(point=pt_coords, radius=0.08, color=YELLOW_E).set_z_index(2)
            dots.add(dot)

            text_str = f"({x_val}, {y_val})," if idx < len(first_x_values) - 1 else f"({x_val}, {y_val})"
            coord_item = Text(text_str, color=BLUE_E, font_size=20, slant=ITALIC)

            if idx == 0:
                coord_item.next_to(eq_quadratic, DOWN, buff=0.6, aligned_edge=LEFT)
            else:
                coord_item.next_to(last_item, RIGHT, buff=0.18)

            points_row_1.add(coord_item)
            last_item = coord_item

            self.add(dot)
            self.play(
                Write(coord_item),
                GrowFromCenter(dot),
                Flash(dot, color=RED, line_length=0.15, flash_radius=0.25),
                run_time=0.65
            )
            self.wait(0.15)

        self.wait(0.5)

        # 5. Draw the half parabola (x from 0 to 3)
        half_parabola = first_quad_plane.plot(
            lambda x: x ** 2,
            x_range=[0, 3],
            color=BLACK,
            stroke_width=3.5
        )

        self.play(Create(half_parabola), run_time=1.5)
        self.wait(1.5)

        # 6. Reshape the NumberPlane into 2 quadrants (x from -5 to 5)
        two_quad_plane = NumberPlane(
            x_range=[-5, 5, 1],
            y_range=[0, 10, 1],
            x_length=5.5 * UNIT_SIZE,  # Sized slightly larger to accomodate -5 to 5
            y_length=5 * UNIT_SIZE,
            axis_config={
                "color": BLUE_C,
                "stroke_width": 2,
                "include_numbers": True,
                "font_size": 20,
                "decimal_number_config": {"color": BLACK, "num_decimal_places": 0},
            },
            x_axis_config={
                "numbers_to_include": [-5, -4, -3, -2, -1, 1, 2, 3, 4, 5],
            },
            y_axis_config={
                "numbers_to_include": range(1, 11),
            },
            background_line_style={
                "stroke_color": TEAL,
                "stroke_width": 1,
                "stroke_opacity": 0.4,
            }
        )
        two_quad_plane.shift(RIGHT * 3.0)  # Move slightly right to provide padding for -5
        two_quad_plane.set_z_index(-1)

        # Correct Y-Axis positionings for the new reshaped plane
        for num in two_quad_plane.y_axis.numbers:
            num.next_to(two_quad_plane.c2p(0, num.get_value(), 0), LEFT, buff=0.18)

        # Define targets on the transformed plane
        target_dots = VGroup()
        for idx, x_val in enumerate(first_x_values):
            y_val = x_val ** 2
            pt_coords = two_quad_plane.c2p(x_val, y_val, 0)
            target_dots.add(Dot(point=pt_coords, radius=0.08, color=YELLOW_E).set_z_index(2))

        target_half_parabola = two_quad_plane.plot(
            lambda x: x ** 2,
            x_range=[0, 3],
            color=BLACK,
            stroke_width=3.5
        )

        # Update and transform the existing visuals to match the 2-quadrant space scale
        self.play(
            ReplacementTransform(first_quad_plane, two_quad_plane),
            ReplacementTransform(dots, target_dots),
            ReplacementTransform(half_parabola, target_half_parabola),
            run_time=2.0
        )
        self.wait(1.0)

        # Update references
        dots = target_dots
        half_parabola = target_half_parabola

        # 7. Plot the remaining values from x = -3 to -1 in 2-quadrant space
        points_row_2 = VGroup()
        remaining_dots = VGroup()
        last_item_row2 = None

        remaining_x_values = [-1, -2, -3]

        for idx, x_val in enumerate(remaining_x_values):
            y_val = x_val ** 2
            pt_coords = two_quad_plane.c2p(x_val, y_val, 0)

            dot = Dot(point=pt_coords, radius=0.08, color=YELLOW_E).set_z_index(2)
            remaining_dots.add(dot)

            text_str = f"({x_val}, {y_val})," if idx < len(remaining_x_values) - 1 else f"({x_val}, {y_val})"
            coord_item = Text(text_str, color=BLUE_E, font_size=20, slant=ITALIC)

            if idx == 0:
                coord_item.next_to(points_row_1, DOWN, buff=0.35, aligned_edge=LEFT)
            else:
                coord_item.next_to(last_item_row2, RIGHT, buff=0.18)

            points_row_2.add(coord_item)
            last_item_row2 = coord_item

            self.add(dot)
            self.play(
                Write(coord_item),
                GrowFromCenter(dot),
                Flash(dot, color=RED, line_length=0.15, flash_radius=0.25),
                run_time=0.65
            )
            self.wait(0.15)

        self.wait(0.5)

        # 8. Draw only the remaining left portion of the parabola outward from (0, 0) to (-3, 9)
        remaining_parabola = two_quad_plane.plot(
            lambda x: x ** 2,
            x_range=[-3, 0],
            color=BLACK,
            stroke_width=3.5
        ).reverse_direction()

        self.play(
            Create(remaining_parabola),
            run_time=1.5
        )
        self.wait(2.5)

        # 9. Slowly plot two new points on the parabola: (-2, 4) and (3, 9)
        p1_coords = two_quad_plane.c2p(-2, 4, 0)
        p2_coords = two_quad_plane.c2p(3, 9, 0)

        secant_dot_1 = Dot(point=p1_coords, radius=0.09, color=RED_E).set_z_index(4)
        secant_dot_2 = Dot(point=p2_coords, radius=0.09, color=RED_E).set_z_index(4)

        self.play(GrowFromCenter(secant_dot_1), run_time=1.2)
        self.wait(0.4)
        self.play(GrowFromCenter(secant_dot_2), run_time=1.2)
        self.wait(0.6)

        # 10. Draw a secant line passing through (-2, 4) and (3, 9) -> slope m = 1, equation y = x + 6
        secant_line = Line(
            start=two_quad_plane.c2p(-4.5, 1.5, 0),
            end=two_quad_plane.c2p(4, 10, 0),
            color=RED_E,
            stroke_width=3.5
        ).set_z_index(3)

        self.play(Create(secant_line), run_time=1.5)
        self.wait(0.8)

        # 11. Remove the yellow plots and their coordinate text from the left side
        all_yellow_dots = VGroup(*dots, *remaining_dots)
        all_coord_texts = VGroup(points_row_1, points_row_2)

        self.play(
            FadeOut(all_yellow_dots),
            FadeOut(all_coord_texts),
            run_time=1.2
        )
        self.wait(0.5)

        # 12. Draw Rise & Run guides on the plane and show the slope calculation on the left
        corner_coords = two_quad_plane.c2p(3, 4, 0)

        run_line = DashedLine(p1_coords, corner_coords, color=GREEN_E, stroke_width=3).set_z_index(3)
        rise_line = DashedLine(corner_coords, p2_coords, color=ORANGE, stroke_width=3).set_z_index(3)

        run_label = MathTex(r"\text{Run} = 5", color=GREEN_E, font_size=24).next_to(run_line, DOWN, buff=0.15)
        rise_label = MathTex(r"\text{Rise} = 5", color=ORANGE, font_size=24).next_to(rise_line, RIGHT, buff=0.15)

        # Slope equations arranged cleanly below y = x² on the left side
        slope_formula = MathTex(
            r"\text{Slope} = \frac{\text{Rise}}{\text{Run}} = \frac{y_2 - y_1}{x_2 - x_1}",
            color=BLUE_E,
            font_size=26
        )
        slope_formula.next_to(eq_quadratic, DOWN, buff=0.6, aligned_edge=LEFT)

        slope_sub = MathTex(
            r"= \frac{9 - 4}{3 - (-2)} = \frac{5}{5} = 1",
            color=RED_E,
            font_size=28
        )
        slope_sub.next_to(slope_formula, DOWN, buff=0.35, aligned_edge=LEFT)

        self.play(
            Create(run_line),
            Write(run_label),
            Create(rise_line),
            Write(rise_label),
            Write(slope_formula),
            run_time=1.8
        )
        self.wait(0.6)
        self.play(Write(slope_sub), run_time=1.5)
        self.wait(2.5)

        # 13. Place dots with equal visual spacing along the parabola arc between (-2, 4) and (3, 9)
        sub_curve = two_quad_plane.plot(
            lambda x: x ** 2,
            x_range=[-2, 3],
        )

        # Equal spacing based on visual arc length (e.g., 0.14 Manim units between dot centers)
        dot_gap = 0.14
        num_dots = int(sub_curve.get_arc_length() / dot_gap)

        # Exclude t = 0 and t = 1 so the endpoints (-2, 4) and (3, 9) are untouched
        proportions = np.linspace(0, 1, num_dots + 1)[1:-1]

        curve_dots = VGroup(*[
            Dot(
                point=sub_curve.point_from_proportion(t),
                radius=0.045,
                color=TEAL_D
            ).set_z_index(4)
            for t in proportions
        ])

        self.play(
            LaggedStart(
                *[GrowFromCenter(dot) for dot in curve_dots],
                lag_ratio=0.06
            ),
            run_time=2.5
        )
        self.wait(2.5)

        ## Because a non-linear curve changes direction constantly, it does not have one single slope.

        # 14. Clear previous secant clutter or keep it minimal, then draw tangent at (-2, 4)
        self.wait(1.5)

        # Fade out the previous secant line, rise/run guides, slope formulas, and teal dots
        self.play(
            FadeOut(secant_line),
            FadeOut(run_line),
            FadeOut(rise_line),
            FadeOut(run_label),
            FadeOut(rise_label),
            FadeOut(slope_formula),
            FadeOut(slope_sub),
            FadeOut(curve_dots),
            FadeOut(secant_dot_2),
            run_time=1.2
        )
        self.wait(0.8)

        # Tangent line at (-2, 4): y = -4x - 4
        # Using a small x-range around x = -2 (from x = -2.45 to x = -1.55) for a short segment
        tangent_line = two_quad_plane.plot(
            lambda x: -4 * x - 4,
            x_range=[-2.45, -1.55],
            color=RED_C,
            stroke_width=4
        ).set_z_index(4)

        self.play(Create(tangent_line), run_time=1.5)
        self.wait(0.8)

        # 15. Write the tangent line equation on the left side below y = x²
        tangent_label = Text(
            "Tangent (-2, 4):",
            color=BLUE_E,
            font_size=22,
            slant=ITALIC
        ).next_to(eq_quadratic, DOWN, buff=0.6, aligned_edge=LEFT)

        tangent_eq = MathTex(
            r"y = -4x - 4",
            color=PURPLE_E,
            font_size=30
        ).next_to(tangent_label, DOWN, buff=0.3, aligned_edge=LEFT)

        self.play(Write(tangent_label), run_time=1.0)
        self.play(Write(tangent_eq), run_time=1.2)
        self.wait(2.5)

        instant_rate_label = VGroup(
            Text("Instantaneous rate of change:", color=BLUE_E, font_size=22, slant=ITALIC),
            MathTex(r"m = -4", color=PURPLE_E, font_size=30)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        instant_rate_label.next_to(tangent_eq, DOWN, buff=0.45, aligned_edge=LEFT)

        self.play(Write(instant_rate_label), run_time=1.4)
        self.wait(2.5)


class Scene7(Scene):
    def construct(self):
        # 1. Set white background
        self.camera.background_color = WHITE

        # 2. Define source (bottom-mid) and destination (top-mid) with symmetric margins
        margin = 1.0
        bottom_y = -config.frame_height / 2 + margin
        top_y = config.frame_height / 2 - margin

        source_pos = np.array([0.0, bottom_y, 0.0])
        dest_pos = np.array([0.0, top_y, 0.0])

        dot_radius = 0.1
        source_dot = Dot(point=source_pos, color=BLACK, radius=dot_radius, z_index=3)
        dest_dot = Dot(point=dest_pos, color=BLACK, radius=dot_radius, z_index=3)

        self.play(FadeIn(source_dot, scale=1.5), FadeIn(dest_dot, scale=1.5))
        self.wait(0.5)

        # 3. Create and animate flags at source and destination (no Start/End labels)
        source_flag = self.create_flag(
            base_point=source_pos,
            flag_color=GREEN_E,
        )
        dest_flag = self.create_flag(
            base_point=dest_pos,
            flag_color=RED_E,
        )

        self.play(Create(source_flag), Create(dest_flag), run_time=1.2)
        self.wait(0.4)

        # 4. Draw the straight dashed line from source to destination right after flags
        straight_line = DashedLine(
            start=source_pos,
            end=dest_pos,
            dash_length=0.18,
            dashed_ratio=0.55,
            color=RED_E,
            stroke_width=4,
            z_index=3,
        )
        self.play(Create(straight_line), run_time=1.4, rate_func=linear)
        self.wait(0.4)

        # 4a. Pick 3 fixed positions along the straight dashed line and draw dots one by one
        sample_proportions = [0.25, 0.50, 0.78]
        line_dots = VGroup(*[
            Dot(
                point=interpolate(source_pos, dest_pos, t),
                color=PURPLE_E,
                radius=0.09,
                z_index=4,
            )
            for t in sample_proportions
        ])

        for dot in line_dots:
            self.play(FadeIn(dot, scale=1.6), run_time=0.45)
        self.wait(0.3)

        # 5. Show Distance, Time, and Average Rate of Change on the right side (right-aligned)
        distance_text = Text("Distance = 150 km", font_size=22, color=BLACK)
        time_text = Text("Time travelled = 2 hours", font_size=22, color=BLACK)
        speed_text = Text(
            "Average rate of change (Speed)",
            font_size=22,
            color=BLUE_E,
            weight=BOLD,
            line_spacing=1.2,
        )
        cal1 = Text("= 150 / 2", font_size=22, color=BLACK)
        cal2 = Text("= 75 km/h", font_size=22, color=BLACK)

        stats_group = VGroup(distance_text, time_text, speed_text, cal1, cal2).arrange(
            DOWN, aligned_edge=RIGHT, buff=0.22
        )
        stats_group.to_corner(DR, buff=0.45).shift(UP * 1.5)

        self.play(FadeIn(distance_text, shift=UP * 0.15), run_time=0.7)
        self.play(FadeIn(time_text, shift=UP * 0.15), run_time=0.7)
        self.wait(0.3)
        self.play(Write(speed_text), run_time=1.2)
        self.play(Write(cal1), run_time=1.2)
        self.play(Write(cal2), run_time=1.2)
        self.wait(0.6)

        # 6. Create and draw the full S-curve path
        start_anchor = source_pos + UP * dot_radius
        end_anchor = dest_pos + DOWN * dot_radius
        mid_pos = np.array([0.0, 0.0, 0.0])

        horizontal_reach = config.frame_width * 0.42

        lower_curve = CubicBezier(
            start_anchor,
            start_anchor + np.array([0.0, 1.3, 0.0]),
            mid_pos + np.array([-horizontal_reach, -1.5, 0.0]),
            mid_pos,
        )

        upper_curve = CubicBezier(
            mid_pos,
            mid_pos + np.array([horizontal_reach, 1.5, 0.0]),
            end_anchor + np.array([0.0, -1.3, 0.0]),
            end_anchor,
        )

        raw_path = VMobject()
        raw_path.set_points(
            np.concatenate([lower_curve.points, upper_curve.points])
        )
        uniform_points = self.resample_by_arc_length(raw_path, num_samples=400)

        snake_path = VMobject(color=BLUE_D, stroke_width=6, z_index=2)
        snake_path.set_points_smoothly(uniform_points)

        self.play(Create(snake_path), run_time=4.2, rate_func=linear)
        self.wait(0.6)

        # 7. Place top-view car at Start and draw crossed-region line behind it
        car = self.create_top_view_car(color=BLUE_E)
        car.move_to(snake_path.point_from_proportion(0))
        start_angle = self.get_path_angle(snake_path, 0)
        car.rotate(start_angle)
        car.current_angle = start_angle

        progress = ValueTracker(0.0)

        # Highlighted trail overlaid on snake_path showing the region the car has crossed
        traveled_trail = always_redraw(
            lambda: VMobject(z_index=2.5)
            .pointwise_become_partial(snake_path, 0, progress.get_value())
            .set_stroke(color=GREEN_D, width=7)
        )
        self.add(traveled_trail)

        def update_car(mob):
            t = progress.get_value()
            mob.move_to(snake_path.point_from_proportion(t))
            target_angle = self.get_path_angle(snake_path, t)
            mob.rotate(target_angle - mob.current_angle)
            mob.current_angle = target_angle

        self.play(FadeIn(car, scale=0.8), run_time=0.6)
        car.add_updater(update_car)

        # Stage A: Move gradually from Start to stop point (t = 0.0 -> 0.32)
        stop_t = 0.32
        self.play(
            progress.animate.set_value(stop_t),
            run_time=2.2,
            rate_func=rate_functions.ease_in_sine,
        )

        # Stop car and draw a dot where it stops
        car.remove_updater(update_car)
        stop_dot = Dot(
            point=snake_path.point_from_proportion(stop_t),
            color=ORANGE,
            radius=0.11,
            z_index=4,
        )
        self.play(FadeIn(stop_dot, scale=1.6), run_time=0.4)
        self.wait(0.7)
        car.add_updater(update_car)

        # Stage B: Continue motion and suddenly increase speed (t = 0.32 -> 0.56)
        self.play(
            progress.animate.set_value(0.56),
            run_time=0.9,
            rate_func=rate_functions.ease_in_cubic,
        )

        # Stage C: Gradually slow down as traffic cars fade in ahead (t = 0.56 -> 0.72)
        traffic_cars = self.create_traffic_cars(
            snake_path, proportions=[0.66, 0.72, 0.78]
        )
        self.play(
            progress.animate.set_value(0.72),
            FadeIn(traffic_cars, lag_ratio=0.15),
            run_time=2.4,
            rate_func=rate_functions.ease_out_cubic,
        )

        # Creep slowly behind traffic, then fade traffic out (t = 0.72 -> 0.78)
        self.play(
            progress.animate.set_value(0.78),
            traffic_cars.animate.shift(UP * 0.25 + LEFT * 0.15).set_opacity(0),
            run_time=1.3,
            rate_func=linear,
        )
        self.remove(traffic_cars)

        # Stage D: Accelerate continuously to End and drop a second dot in motion at t = 0.85
        second_stop_t = 0.85
        second_stop_dot = Dot(
            point=snake_path.point_from_proportion(second_stop_t),
            color=ORANGE,
            radius=0.11,
            z_index=4,
        ).set_opacity(0)
        self.add(second_stop_dot)

        def reveal_second_dot(mob):
            if progress.get_value() >= second_stop_t:
                mob.set_opacity(1)
                mob.remove_updater(reveal_second_dot)

        second_stop_dot.add_updater(reveal_second_dot)

        self.play(
            progress.animate.set_value(1.0),
            run_time=1.0,
            rate_func=rate_functions.ease_in_quad,
        )

        car.remove_updater(update_car)
        self.wait(2.5)

        # Top-left explanatory text appearing line by line
        note_line1a = Text(
            "Non-linear curve changes direction",
            font_size=21,
            color=BLUE_E,
            weight=BOLD,
        )
        note_line1b = Text(
            "constantly.",
            font_size=21,
            color=BLUE_E,
            weight=BOLD,
        )

        note_line2 = Text(
            "No single slope",
            font_size=21,
            color=BLUE_E,
            weight=BOLD,
        )

        note_line3 = Text(
            "Instantaneous rate of change (Speed)",
            font_size=22,
            color=BLUE_E,
            weight=BOLD,
            line_spacing=1.2,
        )

        top_left_notes = VGroup(note_line1a, note_line1b, note_line2).arrange(
            DOWN, aligned_edge=LEFT, buff=0.22
        )
        top_left_notes.to_corner(UL, buff=0.45).shift(DOWN * 0.5)

        note_line3.next_to(top_left_notes, DOWN * 1.5, aligned_edge=LEFT)

        underline = Underline(note_line3[0:13], color=BLUE_E)

        self.play(Write(note_line1a), run_time=1.4)
        self.play(Write(note_line1b), run_time=1.4)
        self.wait(1.0)
        self.play(Write(note_line2), run_time=0.8)
        self.wait(3)
        self.play(Write(note_line3), run_time=0.8)
        self.wait(1.5)
        self.play(Create(underline), run_time=0.8)

    def resample_by_arc_length(self, path: VMobject, num_samples: int = 400):
        """Re-parameterizes a VMobject so points are spaced by equal physical distance."""
        dense_t = np.linspace(0, 1, 2000)
        dense_pts = np.array([path.point_from_proportion(t) for t in dense_t])

        segment_lengths = np.linalg.norm(np.diff(dense_pts, axis=0), axis=1)
        cumulative_dist = np.concatenate([[0.0], np.cumsum(segment_lengths)])
        total_length = cumulative_dist[-1]

        target_dists = np.linspace(0, total_length, num_samples)
        resampled_pts = np.column_stack([
            np.interp(target_dists, cumulative_dist, dense_pts[:, dim])
            for dim in range(3)
        ])
        return resampled_pts

    def create_flag(self, base_point, flag_color):
        """Helper method to build a flagpole with a compact pennant leaf."""
        pole_height = 0.65
        pole = Line(
            start=base_point,
            end=base_point + UP * pole_height,
            color=DARK_GRAY,
            stroke_width=3.5,
            z_index=4,
        )

        pennant = Polygon(
            base_point + UP * pole_height,
            base_point + UP * (pole_height - 0.14) + RIGHT * 0.34,
            base_point + UP * (pole_height - 0.28),
            color=flag_color,
            fill_color=flag_color,
            fill_opacity=0.9,
            stroke_width=1.5,
            z_index=4,
        )

        return VGroup(pole, pennant)

    def get_path_angle(self, path: VMobject, t: float, eps: float = 0.005) -> float:
        """Returns the tangent angle of the path at proportion t."""
        t0 = max(0.0, t - eps)
        t1 = min(1.0, t + eps)
        delta = path.point_from_proportion(t1) - path.point_from_proportion(t0)
        return np.arctan2(delta[1], delta[0])

    def create_top_view_car(self, color=BLUE_E) -> VGroup:
        """Builds a clean top-down car icon facing RIGHT (angle = 0)."""
        body = RoundedRectangle(
            corner_radius=0.08,
            width=0.46,
            height=0.24,
            color=BLACK,
            stroke_width=1.5,
            fill_color=color,
            fill_opacity=1.0,
        )
        cabin = RoundedRectangle(
            corner_radius=0.04,
            width=0.22,
            height=0.18,
            color=WHITE,
            stroke_width=1.0,
            fill_color=LIGHT_GRAY,
            fill_opacity=0.95,
        ).shift(LEFT * 0.02)
        windshield = Polygon(
            [0.05, 0.08, 0],
            [0.12, 0.06, 0],
            [0.12, -0.06, 0],
            [0.05, -0.08, 0],
            color=DARK_GRAY,
            fill_color=DARK_GRAY,
            fill_opacity=0.85,
            stroke_width=0,
        )
        wheels = VGroup(*[
            RoundedRectangle(
                corner_radius=0.015,
                width=0.09,
                height=0.04,
                color=BLACK,
                fill_color=BLACK,
                fill_opacity=1.0,
                stroke_width=0,
            ).move_to([wx, wy, 0])
            for wx in (-0.13, 0.13)
            for wy in (-0.13, 0.13)
        ])
        headlights = VGroup(*[
            Dot(point=[0.22, hy, 0], radius=0.02, color=YELLOW)
            for hy in (-0.07, 0.07)
        ])

        car = VGroup(wheels, body, cabin, windshield, headlights)
        car.set_z_index(5)
        car.current_angle = 0.0
        return car

    def create_traffic_cars(self, path: VMobject, proportions: list[float]) -> VGroup:
        """Places smaller traffic cars ahead along the path aligned to its tangent."""
        colors = [GRAY_D, TEAL_E, MAROON_E]
        cars = VGroup()
        for idx, t in enumerate(proportions):
            t_car = self.create_top_view_car(color=colors[idx % len(colors)])
            t_car.scale(0.88)
            angle = self.get_path_angle(path, t)
            normal = np.array([-np.sin(angle), np.cos(angle), 0.0])
            offset = normal * (0.28 if idx % 2 == 0 else -0.28)
            t_car.move_to(path.point_from_proportion(t) + offset)
            t_car.rotate(angle)
            t_car.set_z_index(4)
            cars.add(t_car)
        return cars
    


class Scene8(Scene):
    def construct(self):
        self.camera.background_color = WHITE

        # 1. Show m = (y2 - y1) / (x2 - x1) in the center
        slope_formula = MathTex(
            r"m = \frac{y_2 - y_1}{x_2 - x_1}",
            color=BLUE_E,
            font_size=52
        ).move_to(ORIGIN)

        self.play(Write(slope_formula), run_time=1.5)
        self.wait(1.0)

        # 2. Draw a big cross over the formula marking it as wrong
        cross = Cross(slope_formula, stroke_color=RED_E, stroke_width=8, scale_factor=1.15)

        self.play(Create(cross), run_time=0.8)
        self.wait(1.2)

        # 3. Hide both the formula and the cross mark
        self.play(
            FadeOut(slope_formula),
            FadeOut(cross),
            run_time=1.0
        )
        self.wait(0.5)

        # 4. Show y = x² in the center
        eq_quadratic = Text(
            "y = x²",
            color=BLUE_C,
            font_size=52,
            t2c={"x": GREEN, "y": RED, "²": ORANGE},
            slant=ITALIC
        ).move_to(ORIGIN)

        self.play(Write(eq_quadratic), run_time=1.2)
        self.wait(1.0)

        # 5. Transform y = x² into y' = 2x
        eq_derivative = Text(
            "y' = 2x",
            color=BLUE_C,
            font_size=52,
            t2c={"y'": RED, "2": YELLOW_E, "x": GREEN},
            slant=ITALIC
        ).move_to(ORIGIN)

        self.play(TransformMatchingShapes(eq_quadratic, eq_derivative), run_time=1.5)
        self.wait(1.0)

        # 6. Draw a horizontal line with an arrow below the equation
        # Create a compact double-ended horizontal arrow first, then rotate and expand horizontally
        arrow_line = DoubleArrow(
            start=LEFT * 1.2,
            end=RIGHT * 1.2,
            color=BLACK,
            stroke_width=4,
            tip_length=0.22,
            buff=0
        )
        arrow_line.next_to(eq_derivative, DOWN, buff=1.0)

        self.play(GrowFromCenter(arrow_line), run_time=1.0)
        self.wait(0.4)

        # 7. Rotate the line and grow/stretch it horizontally
        self.play(
            Rotate(arrow_line, angle=PI / 6),
            run_time=1.0,
            rate_func=smooth
        )
        self.play(
            Rotate(arrow_line, angle=-PI / 3),
            run_time=1.2,
            rate_func=smooth
        )
        self.play(
            Rotate(arrow_line, angle=PI / 6),
            run_time=0.9,
            rate_func=smooth
        )

        # Grow the line horizontally
        self.play(
            arrow_line.animate.stretch_to_fit_width(7.0),
            run_time=1.5,
            rate_func=smooth
        )
        self.wait(2.5)


class Scene9(ThreeDScene):
    def construct(self):
        self.camera.background_color = WHITE
        self.set_camera_orientation(phi=0 * DEGREES, theta=-90 * DEGREES)

        # ==========================================
        # CREATE AND POSITION THE GRAPH GRID & AXES
        # ==========================================
        number_plane_scaled = NumberPlane(
            x_range=(0, 6, 1),
            y_range=(0, 7, 1),
            x_length=8,
            y_length=8,
            background_line_style={
                "stroke_color": LIGHT_GRAY,
                "stroke_width": 1,
                "stroke_opacity": 1
            },
            axis_config={
                "stroke_color": BLACK,
                "stroke_width": 3,
                "include_tip": True,
                "tip_width": 0.4,
                "tip_length": 0.3,
            },
            x_axis_config={
                "line_to_number_buff": 0.1, # Increases spacing away from axis lines
                "label_direction": DOWN
            },
            y_axis_config={
                "label_direction": LEFT,     # Forces Y labels strictly to the left of the axis
            }
        )

        # Scale down slightly if needed and align to right screen edge
        number_plane_scaled.scale(0.9)
        number_plane_scaled.to_edge(RIGHT, buff=0.6)

        number_plane_scaled.add_coordinates(
            font_size = 14,     
            color = BLACK      
        )

        # ==========================================
        # DRAW PARABOLA THROUGH PLOTTED POINTS
        # ==========================================
        # Define the parabola function from your equation: y = (x^2 - 6x + 10) / 2
        def parabola_func(x):
            return (x**2 - 6*x + 10) / 2

        # Create the curve mapped onto your NumberPlane from x=0 to x=6
        parabola = number_plane_scaled.plot(
            parabola_func,
            x_range=[0, 6],
            color=BLACK,
            stroke_width=4
        )

        # Ensure layer ordering: Grid < Parabola < Dots
        # Setting z_index guarantees the parabola stays below the dots
        parabola.set_z_index(1)

        self.play(
            FadeIn(number_plane_scaled),
            FadeIn(parabola),
            run_time=3
        )

        self.play(
            FadeOut(number_plane_scaled),
            run_time=1.5
        )

        # ==========================================================
        # 3. INITIAL SIDE-VIEW STICKMAN AT POINT (0, 5)
        # ==========================================================
        point_0_5 = number_plane_scaled.c2p(0, 5, 0)
        vertex_point = number_plane_scaled.c2p(3, 0.5, 0)

        # Build initial side-view stickman
        head_side = Circle(radius=0.07, color="#090949", fill_opacity=1)
        body_side = Line(start=ORIGIN, end=DOWN * 0.22, stroke_width=2.5, color="#090949")
        head_side.next_to(body_side, UP, buff=0.02)

        arm_side_l = Line(
            start=body_side.get_start() + DOWN * 0.04,
            end=body_side.get_start() + DOWN * 0.18 + RIGHT * 0.02,
            stroke_width=2.5,
            color="#090949"
        )
        arm_side_r = arm_side_l.copy()

        leg_side_l = Line(
            start=body_side.get_end(),
            end=body_side.get_end() + DOWN * 0.18 + RIGHT * 0.02,
            stroke_width=2.5,
            color="#090949"
        )
        leg_side_r = leg_side_l.copy()

        stickman_side = VGroup(
            head_side, body_side, arm_side_l, arm_side_r, leg_side_l, leg_side_r
        )
        stickman_side.move_to(point_0_5, aligned_edge=DOWN)

        self.play(Create(stickman_side), run_time=0.5)
        #self.wait(1)

        # ==========================================================
        # 4. FIXED SYNCHRONIZED ROTATION + BODY TURN
        # ==========================================================
        angle_tracker = ValueTracker(0)

        def get_turning_stickman():
            t = angle_tracker.get_value()  # 0 to 1 (fraction of 90 deg)
            rad = t * 90 * DEGREES

            # Position of point (0,5) rotated by 'rad' around vertex_point
            rel = point_0_5 - vertex_point
            
            # Corrected rotation direction matching Manim's Rotate(axis=UP)
            rot_x = rel[0] * np.cos(rad) + rel[2] * np.sin(rad)
            rot_z = -rel[0] * np.sin(rad) + rel[2] * np.cos(rad)
            current_pos = vertex_point + np.array([rot_x, rel[1], rot_z])

            # Interpolate limb positions from side profile (t=0) to back view (t=1)
            arm_x = interpolate(0.02, 0.06, t)
            leg_x = interpolate(0.02, 0.05, t)

            head = Circle(radius=0.07, color="#090949", fill_opacity=1)
            body = Line(start=ORIGIN, end=DOWN * 0.22, stroke_width=2.5, color="#090949")
            head.next_to(body, UP, buff=0.02)

            arm_l = Line(
                start=body.get_start() + DOWN * 0.03,
                end=body.get_start() + DOWN * 0.16 + LEFT * arm_x,
                stroke_width=2.5,
                color="#090949"
            )
            arm_r = Line(
                start=body.get_start() + DOWN * 0.03,
                end=body.get_start() + DOWN * 0.16 + RIGHT * arm_x,
                stroke_width=2.5,
                color="#090949"
            )

            leg_l = Line(
                start=body.get_end(),
                end=body.get_end() + DOWN * 0.18 + LEFT * leg_x,
                stroke_width=2.5,
                color="#090949"
            )
            leg_r = Line(
                start=body.get_end(),
                end=body.get_end() + DOWN * 0.18 + RIGHT * leg_x,
                stroke_width=2.5,
                color="#090949"
            )

            fig = VGroup(head, body, arm_l, arm_r, leg_l, leg_r)
            fig.move_to(current_pos, aligned_edge=DOWN)
            return fig

        dynamic_stickman = always_redraw(get_turning_stickman)
        self.wait(0.7)

        self.play(ReplacementTransform(stickman_side, dynamic_stickman), runtime=0.3)

        self.play(
            Rotate(
                parabola,
                angle=90 * DEGREES,
                axis=UP,
                about_point=vertex_point
            ),
            angle_tracker.animate.set_value(1.0),
            run_time=2.5,
            rate_func=smooth
        )
        self.wait(2)

        # ==========================================================
        # 5. CAMERA ZOOM ON THE STICKMAN (THREEDSCENE COMPATIBLE)
        # ==========================================================
        # Calculate final rotated position of (0, 5) around vertex_point (3, 0.5)
        rel = point_0_5 - vertex_point
        final_stickman_pos = vertex_point + np.array([0, rel[1], -rel[0]])

        # Zoom in on the stickman using move_camera
        self.move_camera(
            frame_center=final_stickman_pos,  # Targets camera focus directly on stickman
            zoom=2.5,                           # Zooms camera in (default scale is 1.0)
            run_time=2.0,
            rate_func=smooth
        )
        self.wait(2)

        # ==========================================================
        # 6. INSTANT COLOR SWAP: BLACK BACKGROUND & WHITE STICKMAN
        # ==========================================================
        # 1. Create solid black background overlay covering the camera view
        black_bg = Rectangle(
            width=20,
            height=20,
            fill_color=BLACK,
            fill_opacity=1,
            stroke_width=0
        )
        black_bg.move_to(final_stickman_pos + OUT * -0.1)

        # 2. Get static stickman at final position (t=1.0) and color it pure WHITE
        stickman_white = get_turning_stickman()
        stickman_white.set_color(WHITE)

        # 3. Instantaneous swap (no self.play / no fade duration)
        self.remove(dynamic_stickman, parabola)
        self.add(black_bg, stickman_white)
        self.wait(2)
