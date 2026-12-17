# Xylolabs/Baguettotron-QC

## Resumen

Baguettotron-QC es una distribucion cuantizada de PleIAs/Baguettotron orientada a la ejecucion en NPU Qualcomm Hexagon. El autor, Xylolabs, publica los binarios de contexto QNN (QNN context binaries) generados a partir del checkpoint `504b4c11c8a4` del modelo base, con pesos en precision W8A16 y cache KV en UINT8 para una longitud de contexto de 1024 tokens. El paquete se distribuye como repositorio ONNX Runtime de 0,7 GB, con la libreria `onnxruntime` y el backend `onnxruntime-qnn`.

El modelo resuelve un problema de despliegue muy concreto: llevar un modelo de generacion de texto a hardware Qualcomm (Hexagon HTP v68, SoC QCS6490 DragonWing) sin recompilar ni reconvertir el grafo, mediante binarios precompilados que se cargan directamente con ONNX Runtime. Es relevante porque permite inferencia local en dispositivos embebidos y de borde con un consumo de memoria bajo (157 MB de RSS medidos) y un binario de 329,5 MB en modo autoregresivo `AR=1`.

La ficha describe una cuantizacion especifica de un modelo base cuyo detalle arquitectonico no se incluye en la informacion disponible; los datos de parametros, contexto original y entrenamiento del modelo base no aparecen en la model card de esta distribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base PleIAs/Baguettotron; distribucion ONNX/QNN) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (`ctx_len=1024` en los binarios QNN) |
| Tipos de cuantizacion | W8A16 en pesos, UINT8 en cache KV |
| Idiomas soportados | ingles, frances, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | binarios de contexto QNN (QNN context binaries) para Hexagon NPU, cargados via ONNX Runtime (`onnxruntime-qnn`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base PleIAs/Baguettotron en la documentacion de esta distribucion: no se indican tipo de transformer, numero de capas, dimensiones de atencion ni regimen de entrenamiento. Lo que si se documenta es la transformacion aplicada: cuantizacion de pesos a W8A16 y de la cache KV a UINT8, con compilacion a binarios de contexto QNN especificos para Qualcomm Hexagon HTP v68.

Los binarios se ofrecen en dos variantes de ejecucion: `AR=1` (autoregresivo token a token, 329,5 MB incluyendo la cabeza de salida) y `AR=64` (295,3 MB), pensada para procesar bloques de 64 tokens. El paquete incluye un script `run_qnn_llm.py` que orquesta la carga del binario, la tokenizacion y el bucle de generacion sobre ONNX Runtime con el proveedor QNN.

## Capacidades

- Generacion de texto autoregresiva en ingles y frances, con soporte declarado multilingue.
- Ejecucion en NPU Qualcomm Hexagon mediante el proveedor `onnxruntime-qnn`, sin necesidad de GPU ni CPU de altas prestaciones.
- Inferencia con contexto fijo de 1024 tokens, adecuada para prompts y respuestas cortas.
- Dos modos de ejecucion precompilados: `AR=1` para decodificacion token a token y `AR=64` para procesamiento por bloques.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistentes locales en dispositivos de borde: el modelo cabe en 157 MB de RSS y 329,5 MB de binario, por lo que puede ejecutarse en un SoC QCS6490 sin GPU dedicada para tareas de generacion de texto breve en ingles o frances.
- Clasificacion y etiquetado de texto en el dispositivo: con 1024 tokens de contexto se pueden procesar resenas, tickets o mensajes cortos y generar etiquetas o resumenes sin enviar datos a la nube.
- Autocompletado y sugerencias en aplicaciones moviles o industriales: el modo `AR=1` con 18,59 tokens/s de generacion permite sugerencias de una o dos frases con latencia aceptable para interfaces de usuario.
- Procesamiento por lotes en el borde con `AR=64`: el modo de bloque de 64 tokens alcanza 198,60 tokens/s de prefill (`pp128`), util para indexar o resumir lotes de documentos cortos en un gateway local.
- Filtrado y moderacion de contenido en tiempo real: la ventana de 1024 tokens cubre mensajes individuales y la ejecucion en NPU libera la CPU del dispositivo para el resto de la aplicacion.
- Prototipado de pipelines ONNX Runtime con backend QNN: el repositorio sirve como referencia reproducible para validar el flujo `hf download` + `run_qnn_llm.py` antes de portar otros modelos al mismo hardware.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en el dispositivo, evita el envio de texto a servicios externos, lo que encaja en escenarios industriales o sanitarios con datos sensibles.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a la medicion sobre QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (`AR=1` / `AR=64`) | `pp128` (tokens/s) | `tg32` (tokens/s) | RSS / Temp |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W8A16 + UINT8 KV | 329,5 MB (`AR=1` + head) / 295,3 MB (`AR=64`) | 198,60 | 18,59 | 157 MB / 45,7 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor remite a un archivo `BENCHMARKS.md` del repositorio para el desglose completo de precision y detalles, no incluido en la model card.

## Requisitos de hardware

- VRAM: no aplica; la ejecucion es sobre NPU Qualcomm Hexagon, no sobre GPU. El consumo de memoria medido es de 157 MB de RSS.
- GPU recomendadas: no aplica. El backend es `onnxruntime-qnn` y los binarios estan compilados para Hexagon HTP v68.
- Hardware objetivo: SoC Qualcomm QCS6490 DragonWing (HTP v68). No se documenta compatibilidad con otras generaciones de Hexagon.
- Cabe en hardware de borde: si, con un binario de 329,5 MB (`AR=1`) o 295,3 MB (`AR=64`) y 157 MB de RSS.
- Opciones de despliegue: ONNX Runtime con el proveedor QNN (`pip install onnxruntime onnxruntime-qnn numpy tokenizers huggingface-hub`), descarga con `hf download Xylolabs/Baguettotron-QC --local-dir baguettotron-qc` y ejecucion con `python3 baguettotron-qc/run_qnn_llm.py --prompt "..."`. No se documentan vLLM, llama.cpp, Ollama ni TGI para esta distribucion.
- Latencia y throughput: 198,60 tokens/s en prefill (`pp128`) y 18,59 tokens/s en generacion (`tg32`) en modo `burst` con `ctx_len=1024`.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La comparativa natural seria con el modelo base PleIAs/Baguettotron sin cuantizar y con otras distribuciones ONNX/QNN de modelos de texto, pero no se incluyen cifras de parametros, contexto ni rendimiento de esas alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Baguettotron-QC | no disponible | 1024 tokens | 198,60 pp128 / 18,59 tg32 en QCS6490 | Apache-2.0 | Hugging Face (ONNX/QNN) |
| PleIAs/Baguettotron | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Alternativas ONNX/QNN | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La ventana de contexto esta fijada en 1024 tokens en los binarios QNN; no se documenta soporte para contextos mayores sin recompilar.
- Solo se declaran ingles y frances como idiomas; el soporte multilingue adicional no esta detallado.
- No hay datos de calidad (benchmarks de razonamiento, codigo o matematicas) para esta cuantizacion; los unicos numeros publicados son de rendimiento en hardware.
- La cuantizacion W8A16 con cache KV en UINT8 puede degradar la calidad respecto al modelo base; no se documenta la perdida medida.
- Los binarios estan compilados para Hexagon HTP v68 (QCS6490); no se garantiza su funcionamiento en otras generaciones de NPU Qualcomm.
- Licencia Apache-2.0 heredada de PleIAs/Baguettotron, con un archivo NOTICE adicional; conviene revisar ese NOTICE antes de uso comercial.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm Incorporated. Qualcomm, Dragonwing y Hexagon son marcas de Qualcomm.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni de validacion por terceros.
- Riesgo de alucinacion no cuantificado; al ser un modelo pequeno orientado a borde, conviene validar las salidas en aplicaciones sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Baguettotron-QC
- Modelo base: https://huggingface.co/PleIAs/Baguettotron
- Revision del modelo base referenciada: https://huggingface.co/PleIAs/Baguettotron/tree/504b4c11c8a48c168ce3cbae8afa4ed759eb5b25
- Repositorio de assets del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md (referenciado en la model card, no incluido en la informacion disponible)
- Aviso de licencia: NOTICE (referenciado en la model card, no incluido en la informacion disponible)
