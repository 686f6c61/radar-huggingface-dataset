# VivekSai07/xvla-franka-gen-g2-189290

## Resumen

X-VLA Franka Panda household props G2 (checkpoint step 189.290) es un modelo de politica visuolinguoaccion (VLA) para robotica, desarrollado por VivekSai07 y publicado en Hugging Face bajo la libreria LeRobot. Se obtiene mediante ajuste fino del modelo base `lerobot/xvla-base` sobre la union de dos conjuntos de demostraciones simuladas: G1 (3.000 demostraciones con aleatorizacion de dominio) y G2 (1.200 demostraciones de recuperacion con reagarre, reacercamiento y ruido tipo DART), orientadas a clasificacion de objetos en contenedores condicionada por lenguaje sobre un brazo Franka Panda en robosuite.

El modelo recibe como entrada dos camaras de 512 x 512 pixeles, una instruccion en lenguaje natural y un vector de estado de 17 valores (9 posiciones de articulaciones y dedos, wrench de muneca de 6 componentes y fuerzas de dedos de 2 componentes, recortadas y estandarizadas con las constantes de `force_constants.json`). El checkpoint raiz corresponde al paso 189.290, que tambien es la ultima actualizacion del entrenamiento, y se acompana de un checkpoint intermedio en `checkpoints/step_151432/`.

Es relevante como archivo privado de un estudio controlado sobre generalizacion en manipulacion: compara el brazo A4 (G1 + recuperacion) frente al control A1 (solo G1) en cinco ejes de perturbacion, con la conclusion explicita de que los datos de recuperacion no mejoraron el eje de perturbacion. El repositorio ocupa 13,1 GB e incluye pesos, configuracion, datos de evaluacion y codigo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | X-VLA (politica visuolinguoaccion basada en transformer; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | safetensors (`model.safetensors`) |
| Libreria | lerobot |
| Modelo base | lerobot/xvla-base |
| Entradas | 2 camaras 512 x 512, instruccion de texto, estado de 17 valores (articulaciones, wrench, fuerzas de dedos) |
| Tamano del repositorio | 13,1 GB |
| Checkpoint raiz | step 189.290 (ultima actualizacion) |
| Checkpoint adicional | `checkpoints/step_151432/` |
| Semilla de entrenamiento | 20261007 |
| Tarea | Clasificacion en contenedores condicionada por lenguaje (brazo "A4") |

## Arquitectura y entrenamiento

X-VLA es una arquitectura de politica visuolinguoaccion que procesa conjuntamente imagenes de camara, instrucciones de texto y estado propioceptivo y de fuerza para producir acciones de control del brazo Franka Panda. La model card no detalla el numero de capas, dimensiones ocultas ni mecanismo de atencion; si indica que el transformer recibe la etiqueta ruidosa como entrada, motivo por el cual la etiqueta enmascarada se pone a cero en la entrada del modelo.

El ajuste fino se realizo durante 189.290 actualizaciones con tamano de lote efectivo 8, lo que equivale a 8/9 de una epoca sobre los 1.703.576 fragmentos completos de 30 pasos de los 3.780 episodios de entrenamiento. Los datos combinan las 3.000 demostraciones con aleatorizacion de dominio de G1 y las 1.200 demostraciones de recuperacion de G2 (reagarre tras caida, reacercamiento tras desplazamiento y ruido tipo DART). Se enmascara la perdida de objetivos de pinza forzada a abrir y de objetivos articulares con rafaga de ruido. El estado de fuerza se recorta y estandariza con constantes derivadas de los episodios de entrenamiento de ambos conjuntos (digest `84e83b1140c808cdc2d4483d03269c0000046a52f163a73850d0810ac713fa96`). No se informa de RLHF, DPO ni de tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de acciones de manipulacion para un brazo Franka Panda en simulacion robosuite.
- Condicionamiento por lenguaje natural en ingles para instrucciones de clasificacion en contenedores.
- Fusion multimodal de dos camaras de 512 x 512, estado articular y medidas de fuerza-par (wrench) y fuerzas de dedos.
- Manejo de perturbaciones de iluminacion, fondo, distractores y cambios espaciales dentro de los rangos de entrenamiento.
- Recuperacion de episodios tras perturbaciones (reagarre, reacercamiento), aunque sin mejora medida en el eje de perturbacion.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision general fuera de las camaras de robot, audio ni modo de razonamiento.

## Casos de uso

- Investigacion en generalizacion de politicas VLA: el modelo sirve como brazo experimental A4 para comparar el efecto de anadir demostraciones de recuperacion frente a un control entrenado solo con G1, con evaluacion pareada sobre 142 layouts.
- Clasificacion de objetos en contenedores en simulacion: se usa para ordenar props domesticos en robosuite recibiendo la instruccion en texto y las dos vistas de camara, aprovechando el condicionamiento por lenguaje.
- Estudio de robustez ante perturbaciones: permite medir la caida de exito en ejes de iluminacion, fondo, distractores, cambios espaciales y perturbaciones fisicas, con intervalos de confianza al 95 %.
- Analisis de politicas con entrada de fuerza-par: al incorporar wrench de muneca y fuerzas de dedos estandarizadas, es adecuado para experimentos que estudian el uso de senales tactiles en el control.
- Reproduccion de experimentos: el repositorio incluye codigo (commit `8d303b4`), configuracion inicial, metricas por actualizacion y resultados de cinco puertas de prelanzamiento, lo que facilita auditar el pipeline de entrenamiento.
- Generacion de datos sinteticos de evaluacion: los archivos `cameras.mp4`, `trace.npz` y `episode.json` de cada ensayo permiten construir conjuntos de referencia para comparar otros checkpoints o politicas.
- Docencia y prototipado en robotica simulada: como archivo autocontenido con modelo base, tokenizer y congelados de dependencias, sirve para montar un entorno reproducible de evaluacion de VLA.

## Benchmarks y rendimiento

La model card recoge una evaluacion sobre 142 layouts, con ensayos perturbados emparejados con el mismo layout en condiciones nominales. El control es A1 (checkpoint 126.900, entrenado solo con G1). La correccion de Holm se aplica sobre cinco ejes y hay una sola semilla de entrenamiento por brazo.

| Eje | A4 perturbado | A1 | A4 menos A1, puntos [IC 95 %] | p de Holm | Caida propia A4 | Eje mantenido A4 / A1 |
|---|---|---|---|---|---|---|
| nominal | 128/142 = 90,1 % | 128 | 0,0 [-4,9; +4,9] | – | – | – |
| iluminacion | 126/142 | 129 | -2,1 [-7,7; +3,5] | 1,0 | +1,4 | si / si |
| fondo | 128/142 | 126 | +1,4 [-4,2; +7,0] | 1,0 | 0,0 | si / si |
| distractores | 124/141 | 114 | +7,1 [+1,4; +12,8] | 0,154 | +2,1 | si / no |
| espacial | 129/142 | 136 | -4,9 [-10,6; +0,7] | 0,57 | -0,7 | si / si |
| perturbacion | 105/140 | 104 | +0,7 [-7,9; +8,6] | 1,0 | +15,0 [+8,6; +22,1] | no / no |

Resultados adicionales: los objetivos de tipo `drop` derribados se recuperaron 0/12 en ambos brazos; los recuperados sobre disparados fueron 105/134 en A4 frente a 103/133 en A1. En la capa de seleccion (144 ensayos por checkpoint) se obtuvieron 76, 105, 125, 126, 122 y 139 aciertos para los pasos 75.716, 113.574, 132.503, 151.432, 170.361 y 189.290, respectivamente. El autor no reclama ningun efecto positivo: la diferencia en distractores no sobrevive a la correccion de Holm.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio de 13,1 GB incluye pesos, checkpoints, datos de evaluacion y codigo, por lo que el peso real del modelo no se puede derivar de ese dato.
- GPU recomendadas: no disponible; al tratarse de un modelo de robotica con dos camaras de 512 x 512 y transformer, se requiere una GPU con memoria suficiente para cargar los pesos en safetensors, pero no se especifica modelo concreto.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: libreria LeRobot; el campo `inference` de la model card esta marcado como `false` y no existe un punto de entrada de reevaluacion solo con el bundle. Para cargar los checkpoints hay que montar `runtime/xvla_base_bundle` en la ruta `/vla/.cache/xvla_trial/bundle/tokenizer`, ya que `config.json` y `policy_preprocessor.json` referencian el tokenizer por su ruta de entrenamiento.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X-VLA Franka G2 (este) | no disponible | no disponible | 90,1 % nominal en 142 layouts; sin mejora significativa en perturbacion | other | Hugging Face, repositorio privado preservado |
| X-VLA Franka G1 (A1, `VivekSai07/xvla-franka-gen-g1-126900`) | no disponible | no disponible | 128/142 nominal; 104/140 en perturbacion | other | Hugging Face |
| lerobot/xvla-base | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

## Limitaciones y advertencias

- Solo simulacion: el autor declara explicitamente que no hay garantia de funcionamiento en robot real.
- Una sola semilla de entrenamiento por brazo, lo que limita la potencia estadistica; la regla de semillas del proyecto se activo y no se siguio.
- Los niveles de perturbacion espacial e iluminacion caen dentro de los rangos de entrenamiento, por lo que la evaluacion mide interpolacion y no extrapolacion.
- El experto de recuperacion quedo por debajo de sus propios criterios piloto, documentado en la tarjeta del conjunto de datos.
- Los datos de recuperacion no mejoraron el eje de perturbacion: los objetivos `drop` derribados se recuperaron 0/12 en ambos brazos.
- La diferencia en distractores (+7,1 puntos) no sobrevive a la correccion de Holm; no se reclama ningun efecto positivo.
- Licencia `other`: se registra como archivo personal preservado; siguen aplicando las licencias del modelo base, de las texturas CC0, de robosuite y de los activos de objetos.
- Portabilidad limitada: las rutas del tokenizer apuntan a `/vla/.cache/xvla_trial/bundle/tokenizer` y el estado del optimizador se omitio, por lo que no es posible reanudar el entrenamiento de forma exacta.
- Idioma: solo ingles (`en`).
- Riesgo de alucinacion y sesgos: no se documentan sesgos conocidos ni evaluaciones de alucinacion en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VivekSai07/xvla-franka-gen-g2-189290
- Modelo base: https://huggingface.co/lerobot/xvla-base
- Control A1: https://huggingface.co/VivekSai07/xvla-franka-gen-g1-126900
- Conjunto G1 (3.000 demostraciones aleatorizadas): https://huggingface.co/datasets/VivekSai07/franka-panda-gen-g1-randomized-3000
- Conjunto G2 (1.200 demostraciones de recuperacion): https://huggingface.co/datasets/VivekSai07/franka-panda-gen-g2-recovery-1200
