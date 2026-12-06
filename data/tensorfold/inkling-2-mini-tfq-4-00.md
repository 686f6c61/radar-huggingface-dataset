# TensorFold/Inkling-2-Mini-TFQ-4.00

## Resumen

Inkling-2-Mini-TFQ-4.00 es una cuantización del modelo base thinkingmachines/Inkling-2-Mini, un Mixture-of-Experts (MoE) con núcleo "loopeado" de 26.400 millones de parámetros. La desarrolla TensorFold, un proyecto de cuantización que aplica su propio formato TFQ (TensorFold Quantization) sobre checkpoints de terceros. El checkpoint que nos ocupa usa el formato TFP6 con activaciones int8 (tfp6_a8) a 4.00 bits por peso (bpw), lo que reduce el peso en disco a 15,65 GiB incluyendo la cabeza MTP opcional.

El modelo resuelve el problema clásico de desplegar un MoE grande en hardware de consumo: el checkpoint original en precisión nativa (NVFP4/MXFP8) no cabe en GPUs de 24 GB, mientras que esta versión sí, con margen para la caché KV. La arquitectura combina 24 capas físicas que ejecutan 48 visitas lógicas (las capas L06..L17 se recorren tres veces), 128 expertos enrutados por capa, dimensión oculta H=2304, dimensión intermedia I=1152 y un vocabulario activo de 200.058 tokens. Incluye torre de visión y cabeza de decodificación especulativa MTP.

Es relevante ahora porque demuestra que un MoE de 26B con capacidades multimodales y de código puede ejecutarse íntegramente en una RTX 3090/4090 o en un Mac de 24 GB de memoria unificada, con una degradación medida muy baja respecto al checkpoint oficial (KL de 0,004024 y Top-1 del 98,18% sobre texto del modelo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con núcleo loopeado (3 pasadas sobre L06..L17), torre de visión y cabeza MTP |
| Parametros totales | 1.927.460.352 según safetensors del repo; el autor declara 26,4B para el modelo base |
| Parametros activos | No disponible (128 expertos enrutados por capa, activación dispersa no cuantificada en la ficha) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | TFQ TFP6 con activaciones int8 (tfp6_a8) y alternativa BF16 (tfp6_a16); 4,00 bpw; también existen tiers 2.00, 2.50, 3.00 y 4.50 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (24 shards MoE verificados con XXH64); decodificación nativa a int8 sin LUT |

## Arquitectura y entrenamiento

El modelo base es un MoE con 24 capas físicas que ejecutan 48 visitas de transformer: las capas L06 a L17 se recorren tres veces por token. Cada capa tiene 128 expertos enrutados con matrices gate, up y down (9.216 matrices MoE en total). La dimensión oculta es 2304 y la intermedia 1152, con un vocabulario activo de 200.058 tokens y softcapping de logits finales a 30,0. Incorpora atención, una capa gated DeltaNet, attn_res, torre de visión, embeddings y lm_head. El checkpoint original usa NVFP4 nativo en L00..L19 y MXFP8 en L20..L23.

La cuantización de TensorFold aplica una calibración consciente del bucle de 3 pasadas: ejecuta el forward exacto de 48 visitas (con diferencia máxima de 0,00000000 frente a Inkling2LoopForCausalLM oficial) y acumula Hessianos ponderados por w² y sensibilidades jacobianas del SwiGLU con softcapping en las tres pasadas, de modo que el núcleo loopeado recibe más bits (+0,10 a +0,24 bpw). Emplea un MCKP global templado a 4,00 bpw, cuantización Hessian-LDLQ-H en dos etapas y pulido por coordenadas en dos pasadas. Las partes no MoE (atención, DeltaNet, visión, embeddings, lm_head, 3,59 GiB) y la cabeza MTP (0,59 GiB) se mantienen verbatim del upstream. No se documentan datos de preentrenamiento, número de tokens ni fases de RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y matemáticas (evaluado en dominios de math y prose).
- Generación de código (dominio code evaluado explícitamente).
- Capacidades multimodales de imagen a texto mediante torre de visión (pipeline image-text-to-text).
- Tool calling y llamadas a funciones (dominio tool calls evaluado).
- Decodificación especulativa nativa mediante cabeza MTP opcional.
- Ejecución en Apple Silicon, CUDA y ROCm según los tags del repo.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de código en local: el modelo soporta generación de código y tool calling, y cabe en una RTX 4090, por lo que puede integrarse en un IDE o pipeline de CI/CD sin depender de la nube.
- Atención al cliente automatizada: al ser conversacional y multimodal, puede gestionar tickets con capturas de pantalla adjuntas y mantener contexto multi-turno en un solo GPU de 24 GB.
- Análisis de documentos con imágenes: la torre de visión permite extraer información de capturas, diagramas o formularios y responder en texto, con el modelo residente en memoria unificada de un Mac de 24 GB.
- Agente con uso de herramientas: el soporte de tool calling y la cabeza MTP de decodificación especulativa permiten cadenas de razonamiento multi-paso con latencia reducida en hardware de consumo.
- Prototipado de investigación en MoE loopeados: al mantener las partes no MoE verbatim y ofrecer cinco tiers de cuantización (2.00 a 4.50 bpw), sirve para estudiar el impacto de la precisión en el comportamiento del bucle sin reentrenar.
- Despliegue en estaciones Apple Silicon: los tags apple-silicon y el footprint de 15,06 GiB permiten ejecutar el modelo íntegramente en memoria unificada de un Mac de 24 GB para tareas de generación y razonamiento offline.
- Evaluación de robustez de cuantizaciones: los informes de KL, Top-1/Top-5 y paradas prematuras (0/46.262) permiten comparar tiers y validar pipelines de cuantización propios.

## Benchmarks y rendimiento

Los datos publicados por el autor son métricas de fidelidad de la cuantización frente al checkpoint oficial, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). Se presentan a continuación.

| Metrica | TFQ 2.00 | TFQ 2.50 | TFQ 3.00 | TFQ 4.00 | TFQ 4.50 |
|---|---:|---:|---:|---:|---:|
| KL modelo-texto | 0,070282 | 0,024393 | 0,014582 | 0,004024 | 0,002631 |
| Top-1 | 92,62% | 95,44% | 96,49% | 98,18% | 98,56% |
| Top-5 | 99,600% | 99,922% | 99,963% | 99,998% | 99,998% |
| Delta PPL | +4,686% | +1,205% | +0,497% | -0,079% | +0,009% |
| Paradas prematuras | 0 | 0 | 0 | 0 | 0 |
| Huella núcleo / total | 9,37 / 9,96 GiB | 10,79 / 11,38 GiB | 12,21 / 12,80 GiB | 15,06 / 15,65 GiB | 16,48 / 17,08 GiB |

La evaluación se hizo sobre 50 secuencias de 2.048 tokens (102.350 predicciones, incluidas 46.262 de texto del asistente) en cinco dominios retenidos (chat, código, matemáticas, prosa y tool calls), comparando log-probabilidades FP64 sobre el vocabulario completo de 200.058 tokens. No se han publicado resultados de benchmarks de tareas estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: 15,06 GiB para el núcleo sin MTP; 15,65 GiB con la cabeza MTP (0,59 GiB).
- GPU de 24 GB (RTX 3090, RTX 4090): cabe con 8,3 a 8,9 GiB de margen para caché KV.
- GPU de 32 GB (RTX 5090): cabe con más de 16 GiB de margen para KV.
- Apple Silicon de 24 GB o más: residente al 100% en memoria unificada.
- Opciones de despliegue: el repo declara inference: false y no documenta integración con vLLM, llama.cpp, Ollama o TGI; el formato TFQ TFP6 requiere el runtime de TensorFold (tfq3-inspect para verificación).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-TFQ-4.00 (este) | 26,4B MoE (1.927.460.352 en safetensors) | No disponible | TFQ TFP6 int8, 4,00 bpw | Apache 2.0 | Hugging Face, 0 descargas |
| Inkling-2-Mini (base) | 26,4B MoE | No disponible | NVFP4 / MXFP8 nativo | Apache 2.0 | Hugging Face |
| Inkling-2-Mini-TFQ-2.00 | 26,4B MoE | No disponible | TFQ TFP6, 2,00 bpw | Apache 2.0 | Hugging Face, cabe en 12 GB |
| Inkling-2-Small-TFQ-2.32 | 587B | No disponible | TFQ TFP6, 2,32 bpw | No disponible | Hugging Face |

Como alternativas de la misma categoría (MoE de ~25-30B cuantizado para consumo) no se dispone de datos verificables en la información proporcionada; la comparativa se limita a los tiers del propio proyecto.

## Limitaciones y advertencias

- El repo tiene 0 descargas y 0 likes, y declara inference: false: no hay evidencia de uso en producción ni de soporte de runtimes estándar.
- El formato TFQ TFP6 es propietario del proyecto TensorFold; sin su runtime no se puede cargar el checkpoint en vLLM, llama.cpp, Ollama o TGI.
- Los benchmarks publicados miden fidelidad respecto al checkpoint oficial, no calidad absoluta en tareas; no hay MMLU, HumanEval ni GSM8K.
- El recuento de parámetros de safetensors (1.927.460.352) no coincide con los 26,4B declarados en la model card; conviene verificar la integridad de los shards antes de desplegar.
- La cuantización a 4 bpw introduce una KL de 0,004024 y un Top-1 del 98,18% frente al original; en dominios sensibles puede haber divergencias no medidas.
- No se documentan sesgos, composición del dataset de entrenamiento ni idiomas soportados, lo que impide evaluar riesgos de alucinación o cobertura lingüística.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el runtime TFQ pueden tener condiciones adicionales no detalladas.
- El uso de la cabeza MTP y de la torre de visión requiere que el runtime soporte esas rutas; no se especifica compatibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-4.00
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Tier TFQ 2.00: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-2.00
- Tier TFQ 2.50: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-2.50
- Tier TFQ 3.00: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-3.00
- Tier TFQ 4.50: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-4.50
- Inkling-2-Small (587B): https://huggingface.co/TensorFold/Inkling-2-Small-TFQ-2.32
