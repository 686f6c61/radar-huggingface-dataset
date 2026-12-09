# TensorFold/Inkling-2-Mini-TFQ-Ultra-4.50bpw

## Resumen

Inkling-2-Mini TFQ Ultra 4.50bpw es un checkpoint cuantizado del modelo base thinkingmachines/Inkling-2-Mini, un Mixture-of-Experts (MoE) con núcleo en bucle (looped transformer) de 26.400 millones de parametros totales. Lo desarrolla TensorFold, un proyecto de cuantizacion centrado en formatos propios (TFQ, TFP6) orientados a ejecucion nativa en int8 sin tablas de consulta (LUT). El modelo resuelve el problema de desplegar un MoE de gran tamano en hardware de consumo: reduce el checkpoint a 16,48 GiB de nucleo (17,08 GiB con la cabeza MTP opcional), lo que permite que quepa en una GPU de 24 GB o en un Mac con memoria unificada de 24-32 GB.

La arquitectura combina 24 capas fisicas que ejecutan 48 visitas de transformer (las capas L06..L17 se repiten tres veces), 128 expertos enrutados por capa, dimension oculta H=2304, intermedia I=1152 y un vocabulario activo de 200.058 tokens. Incluye torre de vision y una cabeza nativa de decodificacion especulativa MTP. El pipeline de cuantizacion es consciente del bucle: calibra las tres pasadas de L06..L17 con Hessians ponderados por w² y asigna mas bits al nucleo en bucle.

La relevancia actual esta en que demuestra cuantizacion de muy bajo coste (4,50 bits por peso) con perdida casi nula: KL de 0,002631 frente al checkpoint oficial y un 98,56% de coincidencia Top-1 sobre predicciones de texto del modelo. Es un caso practico de como llevar un MoE de 26B a GPUs consumer manteniendo calidad cercana al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con nucleo en bucle (looped-transformer), 24 capas fisicas / 48 visitas, 128 expertos enrutados por capa, torre de vision |
| Parametros totales | 1.927.460.352 (segun safetensors); el autor declara 26,4B para el modelo base |
| Parametros activos | No disponible (MoE con 128 expertos enrutados, sin cifra de activos publicada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | TFQ TFP6 zero-LUT int8 (4,50 bpw) con activaciones A8 (Hadamard 128x128) o A16 (BF16); el modelo base usa NVFP4 en L00..L19 y MXFP8 en L20..L23 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (TFQ), 24 shards MoE verificados XXH64 |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un MoE con nucleo en bucle: 24 capas fisicas en las que el tramo L06..L17 se ejecuta tres veces por token, alcanzando 48 visitas logicas de transformer. Cada capa tiene 128 expertos enrutados, dimension oculta H=2304 e intermedia I=1152, con un vocabulario activo de 200.058 tokens y softcapping de logits finales a 30,0. Incorpora atencion, DeltaNet con compuerta, attn_res, torre de vision y una cabeza MTP de decodificacion especulativa. El checkpoint base usa NVFP4 nativo en L00..L19 y MXFP8 en L20..L23.

El proceso de cuantizacion de TensorFold es consciente del bucle: ejecuta la pasada forward exacta de 48 visitas (con diferencia maxima absoluta de 0,00000000 frente a Inkling2LoopForCausalLM oficial) y acumula Hessians aditivos ponderados por w² (H_up y H_down post-cuantizacion) junto con sensibilidades jacobianas del SwiGLU con softcapping en las tres pasadas. Esto hace que el nucleo en bucle reciba automaticamente mas bits (+0,10 a +0,24 bpw por encima de preambulo y cola). Las 9.216 matrices MoE enrutadas (24 capas x 128 expertos x {gate, up, down}) se cuantizan con LDLQ-H de dos etapas y pulido de coordenadas en dos pasadas. Los componentes no MoE (atencion, DeltaNet, attn_res, vision, embeddings, lm_head) y la cabeza MTP permanecen intactos.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y codigo: el autor etiqueta el modelo como apto para coding y conversacion.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de vision.
- Decodificacion especulativa nativa mediante cabeza MTP opcional.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: el conjunto de evaluacion incluye dominio de tool calls, lo que sugiere soporte, aunque no se detalla en la model card.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU consumer: al ocupar 16,49 GiB de nucleo, se puede servir en una RTX 3090 o 4090 de 24 GB con unos 6,9-7,5 GiB de margen para KV cache, ideal para prototipos y demos locales.
- Asistente de codigo local: el modelo esta etiquetado para coding y conversacion; con tool calling puede integrarse en editores o pipelines de CI/CD para generacion y revision de codigo en maquinas sin acceso a la nube.
- Atencion al cliente automatizada: un MoE de 26B con calidad cercana al original permite gestionar conversaciones multi-turno en produccion sobre hardware de gama media.
- Procesamiento de documentos con vision: la torre de vision permite extraer texto de capturas o imagenes y responder preguntas sobre ellas en un flujo image-text-to-text.
- Inferencia en Apple Silicon: con 16,49 GiB residentes en memoria unificada, encaja en Macs de 24-32 GB para desarrollo y pruebas offline.
- Evaluacion e investigacion: util como checkpoint de referencia para estudiar cuantizacion de MoE con bucles y decodificacion especulativa MTP sin disponer de GPUs de datacenter.
- Servicio con margen de KV: en RTX 5090 (32 GB) quedan unos 15 GiB libres para cache, lo que permite contextos largos o lotes mayores.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Model-Text KL (FP64, A8) | 0,002631 |
| Top-1 | 98,56% |
| Top-5 | 99,998% |
| Delta PPL | +0,009% |
| Paradas prematuras confirmadas | 0 (1 cruda de 46.262) |
| Shards verificados | 24/24 XXH64 |

Evaluacion sobre 50 x 2.048 (102.350 predicciones de siguiente token, incluidas 46.262 de texto del asistente) en cinco dominios reservados: chat, codigo, matematicas, prosa y tool calls, comparando log-probabilidades FP64 sobre el vocabulario completo de 200.058 tokens. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 16,49 GiB de nucleo; 17,08 GiB con la cabeza MTP opcional.
- GPU recomendadas: RTX 3090/4090 (24 GB) con margen de ~6,9-7,5 GiB para KV; RTX 5090 (32 GB) con ~15 GiB de margen.
- Cabe en GPU consumer: si, en tarjetas de 24 GB o superiores.
- Apple Silicon: residente al 100% en memoria unificada de 24-32 GB.
- Opciones de despliegue: el formato TFQ es propio de TensorFold; la model card enlaza el repositorio TensorFold y TFQ. No se detallan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini TFQ 4.50 (este) | 26,4B (base) | No disponible | KL 0,002631, Top-1 98,56% | Apache 2.0 | Hugging Face |
| Inkling-2-Mini TFQ 4.00 | 26,4B (base) | No disponible | KL 0,004024, Top-1 98,18% | Apache 2.0 | Hugging Face |
| Inkling-2-Mini TFQ 3.00 | 26,4B (base) | No disponible | KL 0,014582, Top-1 96,49% | Apache 2.0 | Hugging Face |
| Inkling-2-Mini (base) | 26,4B | No disponible | Referencia oficial | Apache 2.0 | Hugging Face |

No se dispone de datos de modelos de otros autores para comparar en la informacion proporcionada.

## Limitaciones y advertencias

- El campo de parametros en safetensors (1.927.460.352) no concuerda con los 26,4B declarados por el autor; conviene verificar el conteo real antes de planificar recursos.
- La cuantizacion a 4,50 bpw introduce una desviacion medible (KL 0,002631, Delta PPL +0,009%), pequena pero no nula; para tareas sensibles puede convenir el tier 4.00 o el checkpoint original.
- El formato TFQ es propietario de TensorFold; el ecosistema de herramientas (vLLM, llama.cpp) puede no soportarlo directamente, lo que limita el despliegue a la cadena de herramientas del autor.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos; deben asumirse los del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus dependencias deben revisarse por separado.
- El checkpoint esta marcado como `inference: false` en la model card, lo que puede indicar que no esta pensado para entrenamiento adicional.
- Solo 29 descargas y 1 like en el momento de la consulta: ecosistema de validacion muy reducido.

## Enlaces

- Hugging Face: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-Ultra-4.50bpw
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Tier Inkling-2-Small (587B): https://huggingface.co/TensorFold/Inkling-2-Small-TFQ-2.32
- Tier TFQ 2.00: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-2.00
- Tier TFQ 2.50: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-2.50
- Tier TFQ 3.00: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-3.00
- Tier TFQ 4.00: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-4.00
