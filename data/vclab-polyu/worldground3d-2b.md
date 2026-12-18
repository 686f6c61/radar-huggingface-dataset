# VCLab-PolyU/WorldGround3D-2B

## Resumen

WorldGround3D-2B es un modelo de grounding 3D monocular desarrollado por VCLab-PolyU que, a partir de una unica imagen RGB y un prompt arbitrario (categoria, click, caja 2D o texto libre), localiza todos los objetos objetivo y predice sus cajas 3D metricas (centro, tamano y rotacion completa en el sistema de referencia de la camara) junto con sus cajas 2D. Se construye sobre el backbone vision-lenguaje Qwen3.5-2B con adaptadores LoRA y anade un decodificador 3D estilo DETR que decodifica el conjunto completo de objetivos en paralelo, en lugar de generar coordenadas token a token.

El modelo aborda el problema del grounding 3D abierto en entornos reales: deteccion de objetos 3D con vocabulario abierto, expresiones referenciales con relaciones espaciales, intencion funcional y consultas composicionales de varios saltos, incluyendo consultas sin objetivo (devuelve conjunto vacio en lugar de alucinar). Las intrinsecas de camara son opcionales: si no se proporcionan, una cabeza de camara integrada las estima.

Su relevancia radica en que unifica en un solo esquema tareas de deteccion 3D monocular, referring expression grounding y levantamiento de detecciones 2D a 3D metrico, con un tamano de 2B parametros que permite despliegue en GPU de consumo. Reporta 56,31 ODS en WorldGround3D-Bench (+14,3 sobre el mejor baseline), 35,2 AP3D en Omni3D con prompts de categoria y 38,4 con prompts de caja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone vision-lenguaje Qwen3.5-2B (encoder visual + LLM hibrido Gated-DeltaNet / full-attention) con LoRA all-linear (r=16, alpha=64) + decodificador 3D DETR de 6 capas, 16 cabezas y FFN 4096 |
| Parametros totales | 2B (backbone Qwen3.5-2B; parametros adicionales del decodificador no disponibles) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un backbone vision-lenguaje con encoder visual y un LLM hibrido que combina capas Gated-DeltaNet con capas de atencion completa. Los pesos base permanecen congelados y se aplican adaptadores LoRA all-linear (r=16, alpha=64) tanto en la torre de vision como en la de lenguaje. Las representaciones de 5 capas del LLM espaciadas uniformemente (capas 1, 6, 11, 16 y 21) se concatenan, se proyectan mediante una capa lineal y RMSNorm a una memoria de 1024 dimensiones; los tokens visuales llevan codificacion posicional seno-coseno 2D.

El decodificador 3D tiene 6 capas, 16 cabezas y FFN de 4096. Para prompts de lenguaje utiliza 600 queries aprendidas ancladas en 2D; para prompts visuales usa una query por prompt inicializada en la posicion del click o caja. Cada query se ancla a una localizacion 2D de la imagen y se eleva a 3D metrico a lo largo de su rayo de camara bajo una focal canonica. La decodificacion del conjunto completo de objetivos es paralela, inspirada en DETR, DAB-DETR y DINO. Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Deteccion de objetos 3D monoculares con vocabulario abierto, incluyendo categorias de cola larga ("chair", "traffic cone").
- Grounding 3D referencial con texto libre: apariencia, relaciones espaciales, ordenacion, intencion funcional y consultas composicionales de varios saltos.
- Prompts visuales: un click (x, y) o una caja 2D (x1, y1, x2, y2), cada uno elevado a exactamente una caja 3D en el orden dado.
- Prediccion de cajas 3D metricas completas (centro, tamano y rotacion 3D completa en el sistema de la camara) junto con cajas 2D.
- Manejo de consultas sin objetivo: devuelve un conjunto vacio en lugar de alucinar una caja.
- Estimacion automatica de intrinsecas de camara cuando no se proporcionan.
- Deteccion multi-categoria con una unica codificacion de imagen compartida.
- Soporte de tool calling, agentes, razonamiento multi-paso o capacidades de audio: no disponible.

## Casos de uso

- Deteccion 3D abierta en entornos indoor, outdoor, conduccion, robotica y egocentricos: el modelo acepta prompts de categoria y devuelve cajas 3D metricas a partir de una sola imagen RGB, lo que lo hace adecuado para escenarios donde no hay LiDAR ni calibracion de camara disponible.
- Grounding referencial para agentes encarnados: un agente de manipulacion o navegacion puede consultar "donde esta en 3D" mediante texto libre (apariencia, relacion espacial o intencion funcional), recibiendo cajas 3D con rotacion completa en el sistema de la camara.
- Levantamiento de detecciones 2D a 3D: cualquier detector 2D puede aportar clicks o cajas 2D como prompt visual y WorldGround3D-2B los eleva a cajas 3D metricas, reutilizando el pipeline 2D existente sin reentrenamiento.
- Anotacion automatica y pseudo-etiquetado 3D: con 600 queries ancladas en 2D y decodificacion paralela del conjunto de objetivos, el modelo puede generar etiquetas 3D masivas sobre imagenes sin anotar para entrenar otros modelos.
- Deteccion multi-categoria con una unica codificacion de imagen: al compartir la codificacion visual entre categorias, permite consultar varias categorias sobre la misma imagen sin recomputar el encoder.
- Consultas composicionales y de intencion funcional en escenarios de conduccion: prompts como "que vehiculo esta disenado para llevar muchos pasajeros" se resuelven con cajas 3D metricas, util para analisis de escenas de trafico.
- Filtrado robusto en produccion: ante prompts que no corresponden a ningun objeto, el modelo devuelve un conjunto vacio, evitando cajas espurias en pipelines automatizados.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| WorldGround3D-Bench | ODS | 56,31 (+14,3 sobre el mejor baseline) |
| Omni3D (prompts de categoria) | AP3D | 35,2 |
| Omni3D (prompts de caja) | AP3D | 38,4 |
| Argoverse 2 (zero-shot) | ODS | 46,5 |
| ScanNet (zero-shot) | ODS | 55,2 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repositorio es de 5,0 GB, lo que da una cota inferior aproximada para los pesos en precision de almacenamiento.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el codigo de inferencia esta incluido en el repositorio bajo `inference/`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Los unicos modelos citados en la model card son el backbone Qwen3.5-2B (del que deriva) y los trabajos metodologicos de referencia (DETR, DAB-DETR, DINO, Omni3D), no alternativas de grounding 3D comparables en parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- El modelo esta etiquetado por el autor como destinado a investigacion y desarrollo, no como producto listo para produccion.
- Idiomas soportados: solo ingles; no se garantiza el rendimiento en otros idiomas.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: el modelo declara devolver conjunto vacio ante consultas sin objetivo, pero no se han publicado tasas de falsos positivos ni evaluaciones de calibracion.
- Longitud de contexto: no disponible, lo que impide valorar el manejo de prompts largos o imagenes de alta resolucion.
- Restricciones de licencia: Apache 2.0 para el modelo y su codigo; el backbone Qwen3.5-2B se incluye sin cambios bajo Apache 2.0 y esta fijado a una revision concreta (`15852e8c16360a2fea060d615a32b45270f8a8fc`).
- La deteccion 3D monocular depende de una focal canonica y de la cabeza de estimacion de intrinsecas cuando no se proporciona K; la precision puede degradarse en escenas con camaras atipicas o sin calibracion.
- El modelo se publico en Hugging Face en diciembre de 2026 como vista previa privada, por lo que el ecosistema de herramientas y soporte puede ser limitado.

## Enlaces

- Hugging Face: https://huggingface.co/VCLab-PolyU/WorldGround3D-2B
- Pagina del proyecto: https://polyu-vclab.github.io/WorldGround3D-page/
- Demo online: https://huggingface.co/spaces/VCLab-PolyU/WorldGround3D
- Tech report (arXiv:2612.11709): https://arxiv.org/abs/2612.11709
- Benchmark (dataset): https://huggingface.co/datasets/VCLab-PolyU/WorldGround3D-Bench
- Backbone Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Omni3D (arXiv:2207.10660): https://arxiv.org/abs/2207.10660
- DETR (arXiv:2005.12872): https://arxiv.org/abs/2005.12872
- DAB-DETR (arXiv:2201.12329): https://arxiv.org/abs/2201.12329
- DINO (arXiv:2203.03605): https://arxiv.org/abs/2203.03605
- LoRA (arXiv:2106.09685): https://arxiv.org/abs/2106.09685
