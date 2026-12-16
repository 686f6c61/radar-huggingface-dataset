# Xylolabs/LFM2.5-1.2B-JP-QC

## Resumen

LFM2.5-1.2B-JP-QC es una version cuantizada del modelo LiquidAI/LFM2.5-1.2B-JP, publicada por Xylolabs como binarios de contexto QNN listos para ejecutarse en la NPU Hexagon de Qualcomm. Se trata de un decodificador hibrido de 16 capas que combina convoluciones cortas (short-conv) con atencion GQA, con 1.200 millones de parametros y orientacion principal al japones, aunque tambien declara soporte de ingles y coreano.

El modelo esta empaquetado en formato ONNX con el backend onnxruntime-qnn y cuantizacion W4A16 (pesos de 4 bits, activaciones de 16 bits) junto con KV cache en UINT8, con una longitud de contexto de 1024 tokens. El repositorio ocupa 1,5 GB e incluye scripts de ejecucion (`run_lfm_qc.py`) y binarios de 658 MB (AR=1) y 527 MB (AR=64).

Su relevancia radica en que permite desplegar un LLM conversacional en hardware de borde con NPU Qualcomm (por ejemplo, QCS6490 DragonWing, Hexagon HTP v68), reportando 440,92 tokens/s en prefill y 19,75 tokens/s en generacion con 130 MB de RSS, lo que lo hace adecuado para escenarios de IA en dispositivo con restricciones severas de memoria y consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 16 capas, short-conv + atencion GQA |
| Parametros totales | 1,2 B (1.200 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 con KV cache UINT8; binarios QNN AR=1 y AR=64 |
| Idiomas soportados | ja, en, ko |
| Licencia | LFM Open License v1.0 (lfm1.0, "other") |
| Formato de pesos | ONNX / binarios de contexto QNN (Hexagon) |
| Libreria | onnxruntime, onnxruntime-qnn |
| Hardware objetivo | NPU Qualcomm Hexagon (HTP v68, modo `burst`) |
| Tamano del repositorio | 1,5 GB |

## Arquitectura y entrenamiento

El modelo base, LiquidAI/LFM2.5-1.2B-JP, es un decodificador de 16 capas que combina capas de convolucion corta con atencion de tipo GQA (grouped-query attention). Esta variante QC no modifica la arquitectura: mantiene la del modelo base y aplica una cuantizacion W4A16 (pesos de 4 bits, activaciones de 16 bits) con KV cache en UINT8, compilada a binarios de contexto QNN para la NPU Hexagon de Qualcomm. El contexto se limita a 1024 tokens en esta compilacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO. La model card de esta variante no documenta detalles de entrenamiento ni innovaciones tecnicas adicionales mas alla de la cuantizacion y el empaquetado QNN. Si se indica que la cuantizacion se realizo con la herramienta tensix-bfp-gptq de Xylolabs (referenciada en los assets del repositorio) y que el modelo base corresponde al commit `58ef35ca21bb` de LiquidAI/LFM2.5-1.2B-JP.

## Capacidades

- Generacion de texto en japones, ingles y coreano.
- Razonamiento y conversacion multi-turno dentro de la ventana de 1024 tokens.
- Ejecucion en NPU Qualcomm Hexagon mediante onnxruntime-qnn, con binarios optimizados para AR=1 y AR=64 (autoregresivo y procesamiento por lotes).
- Prefill y generacion de tokens con metricas medidas en QCS6490 DragonWing.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.
- No se documentan capacidades de codigo o matematicas mas alla de las inherentes al modelo base.

## Casos de uso

- Asistentes conversacionales en dispositivo en japones: el modelo puede gestionar conversaciones multi-turno con contexto de 1024 tokens ejecutandose integramente en la NPU Hexagon de un SoC Qualcomm, sin depender de la nube, lo que reduce latencia y protege la privacidad.
- Traduccion japones-ingles-coreano en tiempo real en dispositivos de borde: los tres idiomas declarados permiten tareas de traduccion y localizacion en aplicaciones moviles o embebidas.
- Procesamiento de texto en camaras, lectores de codigos o terminales industriales basados en QCS6490: el bajo consumo de memoria (130 MB RSS) y el throughput de 19,75 tokens/s permiten generacion de texto en escenarios con restricciones termicas (56,2 °C medidos).
- Clasificacion y resumen de documentos cortos en japones en dispositivos de punto de venta o kioscos: el prefill de 440,92 tokens/s permite procesar entradas de hasta 1024 tokens con baja latencia.
- Generacion de respuestas en aplicaciones de mensajeria embebidas: la ventana de 1024 tokens es suficiente para respuestas cortas y contextualizadas en conversaciones de chat.
- Prototipado de pipelines de IA en dispositivo con ONNX Runtime: el script `run_lfm_qc.py` y los binarios AR=1/AR=64 facilitan la integracion en aplicaciones Qualcomm sin necesidad de recompilar el modelo.
- Evaluacion comparativa de cuantizacion W4A16 en NPU: util como referencia para medir el impacto de la cuantizacion en modelos de 1,2 B sobre hardware Hexagon.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 658 MB / 527 MB | 440,92 | 19,75 | 130 MB / 56,2 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card remite a un archivo BENCHMARKS.md para el desglose completo de precisiones y detalles, pero su contenido no esta incluido en la informacion proporcionada.

## Requisitos de hardware

- VRAM/RAM: 130 MB de RSS medidos en ejecucion con el binario AR=1; los binarios ocupan 658 MB (AR=1) y 527 MB (AR=64) en disco.
- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (medido en QCS6490 DragonWing). No se documenta soporte en GPU NVIDIA, AMD ni en CPU generica.
- No cabe en GPU consumer en el sentido habitual: esta compilado especificamente para el backend QNN de Hexagon, no para CUDA.
- Despliegue: onnxruntime + onnxruntime-qnn, con el script `run_lfm_qc.py` incluido en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 440,92 tokens/s en prefill (pp128) y 19,75 tokens/s en generacion (tg32) en QCS6490 DragonWing con modo `burst` y contexto de 1024 tokens.
- Temperatura medida: 56,2 °C durante la ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/LFM2.5-1.2B-JP-QC | 1,2 B | 1024 | ONNX / QNN | LFM 1.0 | NPU Qualcomm Hexagon |
| LiquidAI/LFM2.5-1.2B-JP (base) | 1,2 B | no disponible | safetensors (presumible) | LFM 1.0 | GPU/CPU genericos |
| Otros modelos de 1-2 B en ONNX (p. ej. Qwen2.5-1.5B-Instruct) | ~1,5 B | no disponible | ONNX | variable | CPU/GPU/NPU |

La comparativa con alternativas de la misma categoria no esta documentada en la informacion disponible. La unica comparacion directa posible es con el modelo base LiquidAI/LFM2.5-1.2B-JP, del que esta variante hereda arquitectura y licencia pero restringe el contexto a 1024 tokens y lo especializa para NPU Hexagon con cuantizacion W4A16.

## Limitaciones y advertencias

- Ventana de contexto muy limitada (1024 tokens), insuficiente para tareas que requieran documentos largos o conversaciones extensas.
- Cuantizacion agresiva (W4A16 con KV UINT8): puede degradar la calidad respecto al modelo base en tareas sensibles a precision numerica.
- Especifico de hardware: solo funciona en NPU Qualcomm Hexagon con onnxruntime-qnn; no es portable a GPU NVIDIA/AMD ni a CPU sin recompilacion.
- Enfoque principal en japones: aunque declara en y ko, el rendimiento en estos idiomas no esta cuantificado en la informacion disponible.
- Riesgo de alucinacion inherente a modelos de 1,2 B, sin datos de evaluacion de calidad publicados.
- Licencia LFM Open License v1.0: es necesario revisar los terminos de uso comercial y las restricciones del modelo base LiquidAI antes de desplegar en produccion.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, lo que limita su uso en flujos agenticos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-1.2B-JP-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-JP
- Commit del modelo base referenciado: https://huggingface.co/LiquidAI/LFM2.5-1.2B-JP/tree/58ef35ca21bb2d3ef6e320a938765a9727aefc5d
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: archivo LICENSE en el repositorio de Hugging Face
- Aviso legal: archivo NOTICE en el repositorio de Hugging Face
