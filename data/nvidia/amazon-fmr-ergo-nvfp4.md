# nvidia/Amazon-FMR-Ergo-NVFP4

## Resumen

Amazon-FMR-Ergo-NVFP4 es la version cuantizada en NVFP4 del modelo Ergo de Amazon FMR, un modelo de lenguaje autorregresivo de arquitectura transformer con mezcla de expertos (MoE). Lo publica NVIDIA a traves de su libreria Model Optimizer, que aplica cuantizacion post-entrenamiento a pesos y activaciones para reducir la huella de memoria y habilitar inferencia de baja precision en hardware Blackwell. El modelo base es `Amazon-FMR/Ergo-bf16`.

Con 1,1 billones de parametros totales y 55.000 millones activos por token, Ergo esta disenado para cargas de trabajo de agentes, razonamiento cientifico, codigo y recuperacion en contexto largo: la model card declara una ventana de hasta 1.048.576 tokens de entrada y hasta 131.072 tokens de salida. La version NVFP4 es relevante porque permite desplegar un modelo de este tamano en un nodo de cuatro GPU Blackwell (B300) mediante vLLM o SGLang, algo inviable en bf16 con el mismo presupuesto de memoria.

La licencia es la Amazon Ergo Open-Weights License, que no es una licencia open source estandar y debe revisarse antes de cualquier uso comercial. NVIDIA aclara que el modelo no lo desarrollo ella, sino que lo cuantizo segun los requisitos de un tercero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con mezcla de expertos (ErgoForCausalLM) |
| Parametros totales | 1,1 billones (1.100.000 millones) segun model card; 632.030.853.888 segun metadatos del Hub |
| Parametros activos | 55.000 millones |
| Longitud de contexto | Hasta 1.048.576 tokens de entrada; hasta 131.072 tokens de salida |
| Tipos de cuantizacion | NVFP4 (pesos y activaciones de los operadores lineales de los bloques transformer en las capas MoE); etiquetado como `modelopt_mixed` y 8-bit en los tags del Hub |
| Idiomas soportados | No disponible |
| Licencia | Amazon Ergo Open-Weights License (`other`) |
| Formato de pesos | safetensors (libreria Model Optimizer) |

## Arquitectura y entrenamiento

Ergo es un transformer autorregresivo con arquitectura MoE: 1,1 billones de parametros totales de los que se activan 55.000 millones por token. La model card indica que la cuantizacion NVFP4 se aplica unicamente a los pesos y activaciones de los operadores lineales dentro de los bloques transformer de las capas MoE, dejando el resto de componentes en mayor precision; de ahi la etiqueta `modelopt_mixed`. La cuantizacion se realizo con `nvidia-modelopt` v0.48.0 y el dataset de calibracion fue `Nemotron-Post-Training-Dataset-v2`, un conjunto de conversaciones multiturno curado por NVIDIA.

Los detalles de entrenamiento del modelo base (datos, numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles: la model card los marca explicitamente como "Undisclosed". Tampoco se documentan innovaciones de inferencia como decodificacion especulativa o atencion lineal. Lo que si se documenta es el soporte de un parser de razonamiento propio (`--reasoning-parser ergo` en vLLM), lo que sugiere que el modelo emite etiquetas think durante la generacion.

## Capacidades

- Generacion de texto en modalidad unicamente textual (entrada y salida son cadenas).
- Razonamiento cientifico, evaluado con GPQA Diamond.
- Recuperacion en contexto largo, evaluado con AA-LCR, con ventana declarada de hasta 1.048.576 tokens.
- Codigo cientifico, evaluado con SciCode.
- Seguimiento de instrucciones, evaluado con IFBench.
- Tareas de agente en terminal, evaluado con Terminal-Bench 2.1.
- Modo de razonamiento con etiquetas think, soportado por el parser `ergo` de vLLM.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no documentado explicitamente en la model card.
- Vision y audio: no soportados (el modelo es solo de texto).

## Casos de uso

- Sistemas de agentes autonomos: la model card situa el modelo como pieza para sistemas de agentes de IA; su evaluacion en Terminal-Bench 2.1 indica que esta orientado a tareas de terminal y ejecucion de comandos en bucle, con razonamiento multi-paso.
- Asistentes de programacion: con evaluacion en SciCode y 55.000 millones de parametros activos, es adecuado para generar y revisar codigo cientifico o de proposito general dentro de un IDE o pipeline, siempre que se despliegue en hardware Blackwell.
- Sistemas RAG sobre corpus muy extensos: la ventana de 1.048.576 tokens permite incluir documentacion completa o historiales largos sin troceado agresivo, y AA-LCR mide precisamente la recuperacion en contexto largo.
- Chatbots de atencion al cliente multi-turno: la ventana de entrada larga permite mantener conversaciones extensas con historial completo, aunque el despliegue exige cuatro GPU B300, por lo que solo es rentable a escala.
- Analisis de documentos tecnicos ycientificos: GPQA Diamond y SciCode apuntan a un uso en preguntas de nivel experto y generacion de codigo de analisis; el modelo puede procesar papers o informes completos en una sola pasada.
- Automatizacion de operaciones y DevOps: el rendimiento en Terminal-Bench 2.1 lo hace candidato para agentes que interpretan salidas de shell, ejecutan comandos y corrigen errores de forma iterativa.
- Evaluacion de instrucciones complejas en produccion: IFBench mide el cumplimiento de restricciones detalladas, util para generacion de contenido con formatos y reglas estrictas.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion con las columnas Precision, GPQA Diamond, AA-LCR, IFBench, SciCode y TB2.1, pero los valores numericos no aparecen en la informacion proporcionada (la tabla queda truncada). Por tanto:

No se han publicado resultados numericos de benchmarks en la informacion disponible. Los unicos conjuntos de evaluacion declarados son GPQA Diamond, AA-LCR, SciCode, IFBench y Terminal-Bench 2.1.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 659,8 GB en safetensors, lo que da una cota inferior del orden de 660 GB solo para pesos; a ello hay que sumar cache KV para contextos largos y buffers de activacion.
- GPU recomendadas: NVIDIA Blackwell, en concreto cuatro NVIDIA B300 segun los comandos de despliegue de SGLang (`--tp-size 4 --ep-size 4`). vLLM se documenta con `--tensor-parallel-size 4 --enable-expert-parallel`.
- GPU consumer: no cabe en GPU consumer. El modelo exige un nodo multi-GPU de clase数据中心 Blackwell.
- Opciones de despliegue: vLLM (con el parche `ergo-nvfp4-native` del repositorio `chadvoegele/vllm`) y SGLang, ambos con backend MoE `flashinfer_trtllm`. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Sistema operativo: Linux.
- Latencia y throughput: no disponibles. Los comandos de ejemplo usan `--max-model-len 4096`, `--max-num-seqs 4` y `--gpu-memory-utilization 0.9` en vLLM, y `--context-length 4096`, `--max-running-requests 4`, `--mem-fraction-static 0.84` en SGLang, lo que sugiere un despliegue orientado a baja concurrencia y contextos moderados en la configuracion de referencia.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de alternativas comparables en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales verificables:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Amazon-FMR-Ergo-NVFP4 | 1,1 T totales / 55 B activos | 1.048.576 entrada | Amazon Ergo Open-Weights | Hugging Face, safetensors NVFP4 |
| Amazon-FMR/Ergo-bf16 (modelo base) | 1,1 T totales / 55 B activos | 1.048.576 entrada | Amazon Ergo Open-Weights | Hugging Face, bf16 |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia restrictiva: la Amazon Ergo Open-Weights License no es una licencia open source aprobada; hay que revisar sus terminos antes de uso comercial. La model card afirma que el modelo sirve para uso comercial o no comercial, pero la licencia que rige es la de Amazon.
- Dependencia de hardware: la cuantizacion NVFP4 solo es compatible con NVIDIA Blackwell; no hay soporte documentado para Ampere, Hopper ni GPU consumer.
- Dependencia de software: vLLM requiere un parche de terceros (`chadvoegele/vllm`, rama `ergo-nvfp4-native`), lo que introduce riesgo de mantenimiento y de compatibilidad con versiones upstream.
- Datos de entrenamiento no divulgados: la model card marca como "Undisclosed" la modalidad, recoleccion y etiquetado de los datos de entrenamiento y de test, por lo que no se pueden evaluar sesgos de composicion del dataset.
- Riesgo de alucinacion: no se documenta ninguna mitigacion especifica ni tasas de alucinacion.
- Idiomas: no se especifican los idiomas soportados, por lo que no se puede asumir cobertura multilingue.
- Contexto: aunque la ventana declarada es de 1.048.576 tokens, los ejemplos de despliegue usan 4096 tokens, y no se aportan datos de rendimiento en contextos largos (la tabla de AA-LCR esta truncada).
- Cuantizacion: al ser una version cuantizada a 4 bits, puede haber degradacion respecto al modelo bf16; la informacion disponible no incluye la comparacion numerica entre ambos.
- Uso en produccion: NVIDIA recomienda pruebas iterativas por caso de uso siguiendo la metodologia V-model antes del despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/Amazon-FMR-Ergo-NVFP4
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Parche de vLLM para Ergo NVFP4: https://github.com/chadvoegele/vllm/tree/ergo-nvfp4-native
- Dataset de calibracion: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Sitio de NVIDIA: https://www.nvidia.com/
