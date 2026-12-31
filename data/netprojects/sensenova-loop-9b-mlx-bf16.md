# netprojects/SenseNova-Loop-9B-MLX-bf16

## Resumen

SenseNova-Loop-9B-MLX-bf16 es una conversión a formato MLX en bfloat16 (sin cuantizar) del modelo SenseNova-Loop-9B de SenseTime/SenseNova, publicada por NetProjects (Internet Projects Ltd) para Apple Silicon. El modelo original es un transformer basado en Qwen3.5 con una arquitectura "looped": las capas 4 a 27 se ejecutan dos veces compartiendo pesos, lo que da lugar a 56 pasadas de capa por token en lugar de las 32 de un transformer estándar. Incorpora además dos flujos residuales mHC (multi-head communication) con routers en float32 y escalado YaRN para contexto largo.

Con 9B parámetros, este build ocupa 17,9 GB de pesos y está pensado como referencia para quienes necesitan máxima fidelidad numérica respecto al modelo original o quieren crear sus propias cuantizaciones. Soporta entrada de texto e imagen, tiene una ventana de contexto configurable de hasta 512K tokens con YaRN y una cabeza MTP (multi-token prediction) que acelera la decodificación aproximadamente 1,7 veces. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones significativas.

Es relevante porque demuestra que las arquitecturas con ejecución recurrente de capas pueden ejecutarse de forma fiel en hardware de consumo Apple Silicon (MacBook Pro M5 Max de 128 GB) con una concordancia del 99,1 % en el token top respecto al código PyTorch original, algo poco habitual en ports de arquitecturas no estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer looped basado en Qwen3.5 con mHC de dos flujos y Gated DeltaNet |
| Parametros totales | 9B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512K tokens con YaRN (factor 2 sobre 262.144 posiciones) |
| Tipos de cuantizacion | bf16 (este build); el autor publica también variantes 4-bit, 6-bit y 8-bit en MLX |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (bf16, 17,9 GB) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.5 y añade dos modificaciones estructurales. En primer lugar, la ejecución looped: las capas 0 a 3 se ejecutan una vez, las capas 4 a 27 se ejecutan dos veces con pesos compartidos, y las capas 28 a 31 una vez, totalizando 56 pasadas de capa por token. Cada pasada mantiene su propia ranura de caché KV (atención completa) o estado convolucional/recurrente (Gated DeltaNet). En segundo lugar, las capas 4 a 27 aplican mHC de dos flujos: el estado oculto se divide en dos flujos residuales enrutados por routers en float32 (gates pre/post y una matriz de mezcla 2×2 Sinkhorn con 20 iteraciones). Los 96 tensores de router y los 81 pesos RMSNorm se mantienen en float32 y nunca se cuantizan.

No se dispone de información detallada sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni si se aplicaron técnicas de RLHF o DPO. La model card del build MLX no incluye esos detalles y la información proporcionada no los menciona. La innovación técnica destacable es la decodificación con cabeza MTP (multi-token prediction) que, según el autor del port, acelera la decodificación unas 1,7 veces y produce salida greedy idéntica a la decodificación plana salvo cuando los dos mejores tokens están empatados dentro de 0,25 logits. También destaca el uso de YaRN para extender el contexto hasta 512K tokens.

## Capacidades

- Generación de texto en modo conversacional, con modo de razonamiento activable mediante etiquetas think (`enable_thinking=True`).
- Entrada multimodal de texto e imagen (la entrada de imagen requiere el runtime `sensenova-loop-mlx v0.3.0`, no disponible en `mlx_lm.load` ni en `mlx_lm.server`).
- Razonamiento multi-paso y tareas agénticas, evaluadas por SenseNova en AutomationBench, Terminal-Bench 2.1, GAIA y otras.
- Generación de código y tareas de análisis de datos (NL2Repo, BIRD, AIDABench).
- Contexto largo de hasta 512K tokens con YaRN, lo que permite tareas de recuperación de información en documentos extensos (el autor del port verificó la recuperación de un código oculto en un prompt de 64K tokens con el build de 6 bits).
- Decodificación acelerada mediante MTP (multi-token prediction).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 512K tokens con YaRN, manteniendo el hilo de la conversación sin truncar historial.
- Agentes autónomos de automatización: su rendimiento en AutomationBench (36,67) y GAIA (69,90) lo hace adecuado para pipelines agénticos de múltiples pasos en los que el modelo planifica, ejecuta y verifica acciones.
- Generación de código en producción: puede integrarse en pipelines de CI/CD para generar, revisar o corregir código, con la ventaja de que el modo thinking permite razonamiento previo antes de emitir la respuesta.
- Análisis de datos y consultas SQL: su puntuación en BIRD (72,34) lo hace útil para tareas de text-to-SQL y análisis de bases de datos relacionales.
- Procesamiento de documentos largos con imágenes: al aceptar entrada de imagen y contexto de 512K, sirve para extraer información de informes, facturas o documentos escaneados combinados con texto extenso.
- Asistencia de terminal y operaciones: su resultado en Terminal-Bench 2.1 (59,55) lo hace adecuado para tareas de administración de sistemas y automatización de comandos en entornos controlados.
- Desarrollo local en Apple Silicon: al estar convertido a MLX bf16, permite ejecutar el modelo en un MacBook Pro M5 Max de 128 GB sin GPU dedicada, útil para prototipado e investigación offline.

## Benchmarks y rendimiento

Los siguientes datos son los reportados por SenseNova para el modelo original BF16 (copiados de la model card original) y comparados con la versión Preview y con Qwen3.8-27B:

| Benchmark | SenseNova-Loop-9B | SenseNova-Loop-9B-Preview | Qwen3.8-27B |
|---|---|---|---|
| AutomationBench | 36,67 | 14,33 | 36,67 |
| Terminal-Bench 2.1 | 59,55 | 40,45 | no disponible |
| GAIA | 69,90 | 37,86 | no disponible |
| AIDABench | 65,31 | no disponible | 65,01 |
| NL2Repo | 41,36 | no disponible | 44,60 |
| BIRD | 72,34 | 71,38 | no disponible |

SenseNova indica que el modelo supera a la versión Preview en los siete benchmarks de su gráfico comparativo, que también incluye τ³-Banking y otras líneas base. Ambas versiones usan dos loops por defecto; en el estudio de escalado de loops de SenseNova, tres o cuatro loops obtuvieron puntuaciones aún más altas en algunas tareas.

Además, el autor del port MLX publica métricas de fidelidad respecto al código PyTorch original (Transformers 5.18, bf16) sobre 16 prompts:

| Build | Tamaño | Mismo token top que el código de SenseNova | KL en el último token | Texto greedy idéntico (16 prompts) |
|---|---|---|---|---|
| 6-bit | 7,3 GB | 96,7 % | 0,0056 | 4 / 16 |
| 8-bit | 9,5 GB | 98,6 % | 0,0015 | 11 / 16 |
| 4-bit | 5,1 GB | 84,4 % | 0,1038 | 2 / 16 |
| bf16 (este build) | 17,9 GB | 99,1 % | 0,0005 | 12 / 16 |

## Requisitos de hardware

- VRAM equivalente (memoria unificada en Apple Silicon): 17,9 GB de pesos en bf16; el repo ocupa 19,3 GB. El autor recomienda al menos 48 GB de memoria unificada para este build, ya que la descarga representa como máximo alrededor del 60 % de la memoria del equipo.
- GPU recomendadas: Apple Silicon con memoria unificada; el autor probó en un MacBook Pro M5 Max de 128 GB. No es compatible con CUDA/GPU NVIDIA en este formato MLX.
- Cabe en consumer GPU: sí, en Apple Silicon de 48 GB o más (Mac Studio, MacBook Pro de gama alta). Para equipos de 16 GB el autor recomienda el build de 6 bits (8,7 GB) o el de 4 bits (6,4 GB); para 24 GB, el de 8 bits (10,9 GB).
- Opciones de despliegue: `mlx-lm` 0.32 o superior con Python 3.11 o superior (`mlx_lm.load`, `mlx_lm.server` con `--trust-remote-code`). Para entrada de imagen y decodificación MTP se necesita el runtime `sensenova-loop-mlx v0.3.0`.
- Latencia y throughput estimados: no disponible. El autor indica que la cabeza MTP acelera la decodificación aproximadamente 1,7 veces, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (AutomationBench / BIRD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-Loop-9B (original) | 9B | 512K con YaRN | 36,67 / 72,34 | Apache 2.0 | Hugging Face |
| SenseNova-Loop-9B-Preview | 9B | no disponible | 14,33 / 71,38 | no disponible | Hugging Face |
| Qwen3.8-27B | 27B | no disponible | 36,67 / no disponible | no disponible | no disponible |

El modelo compite con Qwen3.8-27B en AutomationBench (empate a 36,67) y AIDABench (65,31 frente a 65,01), pero queda por detrás en NL2Repo (41,36 frente a 44,60). La ventaja principal frente a Qwen3.8-27B es el tamaño (9B frente a 27B) y la ejecución local en Apple Silicon.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de alucinación; como cualquier modelo generativo, existe riesgo en tareas de recuperación de hechos.
- Limitaciones de contexto o idioma: los idiomas soportados no están disponibles; el contexto de 512K depende de la configuración YaRN y puede degradar la calidad en posiciones muy lejanas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- El build bf16 requiere al menos 48 GB de memoria unificada en Apple Silicon; en equipos de 16 GB hay que usar las variantes cuantizadas del mismo autor.
- La entrada de imagen y la decodificación MTP no funcionan con `mlx_lm.load` ni `mlx_lm.server`; requieren el runtime `sensenova-loop-mlx v0.3.0`.
- El recuento de parámetros (9B) procede del nombre del modelo y no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Este port no está afiliado a SenseTime/SenseNova; es una conversión de terceros (NetProjects) y la fidelidad numérica, aunque alta (99,1 % de mismo token top), no es exacta.
- En decodificación con MTP, la salida greedy puede diferir de la decodificación plana cuando los dos mejores tokens están empatados dentro de 0,25 logits.

## Enlaces

- Repositorio Hugging Face de este build: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-bf16
- Modelo base original: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Variante 6-bit: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-6bit
- Variante 8-bit: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-8bit
- Variante 4-bit: https://huggingface.co/netprojects/SenseNova-Loop-9B-LayerFit-MLX-4bit
- Runtime sensenova-loop-mlx v0.3.0: https://github.com/internet-projects/sensenova-loop-mlx/releases/tag/v0.3.0
- Publicador: https://netprojects.com
