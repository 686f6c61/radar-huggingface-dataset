# Xylolabs/Llama-3.2-3B-Instruct-QC

## Resumen

Llama-3.2-3B-Instruct-QC es una cuantizacion del modelo instructivo Llama 3.2 de 3B parametros de Meta, empaquetada como binarios de contexto QNN (Qualcomm Neural Network) y distribuida a traves de ONNX Runtime con el proveedor de ejecucion QNN para acelerar la inferencia en NPU Qualcomm Hexagon. El autor del repositorio es Xylolabs, una iniciativa comunitaria independiente no afiliada a Qualcomm, que toma la revision `0cb88a4f764b` del modelo base y produce artefactos listos para ejecutarse en hardware con Hexagon HTP.

El modelo resuelve el problema de desplegar un LLM de 3B en plataformas de bajo consumo (placas edge con QCS6490 DragonWing u otros SoC con NPU Hexagon) sin depender de GPU dedicada ni de conectividad a la nube. Frente a las versiones en safetensors o GGUF para CPU/GPU, esta variante aporta pesos cuantizados W4A16 y una cache KV en UINT8 con una ventana de contexto reducida a 1024 tokens, optimizada especificamente para el NPU.

Es relevante porque demuestra un flujo end-to-end reproducible (descarga con `hf download`, ejecucion con `run_qnn_llm.py` y `qnn_multipd.py`) sobre onnxruntime-qnn, con metricas medidas (122,46 tokens/s en prefill `pp128`, 5,02 tokens/s en decodificacion `tg32`) en un SoC de consumo. El repositorio ocupa 4,1 GB y ha registrado 346 descargas y 1 like desde su creacion el 15 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA (28 capas), segun el modelo base Llama 3.2 |
| Parametros totales | 3B (aprox., segun modelo base) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en la compilacion QNN) |
| Tipos de cuantizacion | Pesos W4A16, cache KV UINT8 |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.2 Community License (con Acceptable Use Policy) |
| Formato de pesos | Binarios de contexto QNN (compilados para Hexagon HTP), con runner Python sobre onnxruntime-qnn |
| Libreria | onnxruntime |
| Tamano del repositorio | 4,1 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct (revision `0cb88a4f764b`) |
| Tags de hardware | qualcomm, hexagon, qnn, onnxruntime-qnn |

## Arquitectura y entrenamiento

La variante QC no reentrena el modelo: cuantiza y compila los pesos del Llama-3.2-3B-Instruct de Meta en binarios de contexto QNN ejecutables sobre el Hexagon Tensor Processor (HTP) via onnxruntime-qnn. La arquitectura subyacente es un decoder transformer de 28 capas con atencion por grupos (GQA), la misma del modelo base. La cuantizacion aplica enteros de 4 bits a los pesos con activaciones en 16 bits (W4A16) y una cache KV en UINT8, lo que reduce la huella de memoria del repositorio a los 4,1 GB distribuidos y permite la ejecucion con 409 MB de RSS medidos en el dispositivo de referencia.

La compilacion fija la longitud de contexto en 1024 tokens (`ctx_len=1024`) y divide los ficheros de pesos entre dos procesos NPU mediante el script `qnn_multipd.py`, un cambio introducido el 29 de diciembre de 2026 para evitar agotar el espacio de direcciones tras varios prompts a costa de una perdida de velocidad de aproximadamente el 12 %. No hay informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre procesos de RLHF o DPO: esos detalles pertenecen al modelo base y no se reproducen en la model card consultada. Tampoco se documenta ninguna tecnica de decodificacion especulativa ni de atencion lineal adicional en la variante QC.

## Capacidades

- Generacion de texto autoregresiva en modo instructivo, heredada de Llama-3.2-3B-Instruct (respuestas de instrucciones, resumenes, QA).
- Razonamiento y respuesta en contexto de hasta 1024 tokens (la ventana reducida limita razonamientos largos de varios pasos).
- Generacion de codigo basica y matematicas basicas, limitada por el tamano de 3B y el contexto corto.
- Capacidades multilingues en 8 idiomas declarados: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes.
- Ejecucion sobre NPU Qualcomm Hexagon mediante el proveedor QNN de ONNX Runtime (no es un runner de GPU/CPU).
- Soporte de plantilla de chat con bloque de sistema: el changelog indica que los prompts incorporan el bloque de sistema que escribe la plantilla de Meta.
- El comportamiento de tool calling, function calling y agentes no se describe en la model card; cualquier solucion de ese tipo dependera del modelo base y del runner, no de la variante QC.

## Casos de uso

- **Inferencia LLM en placas edge con SoC Qualcomm**: desplegar un asistente de texto local en dispositivos con QCS6490 DragonWing u otro chip con HTP Hexagon v68, descargando los binarios con `hf download` y ejecutando `run_qnn_llm.py --prompt` sin GPU dedicada ni conexion externa.
- **Aplicaciones offline en dispositivos de bajo consumo**: el uso medido de 409 MB de RSS sobre placa permite integrar un chatbot de comandos o asistencia de campo en entornos sin conectividad (fabricas, vehiculos, dispositivos industriales) donde el coste energetico importa.
- **Generacion de texto en tiempo de ejecucion interactivo**: con 5,02 tokens/s en decodificacion en QCS6490, es viable para respuestas cortas (20-50 tokens) en interfaces de configuracion o asistentes de consola, aunque no para conversacion de alta fluidez.
- **Evaluacion y prototipado de cuantizacion W4A16 en NPU**: usar el modelo como referencia para comparar precision, latency y footprint entre variantes de cuantizacion (W4A16 frente a versiones de mayor precision) en futuras plataformas Hexagon.
- **Generacion de texto en idiomas minoritarios europeos**: con soporte declarado de espanol, aleman, frances, italiano y portugues, sirve para tareas de redaccion o clasificacion en aplicaciones locales de estos mercados.
- **Pipeline de preprocesado en locucion local**: los 122,46 tokens/s en prefill `pp128` permiten procesar prompts de hasta 128 tokens y resumir informacion estructurada localmente antes de reenviar datos a servicios externos, reduciendo trafico y exposicion de datos.
- **Base para agentes en hardware Qualcomm**: el runner y los binarios QNN permiten a desarrolladores construir wrappers propios de agentes que invoquen el NPU; en la model card se documenta un prompt "Quickstart with agents" para que un agente de codigo ejecute el flujo.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (`AR=1` / `AR=64`) | `pp128` (tokens/s) | `tg32` (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 1,83 GB / 1,44 GB | 122,46 | 5,02 | 409 MB / 50,0 °C |

No se han publicado resultados de benchmarks comparativos tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- **VRAM / memoria**: no requiere VRAM de GPU; el despliegue esta disenado para NPU Hexagon integrada. El consumo medido de RSS es de 409 MB y los binarios totalizan 4,1 GB en disco (1,83 GB y 1,44 GB en las variantes de contextos AR=1 y AR=64).
- **GPU recomendadas**: no aplica; el modelo se ejecuta en hardware Qualcomm con HTP Hexagon (referencia: QCS6490 DragonWing, HTP v68). No es una variante para A100, H100 ni RTX 4090.
- **Consumer GPU**: no es compatible con GPU consumer en el formato entregado; para inferencia en GPU consumer habria que acudir al modelo base en safetensors o a variantes GGUF reciprocas.
- **Opciones de despliegue**: `onnxruntime` con `onnxruntime-qnn` y el runner incluido (`run_qnn_llm.py`, acompanado de `qnn_multipd.py` para dividir los pesos entre dos procesos NPU). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en el formato QNN.
- **Latencia y throughput**: 122,46 tokens/s en prefill `pp128` y 5,02 tokens/s en generacion `tg32` en QCS6490 DragonWing en modo `burst` con AR=1/AR=64. El changelog advierte de una perdida aproximada del 12 % desde el 29 de diciembre de 2026 por el reparto de pesos entre dos procesos.
- **Dependencias de ejecucion**: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1`, `huggingface-hub`; el runner requiere `python3`.

## Comparativa con modelos similares

No se han publicado comparativas oficiales de esta variante contra otras alternativas en la informacion suministrada. Como referencia basica del propio autor, se pueden senalar tres modelos de la misma familia o proposito, con los datos disponibles en la ficha del base:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-QC (este) | 3B (W4A16) | 1024 tokens | QNN / onnxruntime-qnn | Llama 3.2 Community License | Hugging Face (`Xylolabs/Llama-3.2-3B-Instruct-QC`) |
| Llama-3.2-3B-Instruct (base) | 3B | 128K tokens segun especificacion estandar de Llama 3.2; el valor reducido a 1024 solo aplica a esta compilacion QNN | safetensors | Llama 3.2 Community License | Hugging Face (`meta-llama/Llama-3.2-3B-Instruct`) |
| Alternativas QNN HTP de terceros | no disponible | no disponible | QNN / ONNX | variable | no disponible |

No constan en la informacion proporcionada datos de rendimiento comparado con otros modelos de 3B ni con variantes cuantizadas para NPU.

## Limitaciones y advertencias

- **Contexto muy reducido (1024 tokens)**: frente a la ventana nominal del modelo base, el prompt del sistema y los mensajes de usuario deben caber en 1024 tokens, lo que descarta dialogos largos, RAG con varios fragmentos y razonamiento de multiples pasos.
- **Throughput bajo en decodificacion**: 5,02 tokens/s en QCS6490 limita la sensacion de respuesta en tiempo real; apto para respuestas cortas, no para conversaciones largas.
- **Riesgo de alucinacion**: no se documenta evaluacion de tasas de alucinacion en esta variant; al ser un 3B cuantizado a 4 bits, la perdida de precision puede agravar errores factuales del base.
- **Sesgos**: no hay informacion sobre sesgos evaluados; hereda los sesgos y politicas del Llama-3.2-3B-Instruct original y de su entrenamiento.
- **Restricciones de licencia**: licencia Llama 3.2 Community License y Acceptable Use Policy de Meta. Requiere atencion al uso comercial (incluye restricciones de uso y del numero de usuarios mensuales para titulares mayores, segun la licencia estandar de Meta) y a la reatribucion en los artefactos. El repositorio no anade permisos adicionales.
- **Compatibilidad de hardware**: solo ejecutable en NPU Qualcomm Hexagon con el proveedor QNN de ONNX Runtime; no es portable a CPU, GPU consumer ni TPU sin un reempaquetado completo.
- **Proyecto no oficial**: la model card aclara que es un proyecto comunitario independiente, sin afiliacion ni patrocinio de Qualcomm; el autor no ofrece garantias de soporte.
- **Cambios recientes con impacto en rendimiento**: la version del 29 de diciembre de 2026 divide los pesos entre dos procesos NPU y pierde cerca del 12 % de velocidad; los prompts solo funcionan si se respeta el bloque de sistema de la plantilla de Meta.
- **Idiomas**: el espanol se lista como soportado, pero se desconoce la calidad real por no haber evaluaciones publicadas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-QC
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Revision referenciada del base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct/tree/0cb88a4f764b7a12671c53f0838cd831a0843b95
- Run guide del autor (Model Zoo): https://modelzoo.xylolabs.com/m/llama-3.2-3b-instruct-qc/
- Benchmarks del autor: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas asociado (referenciado en los assets de la card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivos de licencia citados en la card: `LICENSE.txt`, `USE_POLICY.md` y `NOTICE` (dentro del repositorio del modelo)
