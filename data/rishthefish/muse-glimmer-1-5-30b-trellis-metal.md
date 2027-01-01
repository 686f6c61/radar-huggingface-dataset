# RishTheFish/Muse-Glimmer-1.5-30B-Trellis-Metal

## Resumen

Muse Glimmer 1.5 30B Trellis Metal es una cuantizacion experimental del modelo de texto Muse Glimmer 1.5 30B (meta-models), publicada por RishTheFish. El checkpoint comprime los pesos de texto originales en BF16 (55,71 GB) hasta 6,60 GB mediante codigos trellis agrupados ajustados desde los pesos originales, manteniendo atencion, embeddings, normalizacion y cabeza de salida del checkpoint Ora de 1,9 bpw.

El paquete incluye un runner propio en Python que ejecuta las capas transformer sobre Metal en Apple Silicon, con una huella maxima de proceso de 7,02 GiB y un rendimiento medido de 2,72 tokens/s en generacion greedy tras el prefill. Es un artefacto de investigacion: su layout de tensores empaquetados impide cargarlo con GGUF estandar, Transformers, MLX o llama.cpp.

Su relevancia actual es practica mas que arquitectonica: demuestra que un modelo de 30B puede ejecutarse en un MacBook Air de 24 GB con memoria swap nula, y publica una comparacion pareada con mediciones de latencia, perplexidad y precision en CommonsenseQA frente a otros checkpoints cuantizados del mismo modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle de capas no disponible; 52 capas segun la model card) |
| Parametros totales | 30B (segun nombre del modelo base) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 1.024 slots por defecto en el runner; hasta 2.048 con `--context` (pruebas limitadas) |
| Tipos de cuantizacion | Codigos trellis agrupados con asignacion de bits por proyeccion (formato propietario); tamano de pesos de texto 6,60 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Layout de tensores empaquetado propio (54 archivos de pesos, manifiesto `trellis.json`); no compatible con GGUF estandar |

## Arquitectura y entrenamiento

El modelo base es un transformer de texto de 30B parametros del que se mantienen sin cambios las matrices de atencion, los embeddings, los valores de normalizacion y la cabeza de salida, procedentes del checkpoint oracomputing/Muse-Glimmer-1.5-30B-Ora-1.9bpw-OR. La cuantizacion afecta a las proyecciones gate, up y down de las 52 capas: para cada capa se probaron las ocho combinaciones posibles de mezclar dos representaciones, una con codigos trellis agrupados ajustados desde los pesos BF16 originales y otra heredada de Ora.

Cada proyeccion puede usar su propio orden de canales y asignacion de bits, y dos mapas pequenos reordenan las salidas de gate y up para que coincidan con lo que espera la proyeccion down. Una busqueda con restriccion de tamano selecciono 70 matrices propias y conservo 86 de Ora; el manifiesto registra por capa las tres decisiones en orden gate, up, down. No se especifican datos de entrenamiento, tokens, composicion del dataset ni procesos de RLHF/DPO adicionales.

## Capacidades

- Generacion de texto autoregresiva con decodificacion greedy y esfuerzo de razonamiento bajo.
- Razonamiento basico: el presupuesto de generacion por defecto incluye tokens de razonamiento internos (etiquetas think), que el runner no muestra al usuario.
- Reutilizacion de bloques de tokens de entrada coincidentes en modo interactivo, sin recargar los pesos.
- Ejecucion totalmente local y offline tras la instalacion, sin llamadas de red ni subida de prompts o registros.
- No incluye codificador de vision, asistente especulativo, herramientas (tool calling) ni servicio de red.
- Multilingue: no disponible.

## Casos de uso

- Prototipado local de LLM de 30B en Apple Silicon: permite ejecutar el modelo en un MacBook Air de 24 GB con un pico de 7,02 GiB y sin crecimiento de swap, util para validar prompts, plantillas de chat y comportamiento del modelo antes de pasar a infraestructura mayor.
- Evaluacion de tecnicas de cuantizacion: el repositorio publica comparaciones pareadas de perplexidad en WikiText y precision en CommonsenseQA frente a BF16, GGUF mixto y Ora 1,9 bpw, lo que sirve como caso de estudio reproducible de compresion extrema (88,1% de reduccion de pesos).
- Investigacion sobre formatos de pesos alternativos: el layout trellis con orden de canales y asignacion de bits por proyeccion es un ejemplo concreto de diseno de formato distinto de GGUF o MLX, relevante para quien investigue decodificadores de baja precision.
- Generacion de texto de baja latencia en entorno de escritorio: con un tiempo medio hasta el primer token de 0,92 s tras la carga y 2,72 tokens/s, es adecuado para respuestas cortas gestionadas desde un runner en linea de comandos.
- Procesamiento por lotes por tuberia (stdin): el runner acepta preguntas por entrada estandar, lo que permite encadenarlo a scripts locales para tareas de resumen o transformacion de texto sin levantar un servidor.
- Pruebas de memoria y termica en macOS: el modo `--stats` supervisa presion de memoria, crecimiento de swap, potencia y estado termico, util para caracterizar el comportamiento de inferencia en equipos concretos.

## Benchmarks y rendimiento

Resultados publicados por el autor en las mismas preguntas de desarrollo y pasajes:

| Modelo | Pesos de texto | CommonsenseQA (arriba) | Perplejidad WikiText (abajo) |
|---|---:|---:|---:|
| Muse BF16 original | 55,71 GB | 79,38% | 14,58 |
| ModelLab Mixed GGUF | 10,74 GB | 77,50% | 15,62 |
| Ora 1,9 bpw | 6,61 GB | 77,81% | 18,67 |
| Trellis Metal | 6,60 GB | 78,13% | 18,96 |

Comparacion pareada en el mismo MacBook Air M5 de 24 GB:

| Metrica | Ora 1,9 bpw | Trellis Metal |
|---|---:|---:|
| Decodificacion greedy tras prefill | 2,37 tokens/s | 2,72 tokens/s |
| Tiempo medio hasta el primer token tras carga | 1,06 s | 0,92 s |
| Huella maxima del proceso | 6,57 GiB | 6,90 GiB |
| Crecimiento de swap | 0 MiB | 0 MiB |

El autor indica que la diferencia en CommonsenseQA (una respuesta correcta de 320; intervalo de confianza pareado al 95% de -2,81 a +3,44 puntos porcentuales) y en perplejidad (+1,55% frente a Ora, intervalo de +0,14% a +2,99%) no establece una ventaja general de calidad. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- Memoria: pico de proceso de 7,02 GiB con 1.024 slots de contexto; el runner comprueba que haya 8 GiB disponibles antes de cargar. No validado en Mac de 16 GB.
- GPU recomendadas: Apple Silicon con las operaciones de tensores Metal disponibles en M5 (la medicion se hizo en un MacBook Air M5 de 24 GB). No se documentan pruebas en A100, H100 ni RTX 4090, y el runner no soporta esas plataformas.
- Consumer GPU: cabe en Apple Silicon de 24 GB; en Mac de 16 GB no esta validado. En GPU NVIDIA/AMD no es ejecutable con este runner.
- Despliegue: runner propio en Python con Metal, llama.cpp (solo para el vocabulario) y GGML (solo para decodificar filas de embedding). No es compatible con vLLM, TGI, Ollama, MLX ni Transformers.
- Latencia y rendimiento: 2,72 tokens/s en greedy, 0,92 s hasta el primer token tras la carga; primera compilacion de los 55 programas Metal puede tardar un minuto.

## Comparativa con modelos similares

| Aspecto | Trellis Metal | Ora 1,9 bpw | ModelLab Mixed GGUF | Muse BF16 original |
|---|---|---|---|---|
| Pesos de texto | 6,60 GB | 6,61 GB | 10,74 GB | 55,71 GB |
| CommonsenseQA | 78,13% | 77,81% | 77,50% | 79,38% |
| Perplejidad WikiText | 18,96 | 18,67 | 15,62 | 14,58 |
| Velocidad (tokens/s) | 2,72 | 2,37 | no disponible | no disponible |
| Contexto | 1.024 (hasta 2.048) | no disponible | no disponible | no disponible |
| Licencia | Apache 2.0 | no disponible | no disponible | no disponible |
| Carga en GGUF/MLX/llama.cpp | No | no disponible | Si (GGUF) | Si (formato original) |

## Limitaciones y advertencias

- Formato propietario: el layout empaquetado no lo cargan GGUF estandar, Transformers, MLX ni llama.cpp; el modelo solo es utilizable con el runner incluido.
- Plataforma unica: requiere Apple Silicon con las operaciones Metal de M5; no hay soporte para GPU NVIDIA/AMD ni para Mac de 16 GB (no validado).
- Calidad: perplejidad de WikiText un 1,55% peor que Ora 1,9 bpw y un 30% peor que el BF16 original; la mejora en CommonsenseQA no es estadisticamente concluyente.
- Contexto corto: 1.024 slots por defecto, compartidos entre plantilla de chat y respuesta; 2.048 solo con pruebas limitadas y mayor consumo de memoria.
- Sin capacidades avanzadas: no hay vision, tool calling, agentes, asistente especulativo, servicio de red ni salida en streaming de razonamiento (solo decodificacion greedy y esfuerzo de razonamiento bajo).
- Riesgo de alucinacion inherente a un modelo de lenguaje de 30B cuantizado a baja precision; el autor no publica evaluaciones de seguridad ni sesgos.
- Idiomas: no se declara lista de idiomas soportados; no hay garantia de cobertura multilingue.
- Licencia Apache 2.0 heredada del modelo base, pero el modelo base debe verificarse por separado para condiciones adicionales.
- Repositorio con 0 descargas y 0 likes; es un artefacto de investigacion con pruebas limitadas y un solo equipo de validacion.

## Enlaces

- Hugging Face: https://huggingface.co/RishTheFish/Muse-Glimmer-1.5-30B-Trellis-Metal
- Modelo base BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint Ora 1,9 bpw: https://huggingface.co/oracomputing/Muse-Glimmer-1.5-30B-Ora-1.9bpw-OR
- ModelLab Mixed GGUF: https://huggingface.co/RishTheFish/Muse-Glimmer-1.5-30B-Mixed-GGUF
- Manifiesto de layout: `trellis.json` (dentro del repositorio)
- Articulo referenciado (arxiv:2406.11235): https://arxiv.org/abs/2406.11235
- Homebrew: https://brew.sh/
