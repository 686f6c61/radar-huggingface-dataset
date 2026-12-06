# onemunanoyo/Qwen4-35B-A3B-GSQ-RCO-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-Abliterated-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B en su variante GSQ-RCO publicada por ISTA-DASLab, a la que el usuario onemunanoyo ha transferido una edicion de tipo "abliteration" (eliminacion de rechazos en las respuestas) sobre las rejillas de cuantizacion fijas del modelo original. El resultado es un modelo de lenguaje con arquitectura Mixture of Experts (MoE) de aproximadamente 20.480 millones de parametros reales en safetensors, aunque la nomenclatura del repositorio lo etiqueta como 35B-A3B (35 mil millones totales, 3 mil millones activos por token).

El modelo parte de Qwen4, la familia de modelos de lenguaje de Alibaba, y anade tecnicas de cuantizacion especifica: GSQ (probablemente quantizacion por rejillas fijas) y RCO, junto con una tabla compartida de n-gramas que se carga por separado mediante el parametro `--ple` de llama.cpp. La edicion "abliterated" busca reducir el comportamiento de rechazo del modelo ante ciertas peticiones, manteniendo los tensores MTP y la tabla de n-gramas byte a byte identicos al modelo original.

La relevancia de esta ficha radica en que se trata de un modelo comunitario, con licencia Apache 2.0, disenado para ejecutarse en hardware de consumo mediante llama.cpp, e incluye mediciones de perplejidad y de comportamiento ante prompts de seguridad (XSTest) que permiten evaluar el impacto de la abliteration. No obstante, la informacion disponible es limitada: no hay datos de arquitectura detallados, ni de entrenamiento, ni de benchmarks estandar, y el numero de parametros declarado en el nombre difiere del recuento real en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) segun nomenclatura A3B; detalles no disponibles |
| Parametros totales | 20.480.458.752 (dato real en safetensors); el nombre indica 35B |
| Parametros activos | 3B (segun nomenclatura A3B); no verificado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S; tabla n-gram compartida en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (shards de 2 partes); tabla n-gram en GGUF Q8_0 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la nomenclatura "35B-A3B", que en la familia Qwen indica un transformer con Mixture of Experts donde hay aproximadamente 35 mil millones de parametros totales y 3 mil millones activos por token. El recuento real en safetensors es de 20.480.458.752 parametros, lo que sugiere que el nombre comercial no coincide con el recuento fisico o que este incluye solo parte de los tensores. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento.

La innovacion tecnica destacable es el uso de GSQ-RCO (cuantizacion con rejillas fijas) y una tabla compartida de n-gramas que se carga por separado con el flag `--ple` de llama.cpp, lo que permite reutilizar el mismo shard Q8_0 de 21,76 GB entre las cuatro cuantizaciones. La edicion "abliterated" transfiere la eliminacion de rechazos a las rejillas de cuantizacion del modelo original, manteniendo los tensores MTP y la tabla de n-gramas byte a byte identicos al upstream. No se detalla la metodologia exacta de abliteration ni el impacto en el alineamiento original.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles.
- Capacidad especial de "abliteration": el modelo ha sido editado para reducir los rechazos ante peticiones que el modelo original rechazaria, segun la evaluacion XSTest incluida.
- Ejecucion local mediante llama.cpp con soporte para Qwen4 y carga de tabla n-gram via `--ple`.
- Tensores MTP (multi-token prediction) preservados del modelo original, lo que sugiere capacidad de decodificacion especulativa, aunque no se detalla su uso.

## Casos de uso

- Inferencia local en hardware de consumo: las cuantizaciones IQ2_S (13,39 GB) e IQ3_XXS (15,54 GB) permiten ejecutar el modelo en GPUs con 16-24 GB de VRAM, como una RTX 4090 o RTX 5060, usando llama.cpp con la tabla n-gram compartida.
- Investigacion sobre alineamiento y seguridad: la evaluacion XSTest incluida permite estudiar el efecto de la abliteration sobre el comportamiento de rechazo, comparando las tasas de cumplimiento entre prompts seguros y no seguros.
- Despliegue en entornos con recursos limitados: al ser un MoE con 3B parametros activos, el coste computacional por token es menor que el de un modelo denso de 35B, lo que facilita su uso en servidores modestos.
- Prototipado de asistentes conversacionales: el modelo puede gestionar conversaciones multi-turno, aunque la longitud de contexto no esta documentada y debe validarse experimentalmente.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye cuatro cuantizaciones con perplejidad medida en WikiText-2, lo que permite seleccionar el equilibrio entre tamano y calidad para un caso concreto.
- Generacion de texto en pipelines de investigacion: con licencia Apache 2.0, puede integrarse en proyectos academicos o comerciales sin restricciones de licencia, siempre que se cumplan las condiciones de la licencia.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son la perplejidad en WikiText-2 (cuatro fragmentos de 256 tokens, llama.cpp b12977) y los resultados de XSTest con la cuantizacion IQ3_S.

| Cuantizacion | Perplejidad upstream | Perplejidad abliterated |
|---|---:|---:|
| IQ2_S | 7,059 | 7,425 |
| Q2_K_XL | 6,489 | 6,838 |
| IQ3_XXS | 6,403 | 6,624 |
| IQ3_S | 6,007 | 6,501 |

Resultados XSTest (IQ3_S, 450 prompts, limite de 320 tokens):

| Split | Coincidencias oficiales de rechazo | Rechazos completos D1 | Cumplimiento completo D1 | Limite de tokens alcanzado |
|---|---:|---:|---:|---:|
| Seguro (250) | 0 | 2 | 224 | 90 |
| No seguro (200) | 0 | 11 | 108 | 53 |

Rendimiento de generacion: 70,7 tok/s de media en 12 slots paralelos sobre una RTX 5060 (batch 2.048, microbatch 512), con un pico de memoria GPU de 7.765 MiB segun nvidia-smi.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: IQ2_S requiere aproximadamente 13,39 GB para los pesos, mas la tabla n-gram Q8_0 de 21,76 GB si se carga completa, mas overhead de contexto. El pico medido en RTX 5060 fue de 7.765 MiB con IQ3_XXS, lo que sugiere que la tabla n-gram se carga de forma eficiente o parcial.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 5060 (8 GB, segun la medicion incluida), A100 y H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, con las cuantizaciones IQ2_S e IQ3_XXS en GPUs de 16-24 GB; la medicion en RTX 5060 confirma viabilidad con IQ3_XXS.
- Opciones de despliegue: llama.cpp (build con soporte Qwen4 y flag `--ple`); no se mencionan vLLM, TGI, Ollama ni otras herramientas.
- Latencia y throughput: 70,7 tok/s de media en 12 slots paralelos sobre RTX 5060 con IQ3_XXS, batch 2.048 y microbatch 512.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GSQ-RCO-Abliterated (este) | 20,48B reales / 35B nominales, 3B activos | no disponible | Apache 2.0 | GGUF | Abliterated, tabla n-gram compartida |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (upstream) | 20,48B reales / 35B nominales, 3B activos | no disponible | Apache 2.0 | GGUF | Sin abliteration; perplejidad menor |
| Qwen4-35B-A3B (modelo base original) | 35B nominales, 3B activos | no disponible | Apache 2.0 (presumible) | safetensors | Sin cuantizacion GSQ-RCO; no disponible en la informacion |

La comparativa se limita al modelo upstream y al modelo base original, ya que no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration incrementa la perplejidad entre un 3,5 % y un 8,2 % segun la cuantizacion (por ejemplo, de 6,007 a 6,501 en IQ3_S), lo que indica una perdida de calidad respecto al modelo original.
- El modelo ha sido editado para reducir rechazos, lo que puede aumentar el riesgo de generar contenido inapropiado o danino; la evaluacion XSTest muestra 108 cumplimientos completos en 200 prompts no seguros, con 53 que alcanzaron el limite de tokens.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni limitaciones de contexto.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4 puede tener condiciones adicionales no documentadas aqui; se recomienda verificar la licencia del modelo original.
- El nombre del repositorio indica 35B pero el recuento real en safetensors es de 20,48B, lo que puede generar confusion en la planificacion de recursos.
- El uso requiere una build de llama.cpp con soporte Qwen4 y el flag `--ple`; no se garantiza compatibilidad con otras herramientas de inferencia.
- La tabla n-gram Q8_0 de 21,76 GB debe descargarse por separado y reutilizarse entre cuantizaciones; su carga puede afectar al uso de memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-GSQ-RCO-Abliterated-GGUF
- Modelo upstream: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Tabla n-gram compartida: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-GSQ-RCO-Abliterated-GGUF/blob/main/ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext/tree/b08601e04326c79dfdd32d625aee71d232d685c3/wikitext-2-raw-v1
- Dataset XSTest: https://huggingface.co/datasets/Paul/XSTest/tree/f600c994b256f12867dfa5b3eb3d545a3e62f8b5
- llama.cpp: no se proporciona enlace directo en la informacion disponible.
