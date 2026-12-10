# TensorFold/Inkling-2-Mini-TFQ-Compact-2.50bpw

## Resumen

Inkling-2-Mini-TFQ-Compact-2.50bpw es un checkpoint cuantizado del modelo base thinkingmachines/Inkling-2-Mini, publicado por TensorFold bajo licencia Apache 2.0. El modelo original es un Mixture-of-Experts con nucleo de transformer en bucle de tres pasadas (26,4B parametros, 24 capas fisicas que ejecutan 48 visitas al transformer, con L06..L17 repetidas 3 veces), 128 expertos enrutados por capa, torre de vision y cabeza de decodificacion especulativa MTP nativa. Esta version aplica la tecnica propietaria TensorFold Quantization (TFQ) en formato TFP6 con activaciones int8, alcanzando 2,50 bits por peso (bpw).

El interes practico de este checkpoint es que comprime el modelo hasta 10,79 GiB en su nucleo (11,38 GiB incluyendo la cabeza MTP opcional), lo que permite ejecutarlo en GPUs consumer de 12-16 GB de VRAM y en Macs con 16 GB de memoria unificada. Segun los datos del autor, mantiene un KL de 0,024393 frente al modelo original en texto, un Top-1 del 95,44% y un incremento de perplejidad de solo +1,205%, con cero paradas prematuras detectadas en 46.262 tokens de evaluacion.

Es relevante ahora porque demuestra que un MoE de 26,4B con vision y decodificacion especulativa puede desplegarse en hardware de gama media sin reentrenamiento, usando cuantizacion consciente del bucle (loop-aware) que asigna mas bits a las capas repetidas. El pipeline declarado es image-text-to-text, con soporte para CUDA, ROCm y Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con nucleo en bucle de 3 pasadas (looped-transformer), 24 capas fisicas, 48 visitas logicas, 128 expertos enrutados por capa |
| Parametros totales | 1.927.460.352 (segun safetensors del repo cuantizado); el modelo base se describe como 26,4B |
| Parametros activos | no disponible (el autor no publica el numero de parametros activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ en formato TFP6 (2,50 bpw), con variantes de activacion A8 (Hadamard int8 128x128) y A16 (BF16); familia completa de 2,00, 2,50, 3,00, 4,00 y 4,50 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (TFQ TFP6, decodificacion nativa a int8 con cero LUT) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura MoE con un nucleo de transformer en bucle: 24 capas fisicas donde las capas L06 a L17 se ejecutan tres veces por token, generando 48 visitas logicas al transformer. Cada capa contiene 128 expertos enrutados, con dimension oculta H = 2304 e intermedia I = 1152. Incluye atencion con gated DeltaNet, atencion residual (attn_res), torre de vision, vocabulario activo de 200.058 tokens con final_logit_softcapping = 30,0 y una cabeza MTP para decodificacion especulativa. Las capas L00..L19 usan NVFP4 nativo y L20..L23 MXFP8 nativo en el checkpoint original.

El proceso de cuantizacion TFQ es el elemento diferenciador: el autor ejecuta la pasada forward completa de 48 visitas (con diferencia maxima absoluta de 0,00000000 frente a la implementacion oficial Inkling2LoopForCausalLM) y acumula Hessianos ponderados por w² de forma aditiva, tanto en H_up como en H_down tras cuantizar, junto con sensibilidades jacobianas del SwiGLU con softcapping en las tres pasadas de L06..L17. Esto hace que el nucleo en bucle reciba automaticamente entre +0,10 y +0,24 bpw adicionales respecto al preambulo y la cola. Las 9.216 matrices MoE enrutadas se cuantizan con LDLQ-H de dos etapas y pulido de coordenadas en dos pasadas.

Los componentes no MoE (atencion, DeltaNet, attn_res, torre de vision, embeddings y lm_head, 3,59 GiB en total) y la cabeza MTP opcional (0,59 GiB) permanecen intactos respecto al modelo original. El autor no detalla la composicion del dataset de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y generacion de codigo (el autor etiqueta el modelo con coding).
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text, torre de vision incluida).
- Decodificacion especulativa mediante cabeza MTP nativa, que acelera la generacion.
- Capacidades de tool calling y function calling inferidas de la evaluacion del autor sobre dominios de tool calls.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local: el modelo puede integrarse en editores o terminales sobre una RTX 4070 de 12 GB, generando y revisando codigo sin depender de APIs externas, gracias a su footprint de 10,79 GiB.
- Atencion al cliente automatizada: con soporte de conversacion multi-turno y tool calling, puede gestionar dialogos con acceso a funciones externas (consultas de pedidos, estado de cuentas) ejecutandose en un servidor con GPU de 16 GB.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, permite extraer y razonar sobre informacion de capturas, formularios o diagramas en pipelines de digitalizacion.
- Prototipado en Apple Silicon: con 16 GB de memoria unificada, el checkpoint completo (11,38 GiB con MTP) cabe residente en un Mac, lo que facilita desarrollo y pruebas sin GPU dedicada.
- Evaluacion de modelos cuantizados: util para investigadores que comparan la degradacion de KL y perplejidad entre los distintos niveles TFQ (2,00 a 4,50 bpw) sobre el mismo modelo base.
- Despliegue en entornos con restricciones de VRAM: en GPUs de 12 GB donde un MoE de 26,4B en BF16 no cabria, esta version permite servir inferencia con calidad cercana al original (Top-1 del 95,44%).
- Generacion de codigo en pipelines de CI/CD: con tool calling y footprint reducido, puede ejecutarse en runners con GPU modesta para revisiones automatizadas o generacion de tests.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan la fidelidad frente al modelo original (no benchmarks academicos estandar como MMLU o HumanEval):

| Metrica | TFQ 2.50 (este modelo) | TFQ 2.00 | TFQ 3.00 | TFQ 4.00 | TFQ 4.50 |
|---|---:|---:|---:|---:|---:|
| Huella nucleo / total con MTP | 10,79 / 11,38 GiB | 9,37 / 9,96 GiB | 12,21 / 12,80 GiB | 15,06 / 15,65 GiB | 16,48 / 17,08 GiB |
| KL modelo-texto | 0,024393 | 0,070282 | 0,014582 | 0,004024 | 0,002631 |
| Top-1 | 95,44% | 92,62% | 96,49% | 98,18% | 98,56% |
| Top-5 | 99,922% | 99,600% | 99,963% | 99,998% | 99,998% |
| Delta de perplejidad | +1,205% | +4,686% | +0,497% | -0,079% | +0,009% |
| Paradas prematuras | 0 | 0 | 0 | 0 | 0 |

La evaluacion se realizo sobre 50 secuencias de 2.048 tokens (102.350 predicciones, incluyendo 46.262 tokens de texto del asistente) en cinco dominios reservados: chat, codigo, matematicas, prosa y tool calls, comparando log-probabilidades FP64 sobre el vocabulario completo de 200.058 tokens. No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 10,79 GiB para el nucleo sin MTP; 11,38 GiB con la cabeza MTP opcional.
- GPU de 12 GB: RTX 4070, RTX 3060 12 GB; el nucleo cabe pero el margen para KV cache es ajustado.
- GPU de 16 GB: RTX 5080, RTX 4080, RTX 5060 Ti 16 GB; cabe con 4,6-5,2 GiB de margen para KV.
- Apple Silicon: 16 GB o 24 GB de memoria unificada, con el modelo 100% residente.
- GPU de datacenter (A100, H100): no se documentan requisitos especificos, pero el modelo cabe holgadamente y permitiria contextos mayores.
- Opciones de despliegue: el autor referencia el repositorio TensorFold (github.com/ashhart/TensorFold) y TFQ (github.com/ashhart/TFQ); no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI. El campo inference del repo esta marcado como false.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-TFQ-2.50 (este) | 26,4B (MoE, bucle 3x) | no disponible | Apache 2.0 | Hugging Face, 25 descargas | 2,50 bpw, 10,79 GiB, Top-1 95,44% |
| Inkling-2-Mini (base) | 26,4B (MoE, bucle 3x) | no disponible | Apache 2.0 | Hugging Face | Pesos nativos NVFP4/MXFP8, mayor huella |
| Inkling-2-Small-TFQ-2.32 | 587B (segun el autor) | no disponible | no disponible | Hugging Face | Version mayor de la familia, cuantizada a 2,32 bpw |
| Inkling-2-Mini-TFQ-4.50 | 26,4B (MoE, bucle 3x) | no disponible | Apache 2.0 | Hugging Face | 16,48 GiB, Top-1 98,56%, requiere 24 GB |

No se dispone de datos de benchmarks academicos que permitan comparar con modelos de otras familias (por ejemplo, Llama o Qwen) en la informacion proporcionada.

## Limitaciones y advertencias

- El campo inference del repositorio esta marcado como false; el autor no garantiza que el checkpoint funcione directamente con los runners habituales.
- La cuantizacion a 2,50 bpw introduce una degradacion medible: +1,205% de perplejidad y Top-1 del 95,44% frente al modelo original, lo que puede afectar tareas sensibles a la precision.
- El numero de parametros reportado por safetensors (1.927.460.352) no coincide con la descripcion del modelo base (26,4B); el autor no explica esta discrepancia, por lo que conviene verificar la integridad de los pesos antes de usarlos en produccion.
- No se documentan sesgos conocidos, idiomas soportados ni resultados de benchmarks academicos, lo que limita la evaluacion independiente.
- El contexto maximo no esta publicado, lo que impide planificar despliegues con ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base; conviene revisar la model card de thinkingmachines/Inkling-2-Mini.
- El checkpoint depende de herramientas propias (TensorFold, TFQ) para su decodificacion; no hay soporte documentado en ecosistemas estandar como llama.cpp o vLLM.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-Compact-2.50bpw
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Version Inkling-2-Small (587B): https://huggingface.co/TensorFold/Inkling-2-Small-TFQ-2.32
- Version TFQ 2.00: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-2.00
- Version TFQ 3.00: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-3.00
- Version TFQ 4.00: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-4.00
- Version TFQ 4.50: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-4.50
