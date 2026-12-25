# PGRG/Qwen3-8B-FinQA-Alpha0.7-step150

## Resumen

Qwen3-8B-FinQA-Alpha0.7-step150 es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3-8B, publicado por el usuario PGRG en Hugging Face. El modelo esta especializado en tareas de FinQA (preguntas y respuestas sobre documentos financieros), segun se desprende del conjunto de datos de entrenamiento declarado, MMOPD Finance. El repositorio tiene un caracter marcadamente experimental: 12 descargas, 0 likes y un nombre que indica una etapa concreta de entrenamiento (step 150) y una mezcla de direcciones de Adam con peso 0.7.

El ajuste se realizo durante 150 pasos con una tasa de aprendizaje de 1e-6 y semilla 42, partiendo de los pesos de Qwen3-8B (8.190.735.360 parametros) y exportando los pesos en formato safetensors para inferencia en BF16. La model card reporta una precision in-domain del 70,59% sobre la validacion del entrenamiento con tres semillas. La licencia es Apache 2.0, heredada del modelo base.

Su relevancia es limitada pero concreta: sirve como referencia reproducible para experimentos de ajuste fino sobre dominio financiero con Qwen3-8B y como punto de partida para quien quiera evaluar el efecto de la mezcla de direcciones de Adam en tareas FinQA. No es un modelo de proposito general ni cuenta con validacion externa publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el modelo base admite cuantizacion, pero no se documenta aqui) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 para inferencia) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del transformer decoder-only Qwen3-8B, cuyo backbone no se modifica estructuralmente: se parte de los 8.190.735.360 parametros del modelo base y se aplica un entrenamiento de 150 pasos con tasa de aprendizaje 1e-6 y semilla 42. La innovacion declarada en la model card es metodologica: las direcciones de Adam correspondientes al prompt y a la respuesta se mezclan con un peso de prompt de 0,7 (de ahi el sufijo "Alpha0.7"). No se detalla si se trata de LoRA, full fine-tuning u otra variante; el tamano del repo (16,4 GB) y los parametros completos sugieren pesos completos en lugar de adaptadores.

Los datos de entrenamiento proceden de MMOPD Finance, con evaluacion en FinQA. No se especifica el numero de tokens, la composicion del dataset, ni si hubo etapas de RLHF o DPO. El autor incluye un archivo checksums.json con digests SHA256 de los pesos, lo que facilita la verificacion de integridad en despliegues reproducibles.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre dominio financiero (FinQA), segun el conjunto de entrenamiento declarado.
- Razonamiento y conversacion multi-turno: los tags del Hub incluyen "conversational" y "text-generation".
- Precision in-domain reportada del 70,59% en validacion de entrenamiento con tres semillas.
- Capacidades de tool calling, agentes, vision, audio o modo thinking: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; los idiomas no estan declarados en la model card.

## Casos de uso

- Respuesta a preguntas sobre informes financieros: el modelo se ha ajustado con FinQA, por lo que puede emplearse para extraer y razonar sobre cifras de estados financieros en un pipeline de analisis documental.
- Validacion de pipelines de fine-tuning: al estar publicado con hiperparametros concretos (150 pasos, lr 1e-6, semilla 42, mezcla Adam 0.7), sirve como referencia reproducible para comparar tecnicas de ajuste sobre Qwen3-8B.
- Prototipado de asistentes financieros internos: su licencia Apache 2.0 permite integrarlo en herramientas internas de analisis sin restricciones de uso comercial, siempre que se valide su calidad fuera de dominio.
- Evaluacion academica de metodos de mezcla de direcciones de Adam: el sufijo Alpha0.7 documenta una variante concreta que puede compararse frente al ajuste estandar en experimentos controlados.
- Generacion de borradores de resumenes de documentos contables: como base para un sistema de extraccion asistida, con revision humana obligatoria dado el riesgo de alucinacion.
- Benchmark interno de inferencia en BF16: los pesos safetensors y los checksums SHA256 permiten montar pruebas de rendimiento y verificacion de integridad en entornos de evaluacion.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Precision in-domain (FinQA) | 70,59% | Validacion de entrenamiento, media de tres semillas |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,4 GB de pesos, por lo que se necesitan del orden de 18-20 GB de VRAM contando cache KV y overhead.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para BF16; en GPUs de 16 GB seria necesario cuantizar.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en BF16; en RTX 4080/3080 (16 GB) requeriria cuantizacion a 8 bits o 4 bits, no documentada en el repo.
- Opciones de despliegue: transformers (metodo de carga documentado en la model card), y en principio vLLM, TGI o llama.cpp si se generan pesos GGUF a partir del safetensors; no se proporcionan recetas para estas herramientas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-FinQA-Alpha0.7-step150 | 8.190.735.360 | no disponible | 70,59% in-domain (FinQA) | Apache 2.0 | Hugging Face (12 descargas) |
| Qwen/Qwen3-8B (base) | 8.190.735.360 | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Otras variantes FinQA sobre modelos de ~8B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa posible es frente al modelo base Qwen3-8B, que comparte arquitectura, parametros y licencia; el ajuste anade especializacion en FinQA a costa de posibles regresiones fuera de dominio, no medidas en la informacion disponible.

## Limitaciones y advertencias

- Modelo experimental con muy poca traccion (12 descargas, 0 likes) y sin evaluacion externa ni revision por pares.
- La unica metrica reportada (70,59%) proviene de la validacion del propio entrenamiento, no de un conjunto de test independiente, por lo que puede estar sesgada al alza.
- Riesgo de alucinacion en cifras financieras: no hay datos sobre calibracion ni sobre comportamiento fuera de dominio FinQA.
- Idiomas no declarados; no se garantiza un buen rendimiento en castellano ni en otros idiomas distintos del entrenado.
- Longitud de contexto no documentada en esta ficha; conviene verificarla en la model card de Qwen3-8B antes de usarlo con documentos largos.
- Metodologia de entrenamiento poco detallada (se desconoce si es full fine-tuning o adaptadores, y la composicion exacta de MMOPD Finance).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario debe asumir la responsabilidad de validar el modelo en su dominio concreto.
- No se documentan cuantizaciones oficiales ni recetas de despliegue para vLLM, llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PGRG/Qwen3-8B-FinQA-Alpha0.7-step150
- Modelo base Qwen/Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
