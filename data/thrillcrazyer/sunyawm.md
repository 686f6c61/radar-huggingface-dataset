# Thrillcrazyer/SunyaWM

## Resumen
SunyaWM es un modelo generativo de mundo orientado a robótica, desarrollado por investigadores de la Universidad Nacional de Pusan y la Universidad Nacional de Changwon (Park, Kim, Sim y Bae). No es un LM de texto: es un world–action model que aprende directamente de píxeles RGB en bruto y planifica mediante «joint trajectory completion» (completar conjuntamente la trayectoria estado–acción) en lugar de recurrir a búsqueda en tiempo de inferencia o a backpropagation en test time.

Técnicamente combina un codificador visual siames (ViT-Tiny) que proyecta cada fotograma en un latente isotrópico de 192 dimensiones, y un DiT bidireccional de 6 capas entrenado con Rectified Flow enmascarado de 4 modos, que desruidifica de forma conjunta estados y acciones. Como innovaciones destacables, introduce una atención acoplada a la fase mutua (las fases rotatorias acumulan las acciones ejecutadas entre tokens del mundo) y un esquema de planificación «zero-hint» sin búsqueda CEM ni BPTT de test time.

Es relevante ahora porque reclama aliviar el denominado «Rank–Control Paradox»: representaciones estáticas de mayor calidad no implican mejor control. Con ello, logra tasas de éxito medias del 90,8 % en siete entornos de planificación (PushT, TwoRoom, Cube, Puzzle 3×3, Reacher, etc.), frente al 85,1 % del siguiente mejor baseline (DINOv2 Diffuser). Se publica con checkpoints por tarea y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional DiT (6 capas) con Rectified Flow enmascarado + codificador visual ViT-Tiny siames |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible (grid de 2 × T tokens, con T=6 o T=11 segun la tarea) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control robótico, sin salida de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch checkpoint `.pt` (repo de 1,1 GB) |
| Dimension latente | 192 (latente visual isotropico regulado a N(0, I) via SIGReg) |
| Modos de denoising | 4 (goal-conditioned bridging 30%, forward dynamics 25%, inverse dynamics 15%, random holes 30%) |
| Tarea (pipeline) | robotics |
| Tamaño del repositorio | 1,1 GB |

## Arquitectura y entrenamiento
SunyaWM es un modelo estado–acción end-to-end que consume fotogramas RGB crudos y produce trayectorias conjuntas de estado y acción. Un ViT-Tiny siames codifica cada fotograma en un latente de 192 dimensiones, regularizado hacia una distribución gaussiana estándar mediante un término SIGReg (Isotropic Gauge). Las acciones se estandarizan y se colocan en un grid compartido de tamaño 2 × T junto con los tokens del mundo.

Sobre esos tokens opera un DiT bidireccional de 6 capas entrenado con Rectified Flow enmascarado en cuatro modos complementarios: bridging condicionado a objetivo (30 %), dinámica forward (25 %), dinámica inversa (15 %) y huecos aleatorios (30 %). La atención acopla la geometría a la fase rotatoria que acumula las acciones ejecutadas entre tokens del mundo (Mutual Phase-Coupled Attention). La planificación es «zero-hint, backprop-free»: se fijan (W0, W_goal), se muestrea un lote de S candidatos en una única resolución ODE y se ordenan mediante self-verification con el mismo modelo, sin búsqueda CEM ni BPTT en test time.

Los checkpoints publicados entrenan sobre 20k–40k pasos según tarea (PushT, TwoRoom, Reacher, OGBench Cube y Puzzle 3×3 con T=6; DexMimicGen DrawerCleanup con T=11; extendidos Cube-Double/Triple, Puzzle 4×4, AntMaze y Hanoi). No se documentan en la información disponible el número total de tokens, la composición del dataset ni el uso de RLHF/DPO (no aplica a un modelo de este tipo).

## Capacidades
- Pianificación visual de trayectorias estado–acción de extremo a extremo a partir de píxeles RGB.
- Bridging condicionado a objetivo: dado un estado inicial W0 y un objetivo W_goal, genera trayectorias conjuntas intermedias.
- Dinámica forward (predice siguiente estado dada la acción) y dinámica inversa (infiere acciones a partir de transiciones).
- Relleno de huecos aleatorios en trayectorias parciales (uso como world model general y para imputación de observaciones).
- Planificación zero-hint sin búsqueda CEM ni backpropagation en tiempo de inferencia.
- Auto-verificación de candidatos con el propio modelo (self-verification forward) para priorizar trayectorias.
- Planificación en un único solver ODE por lotes de candidatos (S muestras en paralelo).
- Cobertura en múltiples entornos: PushT, TwoRoom, Reacher, OGBench Cube y Puzzle 3×3, DexMimicGen DrawerCleanup, además de variantes extendidas (Cube-Double/Triple, Puzzle 4×4, AntMaze, Hanoi).
- No es un modelo de lenguaje: no hay generación de texto, tool calling, visión semántica ni capacidades multilingües.

## Casos de uso
- **Manipulación robótica push en laboratorio (PushT)**: dada la posición inicial y objetivo, el modelo completa la trayectoria estado–acción y se usa un lazo de control MPC o rollout con vLLM/loop propio; el checkpoint `SunyaWM-pusht/best.pt` está entrenado a 40k pasos para esta tarea con 95,3 % de éxito.
- **Navegación en entornos con dos habitaciones (TwoRoom)**: el modelo encadena transiciones entre dos habitaciones con ventanas de 25/50 y 100/150 fotogramas; útil para planificación a medio plazo en robótica móvil de interior.
- **Resolución visual de puzles (Puzzle 3×3 y 4×4)**: rellenar huecos aleatorios y completar trayectorias para resolver el puzzle con 96,0 % de éxito (3×3), útil en tareas de manipulación de piezas de laboratorio.
- **Control de robots con efector tipo Reacher**: con el checkpoint `SunyaWM-reacher/best.pt`, se sirve control continuo de alcance con 99,3 % de éxito, aplicable a brazos de bajo coste en setups académicos.
- **Limpieza de cajones (DexMimicGen DrawerCleanup)**: la variante con T=11 y 25k pasos cubre la organización de objetos en cajones (47,3 % de éxito), útil como generador de políticas base o datos de imitación en manipulación diestra.
- **Generación de datos para entrenamiento de políticas (world model como simulador)**: el modo random-holes (30 %) y las dinámicas forward/inverse permiten generar transiciones sintéticas para entrenar una política downstream o hacer model-based RL sin simulador físico adicional.
- **Verificación y filtrado de trayectorias**: la self-verification con el mismo modelo permite puntuar candidatos en pipelines de planificación offline o etiquetado de datasets de robótica.

## Benchmarks y rendimiento
Los resultados provienen de la model card (media sobre 3 seeds, 150 episodios por ajuste, particiones libres de fuga y mismos presupuestos de fotogramas). Los valores están en porcentaje de éxito zero-hint.

| Benchmark (offset / presupuesto) | LeWM (CEM) | Fu LeWAM (Plan) | Hegde LeWAM | DINOv2 UWM | DINOv2 Diffuser | SunyaWM |
|---|---:|---:|---:|---:|---:|---:|
| PushT (25 / 50) | 79,3 | 78,7 | 59,3 | 81,3 | 88,7 | **95,3** |
| TwoRoom (25 / 50) | 84,0 | **100,0** | 94,0 | 98,0 | **100,0** | **100,0** |
| TwoRoom (100 / 150) | 8,0 | **98,7** | 93,3 | 85,3 | 93,3 | 98,0 |
| Cube (25 / 50) | 40,7 | 54,7 | 62,7 | 98,0 | 99,3 | **100,0** |
| Puzzle 3×3 (25 / 50) | 16,0 | 46,0 | 64,7 | 70,7 | 80,7 | **96,0** |
| Reacher (25 / 50) | 76,7 | 24,0 | 97,3 | 64,0 | 83,3 | **99,3** |
| DrawerCleanup (50 / 100) | 6,7 | 35,3 | 14,7 | 41,3 | **50,7** | 47,3 |
| **Media de 7 ajustes** | 44,5 | 62,5 | 69,4 | 76,9 | 85,1 | **90,8** |

Advertencia: en DrawerCleanup, SunyaWM obtiene menos que el baseline DINOv2 Diffuser (47,3 frente a 50,7). No hay benchmarks adicionales (p. ej. latencia o throughput) publicados en la información disponible.

## Requisitos de hardware
- El backbone es ViT-Tiny + DiT 6 capas, por lo que el modelo es muy compacto (repo de 1,1 GB con múltiples checkpoints). La inferencia cabe holgadamente en una GPU de consumo; una estimación por checkpoint es del orden de pocos GB de VRAM, aunque el dato exacto no está en la información disponible.
- Adecuado para GPUs como RTX 3060/4070/4090 para las tareas publicadas; para evaluación a gran escala (150 episodios × 3 seeds × varios ajustes y S candidatos por plan) conviene A100/H100 o RTX 4090.
- Cabe en consumer GPU, incluidas GPUs con 8–12 GB de VRAM para los checkpoints individuales publicados, sin datos exactos publicados.
- El despliegue se realiza a través del repositorio GitHub (`model.py`, `load_sunyawm_checkpoint`), no mediante vLLM/llama.cpp/Ollama/TGI (no aplicables: no es un modelo de lenguaje, los pesos son `.pt`).
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares
Comparativa con baselines publicados en la propia model card (mismos datos, particiones y presupuesto de fotogramas):

| Modelo | Enfoque | Media 7 ajustes (%) | Licencia | Disponibilidad |
|---|---|---:|---|---|
| SunyaWM (este) | Rectified Flow bidireccional + ViT-Tiny, planificación zero-hint | **90,8** | Apache 2.0 | HF + GitHub + paper |
| DINOv2 Diffuser | Enfoque difusivo sobre backbone DINOv2 | 85,1 | no disponible | baseline de referencia |
| Hegde LeWAM | Planificación tipo world–action | 69,4 | no disponible | baseline de referencia |
| Fu LeWAM | Planificación tipo world–action | 62,5 | no disponible | baseline de referencia |
| LeWM (CEM) | World model + búsqueda CEM | 44,5 | no disponible | baseline de referencia |
| DINOv2 UWM | World model sobre DINOv2 | 76,9 | no disponible | baseline de referencia |

En contextos con presupuesto fotogramico y datasets coincidentes, SunyaWM destaca en PushT, Cube, Puzzle 3×3 y Reacher, y empata en TwoRoom; queda por detrás en DrawerCleanup. No se dispone de comparativas frente a otros world models robóticos recientes fuera de este conjunto.

## Limitaciones y advertencias
- No es un modelo de lenguaje ni un chatbot: no admite instrucciones textuales, tool calling, agentes conversacionales ni capacidades multilingües.
- Los checkpoints publicados están entrenados por tarea y entorno específicos; no se documenta un checkpoint generalista que cubra todos los entornos con un único peso.
- En DrawerCleanup el modelo queda por debajo del baseline DINOv2 Diffuser (47,3 % frente a 50,7 %), lo que indica debilidades en tareas de manipulación diestra con horizonte más largo (T=11).
- La división de datos, los presupuestos de fotogramas y las métricas provienen de la model card del autor; no se han reproducido de forma independiente.
- El modelo aprende de píxeles crudos, por lo que queda expuesto al sesgo de la distribución de apariencia de los entornos de entrenamiento (colores, texturas, iluminación) y no está validado fuera de los entornos OGBench/TwoRoom/PushT/Reacher/DexMimicGen.
- El esquema de planificación genera trayectorias por ODE en test time con S candidatos; conviene controlar S y el número de pasos del solver en producción para ajustar latencia.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de atribución del repositorio.
- Riesgo de planificación errónea cuando el estado inicial o el objetivo caen fuera de la distribución de entrenamiento; no se documentan mecanismos de rechazo o de puntuación de incertidumbre por encima de la self-verification.
- Tamaño del repositorio 1,1 GB: la descarga de todos los checkpoints requiere ese espacio, aunque por tarea basta con uno.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Thrillcrazyer/SunyaWM
- Página del proyecto: https://thrillcrazyer.github.io/SunyaWM
- Repositorio GitHub: https://github.com/Thrillcrazyer/SunyaWM
- Paper en arXiv: https://arxiv.org/abs/2612.38982
- Autor principal (Taekhyun Park): https://thrillcrazyer.github.io
- Perfil Google Scholar de Minseop Kim: https://scholar.google.com/citations?user=ycx-lMoAAAAJ&hl=ko
- Perfil de Sunghyun Sim: https://wdslab.github.io/
- Perfil de Hyerim Bae: https://pnubaelab.github.io/
