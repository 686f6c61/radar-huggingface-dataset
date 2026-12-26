# Xylolabs/LFM2.5-1.2B-Instruct-QC

## Resumen

LFM2.5-1.2B-Instruct-QC es una cuantizacion del modelo base LiquidAI/LFM2.5-1.2B-Instruct (commit `b9d816ab510f`) preparada por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm mediante ONNX Runtime con el backend QNN (`onnxruntime-qnn`). Se distribuye como binarios de contexto QNN, no como pesos en safetensors o GGUF, lo que la hace una opcion especifica para inferencia en dispositivos con SoC Qualcomm (por ejemplo, QCS6490 DragonWing con Hexagon HTP v68).

El modelo es un decoder de 16 capas con atencion por grupos (GQA) y convolucion corta hibrida, cuantizado en un esquema W4A16 con cache KV en UINT8 y una longitud de contexto configurada de 1024 tokens. Resuelve el problema de ejecutar un modelo instructivo de ~1.2B de parametros en hardware movil/embebido Qualcomm con un footprint de entre 526 MB y 658 MB y sin depender de una GPU.

Su relevancia en diciembre de 2026 es practica: permite desplegar generacion de texto multilingue (ingles, coreano, chino, japones) en la NPU de dispositivos Qualcomm con un flujo reproducible via `onnxruntime-qnn`, con benchmarks publicados de 475,40 tokens/s en prefill (`pp128`) y 20,54 tokens/s en decodificacion (`tg32`) sobre QCS6490.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder hibrido de 16 capas con convolucion corta y atencion por grupos (GQA) |
| Parametros totales | ~1.2B (heredados del modelo base LFM2.5-1.2B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (configuracion del despliegue QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits); cache KV en UINT8 |
| Idiomas soportados | Ingles, coreano, chino, japones y multilingue |
| Licencia | LFM Open License v1.0 (lfm1.0), etiquetada como `other` |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime (no safetensors ni GGUF) |

Datos adicionales del repositorio: tamano total de 1.5 GB, libreria `onnxruntime`, pipeline `text-generation`, 77 descargas y 0 likes en el momento de la consulta. Tamano de binario reportado: 658 MB con `AR=1` y 526 MB con `AR=64`.

## Arquitectura y entrenamiento

La arquitetura corresponde a la del modelo base LFM2.5-1.2B-Instruct: un decoder de 16 capas que combina convolucion corta con atencion por grupos (GQA), un diseno hibrido orientado a reducir coste de atencion y mejorar eficiencia en inferencia. Esta version no reentrena ni modifica la arquitectura, sino que cuantiza el checkpoint base en un esquema W4A16 (pesos de 4 bits, activaciones de 16 bits) y compila el grafo a binarios de contexto QNN para el Hexagon HTP de Qualcomm, con la cache KV almacenada en UINT8 y una ventana de contexto fijada en 1024 tokens.

No se dispone en la informacion proporcionada de detalles sobre el corpus de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre innovaciones tecnicas adicionales mas alla del esquema de cuantizacion y el despliegue sobre NPU. El repositorio incluye un script de arranque (`run_lfm25_qc.py`) y un fichero `BENCHMARKS.md` con el desglose de precisiones y mediciones.

## Capacidades

- Generacion de texto en modo instructivo, heredada del modelo base LFM2.5-1.2B-Instruct.
- Soporte multilingue en ingles, coreano, chino y japones, ademas de la etiqueta `multilingual`.
- Ejecucion en NPU Hexagon de Qualcomm mediante ONNX Runtime con backend QNN (`onnxruntime-qnn`).
- Inferencia con cache KV cuantizada en UINT8 y contexto de 1024 tokens.
- Compatibilidad con el flujo de descarga y ejecucion via `huggingface-hub` y el script `run_lfm25_qc.py` incluido en el repositorio.
- Soporte de tool calling, agentes, modo de razonamiento explicito, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes locales en dispositivos Qualcomm: el modelo puede ejecutarse en la NPU Hexagon de un SoC como el QCS6490 con 526-658 MB de binario y 130 MB de RSS, lo que permite asistentes de texto sin GPU dedicada.
- Generacion de respuestas cortas en aplicaciones moviles: con `tg32` de 20,54 tokens/s y contexto de 1024 tokens, es adecuado para respuestas breves en pantallas de movil o terminales embebidos.
- Procesamiento de comandos en ingles, coreano, chino y japones: el soporte multilingue permite atender consultas en esos idiomas en el mismo despliegue.
- Prototipado de pipelines ONNX Runtime QNN: el repositorio incluye un script de arranque y un fichero de benchmarks que sirven como plantilla para validar inferencia en NPU antes de pasar a produccion.
- Evaluacion de cuantizacion W4A16 con cache KV UINT8: util para equipos que comparan precision y velocidad de distintos esquemas de cuantizacion sobre Hexagon HTP.
- Inferencia en entornos con restricciones termicas y de memoria: el benchmark reporta 51,5 °C y 130 MB de RSS en QCS6490, datos utiles para disenar despliegues embebidos con presupuesto termico ajustado.
- Integracion en aplicaciones edge con ONNX Runtime: al distribuirse como binarios QNN, encaja en stacks que ya usan `onnxruntime` y `onnxruntime-qnn` sin convertir pesos a otros formatos.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 658 MB / 526 MB | 475,40 | 20,54 | 130 MB / 51,5 °C |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para esta cuantizacion.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el despliegue es sobre NPU Hexagon, con binarios de 658 MB (`AR=1`) o 526 MB (`AR=64`) y un RSS medido de 130 MB en QCS6490.
- Hardware objetivo: SoC Qualcomm con Hexagon HTP, validado en QCS6490 DragonWing (Hexagon HTP v68).
- GPU dedicadas (A100, H100, RTX 4090): no disponible; los binarios QNN estan orientados a NPU Hexagon, no a GPUs de escritorio o servidor.
- Opciones de despliegue: ONNX Runtime con backend QNN (`onnxruntime`, `onnxruntime-qnn`), script `run_lfm25_qc.py` y descarga via `huggingface-hub`. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 475,40 tokens/s en `pp128` y 20,54 tokens/s en `tg32` sobre QCS6490 en modo `burst` con `ctx_len=1024`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/LFM2.5-1.2B-Instruct-QC | ~1.2B | 1024 tokens | Binarios QNN para ONNX Runtime (W4A16, KV UINT8) | LFM Open License v1.0 | Optimizado para NPU Hexagon; benchmarks en QCS6490 |
| LiquidAI/LFM2.5-1.2B-Instruct | ~1.2B | No disponible en la informacion | Pesos del modelo base (checkpoint `b9d816ab510f`) | LFM Open License v1.0 | Modelo base sin cuantizar para QNN; mismo linaje |
| Otras cuantizaciones del mismo base | ~1.2B | No disponible | No disponible | LFM Open License v1.0 | No se documentan en la informacion proporcionada |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato, licencia y disponibilidad.

## Limitaciones y advertencias

- El contexto esta fijado en 1024 tokens en esta configuracion QNN; conversaciones o documentos mas largos requieren truncado o estrategias externas.
- La cuantizacion W4A16 con cache KV en UINT8 puede degradar la calidad frente al modelo base en tareas de razonamiento, codigo o matematicas; no se publican evaluaciones de calidad en la model card.
- Los binarios estan orientados a NPU Hexagon de Qualcomm; no son directamente utilizables en GPU, CPU generica ni en stacks como llama.cpp o vLLM.
- Riesgo de alucinacion propio de un modelo de ~1.2B de parametros; conviene validar salidas en produccion.
- Sesgos conocidos del modelo base no documentados en la informacion proporcionada.
- La licencia LFM Open License v1.0 puede imponer restricciones de uso comercial; debe revisarse el fichero `LICENSE` y el `NOTICE` antes de desplegar.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- El repositorio tiene 77 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-1.2B-Instruct-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Checkpoint base concreto: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct/tree/b9d816ab510f9a28dca37cb182e9da8b0226e13c
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/lfm2.5-1.2b-instruct-qc/
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de assets y herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
