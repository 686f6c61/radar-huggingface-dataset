# Xylolabs/SmolLM2-360M-Instruct-QC

## Resumen

SmolLM2-360M-Instruct-QC es una version cuantizada y empaquetada como binarios de contexto QNN del modelo SmolLM2-360M-Instruct de HuggingFaceTB, preparada por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm mediante ONNX Runtime con el execution provider QNN. No se trata de un modelo nuevo: es un artefacto de despliegue que traduce un decoder compacto de 360 millones de parametros a un formato optimizado para aceleracion en el borde (edge).

El modelo base es un decoder transformer de 32 capas con atencion de consulta agrupada (GQA) y 360 millones de parametros, disenado por Hugging Face para entornos con recursos muy limitados. Esta variante aplica cuantizacion W8A16 (pesos en 8 bits, activaciones en 16 bits) con cache KV en UINT8 y una longitud de contexto fijada en 1024 tokens, lo que reduce el peso del binario a 367 MB (o 322 MB en modo AR=64) frente a los aproximadamente 720 MB en precision original.

Su relevancia es practica: permite ejecutar un modelo de lenguaje instructivo en hardware movil o embebido con NPU Qualcomm (por ejemplo, QCS6490 DragonWing con Hexagon HTP v68), alcanzando 368 tokens/s en prefill y 23,92 tokens/s en generacion con un consumo de memoria RSS de 126 MB. Esta orientado a desarrolladores que despliegan LLM en dispositivos sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 32 capas con GQA (heredada de SmolLM2-360M-Instruct) |
| Parametros totales | 360 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en esta cuantizacion) |
| Tipos de cuantizacion | W8A16 con cache KV UINT8 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime (onnxruntime-qnn) |

## Arquitectura y entrenamiento

La arquitectura corresponde integramente a SmolLM2-360M-Instruct: un transformer decoder de 32 capas con atencion de consulta agrupada (GQA), disenado para reducir el coste de la cache KV frente a la atencion multi-cabeza clasica. El modelo base fue entrenado por Hugging Face sobre un corpus de datos en ingles (la model card del modelo base detalla la composicion, aunque esta ficha no dispone de esos datos concretos) con un proceso de ajuste por instrucciones posterior al preentrenamiento.

La innovacion de esta variante no reside en el entrenamiento, sino en el empaquetado: Xylolabs compila el modelo a grafos QNN ejecutables en la NPU Hexagon, con cuantizacion W8A16 y cache KV en UINT8. El resultado son binarios de contexto que ONNX Runtime carga directamente sobre el HTP (Hexagon Tensor Processor). El repositorio ocupa 0,8 GB e incluye scripts de ejecucion (`run_qnn_llm.py`) y documentacion de benchmarks (`BENCHMARKS.md`). No se documenta en la informacion disponible ningun proceso de entrenamiento adicional, destilacion ni ajuste especifico para esta cuantizacion.

## Capacidades

- Generacion de texto en ingles con modo instruct (sigue instrucciones conversacionales basicas).
- Razonamiento sencillo y respuesta a preguntas de conocimiento general, limitado por el tamano de 360M.
- Generacion de codigo basica y tareas de formato de texto.
- Ejecucion en NPU Qualcomm Hexagon mediante ONNX Runtime con el execution provider QNN.
- Soporte de inferencia en dos regimenes: autoregresivo puro (AR=1) y con procesamiento por lotes de 64 tokens (AR=64), segun los binarios incluidos.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- Capacidad multilingue limitada al ingles segun la etiqueta de idioma del repositorio.

## Casos de uso

- Asistentes de voz o texto en dispositivos moviles con chip Qualcomm: el modelo cabe en 126 MB de RSS y corre sobre la NPU Hexagon, lo que permite integrar un chatbot instructivo en un telefono o wearable sin depender de la nube.
- Clasificacion y enrutamiento de intenciones en el borde: con 23,92 tokens/s en generacion, se pueden procesar peticiones cortas de usuario (por ejemplo, decidir entre varias acciones) en menos de un segundo en un QCS6490.
- Autocompletado y sugerencias de texto en aplicaciones de productividad offline: la ventana de 1024 tokens es suficiente para completar frases o parrafos cortos en editores locales.
- Prototipado de pipelines de IA en el borde para investigacion: permite validar el flujo ONNX Runtime + QNN y medir latencias reales antes de invertir en modelos mayores.
- Filtrado y moderacion basica de contenido en dispositivos: generar etiquetas o resumenes cortos de texto de entrada sin enviar datos a servidores externos.
- Educacion y demos de LLM en hardware embebido: el binario de 367 MB y el script `run_qnn_llm.py` facilitan demostraciones reproducibles de inferencia local en placas DragonWing.
- Generacion de respuestas FAQ predefinidas en kioscos o terminales industriales: el modelo puede reformular respuestas a partir de plantillas con contexto corto.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 + UINT8 KV | 367 MB / 322 MB | 368,07 | 23,92 | 126 MB / 47,3 °C |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta variante cuantizada ni para el modelo base en esta ficha.

## Requisitos de hardware

- VRAM/RAM: 126 MB de RSS en ejecucion segun la medicion del autor; el binario en disco ocupa 367 MB (AR=1) o 322 MB (AR=64), y el repositorio completo 0,8 GB.
- GPU/NPU recomendadas: NPU Qualcomm Hexagon HTP v68 (QCS6490 DragonWing) es el hardware de referencia medido. No se documenta compatibilidad con GPU NVIDIA, AMD ni Apple Silicon en la informacion disponible.
- Cabe en hardware consumer: si, en placas y dispositivos con NPU Qualcomm compatibles con QNN; no hay datos de ejecucion en GPU consumer.
- Opciones de despliegue: ONNX Runtime con `onnxruntime-qnn` (dependencias: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers`, `huggingface-hub`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 368,07 tokens/s en prefill de 128 tokens (`pp128`) y 23,92 tokens/s en generacion de 32 tokens (`tg32`) en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| SmolLM2-360M-Instruct-QC (este) | 360M | 1024 | Binarios QNN para NPU Hexagon | Apache-2.0 | W8A16, UINT8 KV, optimizado para Qualcomm |
| SmolLM2-360M-Instruct (base) | 360M | 8192 (segun model card del base; no verificado en esta ficha) | Safetensors / transformers | Apache-2.0 | Precision original, requiere GPU o CPU |
| SmolLM2-135M-Instruct | 135M | no disponible | Safetensors / transformers | Apache-2.0 | Menor tamano, menor calidad; no cuantizado para QNN |
| Qwen2.5-0.5B-Instruct | 500M | no disponible | Safetensors / transformers | Apache-2.0 | Mayor tamano y multilingue; sin binarios QNN documentados |

La comparativa se limita a lo que la informacion disponible permite afirmar; no se dispone de datos de rendimiento de los modelos alternativos en el mismo hardware.

## Limitaciones y advertencias

- Modelo de 360M parametros: capacidad de razonamiento, conocimiento factual y coherencia limitadas; propenso a alucinaciones en preguntas abiertas.
- Solo ingles: no se garantiza un rendimiento aceptable en castellano ni en otros idiomas.
- Contexto fijado en 1024 tokens en esta cuantizacion, muy inferior al contexto del modelo base; no apto para documentos largos ni conversaciones extensas.
- La cuantizacion W8A16 y la cache KV en UINT8 pueden degradar la calidad respecto al modelo en precision original; no se documenta una evaluacion de la perdida de calidad.
- Dependencia de hardware Qualcomm Hexagon y del execution provider QNN: no es portable a GPU o CPU sin reconvertir el modelo.
- Licencia Apache-2.0 heredada del modelo base; se permite uso comercial, pero debe conservarse el aviso de licencia y el archivo NOTICE.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema y soporte muy limitados.
- No se documenta soporte de tool calling ni de agentes, lo que restringe su uso en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/SmolLM2-360M-Instruct-QC
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Revision del modelo base citada en la model card: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct/tree/a10cc1512eabd3dde888204e902eca88bddb4951
- Repositorio de assets y herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio de Hugging Face (no se proporciona URL directa en la informacion disponible)
- Aviso de licencia: NOTICE dentro del repositorio de Hugging Face (no se proporciona URL directa en la informacion disponible)
