# TensorFold/Inkling-2-Mini-TFQ-3.00

## Resumen

Inkling-2-Mini-TFQ-3.00 es una cuantizacion del checkpoint base thinkingmachines/Inkling-2-Mini, un modelo de mezcla de expertos (MoE) con nucleo en bucle de 26.400 millones de parametros publicado por Thinking Machines. La version TFQ 3.00 la distribuye TensorFold aplicando su formato propietario TensorFold Quantization (TFQ) en variante TFP6, un esquema de precision mixta a 3,00 bits por peso con decodificacion nativa a int8 sin tablas de consulta (zero-LUT). El objetivo es reducir la huella de memoria del modelo original hasta unos 12,21 GiB de nucleo, de modo que quepa en una GPU de 16 GB o en un Mac con 24 GB de memoria unificada, manteniendo una fidelidad alta respecto al modelo en coma flotante.

El modelo base combina una arquitectura de transformer con bucle (las capas fisicas L06..L17 se ejecutan tres veces por token, dando 48 visitas logicas), 128 expertos enrutados por capa y una torre de vision, ademas de una cabeza nativa de decodificacion especulativa MTP (multi-token prediction). El checkpoint cuantizado conserva intactas todas las partes no-MoE (atencion, DeltaNet con puerta, torre de vision, embeddings y lm_head, 3,59 GiB) y solo cuantiza las 9.216 matrices MoE enrutadas.

La relevancia de esta ficha es practica: permite ejecutar un modelo multimodal de 26,4B con contexto conversacional y codigo en hardware de consumo, a costa de una perdida medible de fidelidad (KL de 0,014582 frente al modelo original y un incremento de perplejidad del 0,497 %). Es una opcion intermedia dentro de la propia familia TFQ, que ofrece cinco niveles entre 2,00 y 4,50 bits por peso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con nucleo en bucle (looped transformer), 24 capas fisicas con 48 visitas logicas (L06..L17 x3), 128 expertos enrutados por capa, torre de vision, cabeza MTP |
| Parametros totales | 1.927.460.352 (segun safetensors del repo cuantizado); el modelo base se describe como 26,4B |
| Parametros activos | no disponible (el numero de expertos activos por token no se detalla en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ TFP6 a 3,00 bpw (precision mixta 2,0-5,0 bpw), con modos de activacion tfp6_a8 (Hadamard int8) y tfp6_a16 (BF16); familia completa: 2.00, 2.50, 3.00, 4.00 y 4.50 bpw |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (24 shards MoE verificados XXH64), mas mtp.safetensors opcional |

## Arquitectura y entrenamiento

El modelo base es un MoE con nucleo en bucle: 24 capas fisicas, de las cuales L06..L17 se recorren tres veces por token, generando 48 visitas de transformer. Cada capa tiene 128 expertos enrutados, con dimension oculta H = 2304 e intermedia I = 1152, vocabulario activo de 200.058 tokens y softcapping de logits final a 30,0. Incluye atencion con compuerta DeltaNet, atencion residual (attn_res), torre de vision y una cabeza MTP para decodificacion especulativa. El checkpoint original mezcla precisiones nativas: L00..L19 en NVFP4 y L20..L23 en MXFP8.

La cuantizacion TFQ 3.00 se apoya en una calibracion consciente del bucle: el pipeline ejecuta el forward de 48 visitas exacto (diferencia maxima absoluta de 0,00000000 frente a la implementacion oficial Inkling2LoopForCausalLM) y acumula hessianos aditivos ponderados por w² y sensibilidades jacobianas del SwiGLU con softcapping a lo largo de las tres pasadas, de forma que el nucleo en bucle recibe mas bits (+0,10 a +0,24 bpw) que el preambulo y la cola. Las 9.216 matrices MoE enrutadas se cuantizan con LDLQ-H de dos etapas y pulido por coordenadas en dos pasadas. El formato TFP6 decodifica directamente a int8 con cero LUTs (aritmetica pura de ALU), lo que facilita su ejecucion en CUDA, ROCm y Apple Silicon. No se detallan en la informacion el volumen de tokens de entrenamiento ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y generacion de codigo (etiquetado explicito como modelo de coding).
- Procesamiento de imagen y texto (pipeline image-text-to-text, torre de vision integrada).
- Razonamiento matematico (evaluado en el conjunto de dominios de la model card).
- Llamada a herramientas y function calling (dominio de tool calls incluido en la evaluacion).
- Decodificacion especulativa nativa mediante la cabeza MTP opcional.
- Capacidades multilingues: no disponibles en la informacion.

## Casos de uso

- Asistente de codigo en local: con 12,21 GiB de nucleo cabe en una RTX 4080 o 5080 de 16 GB, permitiendo autocompletado y generacion de funciones sin depender de la nube.
- Atencion al cliente automatizada: el modelo base mantiene conversaciones multi-turno y la version cuantizada conserva el 96,49 % de coincidencia top-1 con el original, suficiente para dialogos de soporte.
- Analisis de imagenes con texto: la torre de vision intacta permite describir capturas, extraer datos de documentos escaneados o responder preguntas sobre imagenes.
- Agentes con tool calling: el soporte de function calling y la cabeza MTP aceleran bucles de razonamiento de varios pasos en entornos de automatizacion.
- Prototipado en Apple Silicon: con 24 GB de memoria unificada el modelo reside por completo, util para desarrollo y pruebas en portatiles Mac.
- Generacion asistida de documentacion tecnica y prosa: el checkpoint mantiene alta fidelidad en dominios de prosa y matematicas segun la evaluacion KL del autor.
- Despliegue en estaciones de trabajo con una sola GPU de 24 GB (RTX 3090/4090), dejando mas de 11 GiB para cache KV y contexto largo.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). En su lugar ofrece metricas de fidelidad de la cuantizacion frente al modelo original, calculadas sobre 50 secuencias de 2.048 tokens (102.350 predicciones, incluidas 46.262 de texto de asistente) con log-probabilidades en FP64 sobre el vocabulario completo de 200.058 tokens.

| Metrica | TFQ 2.00 | TFQ 2.50 | TFQ 3.00 (este) | TFQ 4.00 | TFQ 4.50 |
|---|---:|---:|---:|---:|---:|
| Huella nucleo / total con MTP | 9,37 / 9,96 GiB | 10,79 / 11,38 GiB | 12,21 / 12,80 GiB | 15,06 / 15,65 GiB | 16,48 / 17,08 GiB |
| KL modelo-texto | 0,070282 | 0,024393 | 0,014582 | 0,004024 | 0,002631 |
| Top-1 | 92,62 % | 95,44 % | 96,49 % | 98,18 % | 98,56 % |
| Top-5 | 99,600 % | 99,922 % | 99,963 % | 99,998 % | 99,998 % |
| Delta de perplejidad | +4,686 % | +1,205 % | +0,497 % | -0,079 % | +0,009 % |
| Paradas prematuras | 0 | 0 | 0 | 0 | 0 |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM de inferencia: 12,21 GiB de nucleo; 12,80 GiB con la cabeza MTP opcional.
- GPU de 16 GB: RTX 5080, RTX 4080 y RTX 5060 Ti de 16 GB, con 3,2-3,8 GiB de margen para cache KV.
- GPU de 24 GB: RTX 3090 y RTX 4090, con mas de 11 GiB libres para contexto largo y MTP.
- Apple Silicon: Mac de 24 o 32 GB o mas, con el modelo residente en memoria unificada.
- Opciones de despliegue: el formato TFQ requiere el runtime TensorFold/TFQ; no es compatible con llama.cpp, Ollama, vLLM ni TGI de forma nativa segun la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-TFQ-3.00 | 26,4B (base), 1,93B en safetensors | no disponible | 3,00 bpw, 12,21 GiB | apache-2.0 | Hugging Face (TensorFold) |
| Inkling-2-Mini-TFQ-4.00 | 26,4B (base) | no disponible | 4,00 bpw, 15,06 GiB | apache-2.0 | Hugging Face (TensorFold) |
| Inkling-2-Mini-TFQ-2.50 | 26,4B (base) | no disponible | 2,50 bpw, 10,79 GiB | apache-2.0 | Hugging Face (TensorFold) |
| thinkingmachines/Inkling-2-Mini | 26,4B | no disponible | BF16/nativo (NVFP4, MXFP8) | apache-2.0 | Hugging Face (Thinking Machines) |

No se dispone de datos de modelos de otros autores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida medible: KL de 0,014582, top-1 del 96,49 % y +0,497 % de perplejidad respecto al modelo original; para tareas de alta precision puede ser preferible TFQ 4.00 o 4.50.
- El checkpoint esta marcado con `inference: false` en la model card; requiere el runtime TensorFold/TFQ, no soportado por los servidores de inferencia convencionales.
- Sesgos conocidos: no disponibles en la informacion.
- Riesgo de alucinacion: no cuantificado en la informacion; es esperable en modelos generativos de este tamano.
- Idiomas soportados: no disponibles; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- La licencia apache-2.0 permite uso comercial, pero debe verificarse que el modelo base y el formato TFQ no anadan restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- El numero de parametros reportado por safetensors (1,93B) no coincide con el tamano nominal de 26,4B del modelo base; conviene tratarlo con cautela al planificar recursos.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-3.00
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Variante Inkling-2-Small (587B): https://huggingface.co/TensorFold/Inkling-2-Small-TFQ-2.32
- TFQ 2.00: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-2.00
- TFQ 2.50: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-2.50
- TFQ 4.00: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-4.00
- TFQ 4.50: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-4.50
