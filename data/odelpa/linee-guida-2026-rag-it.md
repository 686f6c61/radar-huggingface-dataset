# odelpa/linee-guida-2026-rag-it

## Resumen

`odelpa/linee-guida-2026-rag-it` no es un modelo de lenguaje en sentido estricto, sino un paquete reproducible que combina una pipeline de generacion aumentada por recuperacion (RAG) con un corpus indexado de 773 abstracts de guias clinicas y documentos de consenso publicados en 2026 bajo licencia CC BY 4.0 en Europe PMC. El autor, odelpa, publica conjuntamente el indice documental, el codigo de la pipeline, el conjunto de preguntas de evaluacion y los resultados item por item, lo que permite verificar de forma independiente cada cifra reportada.

El componente generativo es MedGemma-27B text-it en cuantizacion GGUF Q4_K_M, un modelo medico de Google sujeto a los terminos HAI-DEF. El paquete no redistribuye pesos: el Modelfile de Ollama apunta al modelo base alojado en `unsloth/medgemma-27b-text-it-GGUF`, de modo que el usuario descarga y acepta los terminos de Google por separado. La innovacion metodologica es un gate de confianza que decide cuando activar el contexto recuperado, calibrado exclusivamente sobre el split de desarrollo.

El interes actual reside en su enfoque de evaluacion: mide la capacidad de incorporar conocimiento posterior al corte de entrenamiento (guias de 2026) mediante recuperacion BM25 sobre abstracts, con un diseno "a libro abierto" que aisla la recuperacion y el uso de informacion nueva frente a la competencia clinica general. Los resultados reportados muestran una mejora de +25,95 puntos porcentuales en el split de test con el gate activo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline RAG (retrieval BM25 + gate de confianza + prompt) sobre LLM MedGemma-27B text-it |
| Parametros totales | 27 000 millones (modelo base MedGemma-27B); el paquete no contiene pesos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica referenciada) |
| Idiomas soportados | italiano, ingles (fuentes del corpus en ingles) |
| Licencia | Apache-2.0 para codigo y paquete; modelo base bajo HAI-DEF ToU; corpus CC BY 4.0 |
| Formato de pesos | GGUF (via Ollama); el paquete no incluye pesos |

## Arquitectura y entrenamiento

El paquete no entrena ningun modelo. La arquitectura efectiva es una pipeline de recuperacion y aumento de prompt: un indice BM25 construido sobre 773 abstracts de guias y consensos de 2026 (con metadatos y atribucion por documento, en `documents.jsonl` y `chunks.jsonl`), un recuperador que devuelve fragmentos, y un gate de confianza con umbrales `(t_r, t_c, t_n) = (0,6; 0,7; 1,01)` calibrados solo sobre el split de desarrollo (86 items). El gate decide si se inyecta contexto recuperado en el prompt antes de invocar a MedGemma-27B Q4_K_M.

El modelo base MedGemma-27B text-it es un transformer de 27 000 millones de parametros ajustado para dominio medico por Google, con terminos de uso especificos (HAI-DEF). El autor no documenta en esta ficha el numero de tokens de entrenamiento ni la composicion del dataset del modelo base. La innovacion tecnica destacable es el diseno de evaluacion: preguntas generadas por MedGemma a temperatura 0 a partir de abstracts presentes en el indice, retenidas solo si el modelo, con el abstract delante, elige la respuesta esperada, lo que mide recuperacion de conocimiento post-corte y no competencia clinica.

## Capacidades

- Recuperacion de informacion sobre un corpus cerrado de abstracts de guias clinicas de 2026 mediante BM25.
- Generacion de respuestas de opcion multiple (A-D) condicionadas a contexto recuperado.
- Gate de confianza que decide dinamicamente si activar el contexto recuperado.
- Trazabilidad de fuentes: la interfaz Gradio incluida muestra las fuentes de cada respuesta.
- Evaluacion reproducible: script `evaluate.py` y conjuntos de preguntas dev (86) y test (131) publicados.
- Soporte de despliegue local via Ollama con Modelfile incluido.
- Capacidades multilingues limitadas a italiano e ingles segun metadatos; el corpus fuente esta en ingles.
- No soporta tool calling, agentes multi-paso ni vision de forma documentada en este paquete.

## Casos de uso

- Evaluacion de RAG sobre conocimiento post-corte: el paquete permite reproducir el experimento completo con `python evaluate.py test ../dataset/chunks.jsonl` y verificar la mejora de +25,95 puntos en test, util para investigar actualizacion de conocimiento en LLM medicos.
- Investigacion metodologica sobre gates de confianza: los umbrales calibrados en dev y el codigo del gate permiten estudiar cuando la recuperacion aporta valor frente a respuestas sin contexto.
- Auditoria de pipelines RAG clinicas: el corpus con atribucion por documento y el fichero `license_check_europepmc_20261026.json` sirven como plantilla de verificacion de licencias en corpus medicos.
- Prototipado de asistentes de consulta de guias: la interfaz Gradio que muestra fuentes permite demostrar flujos de consulta documental con trazabilidad, siempre como herramienta informativa y no diagnostica.
- Docencia en NLP clinico: los splits dev/test, las preguntas y los resultados item por item permiten construir ejercicios de evaluacion estadistica (SE apareada, z-score) sobre sistemas RAG.
- Benchmarking de recuperadores: el hit@1 de 0,992 sobre el corpus sirve como referencia para comparar otros recuperadores (densos frente a BM25) sobre el mismo indice.
- Estudio de cuantizacion: la configuracion Q4_K_M de un modelo de 27 000 millones permite medir el impacto de la cuantizacion en tareas de comprension de contexto recuperado.

## Benchmarks y rendimiento

Resultados reportados por el autor (MedGemma-27B Q4, base frente a base+RAG):

| Conjunto | n | Base | Base + RAG (gate) | Base + RAG (siempre activo) |
|---|---|---|---|---|
| dev (calibracion del gate) | 86 | 0,744 | 0,977 | 0,977 |
| test (ejecutado una vez) | 131 | 0,649 | 0,908 | 0,947 |

Metricas adicionales en test: delta de +25,95 puntos porcentuales, error estandar apareada de 4,28 puntos, z = 6,07 (37 respuestas correctas mas, 3 menos). Retrieval hit@1 de 0,992; tasa de fallo de parseo (parse_fail) de 0. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un modelo de 27 000 millones en Q4_K_M requiere aproximadamente 16-18 GB de VRAM solo para pesos, mas overhead de contexto, aunque el autor no publica cifras.
- GPU recomendadas: no especificadas por el autor; por tamano, una GPU de 24 GB (RTX 4090, A10G, L4 en configuraciones con offload) seria el minimo practico para Q4_K_M.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) con Q4_K_M; no confirmado en la informacion disponible.
- Opciones de despliegue: Ollama (via Modelfile incluido), llama.cpp (formato GGUF) y Gradio (esqueleto en `space/`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| linee-guida-2026-rag-it (este paquete) | 27 000 M (base) | no disponible | RAG BM25 + gate sobre MedGemma-27B | Apache-2.0 (paquete); HAI-DEF (base) | Hugging Face, Ollama |
| MedGemma-27B text-it | 27 000 M | no disponible | LLM medico base | HAI-DEF ToU | Hugging Face (Google) |
| MedGemma-27B text-it GGUF (unsloth) | 27 000 M | no disponible | Cuantizacion del base | HAI-DEF ToU | Hugging Face |
| Otros sistemas RAG medicos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas RAG equivalentes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un dispositivo medico: el autor declara explicitamente que no debe usarse para diagnostico, terapia ni decisiones clinicas.
- Test "a libro abierto": las preguntas se generaron a partir de abstracts presentes en el indice y se retuvieron solo si el modelo acertaba con el abstract delante; mide recuperacion de informacion nueva, no competencia clinica general.
- Las preguntas no han sido revisadas por clinicos y algunas guias del corpus no son clinicas (metodologia, bioinformatica).
- Solo se indexan abstracts, no texto completo; el formato es opcion multiple A-D y las fuentes estan en ingles.
- El split de test se ejecuto una sola vez; el preprint no ha pasado revision por pares.
- Restricciones vinculantes HAI-DEF ToU §3.2: prohibido el uso que pueda llevar a una autoridad regulatoria a considerar a Google fabricante de un dispositivo medico, y los usos de la Prohibited Use Policy.
- El paquete no contiene pesos: el usuario debe descargar MedGemma-27B y aceptar los terminos de Google por separado.
- Riesgo de alucinacion inherente al modelo base, mitigado parcialmente por la visualizacion de fuentes pero no eliminado.
- Las respuestas generadas por MedGemma en `code/data/` no han sido revisadas por clinicos; quien las reutilice asume la responsabilidad (§3.3).
- Sesgos conocidos del modelo base no documentados en esta ficha.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/odelpa/linee-guida-2026-rag-it
- Repositorio de indice (dataset): https://huggingface.co/datasets/odelpa/linee-guida-2026-rag-it-index
- Modelo base GGUF: https://huggingface.co/unsloth/medgemma-27b-text-it-GGUF
- Preprint en Zenodo: https://doi.org/10.5281/zenodo.23664674
- Terminos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Prohibited Use Policy HAI-DEF: https://developers.google.com/health-ai-developer-foundations/prohibited-use-policy
- Explicacion divulgativa (PDF en el repo): paper/divulgativa.pdf
- Preprint (PDF en el repo): paper/linee-guida-2026-rag-it_preprint.pdf
