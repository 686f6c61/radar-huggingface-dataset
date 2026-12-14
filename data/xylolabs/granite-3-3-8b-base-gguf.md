# Xylolabs/granite-3.3-8b-base-GGUF

## Resumen

Xylolabs/granite-3.3-8b-base-GGUF es una familia de cuantizaciones GGUF del modelo base ibm-granite/granite-3.3-8b-base de IBM, publicada por Xylolabs para su uso con llama.cpp. El modelo subyacente es un transformer denso de 8.170.835.968 parametros (aproximadamente 8,17 mil millones) orientado a generacion de texto, y esta cuantizacion conserva la licencia Apache 2.0 del original, lo que permite uso comercial sin restricciones adicionales.

El repositorio ofrece una escalera completa de cuantizaciones, desde Q2_K (3,10 GB) hasta Q8_0 (8,68 GB), incluyendo variantes propias de Xylolabs con cuantizacion IQ (IQ1_S hasta IQ4_NL). Todas las variantes estan calibradas con imatrix, una tecnica que ajusta los pesos de cuantizacion usando estadisticas de activacion sobre un corpus de calibracion, lo que mejora la fidelidad respecto a cuantizaciones sin calibrar en bits bajos.

La relevancia practica de esta ficha radica en que permite ejecutar un modelo de 8B en hardware de consumo: la variante Q4_K_M (4,94 GB) cabe en GPUs con 8 GB de VRAM, y la Q8_0 (8,68 GB) se ejecuta comodamente en una RTX 4090 o 3090 con 24 GB. El autor publica ademas metricas de divergencia KL frente a la referencia BF16, lo que permite elegir la cuantizacion segun el compromiso entre tamano y degradacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base ibm-granite/granite-3.3-8b-base) |
| Parametros totales | 8.170.835.968 (~8,17B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K (segun tabla de hardware del autor) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ4_NL, IQ3_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de IBM perteneciente a la familia Granite 3.3, con 8.170.835.968 parametros. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponde al modelo original ibm-granite/granite-3.3-8b-base y no se reproduce aqui. El checkpoint de referencia citado por el autor es `cfb7adb4`.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: todas las variantes estan calibradas con imatrix, que estima la importancia de cada peso a partir de las activaciones observadas durante la calibracion y ajusta la asignacion de bits en consecuencia. El autor evalua la fidelidad de cada cuantizacion mediante divergencia KL y acuerdo top-1 frente a una referencia BF16 sobre WikiText-2 y un corpus de prosa reservado, lo que permite cuantificar la perdida de calidad de forma objetiva. Las variantes por debajo de 4,5 bits por peso (IQ3_M, IQ3_S, IQ3_XXS, IQ2_*, IQ1_*) se marcan como "pending" en la model card y estan pensadas para entornos con memoria limitada.

## Capacidades

- Generacion de texto autoregresiva: es un modelo base, no un modelo instruido, por lo que no sigue instrucciones de forma nativa ni tiene un formato de chat definido.
- Razonamiento y conocimiento general: hereda las capacidades del checkpoint Granite 3.3 8B base, orientado a tareas de comprension y generacion de lenguaje.
- Codigo y matematicas: no se detalla en la model card de la cuantizacion; depende del modelo base.
- Tool calling / function calling: no disponible en esta cuantizacion (es un modelo base sin post-entrenamiento de instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Generacion de texto en local con llama.cpp: usar `llama-cli -hf Xylolabs/granite-3.3-8b-base-GGUF:Q4_K_M` permite ejecutar el modelo en una maquina de consumo sin dependencias de la nube; adecuado para prototipado y pruebas offline.
- Fine-tuning ligero sobre la cuantizacion: aunque el GGUF no es el formato ideal para entrenamiento, sirve como referencia para validar que el modelo base funciona antes de invertir en un fine-tuning sobre safetensors.
- Completado de texto y autocompletado en editores: al ser un modelo base, encaja en tareas de continuacion de texto (documentacion, prosa tecnica) donde no se requiere seguir instrucciones.
- Evaluacion comparativa de cuantizaciones: las metricas de divergencia KL y top-1 publicadas permiten a un equipo elegir la variante con el mejor compromiso tamano/calidad para su caso concreto.
- Despliegue en entornos con VRAM limitada: la variante IQ2_XXS (2,27 GB) o IQ1_S (1,84 GB) permite ejecutar el modelo en GPUs de gama baja o en CPU, a costa de una degradacion notable.
- Servicio de generacion de texto en CPU con Ollama o llama.cpp: para cargas de baja concurrencia donde no hay GPU disponible, la Q4_K_M (4,94 GB) es un punto de partida razonable.
- Base para pipelines de generacion aumentada por recuperacion (RAG): el modelo base puede usarse para tareas de continuacion o resumen cuando se le proporciona contexto en el prompt, aunque sin instrucciones explicitas su comportamiento es menos controlable que un modelo instruido.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion (divergencia KL y acuerdo top-1) frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se reproducen a continuacion los datos disponibles:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,10 GB | 0,221830 | 80,48% | 0,352184 | 72,08% |
| Q3_K_M | 4,00 GB | 0,076613 | 88,48% | 0,087755 | 85,02% |
| IQ4_XS | 4,43 GB | 0,027557 | 93,09% | 0,029445 | 90,87% |
| Q4_K_S | 4,69 GB | 0,026113 | 93,17% | 0,026606 | 91,51% |
| Q4_K_M | 4,94 GB | 0,021326 | 93,83% | 0,021222 | 92,57% |
| Q5_K_M | 5,80 GB | 0,008197 | 95,75% | 0,008204 | 95,20% |
| Q6_K | 6,71 GB | 0,002839 | 97,56% | 0,003299 | 97,06% |
| Q8_0 | 8,68 GB | 0,000843 | 98,68% | 0,001109 | 98,14% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~2 GB (IQ1_S, 1,84 GB de pesos) hasta ~9 GB (Q8_0, 8,68 GB de pesos), mas overhead de contexto y KV cache.
- GPU recomendadas segun el autor: RTX 4090 / 3090 (24 GB) con Q8_0 y contexto 32K; RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB) y Mac Studio M5 Max (128 GB) con Q8_0 y contexto 32K.
- Cabe en GPU de consumo: si; Q4_K_M (4,94 GB) cabe en GPUs de 8 GB, y Q2_K (3,10 GB) en GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia tipo Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/granite-3.3-8b-base-GGUF | ~8,17B | 32K | Apache 2.0 | GGUF | Cuantizacion imatrix con metricas KL publicadas |
| ibm-granite/granite-3.3-8b-base | ~8,17B | no disponible en esta ficha | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| Otras cuantizaciones GGUF de Granite 3.3 8B | ~8,17B | 32K | Apache 2.0 | GGUF | Depende del publicador; no se dispone de comparativa de metricas |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene formato de chat; para uso conversacional requiere post-entrenamiento o prompts de continuacion muy controlados.
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ3_M, IQ3_S, IQ3_XXS, IQ2_*, IQ1_*) estan marcadas como "pending" en la model card y presentan degradacion significativa (Q2_K baja al 72,08% de acuerdo top-1 en held-out).
- La model card no documenta sesgos, composicion del dataset ni evaluaciones de seguridad del modelo base.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones de factualidad publicadas en esta ficha.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base original de IBM.
- El tamano del repositorio (71,6 GB) incluye todas las variantes; descargar solo el archivo GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-3.3-8b-base-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-base
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggerganov/llama.cpp
