# ryanpavlicek/pyaegean-grc-gemma4-12b-gguf

## Resumen

pyaegean-grc-gemma4-12b-gguf es un modelo de traduccion filologica de griego antiguo a ingles desarrollado por ryanpavlicek como parte del proyecto pyaegean. Se construye mediante fine-tuning del modelo base google/gemma-4-12B-it y se distribuye en formato GGUF para inferencia local. Con 11.938.807.856 parametros (aproximadamente 12B), el modelo cubre nueve dominios del griego antiguo: papiros documentales e inscripciones en piedra, verso arcaico/epico, drama atico clasico, historia y prosa, filosofia y oratoria, prosa tecnica y medica, patristica, Septuaginta y koiné del Nuevo Testamento.

La version v2 incorpora un corpus con licencia abierta de 108.527 pares alineados sobre 3.123 obras y documentos (6,27 millones de palabras griegas), sin datos NonCommercial. Destaca por su vocabulario BPE nativo de 8.192 tokens para griego politonico (270.336 tokens totales), con embeddings split-tied que logran 1,17 tokens por palabra en Juan 1:1 y 1,50 en prosa atica, manteniendo un round-trip Unicode exacto del 100% dentro de llama.cpp y cero IDs extendidos en ingles.

El modelo resuelve un problema especifico de nicho: la traduccion filologica precisa de griego antiguo con fundamento en analisis morfologico (parse-grounded), ofreciendo conmutacion de estilo entre ingles moderno claro e ingles literario tradicional, ademas de notas de estudio gramaticales en ingles llano. Su relevancia actual radica en que permite ejecutar esta tarea en GPU de consumo (desde 8 GB de VRAM con cuantizacion Q4_K_M) y se integra con la herramienta pyaegean.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-12B-it, fine-tuning) |
| Parametros totales | 11.938.807.856 (~12B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF); BF16 merge disponible para conversion |
| Idiomas soportados | grc (griego antiguo), en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors BF16 para el merge previo) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de google/gemma-4-12B-it, un transformer de aproximadamente 12B parametros. El autor no detalla la arquitectura interna del base (numero de capas, dimensiones de atencion, mecanismo de atencion), por lo que se asume la del modelo original de Google, no disponible en esta ficha.

El entrenamiento se realizo sobre un corpus v2 de 108.527 pares alineados griego-ingles procedentes de 3.123 obras y documentos, con 6,27 millones de palabras griegas y cero datos con licencia NonCommercial. El corpus expande la v1 con papiros documentales e inscripciones (HGV/DC3, IAph2007, IOSPE), las 19 obras supervivientes de Euripides mas Esquilo y Sofocles, patristica ampliada (Eusebio, Hechos primitivos, Padres Apostolicos, Basilio), Filon, Sexto Empirico, Aristoteles, Polibio y un registro tecnico/medico/cientifico dedicado.

Las innovaciones tecnicas destacables incluyen: vocabulario BPE nativo de 8.192 tokens para griego politonico con embeddings split-tied (270.336 tokens totales); conmutacion de estilo explicita (Clear Modern English frente a Traditional/Literary English) con solo 0,8% de fuga arcaica en pasajes modernos; notas de estudio gramaticales en ingles llano con 27/27 formatos limpios y cero fugas de etiquetas UD; y evaluacion con grounding en grc-joint-v4 mas Autenrieth, Middle Liddell y Dodson. El merge BF16 paso 4/4 de paridad exacta de logits top-1 (peor diferencia absoluta de 1,375) antes de la conversion a GGUF con ggml-org/llama.cpp.

## Capacidades

- Traduccion de griego antiguo a ingles en nueve dominios: papiros documentales, epigrafia, verso epico/arcaico, drama atico, historia y prosa, filosofia y oratoria, prosa tecnica y medica, patristica, Septuaginta y koiné del Nuevo Testamento.
- Traduccion fundamentada en analisis morfologico (parse-grounded) mediante grounding con grc-joint-v4, Autenrieth, Middle Liddell y Dodson.
- Conmutacion de estilo de traduccion: ingles moderno claro o ingles literario tradicional, controlable mediante instruccion explicita.
- Generacion de notas de estudio gramaticales en ingles llano, con formato estructurado y sin fugas de etiquetas UD.
- Procesamiento de griego politonico con tokenizacion BPE nativa y round-trip Unicode exacto del 100%.
- Capacidad conversacional (etiqueta conversational en el Hub), con soporte de modo de razonamiento desactivable (enable_thinking=false en llama-server).
- Capacidad multilingue limitada a griego antiguo e ingles.
- No se menciona soporte de tool calling, function calling ni vision en la informacion disponible.

## Casos de uso

- Traduccion de papiros documentales y epigrafia: el modelo rinde especialmente en el registro documentary (chrF++ 55,67 / BLEU 29,12 en la evaluacion bloqueada), por lo que es adecuado para transcribir y traducir contratos, cartas y decretos sobre papiro o piedra con vocabulario tecnico especifico.
- Edicion filologica de drama atico: con 19 obras de Euripides, Esquilo y Sofocles en el corpus, puede asistir en la traduccion de coros y dialogos con registro literario tradicional, util para ediciones academicas.
- Analisis de textos patristicos: el registro patristic obtiene chrF++ 54,81 / BLEU 27,36, adecuado para traducir a los Padres de la Iglesia manteniendo terminologia teologica consistente.
- Estudio de la Septuaginta y koiné del Nuevo Testamento: el modelo cubre ambos dominios con vocabulario BPE optimizado (1,17 tokens/palabra en Juan 1:1), util para trabajo exegetico y comparativo entre versiones.
- Generacion de notas de estudio para estudiantes: las notas gramaticales en ingles llano (27/27 sin truncamientos en la prueba bloqueada) permiten crear material didactico de griego antiguo a partir de pasajes concretos.
- Procesamiento de prosa tecnica y medica: el registro technical (chrF++ 50,37 / BLEU 20,01) lo hace adecuado para traducir tratados medicos y cientificos de la Antiguedad con terminologia especializada.
- Despliegue local en flujos de investigacion: al ejecutarse en GPU de consumo desde 8 GB de VRAM, puede integrarse en pipelines de investigacion en humanidades digitales sin enviar textos a servicios en la nube.

## Benchmarks y rendimiento

Evaluacion one-shot bloqueada (n = 360, 40 pasajes x 9 registros sobre 60 obras no vistas), con llama-server --jinja, decodificacion greedy (temperatura 0, max_tokens 640), razonamiento desactivado y grounding activo (grc-joint-v4 + Autenrieth / Middle Liddell / Dodson):

| Modelo (GGUF) | chrF++ / BLEU sin grounding | chrF++ / BLEU con grounding | Sondas de gramatica (grounded) | Fuga arcaica en moderno | Notas de estudio (27) | Velocidad (L4) |
|---|---:|---:|---:|---:|---:|---:|
| google/gemma-4-12B-it stock (Q4_K_M) | 42,07 / 13,97 | 42,28 / 13,87 | 83,5% | 0,4% | 27/27 (6 trunc.) | 56,1 tok/s |
| pyaegean v1 (Q5_K_M) | 46,40 / 18,95 | 46,88 / 19,36 | 92,3% | 1,7% | n/a | 56,5 tok/s |
| pyaegean v2 (Q4_K_M) | 46,83 / 19,88 | 46,45 / 19,91 | 96,7% | 0,4% | 26/27 (0 trunc.) | 60,3 tok/s |
| pyaegean v2 (Q5_K_M, por defecto) | 47,38 / 20,37 | 48,13 / 21,30 | 96,7% | 0,8% | 27/27 (0 trunc.) | 55,4 tok/s |
| pyaegean v2 (Q8_0) | 47,35 / 20,54 | 47,74 / 21,46 | 96,7% | 0,0% | 27/27 (0 trunc.) | 44,5 tok/s |

Desglose por registro en locked_test_360 (grounded, chrF++ / BLEU):

| Registro (40 pasajes no vistos) | Gemma 4 stock Q4_K_M | pyaegean v1 Q5_K_M | pyaegean v2 Q5_K_M | v2 vs stock | v2 vs v1 |
|---|---:|---:|---:|---:|---:|
| Documentary (papiros/epigrafia) | 42,28 / 13,42 | 44,56 / 16,90 | 55,67 / 29,12 | +13,39 / +15,70 | +11,11 / +12,22 |
| Drama | 36,38 / 6,58 | 37,98 / 8,80 | 39,66 / 11,03 | +3,28 / +4,45 | +1,68 / +2,23 |
| Technical (medico/cientifico) | 44,91 / 14,04 | 49,19 / 18,14 | 50,37 / 20,01 | +5,46 / +5,97 | +1,18 / +1,87 |
| Patristic (Padres de la Iglesia) | 49,69 / 20,18 | 53,84 / 26,38 | 54,81 / 27,36 | +5,12 / +7,18 | +0,97 / +0,98 |
| Epic Verse | 40,07 / 8,47 | 45,69 / 13,... | no disponible | no disponible | no disponible |

Nota: la informacion proporcionada se corta en la fila Epic Verse; no se dispone de los valores completos de los registros restantes (epic verse, historia/prosa, filosofia/oratoria, Septuaginta, koiné). El autor reporta cero salidas vacias en las 1.125 salidas de DEV y test bloqueado con v2 Q5_K_M y cero fugas de plantilla o de etiquetas think en todos los modelos.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (v2): Q4_K_M 6,90 GiB (GPU de 8 GB VRAM o 16 GB de memoria unificada); Q5_K_M 7,98 GiB (GPU de 10-12 GB VRAM o 16 GB unificada, recomendado por defecto); Q6_K 9,14 GiB (GPU de 12-16 GB VRAM o 24 GB unificada); Q8_0 11,83 GiB (GPU de 16-24 GB VRAM o 32 GB+ unificada, referencia casi sin perdida).
- GPU recomendadas: el autor cita GPU de 8 GB VRAM como minimo para Q4_K_M; la velocidad medida se realizo en una NVIDIA L4 (55,4 tok/s con Q5_K_M grounded). No se mencionan A100, H100 ni RTX 4090 en la informacion disponible, aunque por tamano caben en todas ellas.
- Cabe en GPU de consumo: si, desde 8 GB de VRAM con Q4_K_M (por ejemplo, RTX 3060 8 GB o superiores).
- Opciones de despliegue: llama.cpp (llama-server --jinja, con soporte de plantilla Jinja y modo thinking desactivable), integracion con la libreria pyaegean (>= 0.85.0 para v2), endpoints compatibles (tag endpoints_compatible). No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: 60,3 tok/s (Q4_K_M), 55,4 tok/s (Q5_K_M), 44,5 tok/s (Q8_0) en NVIDIA L4 con grounding; 56,1 tok/s para el modelo stock Q4_K_M y 56,5 tok/s para v1 Q5_K_M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | chrF++ / BLEU grounded | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pyaegean-grc-gemma4-12b v2 (Q5_K_M) | ~12B | no disponible | 48,13 / 21,30 | apache-2.0 | GGUF en Hugging Face |
| google/gemma-4-12B-it (stock, Q4_K_M) | ~12B | no disponible | 42,28 / 13,87 | no disponible en esta ficha | Hugging Face |
| pyaegean v1 (Q5_K_M) | ~12B | no disponible | 46,88 / 19,36 | apache-2.0 | GGUF en el mismo repo (compatibilidad) |

No se dispone de otros modelos comparables de traduccion de griego antiguo en la informacion proporcionada. La comparativa se limita al modelo base sin fine-tuning y a la version anterior del propio modelo, que muestran una mejora de +5,85 chrF++ y +7,43 BLEU sobre el stock en la configuracion grounded.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo de traduccion de nicho, el riesgo de sesgo de dominio (sobrerrepresentacion de ciertos autores o registros del corpus) no esta cuantificado.
- Riesgo de alucinacion: no se reportan tasas de alucinacion; el uso de grounding morfologico reduce el riesgo, pero la evaluacion se realizo con grounding activo y no se ofrecen cifras sin el.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible; el modelo solo cubre griego antiguo e ingles, sin soporte de otros idiomas.
- Restricciones de licencia: licencia apache-2.0, que permite uso comercial; el corpus de entrenamiento se declara libre de datos NonCommercial, pero el modelo base google/gemma-4-12B-it tiene su propia licencia que debe verificarse antes de uso comercial.
- Caveats para produccion: la evaluacion se hizo con decodificacion greedy (temperatura 0) y razonamiento desactivado; el rendimiento con muestreo o con thinking activado no esta documentado. La fuga arcaica en pasajes modernos es del 0,8% con Q5_K_M (0,4% con Q4_K_M, 0,0% con Q8_0), relevante si se exige ingles moderno estricto. Los resultados por registro solo estan completos para documentary, drama, technical y patristic en la informacion disponible. El repo ocupa 77,0 GB por incluir los cuatro GGUF de v2 y los cuatro historicos de v1, lo que hay que tener en cuenta al descargar.

## Enlaces

- Hugging Face: https://huggingface.co/ryanpavlicek/pyaegean-grc-gemma4-12b-gguf
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio pyaegean: https://github.com/ryanpavlicek/pyaegean
- llama.cpp (upstream usado para conversion): https://github.com/ggml-org/llama.cpp
- Manifiesto del test bloqueado: https://huggingface.co/ryanpavlicek/pyaegean-grc-gemma4-12b-gguf/blob/main/locked_test_v2_balanced_360.manifest.json
- Recibo de merge BF16: https://huggingface.co/ryanpavlicek/pyaegean-grc-gemma4-12b-gguf/blob/main/merge_receipt_v2.json
