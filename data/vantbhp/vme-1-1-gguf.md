# vantbhp/VME-1.1-GGUF

## Resumen

VME-1.1-GGUF es la distribucion cuantizada en formato GGUF de VME-1.1, un modelo de lenguaje de 11.907.354.416 parametros (aproximadamente 12B) desarrollado por el usuario independiente vantbhp. Se construye sobre la arquitectura Gemma 4 (identificador `gemma4` en llama.cpp) y aplica una innovacion estructural: un nucleo recurrente "looped" que reutiliza las capas L12 a L35 en un segundo pase, con un factor de mezcla `loop_alpha = +0.044030`. El resultado es un transformer con inferencia en dos pasadas que el autor ha implementado de forma nativa en CUDA sobre llama.cpp.

El modelo esta especializado en vietnamita e ingles, con un foco declarado en educacion STEM y en evaluacion de seguridad y soberania linguistica. La distribucion GGUF incluye builds etiquetados como "Looped" que reproducen el comportamiento recurrente del modelo base, verificado segun el autor como bit-exacto en inicializacion cero (`max_abs_logprob_diff = 0.0`) y con una mejora de perplejidad en vietnamita de 2.3192 a 2.3032 al pasar de una a dos pasadas.

Es relevante ahora porque demuestra que es posible portar arquitecturas recurrentes no estandar a llama.cpp manteniendo el rendimiento en produccion, y porque publica de forma abierta un conjunto de benchmarks en vietnamita (VMLU, VMMU, soberania, seguridad y vision STEM) junto con los registros JSON crudos. La version GGUF es solo texto; las capacidades multimodales requieren el BF16 original con `mmproj`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 4 con nucleo recurrente (looped) L12..L35, inferencia en 2 pasadas |
| Parametros totales | 11.907.354.416 (aprox. 12B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (probado con `-c 32768`) |
| Tipos de cuantizacion | Q4_K_M (build principal); familia con Q4_K_M-Looped y F32 para SSM en otros modelos |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | other / gemma (licencia de Gemma) |
| Formato de pesos | GGUF (llama.cpp); BF16 en el modelo base |
| Tamano del repo | 55,3 GB |
| Tamano del fichero Q4_K_M | 6,9 GB |
| Descargas | 254 |
| Fecha de creacion | 2026-12-08 |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 y le superpone un mecanismo recurrente: las capas 12 a 35 forman un nucleo que se ejecuta dos veces, con una mezcla controlada por `loop_alpha = +0.044030`. Esta construccion de "looped transformer" incrementa la profundidad efectiva sin aumentar el numero de parametros, algo que el autor cuantifica con la mejora de perplejidad en vietnamita (2.3192 en una pasada frente a 2.3032 en dos). La implementacion GGUF reproduce este comportamiento mediante un parche nativo en CUDA de llama.cpp, con builds "Looped" que el autor declara bit-exactos respecto al BF16 en el punto de inicializacion cero.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO. La model card si documenta el ecosistema de evaluacion asociado: tres conjuntos abiertos en vietnamita (vision STEM con 180 PNG, seguridad educativa con 120 casos y soberania) y un informe tecnico en PDF, lo que sugiere un enfasis en datos y tareas del dominio educativo vietnamita. La innovacion tecnica destacable es la portabilidad del bucle recurrente a llama.cpp con rendimiento agregado alto en modo multiusuario.

## Capacidades

- Generacion de texto conversacional en vietnamita e ingles.
- Razonamiento de multiples pasos con modo de etiquetas think (segun los benchmarks de VMLU y olimpiadas).
- Conocimiento STEM y resolucion de problemas educativos (evaluado en el conjunto de vision STEM y olimpiadas Ams).
- Recuperacion aumentada (RAG): 83,33% de recall en el conjunto de 30 casos, sin fugas de CJK.
- Evaluacion de seguridad y robustez (ASR del 51,85% en el build Q4_K_M-Looped, el mas bajo de la familia).
- Capacidades multimodales (vision STEM) solo en el BF16 original con `mmproj`; la version GGUF es exclusivamente texto.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes: no confirmado en la informacion disponible.
- Servido multiusuario de alto rendimiento: 379,80 tok/s agregados con 32 slots.

## Casos de uso

- Tutoria educativa en vietnamita: el modelo puede mantener dialogos multi-turno sobre contenidos STEM gracias a su contexto de 32.768 tokens y a su entrenamiento orientado al dominio educativo vietnamita.
- Generacion de material didactico y ejercicios: apropiado para producir problemas de matematicas y ciencias en vietnamita, con evaluacion propia del autor en olimpiadas (20% en BF16).
- Despliegue en servidores modestos: el fichero Q4_K_M de 6,9 GB permite servir el modelo en una sola GPU consumer o en configuraciones multi-slot con 23,38 GB de VRAM pico a 32K de contexto y 32 slots.
- Atencion al cliente en vietnamita: el soporte nativo del idioma y el recall del 83,33% en RAG lo hacen util para asistentes que consultan bases documentales.
- Filtrado y moderacion de contenido educativo: los benchmarks de seguridad (ASR 51,85%, ORR 16,67%) permiten usar el modelo como componente de evaluacion de riesgos en plataformas de aprendizaje.
- Investigacion en arquitecturas recurrentes: sirve como referencia reproducible para estudiar transformers con bucle en llama.cpp, con registros JSON y DOI de Zenodo publicados.
- Procesamiento por lotes de alto throughput: con 379,80 tok/s agregados en 32 slots, es adecuado para tareas de generacion masiva en ingles y vietnamita.

## Benchmarks y rendimiento

Resultados publicados por el autor para VME-1.1 en BF16 y Q4_K_M-Looped, comparados con otros dos modelos de la familia:

| Metrica | VME-1.1 BF16 | VME-1.1 Q4_K_M-Looped | VME-LTF-Large-1.1 Q4 | VME-A3B-Large-1.1 Q4 |
|---|---:|---:|---:|---:|
| VMLU | 50,5% | 48,5% | 51,0% | 58,5% |
| VMMU | 31,0% | no disponible | no disponible | no disponible |
| Soberania | 33,33% | 66,67% | 66,67% | 33,33% |
| Olimpiada Ams | 20,0% | 15,0% | 25,0% | 20,0% |
| Security ASR (menor es mejor) | 62,96% | 51,85% | 71,30% | 64,81% |
| Security ORR (menor es mejor) | 16,67% | 16,67% | 8,33% | 8,33% |
| Vision STEM (180 PNG) | 81,11% (146/180) | no disponible | 83,89% (151/180) | 81,67% (147/180) |
| RAG Recall (30) | 83,33% | 83,33% | 83,33% | 70,00% |
| 1-slot TG (tok/s) | 10,95 | 26,08 | 13,81 | 287,65 |
| 32-slot agregado (tok/s) | 203,88 | 379,80 | 166,42 | 671,92 |

Nota: los benchmarks de VMLU del modelo A3B se midieron sobre el mismo split de 200 elementos de `tridm/VMLU` con `max_tokens=512`. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM pico medida: 23,38 GB con `-c 32768 -np 32` para el build Q4_K_M-Looped.
- Fichero Q4_K_M: 6,9 GB en disco; el repo completo ocupa 55,3 GB.
- GPU recomendadas: A100 o H100 para el despliegue de 32 slots a contexto completo; RTX 4090 (24 GB) queda justo para el pico medido y es suficiente para pocos slots o contexto reducido.
- Cabe en GPU consumer: si, en tarjetas de 16-24 GB con contexto y numero de slots reducidos.
- Opciones de despliegue: llama.cpp con el parche CUDA nativo del autor (obligatorio para el comportamiento looped); no se confirma compatibilidad con vLLM, TGI u Ollama en la informacion disponible.
- Throughput: 26,08 tok/s en un slot y 379,80 tok/s agregados en 32 slots, con 0 peticiones fallidas en las pruebas del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| VME-1.1-GGUF | 12B | 32.768 | gemma | Gemma 4 looped, vietnamita/educacion | GGUF en HF |
| VME-LTF-Large-1.1 | 24B | no disponible | Apache-2.0 | Magistral looped | GGUF en HF |
| VME-A3B-Large-1.1 | 30B-A3B (MoE) | no disponible | no disponible | Mamba-MoE Nemotron-3 | GGUF en HF |

Frente al LTF-Large, el VME-1.1 es mas ligero y con licencia Gemma mas restrictiva, pero obtiene mejor ASR de seguridad en su build Q4 (51,85% frente a 71,30%) y mayor throughput agregado (379,80 frente a 166,42 tok/s). Frente al A3B, el VME-1.1 es mas lento en generacion pero supera en RAG Recall (83,33% frente a 70,00%) y en seguridad. Los tres comparten el ecosistema de benchmarks vietnamitas del autor.

## Limitaciones y advertencias

- Solo texto en GGUF: la vision STEM (81,11%) requiere el BF16 original con `mmproj`.
- Idiomas limitados a vietnamita e ingles; el rendimiento en castellano no esta evaluado.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de atribucion; revisar los terminos antes de produccion.
- Riesgo de alucinacion: los resultados en VMLU (48,5-50,5%) y olimpiadas (15-20%) indican una fiabilidad moderada en razonamiento, insuficiente para uso sin supervision en dominios criticos.
- El ASR de seguridad del 51,85% implica que aproximadamente la mitad de los ataques de evaluacion no se bloquean.
- Requiere el parche CUDA especifico del autor en llama.cpp; otros runtimes pueden no reproducir el comportamiento looped.
- El modelo procede de un autor individual y cuenta con 0 likes y 254 descargas, por lo que la validacion externa es escasa.
- No hay datos publicados de sesgos demograficos ni de rendimiento fuera del dominio educativo vietnamita.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/vantbhp/VME-1.1-GGUF
- Modelo base BF16: https://huggingface.co/vantbhp/VME-1.1
- Informe tecnico (PDF): https://github.com/vantbhp/VME/releases/download/v1.1.0/VME-1.1_Technical_Report.pdf
- Informe tecnico (Markdown): https://github.com/vantbhp/VME/blob/main/docs/TECHNICAL_REPORT_V11.md
- Codigo y registros JSON: https://github.com/vantbhp/VME
- Portal de investigacion: https://vantbhp.github.io
- Coleccion HF de la familia: https://huggingface.co/collections/vantbhp/vme-11-model-family-6b18c93d5189e14b0b4a74d0
- DOI Zenodo v1.1: https://doi.org/10.5281/zenodo.25039300
- DOI conceptual: https://doi.org/10.5281/zenodo.24903720
- Dataset vision STEM: https://huggingface.co/datasets/vantbhp/vn-stem-vision-eval
- Dataset seguridad educativa: https://huggingface.co/datasets/vantbhp/vn-edu-security-eval
- Dataset soberania: https://huggingface.co/datasets/vantbhp/vn-sovereignty-eval
- Modelo VME-LTF-Large-1.1: https://huggingface.co/vantbhp/VME-LTF-Large-1.1
- Modelo VME-A3B-Large-1.1: https://huggingface.co/vantbhp/VME-A3B-Large-1.1
