# Xylolabs/Qwen3-4B-QC

## Resumen

Xylolabs/Qwen3-4B-QC es una version cuantizada y exportada a ONNX Runtime QNN de Qwen3-4B, pensada para ejecutarse sobre la NPU Hexagon de Qualcomm. El paquete contiene binarios de contexto QNN generados con cuantizacion W4A16 y una cache KV en UINT8, con una longitud de contexto limitada a 1024 tokens y un decodificador de 36 capas con atencion GQA. Los pesos proceden de la revision `1cfa9a720891` del modelo original de Qwen.

El objetivo es claro: llevar un modelo de lenguaje de escala 4B a hardware unicamente onboard de Arm con NPU, sin depender de GPU. Su relevancia actual radica en que despliega inferencia local con un footprint de alrededor de 2 GB en disco, cifras que lo ubican en el terreno de edge computing y de dispositivos de bajo consumo. Está mantenido por Xylolabs y no tiene vinculación oficial con Qualcomm.

La ficha incluye la metodologia de arranque rápido, los benchmarks declarados por el autor sobre QCS6490 DragonWing y advertencias sobre las limitaciones de cuantizacion y contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador de 36 capas con GQA |
| Parametros totales | 4B (heredados de Qwen3-4B); no disponible detalle exacto tras cuantizacion |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 con KV cache UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios QNN/ONNX Runtime (`onnxruntime-qnn`), no safetensors ni GGUF |
| Libreria | onnxruntime |
| Tamano del repo | 5.0 GB en total; binarios W4A16 de 2.27 GB (AR=1) y 1.89 GB (AR=64) |
| Target de ejecucion | Qualcomm Hexagon NPU (QNN), probado en HTP v68 |
| Base | Qwen/Qwen3-4B (relacion: quantized) |

## Arquitectura y entrenamiento

El modelo es una exportacion cuantizada del Qwen3-4B original, que es un transformer decodificador denso de tipo causal language model con 36 capas y atencion grouped-query (GQA). La cuantizacion aplicada es W4A16: pesos de 4 bits con activaciones de 16 bits, y una cache KV almacenada en UINT8. El autor expone binarios QNN en dos variantes segun el factor de atencion autoregresiva (AR=1 y AR=64), cada uno con distinta huella de memoria.

No se ha publicado informacion sobre los datos de entrenamiento del modelo base en la informacion proporcionada ni sobre el proceso de cuantizacion (calibracion, algoritmo, dataset). No hay indicios de RLHF, DPO o tecnicas de ajuste adicionales en la documentacion accesible. Tampoco se describe el tratamiento de las etiquetas think del Qwen3 original tras la exportacion, por lo que no puede confirmarse que ese modo de razonamiento se conserve en el paquete cuantizado.

## Capacidades

- Generacion de texto en modo autoregresivo mediante binarios QNN en ONNX Runtime.
- Soporte de idiomas en, zh y ko; no se declara espanol.
- Ejecucion sobre la NPU Hexagon de Qualcomm, con offload a CPU si procede segun el runtime.
- Script de inferencia `run_qnn_llm.py` incluido en el repositorio para launch directo.
- Dos variantes de factor AR (1 y 64) que permiten ajustar el tradeoff entre memoria y rendimiento.
- No se declara soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la documentacion.
- No se declara cuantizacion alternativa (por ejemplo, W8A8 o INT8) ni formatos portables fuera de QNN.

## Casos de uso

- **Inferencia local en dispositivos de borde**: la combinacion de W4A16 y binarios QNN permite ejecutar generacion de texto en plataformas Arm con Hexagon NPU sin conectividad de red, con un RSS medido de 379 MB.
- **Prototipos de NPU en ordenadores de bajo coste**: util para validar pipelines de inferencia on-device sobre QCS6490 DragonWing y plataformas similares antes de llevarlos a produccion.
- **Asistentes sin conexion**: adecuado para dialogo en ingles, chino o coreano con ventanas cortas (hasta 1024 tokens), donde no se requiere un contexto extenso pero si privacidad total.
- **Autocompletado de texto en aplicaciones embedded**: con una tasa de 4.25 tokens/s en `tg32` y 79 tokens/s en `pp128`, encaja en generacion de lineas cortas o plantillas, no en chat interactivo con baja latencia.
- **Procesamiento de comandos cortos en terminal de dispositivos**: la ventana de 1024 tokens permite clasificacion, resumen breve o reescritura de instrucciones en dispositivos que no pueden albergar un modelo 4B en formato float.
- **Benchmarking comparativo de NPU**: el repositorio `XylolabsInc/npu-benchmarks` y el script `run_qnn_llm.py` lo convierten en un banco de pruebas para medir el impacto de distintas configuraciones (AR=1 vs AR=64) sobre Hexagon.

## Benchmarks y rendimiento

El autor publica resultados medidos en QCS6490 DragonWing (Hexagon HTP v68) en modo `burst` y con `ctx_len=1024`.

| Hardware | Precision | Tamano binario AR=1 / AR=64 | pp128 (tok/s) | tg32 (tok/s) | RSS | Temp |
|---|---|---:|---:|---:|---:|---:|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 2.27 GB / 1.89 GB | 79.00 | 4.25 | 379 MB | 51.2 °C |

El `pp128` mide el tiempo de prefill de 128 tokens y `tg32` la generacion de 32 tokens. No se han publicado resultados en MMLU, HumanEval, GSM8K ni en comparaciones contra otros modelos en la informacion disponible.

## Requisitos de hardware

- **Requisito de ejecucion**: plataforma con Qualcomm Hexagon NPU compatible con QNN y HTP v68 (e.g. QCS6490 DragonWing). No se ha documentado soporte en CPU-only.
- **Memoria**: binario W4A16 de 2.27 GB (AR=1) o 1.89 GB (AR=64); el pegamento de ejecucion reporta 379 MB RSS durante la prueba.
- **GPU recomendadas**: no aplica; el modelo esta cableado a QNN/Hexagon y no se publican rutas para CUDA, ROCm ni Metal.
- **Consumer GPU**: no es el objetivo; el formato de pesos no es GGUF ni safetensors, por lo que llama.cpp, Ollama o vLLM no lo cargan directamente.
- **Opciones de despliegue**: `onnxruntime` + `onnxruntime-qnn`, con `run_qnn_llm.py` incluido en el repo. El README sugiere `pip install onnxruntime onnxruntime-qnn numpy "tokenizers<1" huggingface-hub` y descarga via `hf download`.
- **Latencia y throughput**: 79 tok/s en prefill (128 tokens) y 4.25 tok/s en decode (32 tokens) sobre QCS6490.
- **Contexto de hardware**: la ventana de 1024 tokens es una restriccion dura, no configurable a partir de los binarios descritos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-QC | 4B (Qwen3-4B) | 1024 | QNN/onnxruntime-qnn, W4A16 | Apache-2.0 | Target Hexagon NPU |
| Qwen/Qwen3-4B (original) | 4B | 32K (segun el modelo base, fuera de esta ficha) | safetensors | Apache-2.0 | Requiere GPU/CPU con backend estandar |
| Qwen3-4B en GGUF (cuantizaciones comunitarias) | 4B | Configurable segun runtime | GGUF, llama.cpp | Apache-2.0 | No ejecuta en Hexagon NPU; alternativa en CPU/GPU |

La comparativa se limita al modelo base y a variantes GGUF comunitarias. No se dispone de resultados de benchmarks comparativos publicados para Qwen3-4B-QC frente a otros modelos.

## Limitaciones y advertencias

- **Contexto reducido**: `ctx_len=1024` limita severamente el dialogo multi-turno y las tareas de resumen largo. El modelo base soporta ventanas mucho mayores, pero la exportacion QNN las trunca.
- **Cuantizacion**: no se documenta el proceso de calibracion W4A16 ni si se ha evaluado la degradacion de calidad respecto a los pesos originales. La cache KV en UINT8 introduce un error adicional que no se ha cuantificado.
- **Idiomas**: solo en, zh y ko declarados; no se garantiza calidad en espanol ni en otros idiomas.
- **Alucinacion**: al ser una cuantizacion de un modelo 4B sin evaluacion publica, el riesgo de alucinacion no esta medido. No hay ajuste de seguridad ni mitigaciones adicionales documentadas.
- **Dependencia de hardware**: el paquete solo carga en QNN/Hexagon. No es portable a otros backends sin re-exportar; en particular, no hay GGUF ni safetensors.
- **Marca y soporte**: proyecto comunitario no afiliado a Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- **Licencia**: Apache-2.0 heredada de Qwen/Qwen3-4B, con NOTICE incluido. Es compatible con uso comercial segun la licencia, pero el apilamiento con componentes de Qualcomm (drivers, qnn stack) puede introducir sus propias condiciones.
- **Mantenimento**: el repositorio tiene 97 descargas y 0 likes en el momento de la consulta; el ecosistema de terceros y el soporte a largo plazo no estan garantizados.
- **Etiquetas think**: no se confirma en la documentacion si el modo de razonamiento del Qwen3 original sobrevive a la exportacion QNN ni como se maneja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B/tree/1cfa9a7208912126459214e8b04321603b3df60c
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/qwen3-4b-qc/
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-4B-QC/blob/main/BENCHMARKS.md
- Licencia Apache-2.0: https://huggingface.co/Xylolabs/Qwen3-4B-QC/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Qwen3-4B-QC/blob/main/NOTICE
- Repositorio del proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq
