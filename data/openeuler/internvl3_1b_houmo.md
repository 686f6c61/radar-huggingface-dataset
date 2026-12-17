# openEuler/internvl3_1b_houmo

## Resumen

InternVL3-1B HMM (IB-Robot) es un paquete de despliegue del modelo multimodal InternVL3-1B-Instruct de OpenGVLab, empaquetado por el proyecto openEuler para su ejecución en tarjetas de cómputo Houmo LQ50 / M50 (SoC xh2). No se trata de un modelo entrenado desde cero, sino de una conversión del modelo base a tres módulos compilados en formato HMM (vision, prefill y decode) que se integran en el runtime de inferencia IB-Robot mediante un manifiesto de despliegue con esquema v3.

El modelo resuelve el problema de llevar un modelo de visión-lenguaje de 1.000 millones de parámetros a hardware de borde especializado con aceleración nativa TCIM, evitando la dependencia de GPUs de propósito general. Es relevante ahora porque el ecosistema de IA en el borde está fragmentándose hacia aceleradores dedicados, y este paquete muestra el patrón de empaquetado (manifiesto, contratos de tensor, digests de procedencia) que ese tipo de despliegue requiere.

El repositorio ocupa 1,8 GB e incluye el encoder de visión, los módulos de lenguaje, la tabla de embeddings en FP16, el tokenizador Qwen y scripts de host para preprocesado de cámara y chat en vivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (InternVL3), empaquetado como módulos HMM: vision, prefill y decode |
| Parametros totales | 1B (según el modelo base InternVL3-1B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Prefill de 1280 tokens; KV cache de 1344 a 1345 en decode |
| Tipos de cuantizacion | Módulos HMM compilados con E/S en FP16; tabla de embeddings en FP16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (código y empaquetado; modelo base Apache-2.0) |
| Formato de pesos | HMM compilado (TCIM) para SoC xh2; embeddings en `.npy` FP16 |

## Arquitectura y entrenamiento

El modelo subyacente es InternVL3-1B-Instruct, un transformer multimodal que combina un encoder de visión con un modelo de lenguaje de 1.000 millones de parámetros. En este paquete, el encoder de visión se ha compilado como `vision.hmm` con batch fijo de 4 y resolución de entrada de 448×448 en formato NCHW RGB (contrato de preprocesado `internvl3-b4-rgb448-imagenet-v1`). El componente de lenguaje se divide en `prefill.hmm`, que procesa hasta 1280 tokens de entrada, y `decode.hmm`, que gestiona la generación autoregresiva con una caché KV que crece de 1344 a 1345 posiciones.

La ejecución es iterativa con orquestación a nivel de sesión según la secuencia `vision -> prefill -> decode`, con granularidad de cancelación por checkpoint. Los artefactos se compilaron para Houmo xh2 y se validaron con el runtime TCIM v2.5.0; los digests SHA-256 de cada módulo quedan registrados en `inference_manifest.json`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto multimodal a partir de imagen y texto (`image-text-to-text`).
- Comprensión de imágenes con resolución de 448×448 en lotes de 4.
- Conversación multi-turno mediante orquestación de prefill y decode con caché KV.
- Observación de cámara en vivo: el paquete incluye `assets/live/live_chat.py` para preprocesado de capturas y chat.
- Tokenización y detokenización con el tokenizador Qwen (`vocab.json`, `merges.txt`, `qwen_tok.py`, `qwen_detok.py`).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito, audio o vídeo: no disponible.

## Casos de uso

- Robótica de borde con percepción visual: el paquete está orientado a IB-Robot y a tarjetas Houmo LQ50 / M50, de modo que un robot puede ejecutar un VLM de 1B localmente para interpretar escenas de cámara sin depender de la nube.
- Inspección visual en línea de producción: con entrada fija de 448×448 y batch 4, el modelo puede clasificar o describir lotes de cuatro imágenes por ciclo en un dispositivo embebido.
- Asistente de operador en planta: el script de chat en vivo permite mantener conversaciones sobre la imagen capturada por una cámara conectada, útil para diagnóstico guiado en campo.
- Despliegue en hardware sin GPU: al compilarse a HMM para el SoC xh2, permite integrar un VLM en equipos con acelerador dedicado y presupuesto energético reducido.
- Prototipado de pipelines multimodales con contrato explícito: el manifiesto v3 y los contratos de tensor (`internvl.pixel_values`, `internvl.input_ids`, `internvl.tokens`) facilitan la integración determinista en sistemas de inferencia propios.
- Evaluación de conversión de modelos: los digests de procedencia en `assets/houmo_provenance.json` permiten auditar la trazabilidad entre el modelo base y los artefactos compilados, útil en entornos regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: tarjeta de cómputo Houmo LQ50 / M50 con SoC xh2; no se contempla ejecución en GPU convencional en este paquete.
- VRAM estimada: no disponible (el despliegue es sobre acelerador Houmo con runtime TCIM nativo, no sobre GPU).
- GPU recomendadas: no aplica; el backend es `hmm` sobre `soc: xh2`.
- Ejecución en GPU de consumo: no soportada por este paquete; para ello habría que usar el modelo base `OpenGVLab/InternVL3-1B-Instruct` en su formato original.
- Opciones de despliegue: runtime IB-Robot con `tcim-native-2.5.0`, cargando el manifiesto mediante `load_inference_manifest("models/internvl3_1b_houmo", "houmo_xh2")`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openEuler/internvl3_1b_houmo | 1B | Prefill 1280 tokens; KV 1344-1345 | HMM (TCIM) para xh2 | Apache-2.0 | Hugging Face, 0 descargas |
| OpenGVLab/InternVL3-1B-Instruct | 1B | No disponible en esta ficha | Pesos originales del modelo base | Apache-2.0 | Hugging Face (modelo base) |
| Otros VLM de 1B-2B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con alternativas de borde queda limitada porque este paquete solo es ejecutable en hardware Houmo xh2; frente al modelo base, la diferencia es el formato compilado y el contrato de despliegue, no la arquitectura ni los parámetros.

## Limitaciones y advertencias

- El paquete está acoplado al SoC xh2 y al runtime TCIM v2.5.0; no es portable a GPU ni a otros aceleradores sin reconversión.
- El encoder de visión tiene batch fijo de 4 y resolución fija de 448×448, lo que restringe el preprocesado a ese contrato exacto.
- La ventana de prefill es de 1280 tokens y la caché KV de 1344-1345 posiciones, por lo que contextos largos no están soportados en esta configuración.
- No se especifican idiomas soportados ni datos de sesgo o alucinación; al tratarse de un modelo de 1B, cabe esperar mayor tasa de error que en modelos de mayor tamaño.
- Licencia Apache-2.0 en código, empaquetado y modelo base, permisiva para uso comercial, pero sujeta a las condiciones de uso del runtime y del hardware Houmo.
- El repositorio registra 0 descargas y 0 likes, y no hay benchmarks publicados para esta conversión; conviene validar el rendimiento en el hardware objetivo antes de llevarlo a producción.
- El modelo base es un instruct fine-tune; no se documenta si se aplicaron técnicas de alineación adicionales durante la conversión.

## Enlaces

- Hugging Face: https://huggingface.co/openEuler/internvl3_1b_houmo
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3-1B-Instruct
- Proyecto IB-Robot: https://atomgit.com/openeuler/IB_Robot
