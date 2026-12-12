# Suvir-Misra/Nyaya-Qwen4-35B-A3B-39Domain-MoE

## Resumen

Nyaya-Qwen4-35B-A3B-39Domain-MoE es un modelo de lenguaje especializado en derecho indio, publicado por Suvir-Misra y derivado del checkpoint cuantizado a 4 bits `mlx-community/Qwen4-35B-A3B-4bit-text`. El modelo parte de una arquitectura Qwen4 MoE con 55.518 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, y anade un nucleo de razonamiento juridico compartido de 24 capas junto con 39 expertos LoRA especificos de dominio (GST, banca, derecho penal, arbitraje, maritimo, RERA, SEBI, PMLA, impuesto sobre la renta, aduanas, entre otros).

El problema que aborda es el razonamiento juridico especializado en el ordenamiento indio, incluyendo las reformas penales de 2023 (BNS, BNSS y BSA). Lo hace combinando ajuste supervisado con estrategia mixta sobre ocho fuentes decontaminadas, promediado de checkpoints con SWA, DPO anclado a referencias, entrenamiento negativo y WiSE-FT, ademas de un enrutador de dominios que fusiona el nucleo con el experto correspondiente.

Su relevancia actual radica en que integra recuperacion auditable de estatutos y jurisprudencia mediante NyayaColdStore, un almacen editable en JSONL, lo que permite trazar las fuentes de cada respuesta. El modelo se distribuye unicamente en formato MLX de 4 bits para Apple Silicon, con licencia Apache 2.0 y soporte exclusivo de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4MoeForConditionalGeneration) con nucleo IRAC compartido de 24 capas y 39 expertos LoRA de dominio |
| Parametros totales | 55.518.000.128 (aproximadamente 55,5 mil millones) |
| Parametros activos | Aproximadamente 3 mil millones (variante A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); el checkpoint base es de 4 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); repo de 67,0 GB |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos basado en Qwen4, con unos 55.500 millones de parametros totales y unos 3.000 millones activos por token. Sobre esa base se superpone un nucleo compartido de razonamiento juridico de 24 capas (etapa 7, `adapters_24L_stage7.safetensors`) entrenado con ajuste supervisado de estrategia mixta sobre ocho fuentes decontaminadas, promediado de checkpoints con SWA, DPO anclado a referencias, entrenamiento negativo y WiSE-FT. A este nucleo se anaden 39 adaptadores LoRA especificos de dominio, enrutados dinamicamente mediante `domain_router_39.py`, que combina coincidencia por palabras clave y semantica.

La fusion aplica un peso de 0,70 al nucleo y 0,30 al experto de dominio en las seis capas superiores, y pre-fusiona un 0,30 de la media de los 39 expertos en el checkpoint raiz independiente. El modelo incorpora ademas NyayaColdStore, un mecanismo de recuperacion de estatutos y jurisprudencia auditable y editable a partir de `coldstore/editable_store.jsonl`, pensado para flujos de generacion aumentada por recuperacion (RAG). No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre la composicion detallada del corpus.

## Capacidades

- Generacion de texto y razonamiento juridico especializado en el ordenamiento indio, con estructura IRAC (issue, rule, application, conclusion).
- Cobertura de 39 dominios legales: GST, banca, derecho penal, arbitraje, maritimo, RERA, SEBI, PMLA, impuesto sobre la renta, aduanas, entre otros.
- Recuperacion auditable de estatutos y jurisprudencia mediante NyayaColdStore, con almacen editable en JSONL.
- Enrutamiento de dominio automatico mediante palabras clave y similitud semantica (precision de enrutamiento reportada del 100 % en la suite ColdStore, 25/25).
- Razonamiento multi-paso orientado a preguntas y respuestas legales cerradas (closed-book) y aumentadas por recuperacion.
- Soporte de conversacion multi-turno (pipeline text-generation, etiqueta conversational).
- Capacidades multilingues limitadas al ingles.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Asistencia en consultas legales sobre derecho indio: el modelo responde preguntas sobre BNS, BNSS y BSA de 2023 en modo closed-book, con un 92 % de acierto en la suite GSMS-B, lo que lo hace util para primeras orientaciones y formacion interna.
- Recuperacion aumentada sobre normativa y jurisprudencia: integrado con NyayaColdStore, permite citar y auditar las fuentes estatutarias y jurisprudenciales recuperadas, adecuado para flujos donde la trazabilidad es requisito.
- Clasificacion y enrutamiento de consultas por dominio legal: el enrutador de 39 dominios permite dirigir cada consulta al experto LoRA correspondiente antes de generar la respuesta.
- Formacion y evaluacion de examenes legales: con un 61,3 % de acierto en el benchmark de examenes legales indios (46/75) y un 74,7 % de Pass@5, sirve como banco de practica y generador de preguntas razonadas.
- Analisis fiscal y regulatorio: los expertos de GST, impuesto sobre la renta, aduanas, SEBI y PMLA permiten cubrir consultas especificas de cumplimiento normativo en esas materias.
- Investigacion juridica asistida en Apple Silicon: al estar en formato MLX de 4 bits, puede ejecutarse en equipos Mac con memoria unificada suficiente para prototipos de investigacion y demostraciones locales.
- Generacion de resumenes y explicaciones de normativa para equipos no juristas: el razonamiento estructurado IRAC facilita producir explicaciones paso a paso de la regla aplicable y su aplicacion al caso.

## Benchmarks y rendimiento

| Suite de evaluacion | Resultado | Detalles |
|---|---|---|
| RAG legal multi-dominio con ColdStore (N=25) | 24/25 (96,0 %) | 100,0 % tambien en la etapa 2 |
| Preguntas y respuestas legales no vistas New-HF-100 (N=100) | 75/100 (75,0 %) | `Pravincoder/Indian_traffic_law_QA`: 20/20 (100,0 %); `yugarora2/indian-legal-generated-qa`: 39/50 (78,0 %); `CelesteImperia/Regulatory-QA`: 16/30 (53,3 %) |
| GSMS-B/Indian-Legal-QA-BNS-BNSS-BSA (N=25) | 23/25 (92,0 %) | Preguntas cerradas sobre BNS/BNSS/BSA 2023 |
| `jizzu/llama2_indian_law_v1` (sonda de test, N=20) | 17/20 (85,0 %) | Preguntas estatutarias indias en closed-book |
| `adalat-ai/indian-legal-exam-benchmark` en closed-book (N=75) | 46/75 (61,3 %) | Pico en etapa 5: 51/75 (68,0 %), 74,7 % Pass@5, `clat_pg` 76,0 % Maj@5 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 67,0 GB en formato MLX de 4 bits; se requiere memoria unificada o VRAM en ese orden de magnitud para cargar el checkpoint completo.
- GPU recomendadas: el modelo esta disenado para Apple Silicon mediante MLX, por lo que las GPU NVIDIA (A100, H100, RTX 4090) no son el objetivo del checkpoint publicado; no se documentan requisitos para CUDA.
- Compatibilidad con GPU de consumo: no disponible para tarjetas graficas de consumo convencionales; en Mac se necesita un equipo con memoria unificada suficiente (no se especifica el minimo).
- Opciones de despliegue: libreria MLX; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nyaya-Qwen4-35B-A3B-39Domain-MoE | 55,5 mil millones totales, aproximadamente 3 mil millones activos | no disponible | Derecho indio, 39 dominios, RAG con ColdStore, MLX 4 bits | Apache 2.0 | Hugging Face, solo MLX |
| Qwen4-35B-A3B (base) | 35 mil millones (aproximadamente 3 mil millones activos) | no disponible | Proposito general | no disponible | Hugging Face |
| Modelos legales indios de referencia (`jizzu/llama2_indian_law_v1`, `adalat-ai/indian-legal-exam-benchmark`) | no disponible | no disponible | Derecho indio | no disponible | Hugging Face |

La comparacion cuantitativa con alternativas no esta disponible mas alla de los resultados de las suites de evaluacion citadas en la model card.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no se documenta cobertura de otros idiomas, incluidos los idiomas oficiales de la India.
- El checkpoint esta publicado exclusivamente en formato MLX de 4 bits, lo que limita su uso a entornos Apple Silicon y complica el despliegue en infraestructura CUDA.
- No se dispone de informacion sobre la longitud de contexto, lo que impide planificar casos con documentos extensos sin pruebas previas.
- Riesgo de alucinacion en materia legal: aunque el modelo incorpora recuperacion auditable, las respuestas generadas sin ColdStore pueden contener citas o interpretaciones incorrectas.
- Sesgos potenciales derivados del corpus de entrenamiento, no documentados por el autor.
- El rendimiento en examenes legales cerrados es del 61,3 %, insuficiente para uso autonomo en asesoramiento juridico real sin supervision humana.
- No se documentan resultados de benchmarks en tareas generales (MMLU, HumanEval, GSM8K) fuera del ambito legal.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre la exactitud juridica de las respuestas recae en el integrador.
- El modelo tiene cero descargas y cero likes en el momento de la ficha, por lo que no existe validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Suvir-Misra/Nyaya-Qwen4-35B-A3B-39Domain-MoE
- Modelo base: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text
- Dataset de evaluacion `Pravincoder/Indian_traffic_law_QA`: https://huggingface.co/datasets/Pravincoder/Indian_traffic_law_QA
- Dataset de evaluacion `yugarora2/indian-legal-generated-qa`: https://huggingface.co/datasets/yugarora2/indian-legal-generated-qa
- Dataset de evaluacion `CelesteImperia/Regulatory-QA`: https://huggingface.co/datasets/CelesteImperia/Regulatory-QA
- Dataset de evaluacion `GSMS-B/Indian-Legal-QA-BNS-BNSS-BSA`: https://huggingface.co/datasets/GSMS-B/Indian-Legal-QA-BNS-BNSS-BSA
- Dataset de evaluacion `jizzu/llama2_indian_law_v1`: https://huggingface.co/datasets/jizzu/llama2_indian_law_v1
- Benchmark `adalat-ai/indian-legal-exam-benchmark`: https://huggingface.co/datasets/adalat-ai/indian-legal-exam-benchmark
