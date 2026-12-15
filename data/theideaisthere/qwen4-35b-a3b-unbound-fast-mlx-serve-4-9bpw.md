# theideaisthere/Qwen4-35B-A3B-Unbound-Fast-MLX-Serve-4.9bpw

## Resumen

Qwen4-35B-A3B-Unbound-Fast-MLX-Serve-4.9bpw es un empaquetado cuantizado en formato MLX del modelo Qwen4-35B-A3B-Unbound, una variante "uncensored" del Qwen4-35B-A3B de Alibaba. Lo publica el usuario theideaisthere en Hugging Face y esta pensado para ejecutarse con la libreria mlx-serve en hardware Apple Silicon. El modelo base emplea una arquitectura MoE (mixture of experts) de 40 capas con 256 expertos enrutados y top-8 routing, con atencion lineal gated-delta en 30 capas y atencion completa con indexer QSA en las 10 restantes.

La relevancia de este empaquetado reside en su receta de cuantizacion: aplica una imatrix calibrada sobre los propios pesos BF16 del checkpoint con un corpus que incluye un 24,9% de tokens de codigo, lo que mejora la precision de los expertos enrutados (los unicos cuantizados a 4 bits). Ademas incorpora un delta de "razonamiento conciso" (Lucebox Fast) sobre los pesos originales y conserva la torre de vision y la cabeza MTP de borrador completa, lo que habilita inferencia multimodal y decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (sparse-attention, hyper-connections, ngram-embedding) |
| Parametros totales | 35B (segun denominacion del modelo base) |
| Parametros activos | 3B (segun denominacion del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit g8 en expertos enrutados; 8-bit en no-expertos, embeddings, lm_head y MTP; BF16 en vision tower y pesos no cuantizados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con sidecar ngram_table.bin |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas con hidden size 2048, 256 expertos enrutados y top-8 routing. Combina dos mecanismos de atencion: atencion lineal gated-delta en 30 capas y atencion completa con indexer QSA en las otras 10. Incluye hyper-connections, ngram-embedding y una cabeza MTP (multi-token prediction) de 70 tensores que actua como borrador para decodificacion especulativa.

El proceso de cuantizacion parte de los pesos BF16 de Qwen4-35B-A3B-Unbound (que a su vez deriva del Qwen4-35B-A3B stock mediante ablacion direccional de rango 3 y 11 adaptadores, mas un delta Fast de razonamiento conciso extraido de LuceQwen4-35B-Fast-GGUF). La imatrix se recolecto con 403.371 tokens (agent 100.193, code 100.383, prose 102.004, math 100.791) sobre los propios pesos BF16 del checkpoint, con 256/256 expertos activados en 37 de las 40 capas. La cuantizacion usa weighted least squares por grupo con afinidad de 4 bits y group_size 64 en expertos enrutados, y 8 bits en el resto de componentes cuantizables. El repo ocupa 68,1 GB, de los cuales 45,99 GB son pesos en disco (22,06 GB de 23 shards de trunk, 0,89 GB de vision y 23,04 GB de sidecar ngram_table.bin); la carga en memoria es de 22,95 GB porque el sidecar se mapea en memoria.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Capacidades de vision: pipeline image-text-to-text con torre de vision integrada (333 tensores en BF16).
- Razonamiento conciso gracias al delta Lucebox Fast aplicado sobre el modelo base.
- Decodificacion especulativa mediante la cabeza MTP de borrador (70 tensores intactos).
- Soporte de codigo y matematicas, reforzado por la composicion del corpus de calibracion (24,9% codigo).
- Modelo "uncensored": el base Unbound aplica ablacion direccional para reducir rechazos.
- Soporte de tool calling y agentes: no confirmado explicitamente en la informacion disponible, aunque el corpus de calibracion incluye una porcion de "agent".
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente de codigo en local sobre Apple Silicon: el modelo puede generar y revisar codigo en un Mac con chip M-series gracias a la cuantizacion 4-bit (22,95 GB de carga en memoria) y a la imatrix calibrada con un 24,9% de tokens de codigo, que preserva la precision en los expertos enrutados usados para programacion.
- Razonamiento multimodal en escritorio: el pipeline image-text-to-text permite describir imagenes, extraer texto de capturas o responder preguntas sobre diagramas sin enviar datos a la nube.
- Agentes locales con decodificacion especulativa: la cabeza MTP de borrador acelera la generacion autoregresiva en tareas de varios pasos, adecuada para flujos de agente en local.
- Prototipado de chat sin censura: el modelo base Unbound reduce rechazos en dominios sensibles (investigacion de seguridad, redaccion creativa sin restricciones), util en entornos controlados de evaluacion.
- Generacion de codigo en pipelines de desarrollo: con mlx-serve se puede exponer como servidor local y conectar a editores o scripts de CI para revision de codigo, siempre que el hardware sea Apple Silicon.
- Analisis de documentos con imagenes: combinando vision y ventana de contexto (longitud no disponible en la informacion), se pueden procesar capturas, PDFs escaneados o diagramas tecnicos en local.
- Evaluacion de tecnicas de cuantizacion: el empaquetado documenta con detalle la receta (imatrix, alloc, bits por componente), lo que lo convierte en referencia para estudiar el impacto de la calibracion en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Carga en memoria: 22,95 GB (el sidecar ngram_table.bin de 23,04 GB se mapea en memoria en lugar de residir en RAM).
- Espacio en disco: 45,99 GB para pesos y sidecar; el repo completo ocupa 68,1 GB.
- Hardware objetivo: Apple Silicon (formato MLX y libreria mlx-serve); no es compatible directamente con GPUs NVIDIA/AMD sin reconversion.
- GPU consumer: cabe en Mac con 32 GB de memoria unificada o superior; en equipos de 16 GB no es viable por la carga de 22,95 GB.
- Opciones de despliegue: mlx-serve (version >= 26.11.4), con el comando `mlx-serve --model theideaisthere/Qwen4-35B-A3B-Unbound-Fast-MLX-Serve-4.9bpw --serve`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Fast-MLX-Serve-4.9bpw (este) | 35B totales / 3B activos | no disponible | 4-bit g8 expertos, 8-bit resto, BF16 vision | Apache 2.0 | Hugging Face, MLX |
| theideaisthere/Qwen4-35B-A3B-Unbound-MLX-Serve-4.5bpw | 35B totales / 3B activos | no disponible | 4,5 bits por peso | Apache 2.0 | Hugging Face, MLX |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B totales / 3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | BF16 | no disponible | Hugging Face |

La diferencia clave frente al pack 4.5bpw es el delta Fast de razonamiento conciso; frente al base Unbound, la cuantizacion 4-bit con imatrix y el sidecar ngram; frente al Qwen4 stock, la ablacion direccional "uncensored".

## Limitaciones y advertencias

- El modelo es una variante "uncensored" obtenida por ablacion direccional: puede producir contenido que los modelos alineados rechazan, con implicaciones legales y de seguridad en produccion.
- La cuantizacion 4-bit en expertos enrutados introduce perdida de precision frente al BF16; la imatrix mitiga pero no elimina el efecto.
- El delta Fast de razonamiento conciso puede reducir la profundidad de la cadena de razonamiento en tareas complejas.
- Solo disponible en formato MLX: requiere Apple Silicon y mlx-serve >= 26.11.4; no es desplegable en GPUs NVIDIA sin reconversion.
- La carga de 22,95 GB en memoria limita el uso a equipos con al menos 32 GB de RAM unificada.
- No hay informacion sobre idiomas soportados ni longitud de contexto; no se puede asumir cobertura multilingue ni ventana concreta.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa del rendimiento tras la cuantizacion y el delta.
- El recuento de parametros (35B/3B) procede de la denominacion del modelo base y no esta verificado en la informacion disponible.
- El sidecar ngram_table.bin de 23,04 GB es imprescindible para el funcionamiento del empaquetado; su ausencia degrada el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/theideaisthere/Qwen4-35B-A3B-Unbound-Fast-MLX-Serve-4.9bpw
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Pack hermano 4.5bpw: https://huggingface.co/theideaisthere/Qwen4-35B-A3B-Unbound-MLX-Serve-4.5bpw
- Delta Fast: https://huggingface.co/theideaisthere/Qwen4-35B-A3B-Fast-Delta
- Fuente del delta: https://huggingface.co/Lucebox/LuceQwen4-35B-Fast-GGUF
