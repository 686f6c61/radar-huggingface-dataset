# Xylolabs/LFM3-1.7B-QC

## Resumen

LFM3-1.7B-QC es una version cuantizada del modelo LiquidAI/LFM3-1.7B (1.700 millones de parametros) preparada por Xylolabs para ejecutarse en la NPU Hexagon de Qualcomm mediante ONNX Runtime y el backend QNN. No es un modelo nuevo: es un paquete de binarios de contexto QNN con pesos cuantizados en W4A16 (activaciones de 16 bits y pesos de 4 bits), cabezal LM y puertas de atencion en 8 bits, y cache KV en UINT8 con longitud de contexto de 1024 tokens.

Su relevancia practica es que permite desplegar un modelo de 1,7B en hardware Qualcomm de gama baja (medido sobre un QCS6490 DragonWing, HTP v68) con un consumo de memoria de unos 244 MB de RSS y un binario de entre 747,6 MB y 1.005,6 MB segun se use AR=1 o AR=64. El modelo base es multilingue (ingles, coreano, chino y japones) y se distribuye bajo la licencia LFM Open License v1.0.

El repo ocupa 2,3 GB y la libreria declarada es `onnxruntime`. No esta pensado para GPU de servidor ni para despliegue en la nube, sino para inferencia local en dispositivos con NPU Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-1.7B; esta distribucion son binarios QNN/ONNX) |
| Parametros totales | 1.700 millones (1,7B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (ctx_len configurado en los binarios QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits); puertas de atencion, LM head y cache KV en 8 bits (UINT8) |
| Idiomas soportados | ingles (en), coreano (ko), chino (zh), japones (ja) |
| Licencia | LFM Open License v1.0 (campo `license: other`, `license_name: lfm1.0`) |
| Formato de pesos | binarios de contexto QNN para ONNX Runtime (`onnxruntime-qnn`), con script de ejecucion en Python |

## Arquitectura y entrenamiento

Esta ficha corresponde a una distribucion cuantizada, no a un entrenamiento nuevo. El modelo base es LiquidAI/LFM3-1.7B, del que no se detallan en la informacion disponible la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de esta version es el pipeline de cuantizacion de Xylolabs: pesos en W4A16 (4 bits con activaciones de 16 bits) y, de forma adicional, puertas de atencion, LM head y cache KV en 8 bits. Los binarios se compilan como contexto QNN para la NPU Hexagon (HTP v68) y se ejecutan con `onnxruntime-qnn`. Se ofrecen dos variantes de binario segun el parametro AR (1 o 64), con tamanos de 1.005,6 MB y 747,6 MB respectivamente. El contexto maximo configurado en los binarios es de 1024 tokens.

## Capacidades

- Generacion de texto en ingles, coreano, chino y japones.
- Razonamiento y respuesta a preguntas de proposito general, limitado por el tamano de 1,7B.
- Ejecucion local en NPU Qualcomm Hexagon mediante ONNX Runtime con backend QNN.
- Inferencia con cache KV cuantizada en UINT8 y contexto de 1024 tokens.
- Script de linea de comandos incluido (`run_lfm3_qc.py`) para probar prompts directamente.
- Soporte de tool calling, function calling, modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes locales en dispositivos Qualcomm: el modelo corre en la NPU Hexagon de un QCS6490 con unos 244 MB de RSS, lo que permite integrar un asistente de texto en equipos de borde o embebidos sin GPU dedicada.
- Clasificacion y extraccion de informacion en el dispositivo: con 1024 tokens de contexto se pueden procesar documentos cortos, formularios o mensajes para extraer campos estructurados sin enviar datos a la nube.
- Traduccion y atencion multilingue en ingles, coreano, chino y japones: util en dispositivos comercializados en mercados asiaticos donde se necesita generar respuestas en el idioma del usuario.
- Prototipado de aplicaciones de IA en el borde: el script `run_lfm3_qc.py` y la guia del Model Zoo permiten validar rapidamente el rendimiento (227,44 tokens/s en prefill pp128 y 10,51 tokens/s en generacion tg32 sobre QCS6490) antes de integrar el modelo en una aplicacion mayor.
- Generacion de texto en kioscos o terminales industriales: el bajo consumo de memoria (244 MB) y la temperatura medida (59,0 °C) facilitan su despliegue en equipos sin refrigeracion activa.
- Benchmarking de NPUs Qualcomm: el repo `XylolabsInc/npu-benchmarks` y los datos de `BENCHMARKS.md` permiten comparar el rendimiento de distintas configuraciones de precision (W4A16 + UINT8 KV + W8 head) en hardware Hexagon.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV + W8 head | 1.005,6 MB / 747,6 MB | 227,44 | 10,51 | 244 MB / 59,0 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos son de rendimiento y consumo en el hardware indicado.

## Requisitos de hardware

- VRAM/RAM estimada: 244 MB de RSS en el QCS6490 medido; el binario ocupa entre 747,6 MB (AR=64) y 1.005,6 MB (AR=1) en disco.
- GPU recomendadas: no aplica; esta distribucion esta compilada para NPU Qualcomm Hexagon (HTP v68, QCS6490 DragonWing). No se indica compatibilidad con GPU NVIDIA, AMD ni Apple.
- Cabe en consumer GPU: no disponible; el formato QNN esta orientado a NPU Qualcomm, no a GPU de consumo.
- Opciones de despliegue: ONNX Runtime con backend QNN (`onnxruntime-qnn`), script `run_lfm3_qc.py`, guia del Model Zoo de Xylolabs. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 227,44 tokens/s en pp128 y 10,51 tokens/s en tg32 sobre QCS6490 DragonWing en modo `burst` con `ctx_len=1024`.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia del modelo base, esta distribucion es una cuantizacion W4A16 de LiquidAI/LFM3-1.7B con contexto limitado a 1024 tokens y orientada a NPU Qualcomm; no se dispone de datos de otros modelos comparables en la misma categoria (1,7B en NPU Hexagon) dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens: insuficiente para tareas que requieran ventanas largas, como resumen de documentos extensos o conversaciones multi-turno largas.
- Solo cuatro idiomas: ingles, coreano, chino y japones; no se declara soporte de castellano.
- Cuantizacion agresiva (W4A16 con KV en UINT8): puede degradar la calidad respecto al modelo base en tareas de razonamiento o generacion precisa; no se han publicado evaluaciones de calidad que lo cuantifiquen.
- Riesgo de alucinacion: inherente a un modelo de 1,7B; no se han publicado datos de evaluacion de fidelidad.
- Licencia LFM Open License v1.0: es una licencia `other` con condiciones propias; hay que revisar `LICENSE` y `NOTICE` antes de uso comercial.
- Dependencia de hardware Qualcomm Hexagon (HTP v68): no es portable a GPU ni a CPU sin recompilar; el despliegue esta atado a la NPU y al backend `onnxruntime-qnn`.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Qualcomm Incorporated; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm.
- Repo con 161 descargas y 0 likes: adopcion muy baja, lo que reduce la probabilidad de soporte comunitario y de correcciones.
- No se dispone de informacion sobre tool calling, function calling, agentes ni modo thinking en esta distribucion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM3-1.7B-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/lfm3-1.7b-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio del pipeline de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
