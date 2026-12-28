# ScAGI/Cosmos-H-Dreams-INT8

## Resumen

Cosmos-H-Dreams-INT8 es una conversión no oficial, realizada por ScAGI, del modelo Cosmos-H-Dreams v1 de NVIDIA a precisión INT8. Se trata de un modelo del mundo (world model) orientado a generación de vídeo a partir de una imagen (image-to-video), especializado en simulación de cirugía robótica de escritorio: a partir de una única imagen RGB y una secuencia de acciones de instrumentos, genera un vídeo corto que simula el movimiento de los instrumentos y el tejido durante una sutura.

La relevancia de esta versión radica en la cuantización: el checkpoint en safetensors ocupa 2,381 GB, un 44,1 % menos que el transformer original, lo que permite ejecutar el modelo en GPUs de consumo (se documentan validaciones en una RTX 2060 de 6 GB). Todas las 448 matrices lineales de los 28 bloques del transformer se almacenan en INT8 con signo y escala FP16 por grupo de 64 características; el resto de parámetros (proyección de parches de imagen, embeddings de acción y tiempo, proyección de texto, normalizaciones y cabeza de salida) permanecen en BF16.

Es un modelo de uso exclusivamente offline y de simulación, que requiere un runner Python específico proporcionado por el autor y no funciona con interfaces genéricas de Diffusers ni como modelo de texto. Se distribuye bajo la licencia NVIDIA Open Model License y no incluye datos de entrenamiento ni calibración propios: la cuantización es una conversión directa de los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de vídeo (28 bloques) con proyección de parches de imagen, embeddings de acción y tiempo, y proyección de texto; atención PyTorch con KV cache rodante |
| Parametros totales | no disponible (checkpoint de 2,381 GB en safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | KV cache rodante de hasta 12 frames latentes; no disponible el equivalente en tokens |
| Tipos de cuantizacion | INT8 con signo por pesos lineales (448 matrices), escala FP16 por grupo de 64 features; resto de parámetros en BF16 |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (other) |
| Formato de pesos | safetensors (requiere el runner Python incluido, no compatible con Diffusers genérico) |

## Arquitectura y entrenamiento

El modelo base es Cosmos-H-Dreams v1 de NVIDIA, un world model de generación de vídeo condicionada por imagen y acción. La conversión a INT8 mantiene la arquitectura original: 28 bloques de transformer con 448 matrices lineales cuantizadas en INT8 (redondeo al más cercano con recorte a [−127, 127]) y escala FP16 compartida por cada grupo de 64 características de entrada contiguas. El resto de parámetros permanecen en BF16. El runtime expande una matriz INT8 cada vez para multiplicación en FP16, lo que reduce memoria a costa de trabajo adicional de conversión. No se aplicó entrenamiento ni calibración.

El runner offline usa atención PyTorch con consultas por slices y una KV cache rodante de hasta 12 frames latentes. Codificador de vídeo, transformer y decodificador se ejecutan en etapas separadas, con el historial de convolución temporal en RAM del host. Por defecto, el runner estima cuántos bloques del transformer mantener en RAM según la VRAM disponible; la opción `--offload 8` permite hacer streaming de los pesos lineales de los últimos ocho bloques.

## Capacidades

- Generación de vídeo image-to-video condicionada por imagen RGB y secuencia de acciones de instrumentos.
- Simulación de procedimientos quirúrgicos de escritorio (sutura en superficie de mesa).
- Generación autoregresiva de frames latentes con KV cache rodante de hasta 12 frames latentes.
- Sensibilidad a la entrada: con acciones sustituidas por ceros se detecta cambio en los píxeles generados (diferencia media de 4,438 niveles de intensidad), lo que verifica que el modelo responde a las acciones.
- Ejecución offline en Windows con PyTorch eager y port independiente de Wan 2.1.
- No se documentan tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Simulación de entrenamiento quirúrgico: generar vídeos sintéticos de sutura a partir de una imagen y una trayectoria de acciones para ilustrar movimientos de instrumentos en entornos de formación.
- Evaluación de algoritmos de robótica quirúrgica: usar el modelo como generador de rollouts sintéticos para probar planificadores o controladores antes de validar en hardware real.
- Generación de datos sintéticos para investigación: producir frames de vídeo etiquetados con acciones para aumentar datasets de visión quirúrgica, siempre sin datos de pacientes.
- Pruebas de sensibilidad a acciones: comparar vídeos generados con distintos planes de acción para analizar cómo influye cada movimiento en la simulación.
- Prototipado en GPU de consumo: validar conceptos de world models condicionados por acción en tarjetas de 6-12 GB con la versión INT8, reduciendo requisitos de memoria frente al BF16.
- Investigación educativa sobre cuantización: usar la pareja INT8/FP16 para estudiar el impacto de la cuantización en modelos de difusión de vídeo (PSNR 59,22 dB y diferencia media absoluta de 0,06 frente a FP16).

## Benchmarks y rendimiento

Validación en una RTX 2060 de 6 GB (driver 610.88, 512 × 288 píxeles, seed 1, 12 frames generados a 10 Hz, dos bloques autoregresivos de dos latentes y dos pasos de denoising):

| Modo | Tiempo total (s) | fps generados (total) | Transformer (s) | fps (transformer) | GPU pico (MiB) | Eficiencia / 100 |
|---|---:|---:|---:|---:|---:|---:|
| INT8 / FP16 | 84,51 | 0,142 | 3,43 | 3,50 | 3226 | 100,0 |
| Original en FP16 | 182,05 | 0,066 | 23,11 | 0,52 | 4606 | 57,5 |
| Original en BF16 | 172,14 | 0,070 | 12,79 | 0,94 | 6044 | 52,8 |

Similitud de salidas INT8 frente a FP16: PSNR de 59,22 dB, diferencia media absoluta de 0,06 (escala 0-255) y similitud coseno de los latentes generados de 0,9999974. Una prueba INT8 adicional con bloques de 3 latentes produjo 56 frames nuevos con 3965 MiB de memoria pico asignada por PyTorch. Los datos son de un único ensayo por configuración (smoke test).

## Requisitos de hardware

- VRAM estimada: 3226 MiB en GPU para la ejecución INT8/FP16 completa con todos los bloques en GPU (RTX 2060 de 6 GB); el original en BF16 reservó hasta 6774 MiB, sin garantía de encajar solo en GPU.
- GPU recomendadas: RTX 2060 de 6 GB funciona con INT8; NVIDIA prueba el modelo original en BF16 en GPUs más nuevas; el upstream requiere Linux y al menos 12 GB de VRAM.
- GPU de consumo: sí, desde una RTX 2060 de 6 GB en modo INT8; el port Windows no valida el servidor stock en hardware Turing.
- Opciones de despliegue: runner Python propio del autor en PyTorch eager, con offload configurable (`--offload 8`); no funciona en Diffusers genérico ni en llama.cpp, Ollama o vLLM (no es un LLM).
- Latencia y throughput: 84,51 s totales para 12 frames (0,142 fps totales) y 3,43 s de tiempo de transformer en RTX 2060 con INT8.

## Comparativa con modelos similares

| Modelo | Precisión | Checkpoint | GPU pico (MiB) | Licencia |
|---|---|---|---|---|
| Cosmos-H-Dreams-INT8 (este) | INT8/FP16 | 2,381 GB | 3226 | NVIDIA Open Model License |
| Cosmos-H-Dreams original FP16 | FP16 | mayor (44,1 % más) | 4606 | NVIDIA Open Model License |
| Cosmos-H-Dreams original BF16 | BF16 | mayor | 6044 | NVIDIA Open Model License |

No se dispone de comparativa con otros world models de simulación quirúrgica en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: nunca usar la salida para diagnosticar pacientes, guiar intervenciones, controlar robots físicos, tomar decisiones quirúrgicas autónomas ni sustituir imágenes intraoperatorias reales o juicio clínico.
- Requiere supervisión humana en todo momento.
- Los frames sintéticos pueden representar incorrectamente movimiento, objetos y tejido.
- Usar únicamente entradas autorizadas y evitar identificadores de pacientes.
- Cuantización sin calibración: los resultados comparados con FP16 muestran diferencias métricas (PSNR 59,22 dB) pero las salidas originales no son ground truth y la misma seed no garantiza muestras idénticas entre dtypes.
- El runner es experimental en Windows; la medición BF16 no demuestra que quepa solo en GPU y puede haber paginación a memoria host.
- La medición de sensibilidad a acciones no valida que el movimiento simulado sea correcto.
- No hay soporte de tool calling, agentes ni idiomas documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ScAGI/Cosmos-H-Dreams-INT8
- Modelo base: https://huggingface.co/nvidia/Cosmos-H-Dreams
- Revisión concreta del base usado: https://huggingface.co/nvidia/Cosmos-H-Dreams/tree/cd02fd05d56edf0470140a21420dffabef415309
- Repositorio upstream: https://github.com/isaac-for-healthcare/Cosmos-H-Dreams/tree/aef1804023f592e7bce0c116fa0a0b5e39af420b
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Subcarta de seguridad y secreto: SAFETY_and_SECURITY.md (en el repositorio de Hugging Face)
