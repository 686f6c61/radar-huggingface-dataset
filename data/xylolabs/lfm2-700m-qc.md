# Xylolabs/LFM2-700M-QC

## Resumen

LFM2-700M-QC es una version cuantizada del modelo base LiquidAI/LFM2-700M, preparada por Xylolabs para ejecutarse en las NPU Hexagon de Qualcomm mediante ONNX Runtime con el backend QNN. El paquete no contiene pesos en formato convencional, sino context binaries precompilados de QNN destinados a aceleracion en hardware Qualcomm, con cuantizacion W4A16 (pesos de 4 bits, activaciones de 16 bits) y cache KV en UINT8.

El modelo subyacente es un decoder hibrido de 16 capas que combina convoluciones cortas con atencion GQA, disenado por LiquidAI para inferencia eficiente en dispositivos con recursos limitados. Esta variante fija la longitud de contexto en 1024 tokens y esta orientada a despliegue en placa (edge), no a servidores GPU.

Su relevancia actual radica en que demuestra un flujo de cuantizacion y empaquetado reproducible para NPU Hexagon (HTP v68), con benchmarks medidos en un QCS6490 DragonWing que alcanzan 649,66 tokens/s en prefill y 27,28 tokens/s en generacion, con un consumo de memoria RSS de 126 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder hibrido (16 capas, short-conv + GQA) |
| Parametros totales | 700M (modelo base LFM2-700M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), KV cache UINT8 |
| Idiomas soportados | Ingles y multilingue |
| Licencia | LFM Open License v1.0 (lfm1.0, "other") |
| Formato de pesos | QNN context binaries (ONNX Runtime QNN), repo de 1.0 GB |

## Arquitectura y entrenamiento

El modelo base LFM2-700M emplea una arquitectura de decoder hibrida de 16 capas que alterna convoluciones cortas con capas de atencion con Grouped Query Attention (GQA). Esta combinacion reduce el coste computacional de la atencion clasica y mejora la eficiencia en contextos cortos, lo que encaja con el limite de 1024 tokens impuesto en esta variante cuantizada.

La informacion disponible no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La innovacion tecnica de esta ficha concreta es el pipeline de cuantizacion y empaquetado: los pesos se convierten a W4A16, la cache KV a UINT8 y se compilan context binaries especificos para el Hexagon Tensor Processor v68 en modo `burst`, lo que permite ejecutar el modelo enteramente en la NPU sin depender de la CPU para las operaciones principales.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas (etiqueta multilingue).
- Razonamiento basico y respuesta a preguntas de conocimiento general.
- Generacion de codigo y tareas de instruccion simples, heredadas del modelo base.
- Ejecucion en modo AR=1 (un token por paso) y AR=64 (procesamiento por bloques de 64 tokens), segun el binario seleccionado.
- Inferencia acelerada en NPU Hexagon mediante ONNX Runtime QNN.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistentes locales en dispositivos Qualcomm: el modelo cabe en 126 MB de RSS y se ejecuta en la NPU, lo que permite integrar un asistente de texto en moviles, tablets o placas embebidas con QCS6490 sin saturar CPU ni GPU.
- Clasificacion y enrutado de texto en edge: con 1024 tokens de contexto y 27 tokens/s de generacion, es viable etiquetar tickets, correos o mensajes cortos directamente en el dispositivo antes de enviarlos a la nube.
- Autocompletado y generacion de respuestas cortas en aplicaciones de mensajeria: la latencia de generacion (27,28 tokens/s) es suficiente para sugerencias de una o dos frases en tiempo interactivo.
- Procesamiento de documentos cortos en campo: resumenes de notas, formularios o registros de menos de 1024 tokens en escenarios sin conectividad.
- Prototipado de pipelines ONNX Runtime QNN: sirve como referencia para validar la cuantizacion W4A16 y la compilacion de context binaries antes de portar modelos mayores a Hexagon.
- Pruebas de rendimiento y temperatura en placa: el paquete incluye binarios AR=1 y AR=64 con mediciones de throughput y temperatura (57,5 C), util para caracterizar el comportamiento termico de la NPU en produccion.
- Filtrado y moderacion de contenido en local: inferencia de baja memoria para prefiltrar texto antes de un modelo mayor alojado en servidor.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 427 MB / 328 MB | 649,66 | 27,28 | 126 MB / 57,5 C |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon HTP v68 (Qualcomm QCS6490 DragonWing u otros SoC compatibles con QNN).
- Memoria: 126 MB de RSS en ejecucion; los binarios ocupan 427 MB (AR=1) y 328 MB (AR=64) en disco, dentro de un repo de 1,0 GB.
- No esta pensado para GPU convencionales (A100, H100, RTX 4090); el formato QNN context binary es especifico de Qualcomm.
- Despliegue: ONNX Runtime con `onnxruntime-qnn`, mas `numpy`, `tokenizers` y `huggingface-hub` para descarga y tokenizacion.
- Throughput medido: 649,66 tokens/s en prefill de 128 tokens y 27,28 tokens/s en generacion de 32 tokens.
- Temperatura observada en placa: 57,5 C en modo burst.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2-700M-QC (esta ficha) | 700M | 1024 | QNN context binary (W4A16) | LFM Open License v1.0 | Hugging Face, repo de 1,0 GB |
| LiquidAI/LFM2-700M | 700M | no disponible en esta ficha | safetensors (modelo base) | LFM Open License v1.0 | Hugging Face |
| Otros modelos 700M-1B para edge (p. ej. variantes Qwen o Llama de ~0,5-1B) | ~500M-1B | variable | GGUF, ONNX, safetensors | variable | Hugging Face |

La comparativa con modelos de ~700M de otras familias no se puede completar con datos verificados en la informacion disponible; la diferencia principal de esta variante es el empaquetado especifico para NPU Hexagon, que no ofrecen los modelos base en safetensors.

## Limitaciones y advertencias

- Contexto fijo de 1024 tokens: insuficiente para tareas que requieran documentos largos o conversaciones multi-turno extensas.
- La cuantizacion W4A16 y la cache KV en UINT8 introducen perdida de precision respecto al modelo base; no se documenta la degradacion exacta en tareas de calidad.
- Solo se distribuyen binarios QNN para Hexagon HTP v68; no es portable a GPU ni CPU sin reconvertir el modelo.
- El modelo base es de 700M parametros, con capacidad limitada de razonamiento complejo y riesgo de alucinacion en conocimiento factual.
- La licencia LFM Open License v1.0 es "other" con terminos propios; es necesario revisar el archivo LICENSE y NOTICE antes de uso comercial.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- No se documentan capacidades de tool calling, agentes ni multimodalidad; no asumir su disponibilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM2-700M-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM2-700M
- Repositorio del pipeline de cuantizacion (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio de Hugging Face
- Licencia: LICENSE y NOTICE dentro del repositorio de Hugging Face
