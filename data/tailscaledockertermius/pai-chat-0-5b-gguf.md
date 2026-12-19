# TailscaleDockerTermius/pai-chat-0.5b-GGUF

## Resumen

Pai Chat 0.5B (GGUF) es un modelo de chat en ingles de 0,5 mil millones de parametros obtenido al afinar con un adaptador LoRA (r=16, todas las capas lineales) el modelo base Qwen/Qwen2.5-0.5B-Instruct. El autor, TailscaleDockerTermius, lo entreno durante una epoca sobre 10.000 conversaciones de chat en ingles del dataset HuggingFaceTB/smoltalk, fusiono el adaptador y convirtio el resultado a GGUF con cuantizacion Q4_K_M mediante llama.cpp.

Su relevancia practica es la de un modelo conversacional muy ligero: el archivo cuantizado ocupa aproximadamente 400 MB y esta pensado para ejecutarse en un telefono con llama.cpp o PocketPal. Es un modelo de 0,5B, por lo que resulta adecuado para preguntas sencillas y chat corto, con un conocimiento factual limitado.

El repositorio solo publica la variante Q4_K_M en GGUF, con licencia Apache 2.0 heredada del modelo base, y mantiene el formato de prompt ChatML de Qwen2.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen/Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de 494 millones de parametros. Sobre ese modelo se aplico un adaptador LoRA con rango 16 en todas las capas lineales, entrenado durante una epoca sobre 10.000 conversaciones de chat en ingles extraidas de HuggingFaceTB/smoltalk. Posteriormente se fusiono el adaptador en los pesos base y se convirtio el modelo a GGUF con cuantizacion Q4_K_M usando llama.cpp.

No se han publicado en la informacion disponible detalles sobre el numero total de tokens de entrenamiento, la composicion exacta del subconjunto de smoltalk utilizado, ni sobre tecnicas adicionales como RLHF, DPO o decodificacion especulativa. El prompt esperado es el formato ChatML de Qwen2.5 (`<|im_start|>role ... <|im_end|>`).

## Capacidades

- Generacion de texto conversacional en ingles, orientada a preguntas sencillas y chat corto.
- Razonamiento y conocimiento factual limitados, propios de un modelo de 0,5B.
- Soporte de conversacion multi-turno mediante el formato de prompt ChatML.
- Ejecucion local en dispositivos con recursos muy limitados, incluidos telefonos, mediante llama.cpp.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional en el telefono: el archivo Q4_K_M ocupa unos 400 MB y puede ejecutarse con PocketPal o llama.cpp en movil para responder preguntas simples sin conexion.
- Chat de proposito general en ingles embebido en aplicaciones de escritorio: integrar el GGUF en una app ligera para respuestas cortas y conversacion basica.
- Prototipado de interfaces conversacionales: permite probar flujos de chat multi-turno con el formato ChatML sin necesidad de GPUs dedicadas.
- Educacion y demostraciones: util para mostrar el funcionamiento de un modelo afinado con LoRA y convertido a GGUF en entornos con recursos minimos.
- Pruebas de pipelines de llama.cpp: sirve como modelo de referencia de bajo coste para validar integraciones, prompts y cuantizaciones.
- Generacion de respuestas breves en entornos sin red: al caber en dispositivos de gama baja, es adecuado para tareas de chat simple en escenarios offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 400 MB en cuantizacion Q4_K_M (tamano del archivo GGUF).
- GPU recomendadas: no se especifican; el modelo esta pensado para CPU y dispositivos moviles mediante llama.cpp.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual, aunque su objetivo principal es la ejecucion en CPU y movil.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), PocketPal y otras aplicaciones basadas en llama.cpp. No se documenta soporte para vLLM ni TGI en formato GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Pai Chat 0.5B (GGUF) | 494 M | no disponible | en | Apache 2.0 | GGUF (Q4_K_M) |
| Qwen2.5-0.5B-Instruct (base) | 494 M | no disponible | multilingue | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-1.5B-Instruct | 1.500 M | no disponible | multilingue | Apache 2.0 | safetensors, GGUF |

Pai Chat 0.5B es un ajuste especifico en ingles del modelo base Qwen2.5-0.5B-Instruct, con el mismo numero de parametros y licencia, pero con una unica cuantizacion publicada y sin datos de benchmarks. Frente a Qwen2.5-1.5B-Instruct, ofrece menor capacidad pero un tamano menor, adecuado para movil.

## Limitaciones y advertencias

- Modelo de 0,5B: conocimiento factual limitado y mayor riesgo de alucinacion en preguntas detalladas.
- Entrenado solo en ingles; no se garantiza un buen comportamiento en castellano u otros idiomas.
- Solo se publica la cuantizacion Q4_K_M, lo que limita la precision maxima disponible.
- No se documenta la longitud de contexto soportada.
- No se documentan capacidades de tool calling ni de agentes.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion correspondientes.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria ni benchmarks publicados.

## Enlaces

- Hugging Face: https://huggingface.co/TailscaleDockerTermius/pai-chat-0.5b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
