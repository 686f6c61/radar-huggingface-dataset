# Praha-Labs/Qwen3.5-9B-TikZ-SFT-RFT-DPO-GDPO

## Resumen

Qwen3.5-9B-TikZ-SFT-RFT-DPO-GDPO es un modelo denso de 9.653.104.368 parametros (aproximadamente 9,65B) especializado en la generacion de codigo TikZ y LaTeX a partir de descripciones en lenguaje natural. Lo desarrolla Praha-Labs como destilacion de su modelo "champion" de 35B MoE (Qwen3.6-35B-A3B con GDPO v3), con el objetivo de trasladar la calidad de un modelo grande a un tamano desplegable en hardware mas modesto. Parte del modelo base Qwen/Qwen3.5-9B y se entrena mediante un pipeline de tres etapas que combina SFT, RFT, DPO y GDPO.

El modelo resuelve un nicho muy concreto: la generacion automatica de diagramas TikZ correctos, compilables y sin solapamientos. Para ello el pipeline de entrenamiento usa senales de recompensa verificables en CPU (compilacion con pdflatex, deteccion de solapamientos y evaluacion por un modelo juez Gemma-4-26B), lo que reduce la dependencia de datos anotados manualmente. Es relevante porque demuestra que tecnicas de RL con recompensas programaticas pueden llevar a un modelo de 9B cerca del rendimiento de un MoE de 35B en una tarea de generacion estructurada.

La ficha se basa en la model card publicada por el autor; no se dispone de informacion adicional sobre composicion del dataset, idiomas o detalles de arquitectura interna del modelo base mas alla de lo indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-9B) |
| Parametros totales | 9.653.104.368 (aprox. 9,65B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del transformer denso Qwen/Qwen3.5-9B. Sobre esa base, Praha-Labs aplica un pipeline de cuatro etapas: Stage 0 (SFT) sobre el dataset DaTikZ-V4-Instruct-422K; Stage 1 (RFT) con rejection fine-tuning sobre 14.169 trazas verificadas en CPU con 0 solapamientos y validadas por Gemma-4-26B, destiladas del modelo champion de 35B; Stage 2 (DPO v2) con DPO on-policy controlado por longitud y ponderado por bucles, sobre 12.000 pares con lr=8e-6, beta=0.2 y rpo_alpha=0.5; y Stage 3 (GDPO) con 200 pasos de Group-Decoupled Policy Optimization on-policy (beta=0.02, G=8, lr=1.5e-5) sobre una mezcla disjunta 50/50 de DaTikZ Pool B y prompts sinteticos out-of-distribution en lenguaje natural.

La innovacion tecnica principal es el uso de recompensas verificables en CPU: compilacion real con pdflatex, un detector de solapamientos (overlap_detector) y un modelo juez (Gemma-4-26B). Esto permite optimizar directamente la compilabilidad y la calidad geometrica del TikZ generado, no solo la similitud textual. El entrenamiento se valida con tres familias de evaluadores, manteniendo Qwen3.8-27B e Inkling-2-Mini estrictamente fuera de todo el proceso de entrenamiento, filtrado y senales de recompensa.

## Capacidades

- Generacion de codigo TikZ y LaTeX a partir de descripciones en lenguaje natural.
- Produccion de diagramas compilables con pdflatex (95,3% de compilacion en el benchmark del autor).
- Control de solapamientos geometricos (29,5% de respuestas con solapamiento detectado, la cifra mas baja de la familia).
- Reduccion de bucles en el codigo generado (0,2% de bucles, frente al 4,0% del 35B SFT).
- Generacion de diagramas a partir de prompts out-of-distribution en lenguaje natural (entrenado explicitamente con prompts sinteticos OOD).
- Capacidades generales del modelo base Qwen3.5-9B heredadas por fine-tuning (no documentadas en la model card).
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas.

## Casos de uso

- Generacion automatica de diagramas tecnicos en documentacion: el modelo convierte descripciones textuales de arquitecturas, flujos o redes en codigo TikZ compilable, util para mantener documentacion tecnica versionada en LaTeX.
- Creacion de figuras para articulos academicos: investigadores pueden describir la figura deseada y obtener codigo TikZ editable, con bajo riesgo de solapamientos y bucles, lo que reduce el ciclo de iteracion manual.
- Integracion en pipelines de CI/CD de documentacion: al producir codigo compilable en el 95,3% de los casos, puede insertarse en un flujo que compile y valide automaticamente las figuras generadas antes de publicar.
- Asistente para editores LaTeX: sugerencias de diagramas dentro de entornos como Overleaf o editores locales, aprovechando que el modelo parte de una base de 9B desplegable en hardware mas modesto que el champion de 35B.
- Generacion de diagramas de flujo y esquemas de procesos: a partir de prompts en lenguaje natural OOD, el modelo produce representaciones TikZ de procesos de negocio o flujos de datos.
- Prototipado rapido de figuras en ensenanza: docentes pueden describir un concepto y obtener una figura TikZ lista para incluir en apuntes o presentaciones, con la posibilidad de editar el codigo generado.
- Destilacion y experimentacion con RL: el modelo sirve como referencia reproducible de un pipeline SFT-RFT-DPO-GDPO con recompensas verificables, util para investigadores que quieran replicar la metodologia en otras tareas de generacion estructurada.

## Benchmarks y rendimiento

Resultados publicados por el autor en su benchmark de 3 familias (150 prompts x 3 muestras = 450 respuestas por modelo). Qwen3.8-27B e Inkling-2-Mini se mantuvieron estrictamente fuera de entrenamiento, filtrado y senales de recompensa.

| Modelo | Compilado ↑ | Gate pass ↑ | Bucles ↓ | Solapamiento ↓ | Gemma-4-26B ↑ | Qwen3.8-27B ↑ | Inkling-2-Mini (rew) ↑ | Inkling-2-Mini (faith) ↑ | Media 3 familias ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 35B SFT | 89,1% | 82,2% | 4,0% | 41,4% | 0,545 | 0,602 | 0,602 | 0,666 | 0,583 |
| 35B Champ (GDPO v3) | 93,3% | 91,3% | 0,9% | 35,3% | 0,698 | 0,779 | 0,749 | 0,820 | 0,742 |
| Stage 0: 9B SFT | 81,1% | 75,8% | 8,4% | 42,6% | 0,468 | 0,538 | 0,549 | 0,617 | 0,518 |
| Stage 1: 9B RFT | 90,7% | 89,1% | 5,6% | 34,2% | 0,656 | 0,726 | 0,722 | 0,788 | 0,701 |
| Stage 2: 9B DPO v2 | 93,8% | 91,8% | 2,2% | 33,4% | 0,647 | 0,736 | 0,725 | 0,795 | 0,703 |
| Stage 3: 9B GDPO (este modelo) | 95,3% | 93,6% | 0,2% | 29,5% | 0,676 | 0,762 | 0,752 | 0,823 | 0,730 |

El modelo final supera en compilacion, gate pass, bucles y solapamiento a todas las etapas intermedias y al 35B SFT, y se acerca al 35B Champion en la media de las tres familias (0,730 frente a 0,742).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa por el tamano (9,65B parametros), en FP16 requeriria aproximadamente 19,3 GB de pesos mas overhead de activaciones y cache KV; en cuantizacion de 8 bits, unos 10 GB; en 4 bits, unos 5-6 GB. Estas cifras son estimaciones genericas, no datos del autor.
- GPU recomendadas: no documentadas por el autor. Por tamano, una GPU con 24 GB (RTX 4090, L4, A10) podria alojar el modelo en FP16 con margen limitado; A100/H100 son adecuadas para FP16 con contexto largo.
- Cabe en consumer GPU: previsiblemente si, en cuantizaciones de 8 o 4 bits en GPUs de 12-16 GB o superiores; no confirmado por el autor.
- Opciones de despliegue: no documentadas. Al publicarse solo en safetensors, seria necesario convertir a GGUF para llama.cpp/Ollama o usar vLLM/TGI con los pesos originales; no se confirma compatibilidad.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Compilado (benchmark autor) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen3.5-9B-TikZ-SFT-RFT-DPO-GDPO | 9,65B denso | no disponible | 95,3% | apache-2.0 | Hugging Face |
| Qwen3.6-35B-A3B (35B Champ GDPO v3) | 35B MoE (A3B) | no disponible | 93,3% | no disponible | modelo interno del autor, no publicado como checkpoint en la informacion disponible |
| Qwen3.5-9B (base) | 9B denso | no disponible | no evaluado en este benchmark | apache-2.0 (heredada) | Hugging Face |

No se dispone de datos de benchmarks de modelos TikZ comparables de terceros en la informacion proporcionada. La comparativa se limita a las variantes de la propia familia del autor.

## Limitaciones y advertencias

- Especializacion estrecha: el fine-tuning esta orientado a TikZ/LaTeX; no hay evidencia de que conserve plenamente las capacidades generales del Qwen3.5-9B base, y el autor no las evalua.
- Riesgo de alucinacion: aunque el 95,3% compila, un 4,7% de las respuestas no compila y un 29,5% presenta solapamientos detectados; en produccion es necesario validar con pdflatex y un detector de solapamientos.
- Sesgos conocidos: no documentados en la model card.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles; el entrenamiento parece centrado en prompts en ingles (dataset DaTikZ y prompts sinteticos), sin confirmacion.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B y de los datasets de entrenamiento (DaTikZ-V4-Instruct-422K) antes de un despliegue comercial.
- Dependencia de evaluadores: parte de las senales de recompensa provienen de Gemma-4-26B, lo que puede introducir sesgos del juez en el estilo de las salidas.
- Sin senal de adopcion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por terceros.
- Modelo reciente (creado el 2026-12-03): no hay historial de mantenimiento ni issues documentados.

## Enlaces

- Hugging Face: https://huggingface.co/Praha-Labs/Qwen3.5-9B-TikZ-SFT-RFT-DPO-GDPO
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de SFT citado: https://huggingface.co/datasets/Praha-Labs/DaTikZ-V4-Instruct-422K
- Paper, blog, repositorio o demo: no disponibles en la informacion proporcionada.
