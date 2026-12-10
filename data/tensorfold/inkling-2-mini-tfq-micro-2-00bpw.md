# TensorFold/Inkling-2-Mini-TFQ-Micro-2.00bpw

## Resumen

Inkling-2-Mini-TFQ-Micro-2.00bpw es una cuantizacion del modelo base thinkingmachines/Inkling-2-Mini, un Mixture-of-Experts (MoE) con nucleo "looped" de 26.400 millones de parametros publicado por Thinking Machines. La cuantizacion la firma TensorFold mediante su formato propietario TFQ (TFP6, un esquema nativo int8 con decodificacion puramente ALU y sin tablas de busqueda), que comprime el nucleo MoE a 2,00 bits por peso. El checkpoint resultante ocupa 9,37 GiB en su nucleo y 9,96 GiB incluyendo la cabeza de decodificacion especulativa MTP, lo que permite ejecutarlo en una GPU de 12 GB o en un Mac de 16 GB de memoria unificada.

El modelo base emplea una arquitectura de transformer con bucle: 24 capas fisicas que se ejecutan 48 veces por token (las capas L06 a L17 se repiten tres veces), con 128 expertos enrutados por capa, dimension oculta H = 2304 y dimension intermedia I = 1152. Incorpora ademas una torre de vision, atencion con DeltaNet con compuerta, un vocabulario activo de 200.058 tokens y softcapping del logit final a 30,0. La cuantizacion conserva intactas todas las partes no MoE (atencion, torre de vision, embeddings, lm_head), que suman 3,59 GiB.

La relevancia de esta ficha radica en que demuestra que un MoE de 26.400 millones de parametros puede desplegarse en hardware de consumo manteniendo un 92,62 % de top-1 y un 99,60 % de top-5 frente a las probabilidades FP64 del modelo original, con una divergencia KL de 0,070282 y un incremento de perplejidad de solo el 4,686 %. Es una de las cinco variantes de la familia TFQ (2,00, 2,50, 3,00, 4,00 y 4,50 bpw), siendo esta la de menor huella de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con nucleo looped (24 capas fisicas, 48 visitas por token, L06..L17 repetidas 3 veces) |
| Parametros totales | 1.927.460.352 (segun safetensors del repo); el modelo base se describe como 26,4B |
| Parametros activos | 128 expertos enrutados por capa (no se especifica el numero de activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ TFP6 a 2,00 bpw (nucleo MoE); resto de componentes sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (TFQ TFP6, shards verificados XXH64) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer MoE con un mecanismo de bucle: 24 capas fisicas que ejecutan 48 visitas de transformer por token, ya que las capas L06 a L17 se recorren tres veces. Cada capa contiene 128 expertos enrutados con H = 2304 e I = 1152, y el modelo incorpora atencion con DeltaNet con compuerta, un tensor attn_res, una torre de vision para entrada image-text-to-text y una cabeza MTP de decodificacion especulativa. El vocabulario activo es de 200.058 tokens y el logit final se somete a softcapping a 30,0. Las capas L00 a L19 se publicaron en NVFP4 nativo y las L20 a L23 en MXFP8 nativo.

La cuantizacion TFQ se realizo con una calibracion consciente del bucle de tres pasadas: el pipeline ejecuta el forward looped exacto de 48 visitas (con diferencia maxima absoluta de 0,00000000 frente a la implementacion oficial Inkling2LoopForCausalLM) y acumula hessianos aditivos ponderados por w² (H_up y H_down tras cuantizacion) junto con sensibilidades jacobianas del SwiGLU con softcapping en las tres pasadas de L06 a L17, de modo que el nucleo looped recibe automaticamente una asignacion de bits superior (entre +0,10 y +0,24 bpw por encima del preambulo y la cola). Las 9.216 matrices MoE enrutadas (24 capas x 128 expertos x {gate, up, down}) se cuantizaron directamente desde el checkpoint oficial mediante un MCKP global temperado a 2,00 bpw con LDLQ-H de dos etapas y pulido de coordenadas en dos pasadas. El formato TFP6 decodifica directamente a int8 con cero LUT y soporta ejecucion de activaciones int8 con Hadamard 128x128 (tfp6_a8) o BF16 (tfp6_a16). No se detalla en la informacion disponible el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline image-text-to-text).
- Razonamiento y codigo, segun los dominios de evaluacion declarados (chat, codigo, matematicas, prosa y llamadas a herramientas).
- Capacidades multimodales de imagen a texto gracias a la torre de vision del modelo base.
- Soporte de tool calling y llamadas a funciones, incluido en el conjunto de evaluacion de la cuantizacion.
- Decodificacion especulativa nativa mediante la cabeza MTP opcional (mtp.safetensors, 0,59 GiB).
- Ejecucion en Apple Silicon, CUDA y ROCm segun los tags del repositorio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en local: el modelo cabe en 9,37 GiB y puede gestionar dialogos multi-turno en una GPU de 12 GB o un Mac de 16 GB, lo que permite desplegar un asistente privado sin conexion a servicios externos.
- Generacion de codigo en estaciones de trabajo: con soporte de tool calling y evaluacion especifica en el dominio de codigo, puede integrarse en editores o pipelines locales de CI/CD para autocompletado y revision de parches.
- Analisis de documentos con imagenes: la torre de vision permite procesar capturas, diagramas o formularios y devolver descripciones o extracciones en texto dentro de flujos de digitalizacion.
- Razonamiento matematico asistido: el modelo base se evaluo en el dominio de matematicas y puede emplearse para resolver problemas paso a paso en entornos educativos o de investigacion.
- Agentes con llamadas a herramientas: la combinacion de tool calling y decodificacion especulativa MTP permite construir agentes que consultan APIs y ejecutan tareas de varios pasos con latencia reducida.
- Prototipado e investigacion en cuantizacion: al ser una de las cinco variantes TFQ con metricas KL y top-1 publicadas, sirve para estudiar el compromiso entre huella de memoria y fidelidad respecto al modelo original en hardware de consumo.
- Despliegue en Apple Silicon: los tags apple-silicon y la residencia completa en memoria unificada de 16 GB lo hacen adecuado para aplicaciones de escritorio en Mac.

## Benchmarks y rendimiento

| Metrica | TFQ 2.00 (este modelo) | TFQ 2.50 | TFQ 3.00 | TFQ 4.00 | TFQ 4.50 |
|---|---:|---:|---:|---:|---:|
| Huella nucleo / total (con MTP) | 9,37 / 9,96 GiB | 10,79 / 11,38 GiB | 12,21 / 12,80 GiB | 15,06 / 15,65 GiB | 16,48 / 17,08 GiB |
| KL modelo-texto | 0,070282 | 0,024393 | 0,014582 | 0,004024 | 0,002631 |
| Top-1 | 92,62 % | 95,44 % | 96,49 % | 98,18 % | 98,56 % |
| Top-5 | 99,600 % | 99,922 % | 99,963 % | 99,998 % | 99,998 % |
| Delta de perplejidad | +4,686 % | +1,205 % | +0,497 % | -0,079 % | +0,009 % |
| Paradas prematuras | 0 | 0 | 0 | 0 | 0 |

La evaluacion se realizo sobre 50 secuencias de 2.048 tokens (102.350 predicciones del siguiente token, incluidas 46.262 de model_text del asistente) en cinco dominios estrictamente reservados, comparando probabilidades FP64 sobre el vocabulario completo de 200.058 tokens con softcapping a 30,0. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 9,37 GiB para el nucleo sin MTP; 9,96 GiB incluyendo mtp.safetensors.
- GPU de 12 GB (RTX 4070, RTX 3060 12 GB): cabe con 2 a 2,6 GiB de margen para KV cache.
- GPU de 16 GB (RTX 5060 Ti, RTX 4060 Ti, RTX 4080): cabe con unos 6 GiB de margen para contexto largo.
- Apple Silicon de 16 GB o 24 GB: residente al 100 % en memoria unificada.
- GPU de 24 GB: holgura amplia; las variantes TFQ 4.00 y 4.50 requieren 24 GB.
- Opciones de despliegue: no se especifican frameworks concretos (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible; el formato TFQ requiere el runtime TensorFold/TFQ.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Huella | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-TFQ 2.00 (este) | 26,4B MoE looped | no disponible | apache-2.0 | 9,37 GiB nucleo | Top-1 92,62 %, KL 0,070282 |
| Inkling-2-Mini-TFQ 2.50 | 26,4B MoE looped | no disponible | apache-2.0 | 10,79 GiB nucleo | Top-1 95,44 %, KL 0,024393 |
| Inkling-2-Mini-TFQ 4.00 | 26,4B MoE looped | no disponible | apache-2.0 | 15,06 GiB nucleo | Top-1 98,18 %, KL 0,004024 |
| Inkling-2-Small-TFQ 2.32 | 587B | no disponible | apache-2.0 | no disponible | Variante de mayor escala de la familia |

No se dispone de datos de modelos de otros autores para una comparativa cruzada en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,00 bpw introduce una divergencia medible frente al modelo original: KL de 0,070282, top-1 del 92,62 % y un incremento de perplejidad del 4,686 %, superiores a las variantes de mayor precision de la familia.
- El repositorio declara inference: false; se requiere el runtime TFQ/TensorFold, no basta con transformers estandar.
- El numero de parametros reportado por safetensors (1.927.460.352) no coincide con la descripcion de 26,4B del modelo base; conviene verificar el inventario real antes de planificar el despliegue.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones de veracidad en la informacion disponible.
- No se especifican sesgos conocidos, idiomas soportados ni limitaciones de contexto; estos datos no estan disponibles.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y sus componentes sin cuantizar conservan las condiciones de su publicacion original.
- Las metricas de fidelidad se calcularon sobre dominios reservados concretos; el rendimiento en dominios fuera de esa distribucion puede degradarse mas.
- El uso de la cabeza MTP incrementa la huella en 0,59 GiB y debe validarse por separado en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-Micro-2.00bpw
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Variante Inkling-2-Small (587B): https://huggingface.co/TensorFold/Inkling-2-Small-TFQ-2.32
- Variante TFQ 2.50: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-2.50
- Variante TFQ 3.00: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-3.00
- Variante TFQ 4.00: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-4.00
- Variante TFQ 4.50: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-4.50
