# TensorFold/Inkling-2-Mini-TFQ-Pro-4.00bpw

## Resumen

Inkling-2-Mini-TFQ-Pro-4.00bpw es una cuantizacion del modelo base thinkingmachines/Inkling-2-Mini, publicada por TensorFold bajo el formato propietario TFQ (TensorFold Quantization) en su variante TFP6 con precision nominal de 4.00 bits por peso. El modelo base es un Mixture-of-Experts con nucleo looped de 26.400 millones de parametros totales, del cual este checkpoint conserva unicamente los pesos cuantizados de las 9.216 matrices MoE enrutadas, manteniendo intactos atencion, DeltaNet con puerta, torre de vision, embeddings, lm_head y la cabeza MTP de decodificacion especulativa.

La relevancia de esta publicacion reside en el objetivo de compresion: reduce el checkpoint completo a 15,65 GiB (16,81 GB en disco), lo que permite ejecutarlo integramente en una GPU de 24 GB (RTX 3090, RTX 4090) o en un Mac con memoria unificada de 24 GB, dejando entre 8,3 y 8,9 GiB de margen para la cache KV. Segun los datos del autor, la perdida de calidad medida como divergencia KL frente al checkpoint oficial es de 0,004024, con un Top-1 del 98,18 por ciento y un Top-5 del 99,998 por ciento sobre 102.350 predicciones held-out.

El modelo soporta entrada image-text-to-text, lo que lo situa en la categoria de modelos multimodales con capacidad de razonamiento, codigo y conversacion. La licencia del checkpoint es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con nucleo looped (3 pasadas sobre L06..L17, 48 visitas logicas) y torre de vision |
| Parametros totales | 1.927.460.352 (segun safetensors del checkpoint cuantizado); el modelo base se describe como 26,4B MoE |
| Parametros activos | 128 expertos enrutados por capa, H = 2304, I = 1152 (numero exacto de parametros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ TFP6 con flag A8 (activaciones int8 con Hadamard 128x128) o A16 (activaciones BF16); precision nominal 4,00 bpw; rango de la familia 3,0-6,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (TFQ TFP6, decodificacion nativa a int8 sin LUT) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea un diseno de transformer con nucleo looped: 24 capas fisicas que ejecutan 48 visitas logicas, ya que las capas L06 a L17 se recorren tres veces por token. La capa MoE contiene 128 expertos enrutados con dimension oculta H = 2304 e intermedia I = 1152, vocabulario activo de 200.058 tokens y softcapping de logits finales a 30,0. Incorpora ademas una torre de vision, atencion con gated DeltaNet, attn_res y una cabeza MTP nativa para decodificacion especulativa. Este checkpoint no reentrena el modelo: cuantiza exclusivamente las 9.216 matrices MoE enrutadas (24 capas x 128 expertos x gate/up/down) partiendo del checkpoint oficial, donde L00..L19 usan NVFP4 nativo y L20..L23 usan MXFP8 nativo.

El proceso de cuantizacion de TensorFold aplica una calibracion consciente del bucle de tres pasadas: ejecuta el forward looped completo de 48 visitas (con diferencia absoluta maxima de 0,00000000 frente al Inkling2LoopForCausalLM oficial) y acumula Hessianos aditivos ponderados por w² sobre H_up y H_down, junto con sensibilidades jacobianas Softcapped-SwiGLU, de modo que el nucleo looped recibe automaticamente una asignacion de bits superior (entre +0,10 y +0,24 bpw sobre preambulo y cola). La asignacion global de bits se resuelve con un MCKP temperado exacto a 4,00 bpw, seguido de LDLQ-H en dos etapas y dos pasadas de pulido por coordenadas. El formato TFP6 decodifica directamente a int8 con cero LUT y soporta ejecucion de activaciones int8 con Hadamard 128x128 o en BF16. Los 24 shards MoE fueron verificados con XXH64.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto conversacional.
- Razonamiento y matematicas, segun los dominios de evaluacion declarados (chat, codigo, matematicas, prosa y llamadas a herramientas).
- Generacion de codigo, con etiqueta explicita de coding en el modelo.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de vision.
- Tool calling y function calling, evaluado como dominio especifico en el conjunto held-out.
- Decodificacion especulativa mediante cabeza MTP nativa (opcional, en mtp.safetensors de 0,59 GiB).
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido o thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de 24 GB: el checkpoint cabe en una RTX 3090 o RTX 4090 con 15,06 GiB de nucleo y deja margen para cache KV, lo que permite servir el modelo en hardware de consumo sin infraestructura de centro de datos.
- Inferencia local en Apple Silicon: con 15,06 GiB residentes en memoria unificada, un Mac de 24 GB puede ejecutar el modelo completo, adecuado para desarrolladores que necesitan privacidad de datos sin conexion.
- Asistente de codigo en IDE: la etiqueta coding y el soporte de tool calling permiten integrarlo en pipelines de autocompletado y refactorizacion con llamadas a herramientas de compilacion o test.
- Atencion al cliente automatizada: el pipeline conversacional y la ventana de contexto (no especificada) permiten gestionar dialogos multi-turno con historial, aunque la longitud exacta debe validarse contra el modelo base.
- Analisis de documentos con imagen: al ser image-text-to-text, puede procesar capturas, diagramas o formularios junto con texto para extraccion de informacion estructurada.
- Evaluacion comparativa de cuantizaciones: con cinco tiers publicados (2,00 a 4,50 bpw) y metricas KL y Top-1 documentadas, sirve como referencia para estudiar el compromiso calidad-memoria en modelos MoE looped.
- Prototipado de agentes con decodificacion especulativa: la cabeza MTP opcional permite acelerar la generacion en flujos multi-paso donde la latencia por token es critica.

## Benchmarks y rendimiento

Los datos disponibles son metricas de fidelidad de cuantizacion frente al checkpoint oficial, no benchmarks de tareas estandar.

| Metrica | Valor |
|---|---|
| Divergencia KL (Model-Text, A8) | 0,004024 |
| Top-1 | 98,18 % |
| Top-5 | 99,998 % |
| Delta de perplejidad | -0,079 % |
| Paradas prematuras | 0 / 46.262 (0,000 %) |
| Predicciones evaluadas | 102.350 sobre 50 x 2.048, vocabulario completo de 200.058 en FP64 |

Comparativa dentro de la familia TFQ del mismo modelo base:

| Tier | Nucleo / Total (con MTP) | KL | Top-1 | Delta PPL | Encaje |
|---|---:|---:|---:|---:|---|
| TFQ 2.00 | 9,37 / 9,96 GiB | 0,070282 | 92,62 % | +4,686 % | GPU 12 GB |
| TFQ 2.50 | 10,79 / 11,38 GiB | 0,024393 | 95,44 % | +1,205 % | GPU 12-16 GB |
| TFQ 3.00 | 12,21 / 12,80 GiB | 0,014582 | 96,49 % | +0,497 % | GPU 16 GB |
| TFQ 4.00 (este) | 15,06 / 15,65 GiB | 0,004024 | 98,18 % | -0,079 % | GPU 24 GB |
| TFQ 4.50 | 16,48 / 17,08 GiB | 0,002631 | 98,56 % | +0,009 % | GPU 24 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 15,06 GiB de nucleo sin MTP; 15,65 GiB con la cabeza MTP de 0,59 GiB.
- GPU de 24 GB: RTX 3090 y RTX 4090 encajan con 8,3-8,9 GiB de margen para cache KV.
- GPU de 32 GB: RTX 5090 encaja con mas de 16 GiB de margen.
- Apple Silicon: Mac de 24 GB o superior con memoria unificada; 100 por ciento residente.
- Opciones de despliegue: el formato TFQ TFP6 requiere el runtime TensorFold/TFQ; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-TFQ-Pro-4.00 (este) | 26,4B MoE (base); checkpoint de 1,93B en safetensors | no disponible | Apache 2.0 | Hugging Face, 18 descargas | Cuantizacion 4,00 bpw, 15,06 GiB de nucleo |
| Inkling-2-Mini (base) | 26,4B MoE | no disponible | Apache 2.0 | Hugging Face | Checkpoint oficial sin cuantizar |
| Inkling-2-Small-TFQ-2.32 | 587B (segun enlace del autor) | no disponible | no disponible | Hugging Face | Otro modelo de la familia TFQ, mayor escala |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una degradacion medible: KL de 0,004024 y Top-1 del 98,18 por ciento implican que aproximadamente 1,8 de cada 100 tokens predichos difieren del modelo oficial.
- El checkpoint solo incluye las matrices MoE cuantizadas; el resto de pesos (atencion, vision, embeddings, lm_head) deben provenir del checkpoint oficial, por lo que no es un paquete autonomo completo.
- El formato TFQ TFP6 es propietario de TensorFold y requiere su runtime; la portabilidad a otros motores de inferencia no esta documentada.
- La model card marca inference: false, lo que sugiere que el repositorio puede no estar listo para inferencia directa sin pasos adicionales.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto, lo que limita la evaluacion para produccion multilingue o de contexto largo.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de factualidad en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse que el modelo base thinkingmachines/Inkling-2-Mini mantenga la misma licencia y que el uso del runtime TFQ no imponga restricciones adicionales.
- El numero de parametros del safetensors (1,93B) no coincide con los 26,4B declarados del modelo base; probablemente refleja solo los tensores cuantizados almacenados, pero conviene verificarlo antes de dimensionar infraestructura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-Pro-4.00bpw
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Tier TFQ 2.00: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-2.00
- Tier TFQ 2.50: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-2.50
- Tier TFQ 3.00: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-3.00
- Tier TFQ 4.50: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-4.50
- Inkling-2-Small TFQ 2.32: https://huggingface.co/TensorFold/Inkling-2-Small-TFQ-2.32
- Organizacion Thinking Machines: https://huggingface.co/thinkingmachines
