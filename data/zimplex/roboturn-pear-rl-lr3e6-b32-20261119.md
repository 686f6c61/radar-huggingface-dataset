# zimplex/roboturn-pear-rl-lr3e6-b32-20261119

## Resumen

Roboturn PEAR-RL lr3e6-b32 (checkpoint 55) es un export de pesos completos publicado por el usuario zimplex en Hugging Face, derivado del modelo base Qwen/Qwen3.8-27B mediante un proceso de ajuste denominado PEAR-RL (aprendizaje por refuerzo). El modelo declara la clase de arquitectura Qwen3_5ForConditionalGeneration con pesos en bfloat16 y entradas de vision, lo que lo situa como un modelo multimodal de tipo image-text-to-text con aproximadamente 27.360 millones de parametros.

El checkpoint corresponde al paso de optimizador 55 de una ejecucion planificada de 100 pasos, con tasa de aprendizaje 3e-06, tamano de lote 32, N=8, 124 tareas de entrenamiento y 30 turnos. Segun la model card, la ejecucion se detuvo a peticion del usuario, por lo que se trata de un checkpoint intermedio y no de un modelo final convergido. La validacion se realizo sobre un conjunto comun de 223 casos con temperatura 0.2 y N=1.

Su relevancia es principalmente documental y de investigacion: expone un artefacto intermedio de un pipeline de RL sobre un modelo de 27B con vision, con checksums SHA256 publicados para cada fichero y trazabilidad de la revision de origen. No es un modelo orientado a produccion ni presenta una model card con resultados de rendimiento comparativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con vision) |
| Parametros totales | 27.356.728.560 (~27,36B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (2 shards) + configuracion de inferencia |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura declarada en su config.json como Qwen3_5ForConditionalGeneration, con pesos exportados en bfloat16 y soporte de entradas de vision, tal como reflejan los ficheros preprocessor_config.json y video_preprocessor_config.json incluidos en el repositorio. El pipeline declarado es image-text-to-text, lo que confirma capacidad de procesamiento conjunto de imagen y texto. El repositorio ocupa 111,3 GB, coherente con un modelo de ~27B en bfloat16 mas los ficheros de tokenizer y configuracion.

El entrenamiento consistio en un ajuste por refuerzo (PEAR-RL) sobre el checkpoint Qwen3.8-27B, con tasa de aprendizaje 3e-06, lote de 32, N=8, 124 tareas y 30 turnos por tarea. El export corresponde al paso 55 de 100 y la ejecucion se detuvo a peticion del usuario, de modo que el modelo no completo el ciclo de entrenamiento previsto. La model card indica que los ficheros contienen pesos e informacion de inferencia, mientras que el estado de optimizador, RNG y loader permanece en el checkpoint de entrenamiento privado. Se publican checksums SHA256 de todos los ficheros y se verifico la revision publica de forma anonima contra tamanos y sumas de verificacion.

## Capacidades

- Generacion de texto conversacional en formato multimodal image-text-to-text.
- Procesamiento de imagenes y video como entrada, segun los ficheros de preprocesado incluidos.
- Ajuste orientado a tareas multi-turno (30 turnos por tarea en el entrenamiento), lo que sugiere soporte de dialogos prolongados.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente; el diseno con multiples turnos es compatible con flujos agenticos, pero no se documenta.
- Capacidades multilingues: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Investigacion sobre ajuste por refuerzo: el checkpoint permite reproducir y analizar la evolucion del entrenamiento en el paso 55 frente a checkpoints posteriores o al modelo base, gracias a los checksums y a los logs publicados en GitHub.
- Evaluacion de pipelines multimodales: al aceptar imagen y texto, puede emplearse para probar sistemas de descripcion de imagenes o respuesta a preguntas visuales en entornos de laboratorio.
- Experimentacion con dialogos multi-turno: el entrenamiento con 30 turnos por tarea lo hace adecuado para estudiar la degradacion o mejora de la coherencia en conversaciones largas.
- Comparacion de tecnicas de RL: sirve como referencia intermedia para medir el efecto de PEAR-RL frente a otros metodos de alineamiento sobre Qwen3.8-27B.
- Docencia y formacion: util para ilustrar el ciclo de vida de un checkpoint intermedio, incluyendo verificacion de integridad de pesos.
- Base para fine-tuning posterior: al estar en safetensors y con licencia Apache 2.0, puede reutilizarse como punto de partida en experimentos academicos.
- No se recomienda su uso en produccion ni en atencion al cliente automatizada, dado que es un checkpoint intermedio sin validacion de calidad publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona que la validacion se realiza sobre un conjunto comun de 223 casos con temperatura 0.2 y N=1, sin aportar metricas numericas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 55 GB solo para pesos (27,36B x 2 bytes), mas memoria para cache KV y activaciones; en la practica se requiere una GPU de 80 GB (A100, H100) para inferencia comoda.
- Cuantizacion: no se publican versiones GGUF ni cuantizadas; seria necesario generarlas a partir de los safetensors para reducir requisitos.
- GPU consumer: no cabe en GPUs de 24 GB (RTX 4090) en bfloat16 completo; requeriria cuantizacion a 4-8 bits y posiblemente offloading.
- Opciones de despliegue: transformers es la libreria declarada; vLLM, TGI o llama.cpp no estan confirmados para esta arquitectura concreta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Roboturn PEAR-RL lr3e6-b32 (este) | ~27,36B | no disponible | Apache 2.0 | Hugging Face, 62 descargas |
| Qwen/Qwen3.8-27B (base) | ~27B | no disponible | no disponible en la informacion | Hugging Face |
| Alternativas de ~27B con vision | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 55 de 100 y la ejecucion se detuvo a peticion del usuario; no es un modelo final ni convergido.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad, por lo que no debe asumirse un rendimiento equiparable al modelo base.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Qwen3.8-27B hereda los sesgos del modelo base, no descritos aqui.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada.
- Idiomas soportados: no disponibles, lo que impide garantizar calidad multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen puede tener condiciones adicionales que deben verificarse antes de su explotacion.
- Uso en produccion: desaconsejado sin una evaluacion propia, dado el caracter intermedio del checkpoint y la ausencia de metricas.
- Integridad: se publican checksums SHA256, pero el estado de optimizador y RNG no se incluye, lo que limita la reproducibilidad exacta del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zimplex/roboturn-pear-rl-lr3e6-b32-20261119
- Repositorio de artefactos de entrenamiento (GitHub): https://github.com/zhouqqhh/roboturn/tree/codex/pear-rl-training-artifacts-20261126
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
