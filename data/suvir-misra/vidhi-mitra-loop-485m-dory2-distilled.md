# Suvir-Misra/Vidhi-Mitra-Loop-485M-Dory2-Distilled

## Resumen
Vidhi-Mitra-Loop-485M-Dory2-Distilled es un modelo de lenguaje de 485 millones de parametros (490.330.624 segun los metadatos del Hub) especializado en derecho indio, con enfasis en cuestiones de GST (impuesto sobre bienes y servicios). Lo desarrolla el autor individual Suvir-Misra y se distribuye bajo licencia Apache 2.0.

Tecnicamente es un transformer con bucle ("looped transformer"): dispone de 8 capas fisicas que se reutilizan un numero variable de veces, k en {1, 2, 3, 4}, de modo que la profundidad efectiva de computo es ajustable en inferencia sin anadir parametros. Sobre esa base se ha retrofitted un condicionador sinusoidal de bucle y una puerta delta adaptativa (Dory 2.0), y se ha entrenado en dos fases: continuacion a profundidad mixta y destilacion de escalera de profundidades con profesor congelado.

Es relevante ahora por dos motivos. Primero, porque muestra una receta reproducible de ajuste de un transformer con bucle en un tamano pequeno (sub-500M) con pesos nativos en MLX, cuantizable en safetensors. Segundo, porque aplica decodificacion auto-especulativa entre profundidades de bucle (k=1 hacia k=3), una forma de aceleracion que no requiere un modelo borrador independiente. El contexto maximo no esta documentado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (8 capas fisicas, k variable en {1,2,3,4}), condicionador sinusoidal de bucle y puerta delta adaptativa Dory 2.0 |
| Parametros totales | 490.330.624 (≈485M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos nativos MLX en safetensors) |
| Idiomas soportados | Ingles (en); vocabulario orientado a derecho indio |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato nativo MLX) |

## Arquitectura y entrenamiento
El modelo parte de 8 capas fisicas que se recorren entre 1 y 4 veces. Sobre ese esquema se aplica Dory 2.0, compuesto por un `SinusoidalLoopConditioner`, que inyecta informacion del indice de bucle a traves de senales sinusoidales generadas segun k, y un `AdaptiveDeltaGate`, que modula la actualizacion residual de forma dependiente de la profundidad y de la activacion. El resultado es que el mismo juego de pesos funciona en distintos regimenes de profundidad efectiva, cosa que se explota tanto en entrenamiento como en inferencia.

El entrenamiento se divide en dos fases documentadas. La primera es Mixed-Depth Continuation durante 100 pasos partiendo de una base llamada `ial_thinking_master`, con una perdida combinada que pasa de 5,0578 a 2,1281. La segunda es Frozen-Teacher Depth-Ladder Distillation durante 80 pasos, destilando k=1 a partir de k=3 y k=3 a partir de k=4; la perdida combinada final es 1,9742 con val_loss individuales de 1,3502 (k=1), 1,0592 (k=3) y 1,1550 (k=4). No se documenta el numero de tokens de entrenamiento ni la composicion del dataset, aunque las etiquetas y el nombre indican corpus legales indios y material de GST. No se menciona uso de RLHF ni DPO.

## Capacidades
- Generacion de texto y modelo de lenguaje autoregresivo sobre dominio legal indio y GST.
- Profundidad de computo configurable en inferencia: k=1, 2, 3 o 4 con los mismos pesos.
- Decodificacion auto-especulativa por profundidad: el codigo `generate_kv.py` soporta `last_loop_kv=True` y proposiciones de k=1 verificadas con k=3, con cache KV entre bucles.
- Destilacion de escalera de profundidades, que permite ejecutar en regimen shallow (k=1) con calidad cercana a bucle profundo.
- Capacidad multilingue limitada: solo ingles.
- No se documentan capacidades de tool calling, function calling, vision, audio, ni modo de razonamiento explicito con etiquetas think.
- No se documentan capacidades de agente ni razonamiento multi-paso verificadas fuera del dominio.

## Casos de uso
- Asistencia de consulta sobre GST en ingles: usa la profundidad k=3 o k=4 para consultas que exigen encadenar definiciones y excepciones normativas, y k=1 para peticiones de definiciones cortas.
- Clasificacion y etiquetado de consultas legales indias: el modelo puede asignar categorias (GST, tributario, procedimiento) en un pipeline de triaje previo a revision humana con coste de inferencia bajo.
- Generacion de borradores de respuesta a preguntas frecuentes legales: con 485M de parametros es adecuado como generador base en entornos con GPU limitada, siempre con validacion por un profesional.
- Ejecucion local en portatiles Apple Silicon: los pesos son nativos MLX y el repo pesa 2,0 GB, por lo que puede levantarse con `mlx` sin GPU dedicada.
- Experimento de investigacion sobre transformers con bucle: sirve como referencia reproducible para comparar variantes de condicionamiento de profundidad (sin Dory 2.0, con Dory 2.0, con destilacion) manteniendo fijos los 8 capas fisicas.
- Prueba de decodificacion especulativa a nivel de bucle: el codigo de inferencia permite medir la aceleracion de k=1 hacia k=3 y verificar la distribucion de aceptacion frente a k=3 sin borrador.
- Fine-tuning rapido en una GPU de consumo: el tamano permite LoRA o ajuste completo en memoria reducida para adaptar el estilo a un despacho o un manual concreto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos presentes son perdidas de validacion del propio entrenamiento:

| Etapa | k=1 | k=3 | k=4 | Combinada (k3 + 0,5·k4 + 0,25·k1) |
|---|---:|---:|---:|---:|
| Base `ial_thinking_master` | 9,3688 | 0,7713 | 3,8886 | 5,0578 |
| Dory 2.0 a profundidad mixta (100 pasos) | 1,9544 | 1,0709 | 1,1372 | 2,1281 |
| Destilado en escalera de profundidad (80 pasos) | 1,3502 | 1,0592 | 1,1550 | 1,9742 |

## Requisitos de hardware
- Pesos en FP16/BF16: unos 0,98 GB solo para parametros; el repo ocupa 2,0 GB, lo que sugiere pesos en precision superior o copias adicionales.
- VRAM estimada en inferencia: aproximadamente 1,2-2,0 GB con cache KV para contexto moderado, en funcion del regimen k.
- Cabe en GPU de consumo: el tamanio de 485M permite ejecutarlo en tarjetas de 4-8 GB (RTX 3050/3060/4060, entre otras), aunque la implementacion publicada es MLX, nativa de Apple Silicon, y no se proporcionan pesos GGUF.
- GPU orientadas a centro de datos: A100, H100 y similares son innecesarias por tamano; tendrias sentido solo para experimentos de ajuste con lotes grandes.
- Opciones de despliegue: `mlx` con `looped_transformer.py`, `generate_kv.py` y `config.py` incluidos en el repo. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El repo menciona decodificacion auto-especulativa (k=1 hacia k=3) como mecanismo de aceleracion, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Comentario |
|---|---|---|---|---|---|
| Vidhi-Mitra-Loop-485M-Dory2-Distilled | ≈485M | No disponible | Apache 2.0 | safetensors MLX | Transformer con bucle, dominio legal indio |
| Qwen2.5-0.5B | ≈0,5B | 32K (segun ficha publica) | Apache 2.0 | safetensors, GGUF | Generalista, no especializado en derecho indio |
| SmolLM2-360M | ≈360M | 8K (segun ficha publica) | Apache 2.0 | safetensors, GGUF | Generalista, entrenado en regimen multimodal de datos |
| Legal-BERT / modelos BERT legales | ≈110-340M | 512 tokens | Apache 2.0 | safetensors | Encoder para clasificacion, no generativo |

La comparacion de rendimiento con estos modelos no esta disponible porque no hay benchmarks publicados para este modelo. La diferencia estructural clave frente a las alternativas es el bucle de profundidad configurable y el uso de un formato nativo MLX sin exportaciones GGUF publicadas.

## Limitaciones y advertencias
- Riesgo de alucinacion alto en un modelo de 485M entrenado con pocos pasos (100 + 80) sobre un dominio normativo; cualquier salida debe revisarse por un profesional.
- Sesgos: no documentados, pero un corpus legal indio y en ingles introduce sesgo de jurisdiccion y de idioma.
- Idioma: solo ingles; no hay soporte declarado de hindi ni de otras lenguas indias pese al dominio.
- Contexto: la longitud de contexto no esta especificada, lo que impide planificar usos de documentos largos.
- Licencia: Apache 2.0 permite uso comercial, pero no se asume ninguna garantia sobre la correccion de las respuestas legales.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el mismo dia: se trata de un artefacto recien publicado, sin validacion comunitaria ni autorreporte de evaluaciones externas.
- Dependencia de MLX: no hay pesos GGUF publicados, lo que limita el despliegue fuera de Apple Silicon salvo que se conviertan los pesos.
- El modelo se denomina "Distilled" respecto a un profesor congelado no publicado; no se identifica la procedencia del modelo base `ial_thinking_master`, lo que dificulta la auditoria de datos.

## Enlaces
- Hugging Face: https://huggingface.co/Suvir-Misra/Vidhi-Mitra-Loop-485M-Dory2-Distilled
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
