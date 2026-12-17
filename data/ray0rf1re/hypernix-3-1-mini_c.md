# ray0rf1re/hyperNix-3.1-mini_c

## Resumen

hyperNix-3.1-mini_c es un modelo de lenguaje de pequeno tamano (SLM) de aproximadamente 49 millones de parametros, desarrollado por el usuario ray0rf1re sobre el modelo base Compactbot/hypernix-3.1-mini. Se trata de un ajuste fino orientado a conversacion (chat-tune) realizado con la libreria propietaria HyperNix sobre el dataset HuggingFaceTB/smol-smoltalk (440.871 ejemplos, con perdida calculada solo sobre las respuestas del asistente). El modelo esta disenado para generar respuestas cortas y sencillas en ingles, y su interes radica en ser un ejemplo de entrenamiento desde cero (from-scratch) de un SLM con arquitectura y formato de pesos propios.

La arquitectura es un transformer de 8 capas con dimension de modelo de 512, 8 cabezas de atencion y 2 cabezas KV (atencion agrupada), con una longitud maxima de secuencia de 512 tokens y un vocabulario de 32.000 tokens. El modelo se distribuye en formato safetensors bajo licencia Apache 2.0, lo que permite uso comercial, y esta pensado para experimentacion y despliegue ligero mas que para tareas de alta complejidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (8 capas, d_model 512, 8 cabezas, 2 cabezas KV, RoPE theta 100000) |
| Parametros totales | 48.706.048 (~49M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (lm_head atado, no almacenado) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only con 8 capas, dimension de modelo de 512, 8 cabezas de atencion y 2 cabezas KV (atencion agrupada por grupos de 4), con RoPE de theta 100000 y un vocabulario de 32.000 tokens. La longitud maxima de secuencia es de 512 tokens. El lm_head esta atado a la matriz de embeddings, por lo que no se almacena por separado en el archivo de pesos.

El entrenamiento consistio en un ajuste fino de chat sobre el modelo base Compactbot/hypernix-3.1-mini utilizando el dataset HuggingFaceTB/smol-smoltalk (440.871 ejemplos) con perdida calculada unicamente sobre los tokens del asistente. El mejor val_loss alcanzado fue 2.6645, frente a 6.9494 del modelo sin ajustar. El formato de prompt es `User: <texto>\nAssistant: <texto>`, con EOS para terminar el turno. La libreria de entrenamiento e inferencia es `hypernix`, una implementacion propia del autor (clase `BrewerModel` con `BrewerConfig`).

## Capacidades

- Generacion de texto conversacional en ingles con respuestas cortas y sencillas.
- Ajuste especifico para chat multi-turno mediante el formato `User:` / `Assistant:`.
- Razonamiento basico y respuesta a preguntas simples, limitado por el tamano del modelo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Prototipado de chatbots ligeros en ingles: el modelo puede gestionar conversaciones simples de ida y vuelta con un contexto de 512 tokens, adecuado para demos y pruebas de concepto en entornos con recursos muy limitados.
- Experimentacion educativa en entrenamiento de SLM: sirve como caso de estudio reproducible de un pipeline completo de preentrenamiento y chat-tune con libreria propia (hypernix), util para investigadores que quieran entender el flujo de trabajo.
- Generacion de respuestas cortas en aplicaciones embebidas: al ocupar menos de 0,2 GB en disco y ~49M de parametros, puede desplegarse en dispositivos con poca memoria para tareas de autocompletado o respuesta breve.
- Evaluacion de tecnicas de ajuste con perdida solo en el asistente: el modelo documenta val_loss antes y despues del ajuste (6.9494 frente a 2.6645), lo que lo convierte en una referencia para comparar estrategias de fine-tuning.
- Filtrado o clasificacion de texto sencilla en ingles: con prompts bien acotados y respuestas cortas, puede usarse para tareas de etiquetado binario o extraccion simple, siempre que no se requiera precision alta.
- Base para experimentos de destilacion o continuacion de entrenamiento: al ser un modelo pequeno con licencia Apache 2.0, puede servir como punto de partida para fine-tuning adicional en dominios concretos en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento documentado es el val_loss del ajuste de chat: 2.6645 tras el fine-tuning frente a 6.9494 del modelo base sin ajustar, sobre el dataset smol-smoltalk.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (fp32, ~195 MB de pesos) y alrededor de 100 MB en fp16/bf16; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) o incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: la model card solo documenta inferencia mediante la libreria `hypernix` (`BrewerModel` + `safetensors.torch.load_file`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hyperNix-3.1-mini_c | ~49M | 512 | Ingles | Apache 2.0 | Hugging Face (58 descargas) |
| SmolLM-135M | 135M | 2048 | Ingles | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 494M | 32.768 | Multiidioma | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B | 1.1B | 2048 | Ingles | Apache 2.0 | Hugging Face |

Los modelos comparables son de mayor tamano y con contexto mas amplio; hyperNix-3.1-mini_c destaca por su tamano minimo (~49M) y por usar una libreria y formato propios, lo que reduce su interoperabilidad con el ecosistema estandar. No se dispone de benchmarks comparativos publicados para este modelo.

## Limitaciones y advertencias

- Tamano muy reducido (~49M de parametros): el propio autor advierte que deben esperarse respuestas cortas y simples; no es adecuado para razonamiento complejo, matematicas avanzadas ni codigo.
- Contexto muy limitado (512 tokens): no soporta conversaciones largas ni documentos extensos.
- Solo ingles: no hay soporte multilingue documentado.
- Riesgo de alucinacion alto por la capacidad limitada del modelo; no debe usarse en aplicaciones donde la precision factual sea critica.
- Sesgos conocidos: no disponibles, pero al entrenarse sobre smol-smoltalk hereda los sesgos de ese dataset.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la libreria `hypernix` es propia del autor y su soporte y mantenimiento no estan garantizados.
- Interoperabilidad limitada: el modelo requiere la libreria `hypernix` para cargarse; no hay conversion documentada a GGUF ni soporte en frameworks estandar (vLLM, llama.cpp, Ollama).
- El lm_head esta atado y no se almacena en el archivo de pesos, lo que exige cargar con `strict=False` y reconstruir la cabeza desde la configuracion.
- Modelo con muy pocas descargas (58) y un solo like: no hay validacion comunitaria ni evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/ray0rf1re/hyperNix-3.1-mini_c
- Modelo base: https://huggingface.co/Compactbot/hypernix-3.1-mini
- Dataset smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset smol-smoltalk2: https://huggingface.co/datasets/HuggingFaceTB/smoltalk2
