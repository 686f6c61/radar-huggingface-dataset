# netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje y vision con arquitectura de mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba Group. Esta ficha documenta la version cuantizada a 4 bits realizada por NetProjects, optimizada especificamente para Apple Silicon mediante el framework MLX. El modelo base combina 35.000 millones de parametros totales con 3.000 millones de parametros activos por token, e incorpora una tabla de embeddings n-gram de 20.000 millones de parametros y una cabeza MTP (multi-token prediction) nativa.

La relevancia de esta build radica en que hace viable ejecutar un modelo MoE de vision-lenguaje de gran tamano en hardware de consumo Apple, algo impensable con los pesos BF16 originales. La cuantizacion LayerFit aplica precision diferenciada segun la sensibilidad medida de cada capa: 8 bits en las rutas criticas (proyecciones de atencion, expertos compartidos, mezcladores de hiperconexion, tabla de embeddings), 6 bits en la cabeza de salida y 4 bits en los expertos enrutados, que concentran la mayor parte de los parametros pero solo activan 8 de 256 por token.

El resultado son 35,2 GB de pesos en 7 shards, con una fidelidad medida del 90,3% de acuerdo top-1 en texto y codigo y del 94,2% en respuestas de chat respecto al modelo BF16 original. El pipeline declarado es image-text-to-text, lo que confirma capacidades multimodales de entrada de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal hibrida, hiperconexiones y cabeza MTP; vision-lenguaje |
| Parametros totales | 56.823.261.843 (incluye tabla n-gram de 20B y cabeza MTP) |
| Parametros activos | 3B por token (8 de 256 expertos enrutados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LayerFit 4-bit mixta: 8-bit rutas criticas, 6-bit cabeza de salida, 4-bit expertos enrutados (grupo 64), tabla n-gram affine 4-bit (grupo 32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 35,2 GB; repo total 60,4 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 256 expertos enrutados de los que se activan 8 por token, complementada con expertos compartidos siempre activos. Incorpora mecanismos de atencion lineal hibrida, mezcladores de hiperconexion y una cabeza de prediccion multi-token (MTP) nativa, ademas de una tabla de embeddings n-gram de 20.000 millones de parametros que actua como memoria asociativa de claves y valores. El pipeline image-text-to-text indica que el modelo procesa imagenes ademas de texto.

Esta version concreta no ha sido reentrenada: es una cuantizacion post-entrenamiento de los pesos BF16 originales (revision upstream `849378c8db0d4537b7c6731738147378729d8920`). El proceso LayerFit recopilo 1.024 muestras de calibracion de 512 tokens sobre los pesos BF16 originales, capa a capa, para construir matrices de importancia que guian el redondeo. La herramienta empleada fue oMLX 0.8.5 en modo mejorado con calibracion en streaming. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Comprension de imagenes (pipeline image-text-to-text); el paquete incluye el proyector de imagen y paso una prueba de pregunta sobre imagen.
- Llamada a herramientas (tool calling) y uso de los resultados devueltos por la herramienta, verificado en el empaquetado.
- Generacion de codigo, incluida en el conjunto de evaluacion de fidelidad (texto y codigo).
- Prediccion multi-token mediante la cabeza MTP incluida en los pesos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito (thinking): no disponible.

## Casos de uso

- Asistente local en Mac: el modelo puede servir como asistente conversacional completamente offline en un Mac con Apple Silicon, aprovechando MLX y el runtime de oMLX, sin enviar datos a la nube.
- Analisis de documentos con imagenes: al aceptar entrada image-text-to-text, permite extraer informacion de capturas, diagramas o formularios y responder preguntas sobre ellos en local.
- Automatizacion con herramientas: gracias al soporte verificado de tool calling, puede integrarse en flujos donde el modelo decide invocar funciones (consultas a APIs, lectura de ficheros) y razonar sobre el resultado.
- Desarrollo de codigo asistido en el portatil: con 3B parametros activos por token, la latencia por token es contenida, lo que lo hace util para autocompletado y explicacion de codigo en un entorno de desarrollo local.
- Prototipado de agentes multi-paso: la combinacion de MoE eficiente, contexto conversacional y tool calling permite construir agentes que encadenan varias llamadas sin depender de infraestructura cloud.
- Experimentacion en investigacion: la disponibilidad de builds de 2,5, 3, 4, 5, 6 y 8 bits del mismo modelo permite estudiar el impacto de la cuantizacion en calidad y velocidad sobre un mismo modelo base.
- Despliegue en Macs con poca memoria: las opciones de offload de la tabla n-gram a SSD y de expertos enrutados (con fraccion residente configurable) permiten ejecutar el modelo en equipos con memoria unificada limitada, a costa de velocidad.

## Benchmarks y rendimiento

El autor publica mediciones de fidelidad frente al modelo BF16 original, con los mismos token ids en ambos lados, realizadas el 4 de diciembre de 2026:

| Conjunto de prueba | Posiciones | Acuerdo top-1 | KL media (top-64) |
|---|---|---|---|
| Texto plano y codigo (24 ventanas) | 7.488 | 90,3% | 0,046 |
| Respuestas de chat (12 prompts) | 451 | 94,2% | 0,076 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. En cuanto a rendimiento de ejecucion, el autor menciona que en la build hermana de 3 bits, con limite de memoria MLX de 10 GB y 25% de residencia de expertos, el pico fue de 6,8 GB; para esta build de 4 bits indica que necesita algo mas, sin cifra concreta.

## Requisitos de hardware

- Pesos en disco: 35,2 GB en 7 shards; el repositorio completo ocupa 60,4 GB.
- Memoria: con todos los pesos en memoria unificada se requiere un Mac con al menos 48-64 GB de memoria unificada para operar con holgura; el autor no da una cifra oficial para esta build.
- Offload: con `qwen4_ple_ssd_offload` (tabla n-gram de 12,8 GB en SSD) y `moe_expert_offload_enabled` con `moe_expert_offload_resident_fraction: 0.25`, se reduce drasticamente la memoria necesaria a costa de velocidad; medido en la build de 3 bits con pico de 6,8 GB.
- GPU: exclusivamente Apple Silicon (MLX); no es ejecutable en GPU NVIDIA/AMD con este formato.
- Cabe en GPU de consumo: si, en Macs con chip de la serie M; no en GPUs discretas por el formato MLX.
- Despliegue: runtime Qwen4 incluido en la instalacion Homebrew de oMLX 0.8.5 (mlx-lm y mlx-vlm estandar aun no soportan Qwen4), o el runner offline incluido `run_qwen4.py` (decodificacion greedy, una peticion a la vez). Existe una variante GGUF para llama.cpp con 9 tamanos desde IQ2_M hasta Q8_0.
- Dependencias del runner: transformers 5.25.1, xgrammar 0.2.9, torch 2.15.0, torchvision 0.29.2.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B LayerFit MLX 4-bit (esta ficha) | 56,8B (con n-gram) | 3B | no disponible | MLX safetensors | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B LayerFit MLX 8-bit | mismo base | 3B | no disponible | MLX safetensors | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B GGUF (NetProjects) | mismo base | 3B | no disponible | GGUF (IQ2_M a Q8_0) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B BF16 original | mismo base | 3B | no disponible | safetensors | Apache 2.0 | Hugging Face |

Las builds del mismo autor permiten comparar el compromiso calidad/memoria: mas bits implican mayor fidelidad y mayor huella. No se dispone de datos de benchmarks frente a modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: 90,3% de acuerdo top-1 en texto y codigo implica que aproximadamente 1 de cada 10 predicciones top-1 difiere del modelo BF16.
- El soporte de Qwen4 no esta en mlx-lm ni mlx-vlm estandar; depende del runtime propietario de oMLX 0.8.5, lo que limita la portabilidad y ata el despliegue a esa version concreta.
- El runner offline incluido solo hace decodificacion greedy y procesa una peticion a la vez; no es adecuado para servir multiples usuarios concurrentes.
- El offload de expertos y de la tabla n-gram reduce memoria pero degrada la velocidad de forma significativa; el autor no cuantifica la penalizacion para esta build.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplican los riesgos habituales de los modelos generativos.
- Idiomas soportados: no declarados; no se puede garantizar cobertura multilingue.
- Longitud de contexto: no disponible, lo que impide planificar casos de uso con ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero esta build no esta afiliada a Alibaba Group ni al equipo Qwen; la atribucion al modelo base es responsabilidad del usuario.
- El modelo base y esta cuantizacion estan fechados en diciembre de 2026; verificar la revision upstream antes de desplegar en produccion.

## Enlaces

- Repositorio de esta build: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build de 5 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit
- Build de 6 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-8bit
- Build de 3 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit
- Build de 2,5 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-2.5bit
- Variante GGUF para llama.cpp: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/netprojects
- Sitio web del autor: https://netprojects.com
