# Xylolabs/LFM2.5-VL-1.6B-QC

## Resumen

LFM2.5-VL-1.6B-QC es una cuantizacion de LFM2.5-VL-1.6B, un modelo multimodal de tipo image-text-to-text de 1.600 millones de parametros desarrollado originalmente por LiquidAI. La version QC, publicada por Xylolabs, empaqueta el modelo como binarios de contexto QNN (Qualcomm Neural Network) para ejecutarse en la NPU Hexagon de Qualcomm, con un codificador de vision cuantizado en W8A16 a resolucion 384x384 y un decodificador de texto en W4A16 con cache KV en UINT8 y longitud de contexto de 1024 tokens.

El modelo resuelve la inferencia multimodal (imagen + texto) en hardware de borde con aceleracion NPU, un escenario donde las alternativas basadas en GPU no son viables por consumo y coste. Su relevancia actual radica en que demuestra la viabilidad de ejecutar modelos de vision-lenguaje de 1.6B en plataformas Snapdragon/Hexagon con latencias de decenas de milisegundos por token, habilitando aplicaciones de vision artificial en dispositivos moviles, IoT industrial y sistemas embebidos.

El repositorio ocupa 2,1 GB e incluye scripts de ejecucion (`run_lfm2_vl_qc.py`) basados en `onnxruntime-qnn`. La licencia es la LFM Open License v1.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo multimodal image-text-to-text; codificador de vision + decodificador de texto) |
| Parametros totales | 1.6B (segun el nombre del modelo) |
| Parametros activos | No aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | 1024 tokens (configuracion de los binarios QNN) |
| Tipos de cuantizacion | Vision: W8A16; texto: W4A16 con cache KV UINT8 |
| Idiomas soportados | Ingles, coreano, multilingue |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | Binarios de contexto QNN (QNN context binaries) para ONNX Runtime QNN; repo de 2,1 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base LFM2.5-VL-1.6B (tipo de transformer, atencion, composicion de capas). Lo que si se especifica es la estructura de la version cuantizada: un codificador de vision a 384x384 en precision W8A16 (pesos de 8 bits, activaciones de 16 bits) con un binario de 596,6 MB, y un decodificador de texto en W4A16 con cache KV en UINT8 y un binario de 658,2 MB en modo autoregresivo (`AR=1`).

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion se realizo presumiblemente mediante GPTQ (el repositorio de Xylolabs se llama `tensix-bfp-gptq`), aunque la model card no lo confirma explicitamente. La innovacion tecnica destacable es el empaquetado en binarios de contexto QNN optimizados para la NPU Hexagon HTP v68, lo que permite ejecutar el modelo completo sin GPU.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y dialogos sobre contenido visual.
- Procesamiento multimodal con resolucion de entrada de 384x384 en el codificador de vision.
- Soporte multilingue limitado a ingles, coreano y categorias multilingues declaradas por el autor.
- Ejecucion en NPU Hexagon de Qualcomm mediante `onnxruntime-qnn` y el backend QNN.
- Inferencia autoregresiva con cache KV cuantizada en UINT8 para reducir huella de memoria.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, audio ni generacion de codigo en la informacion disponible.

## Casos de uso

- Asistente visual en dispositivos moviles: el modelo puede describir imagenes capturadas por la camara y responder preguntas sobre ellas ejecutandose en la NPU Hexagon, sin depender de la nube ni de GPU.
- Inspeccion industrial en el borde: con 761,9 ms de latencia en el codificador de vision y 20,70 tokens/s en decodificacion sobre un QCS6490, es adecuado para clasificar y describir imagenes de linea de produccion en tiempo casi real.
- Accesibilidad para personas con discapacidad visual: generacion de descripciones de escenas en ingles o coreano desde un dispositivo portatil con Snapdragon.
- Automatizacion de inventario y logistica: lectura y descripcion de etiquetas o productos a partir de fotos en terminales de mano con NPU Qualcomm.
- Documentacion asistida de campo: tecnicos que fotografian equipos y reciben una descripcion o resumen textual generado localmente, con contexto de 1024 tokens suficiente para prompts cortos.
- Prototipado de aplicaciones VLM en embebidos: validacion de pipelines image-text-to-text en placas DragonWing/QCS6490 antes de portar a produccion, usando los scripts incluidos en el repositorio.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a la ejecucion en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, vision 384x384 y texto con `ctx_len=1024`):

| Componente | Hardware | Precision | Binario | Velocidad / Latencia | RSS / Temperatura |
|---|---|---|---|---|---|
| Vision tower | QCS6490 DragonWing | W8A16 | 596,6 MB | 761,9 ms | 121 MB / 47,7 °C |
| Text decoder | QCS6490 DragonWing | W4A16 + KV UINT8 | 658,2 MB (`AR=1`) | `pp128` 121,32 / `tg32` 20,70 tokens/s | 121 MB / 47,7 °C |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para ejecutarse en NPU Hexagon, no en GPU. El consumo de memoria residente medido es de 121 MB durante la inferencia.
- GPU recomendadas: no aplica para esta version cuantizada; requiere NPU Qualcomm Hexagon (probado en HTP v68 / QCS6490 DragonWing).
- Compatibilidad con GPU de consumo: los binarios QNN no estan pensados para RTX 4090 ni GPUs convencionales; para ello habria que usar el modelo base en otro formato.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn` con backend QNN; script de ejemplo `run_lfm2_vl_qc.py`; descarga via `hf download`.
- Latencia y throughput medidos: 761,9 ms por imagen en el codificador de vision; 121,32 tokens/s en prefill (`pp128`) y 20,70 tokens/s en generacion (`tg32`) en el decodificador de texto.
- Almacenamiento: repositorio de 2,1 GB; binarios individuales de 596,6 MB (vision) y 658,2 MB (texto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-VL-1.6B-QC (este) | 1,6B | 1024 | QNN / NPU Hexagon | LFM 1.0 | Hugging Face (Xylolabs) |
| LiquidAI/LFM2.5-VL-1.6B | 1,6B | No disponible | Pesos originales (formato no especificado) | LFM 1.0 | Hugging Face (LiquidAI) |
| Otros VLM de ~1-2B para borde | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica alternativa directamente comparable es el modelo base de LiquidAI, del que esta version es una cuantizacion para NPU. No se dispone de datos de rendimiento del modelo base en la informacion proporcionada para establecer una comparacion numerica.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens en esta configuracion, insuficiente para conversaciones largas o documentos extensos.
- Resolucion de vision fijada en 384x384, lo que limita el detalle en imagenes de alta resolucion o texto pequeno.
- Idiomas declarados: ingles, coreano y multilingue generico; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion inherente a modelos VLM de 1,6B, especialmente en descripciones detalladas o preguntas sobre texto en imagenes.
- Licencia LFM Open License v1.0: es necesario revisar los terminos para uso comercial; no es una licencia permisiva estandar.
- Dependencia estricta de hardware Qualcomm Hexagon; no es portable a GPU o CPU sin reconvertir el modelo.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Qualcomm; las marcas mencionadas pertenecen a Qualcomm Incorporated.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario no verificables.
- No se documentan capacidades de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-VL-1.6B-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-1.6B
- Revision del modelo base referenciada: https://huggingface.co/LiquidAI/LFM2.5-VL-1.6B/tree/919fde3d022e3f90a4716006f993938ee8c2eb97
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados (referenciados en la model card): BENCHMARKS.md dentro del repositorio
- Licencia (referenciada en la model card): LICENSE y NOTICE dentro del repositorio
