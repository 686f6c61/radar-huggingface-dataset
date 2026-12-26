# Xylolabs/gemma-4-E2B-it-QC

## Resumen

`Xylolabs/gemma-4-E2B-it-QC` es una cuantizacion en formato de binarios de contexto QNN de `google/gemma-4-E2B-it`, publicada por Xylolabs el 15 de diciembre de 2026 y pensada para ejecutarse sobre la NPU Qualcomm Hexagon. El paquete no contiene pesos en safetensors ni GGUF, sino grafos ONNX compilados para el backend `onnxruntime-qnn`, con lo que el modelo base queda adaptado a aceleracion especifica de hardware en lugar de inferencia en GPU generica.

El modelo base es un decodificador de 35 capas con atencion hibrida (sliding y full attention) y Per-Layer Embeddings (PLE). La cuantizacion usa W4A16 para las proyecciones lineales y INT8 para los PLE, con una longitud de contexto de 1024 tokens. El repositorio ocupa 5.6 GB, aunque el binario medido en modo `AR=1` es de 1.38 GB y en `AR=64` de 984 MB.

Su relevancia practica es acotada pero concreta: permite ejecutar un modelo de generacion de texto instructivo en hardware Qualcomm de gama baja (QCS6490 Dragonwing, Hexagon HTP v68) con una huella de memoria de 488 MB RSS y 53.6 °C de temperatura, lo que abre la puerta a despliegues en dispositivos embebidos y edge sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder con atencion hibrida sliding/full, 35 capas y Per-Layer Embeddings (PLE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 en proyecciones lineales; INT8 en PLE; binarios de contexto QNN |
| Idiomas soportados | en, ko, zh, ja, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX / binarios de contexto QNN para `onnxruntime-qnn` (sin safetensors ni GGUF) |
| Libreria | onnxruntime |
| Repositorio | 5.6 GB |
| Pipeline | text-generation |
| Modelo base | google/gemma-4-E2B-it (`4adf15748de9`) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer decoder de 35 capas que alterna atencion sliding-window y atencion completa, lo que reduce el coste de atencion sin eliminar la capacidad de modelar dependencias globales. Ademas usa Per-Layer Embeddings (PLE), una tecnica que separa los embeddings asociados a cada capa del flujo principal para, en principio, reducir el coste de memoria y de acceso a parametros de embedding. En esta version los PLE se cuantizan a INT8 mientras que las proyecciones lineales se mantienen en W4A16, una combinacion orientada a maximizar el ahorro de peso sin degradar en exceso la precision de las capas de embedding.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se aplicaron etapas de RLHF o DPO. Tampoco se documenta si la cuantizacion se realizo con algoritmos especificos de calibracion GPTQ o similares: la model card solo indica W4A16 e INT8 PLE para los binarios QNN, y en la URL de la organizacion aparece una referencia a `tensix-bfp-gptq`, pero sin detalle de metodologia. La innovacion tecnica del paquete consiste en exportar el grafo a binarios de contexto QNN optimizados para el Hexagon HTP v68 y para el backend `onnxruntime-qnn`, con scripts auxiliares (`run_gemma4_qc.py`) y soporte de modos de ejecucion `AR=1` y `AR=64`.

## Capacidades

- Generacion de texto instructivo a partir de prompts (pipeline `text-generation`).
- Soporte multilingue en ingles, coreano, chino, japones y otros idiomas marcados como `multilingual`.
- Inferencia en NPU Qualcomm Hexagon mediante ONNX Runtime con el proveedor QNN.
- Ejecucion local en hardware embebido con aproximadamente 488 MB de RSS.
- Soporte de dos configuraciones de ejecucion (`AR=1` y `AR=64`) para escalar entre un token a la vez y auto-regresion en bloques de 64.
- Capacidad de tool calling, razonamiento agentico, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes de voz o texto en dispositivos Qualcomm de gama embebida: el modelo cabe en 488 MB de memoria residente y corre sobre la NPU Hexagon HTP v68, por lo que se puede integrar en firmware de dispositivos como gateways IoT, camaras o paneles industriales que no tienen GPU dedicada.
- Clasificacion y generacion de respuestas en robots de bajo coste: con `ctx_len=1024` es suficiente para conversaciones cortas de comandos y confirmaciones en ingles, coreano, chino o japones, lo que permite internacionalizar el mismo binario en distintos mercados.
- Prototipos de procesamiento de lenguaje en el edge con QCS6490 u otros chipsets Dragonwing: util para validar pipelines de inferencia antes de pasar a modelos mas grandes o a servidores.
- Extraccion y reescritura de texto local en dispositivos de captura de datos (escaneo, formularios, notas) donde no se puede enviar informacion a la nube por requisitos de privacidad.
- Evaluacion comparativa de cuantizaciones W4A16 frente a FP16 o INT8 en NPU: el repositorio incluye `BENCHMARKS.md` y un benchmark reproducible con `pp128` y `tg32`, lo que facilita medir el impacto de precision en la etapa de prefill y de decodificacion.
- Sistemas limitados por presupuesto de memoria en los que 1.38 GB de binario en `AR=1` o 984 MB en `AR=64` son aceptables, por ejemplo edge boxes que ya cargan otros servicios y necesitan un pequeno modelo instructivo sidecar.
- Integracion en pipelines ONNX Runtime existentes: al usar `onnxruntime` y `onnxruntime-qnn`, se puede reutilizar el codigo de servidor o el runtime movil sin cambiar el formato de ejecucion.

## Benchmarks y rendimiento

Medidos por el autor en QCS6490 Dragonwing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (`AR=1` / `AR=64`) | `pp128` (tok/s) | `tg32` (tok/s) | RSS / Temp |
|---|---|---:|---:|---:|---|
| QCS6490 Dragonwing | W4A16 + INT8 PLE | 1.38 GB / 984 MB | 218.46 | 7.52 | 488 MB / 53.6 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: 488 MB de RSS en inferencia medida; tamano de binario 1.38 GB (`AR=1`) o 984 MB (`AR=64`); repo completo 5.6 GB.
- GPU recomendadas: no aplica; el paquete esta dirigido a Qualcomm Hexagon HTP v68 (probado en QCS6490 Dragonwing). El backend `onnxruntime-qnn` depende de la NPU Qualcomm.
- Cabe en consumer GPU: no disponible en la informacion proporcionada; el formato QNN no se puede ejecutar directamente en CUDA.
- Opciones de despliegue: ONNX Runtime con `onnxruntime-qnn` y `python3 run_gemma4_qc.py` como script de referencia; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: `pp128` 218.46 tokens/s y `tg32` 7.52 tokens/s en QCS6490 Dragonwing, con 488 MB RSS y 53.6 °C.
- Dependencias: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1`, `huggingface-hub`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-it-QC | no disponible | 1024 | ONNX/QNN (NPU Qualcomm) | apache-2.0 | Hugging Face, 95 descargas |
| google/gemma-4-E2B-it | no disponible | no disponible en la informacion | no disponible en la informacion | apache-2.0 (segun el derivado) | Hugging Face |
| Alternativas cuantizadas tipo Gemma en GGUF | no disponible | no disponible | GGUF | depende del derivado | no disponible |
| Modelos edge equivalentes de otros proveedores | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar metricas de calidad con alternativas de la misma categoria. La diferencia principal del paquete de Xylolabs frente al base de Google es el formato de despliegue: binarios QNN especificos para Hexagon frente a pesos estandar.

## Limitaciones y advertencias

- Contexto muy corto (1024 tokens) para tareas de razonamiento largo, resumen de documentos extensos o conversaciones multi-turno prolongadas.
- Cuantizacion W4A16: la perdida de precision frente al modelo original no esta cuantificada en la informacion disponible, por lo que conviene validar en la tarea concreta antes de usar en produccion.
- El paquete solo funciona con `onnxruntime-qnn` en NPU Qualcomm Hexagon; no es portable a GPU NVIDIA, Apple Silicon ni llama.cpp.
- No se documentan capacidades de tool calling, agentes o multi-step reasoning; hay que asumirlas no verificadas.
- Riesgo de alucinacion: como en todo modelo menor cuantizado, mayor probabilidad de errores facticos y de deriva en contextos largos; no hay evaluaciones de seguridad publicadas.
- Licencia Apache-2.0 heredada de `google/gemma-4-E2B-it`, con aviso `NOTICE`; la licencia original de Gemma de Google debe revisarse junto con el `NOTICE` para confirmar condiciones de uso comercial en la distribucion derivada.
- Proyecto comunitario, no afiliado ni respaldado por Qualcomm; el propio README lo advierte y recuerda que Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- Idiomas cubiertos solo en, ko, zh, ja y `multilingual`; el soporte de espanol no esta confirmado en la informacion disponible.
- Poca adopcion actual (95 descargas, 0 likes) y fecha de creacion reciente (15 de diciembre de 2026), por lo que falta validacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-QC
- Modelo base en Hugging Face: https://huggingface.co/google/gemma-4-E2B-it (revision `4adf15748de9`)
- Guia Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/gemma-4-e2b-it-qc/
- Benchmarks NPU de Xylolabs: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de la organizacion (referencia de assets y GPTQ): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de benchmarks del paquete: `BENCHMARKS.md` en el repositorio
- Aviso de licencia: `NOTICE` en el repositorio
