# sais-org/MKB-1.5

## Resumen

MKB-1.5 (Monkey King Bang 1.5) es un modelo fundacional multimodal cientifico desarrollado por sais-org (Shanghai Academy of AI for Science). Se trata de la segunda generacion de MKB, que pasa de unos 11.000 millones a 397.130 millones de parametros totales, con unos 17.000 millones activos por token, montado sobre el backbone mixto MoE Qwen3.5-397B-A17B.

El modelo unifica en un unico backbone cuatro modalidades cientificas (proteinas, ARN, ADN y moleculas pequenas) junto con texto e imagen, e incorpora codificadores cientificos nativos para secuencias y grafos moleculares, incluyendo entradas emparejadas como ARN-proteina. Anade ademas un decodificador dedicado de texto a molecula que convierte descripciones en lenguaje natural en cadenas SMILES.

Su relevancia radica en que ofrece comprension de secuencias biologicas, prediccion de propiedades moleculares y generacion de moleculas en un solo modelo, con una media de 62,67 puntos en 20 tareas biologicas, por delante de modelos especializados como Biology-Instructions (8B) e Intern-S1-Pro (~1T). Se publica bajo licencia Apache 2.0 con pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (Qwen3.5 MoE) multimodal con codificadores cientificos nativos y decodificador texto-a-molecula |
| Parametros totales | 397,13 mil millones |
| Parametros activos | ~17 mil millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card no detalla idiomas; hereda el soporte multilingue del backbone Qwen3.5) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 150,9 GB; snapshot completo ~808 GB) |

## Arquitectura y entrenamiento

MKB-1.5 parte del backbone Qwen3.5-397B-A17B, un transformer de mezcla de expertos con ~397B parametros totales y ~17B activos por token. Sobre ese backbone se anaden codificadores cientificos nativos que representan secuencias biologicas (proteinas, ARN, ADN) y grafos moleculares, permitiendo entradas multimodales como pares ARN-proteina. Un decodificador especifico se encarga de la generacion texto-a-molecula en formato SMILES.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Se indica que la evaluacion de lenguaje y vision se realizo bajo el mismo protocolo que el backbone Qwen3.5, lo que sugiere un ajuste fino sobre el modelo base, pero no se especifican los datos concretos. Existe un informe tecnico en arXiv (2607.20557) que presumiblemente cubre estos detalles.

## Capacidades

- Comprension de secuencias de proteinas, ARN y ADN (tareas de clasificacion, regresion y prediccion de propiedades).
- Comprension de moleculas pequenas y prediccion de propiedades (lipofilicidad, solubilidad, toxicidad, entre otras).
- Generacion de moleculas: decodificador texto-a-molecula que produce cadenas SMILES a partir de descripciones en lenguaje natural.
- Comprension de entradas emparejadas intermodales, como interacciones ARN-proteina y neutralizacion anticuerpo-antigeno.
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text) y capacidades generales de lenguaje y vision heredadas del backbone.
- Razonamiento y matematicas (evaluado en AIME 2025 y MMLU-Pro).
- Soporte conversacional.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Prediccion de funciones de ARN no codificante: el modelo alcanza 93,54 de exactitud en la tarea ncRNA function, por lo que puede clasificar funciones de ARN en pipelines de anotacion genomica.
- Prediccion de interacciones ARN-proteina: con 85,87 de MCC en RPI, es adecuado para priorizar pares de interaccion en estudios de biologia molecular.
- Evaluacion de neutralizacion anticuerpo-antigeno: con 55,57 de MCC, puede usarse para filtrar candidatos de anticuerpos en fases tempranas de desarrollo.
- Diseno de moleculas guiado por texto: el decodificador texto-a-molecula permite generar SMILES a partir de descripciones, util en quimica computacional para proponer estructuras candidatas.
- Prediccion de propiedades farmacologicas: las tareas de SMolInstruct (BBBP, HIV, SIDER, ClinTox, ESOL, lipofilicidad) lo hacen util para cribado ADMET preliminar.
- Analisis de ADN regulatorio: las tareas de promotor, enhancer y union de factores de transcripcion (PD300 con 91,17 de MCC) permiten anotar regiones regulatorias en secuencias genomicas.
- Asistente cientifico multimodal: combinando vision, texto y comprension de moleculas, puede asistir en la interpretacion de figuras y datos en entornos de investigacion.

## Benchmarks y rendimiento

Resultados en 20 tareas biologicas (negrita = mejor, subrayado = segundo mejor):

| Tarea | Metrica | MKB-1.5 (397B) | MKB (~11B) | Biology-Instructions (8B) | Intern-S1-Pro (~1T) |
|---|---:|---:|---:|---:|---:|
| Overall (20 tareas) | Media | **62,67** | 60,11 | 37,44 | 51,97 |
| DNA - Epigenetic marks (EMP) | MCC | **73,49** | 71,99 | 3,64 | 14,02 |
| DNA - Promoter det. 300bp (PD300) | MCC | **91,17** | **91,17** | 58,18 | 82,65 |
| DNA - Core-promoter (CPD) | MCC | **67,14** | 66,35 | 44,54 | 54,60 |
| DNA - TF binding, human (TB-H) | MCC | 53,43 | 54,01 | 24,45 | **54,11** |
| DNA - TF binding, mouse (TB-M) | MCC | 65,82 | **65,91** | 39,91 | 60,80 |
| DNA - Enhancer activity (EA) | PCC | **55,84** | 52,64 | 53,28 | 55,16 |
| RNA - ncRNA function | Acc | **93,54** | 91,46 | 63,09 | 34,50 |
| RNA - Modification | AUC | **96,13** | 96,03 | 59,06 | 57,77 |
| RNA - APA isoform | R² | **84,12** | 79,87 | 59,01 | 82,95 |
| RNA - Mean ribosome loading (MRL) | R² | 32,91 | 35,54 | 47,64 | **52,41** |
| RNA - Programmable switches (PRS) | R² | **38,52** | 25,99 | 26,57 | 33,97 |
| RNA - CRISPR on-target | Spearman ρ | **31,43** | 28,76 | −0,02 | 15,69 |
| Protein - Stability | Spearman ρ | 68,98 | **70,63** | 60,25 | 60,82 |
| Protein - Fluorescence | Spearman ρ | 68,36 | 70,12 | 2,57 | **78,14** |
| Protein - Thermostability | Spearman ρ | 53,42 | 46,37 | 45,07 | **59,56** |
| Protein - EC | Set F1/Fmax | 68,55 | 68,65 | 19,79 | 72,70 |
| Protein - Solubility | Acc | 66,02 | 67,26 | 63,02 | **67,60** |
| Cross-modal - RPI | MCC | **85,87** | 76,49 | 74,26 | 58,51 |
| Cross-modal - AAN | MCC | **55,57** | 42,96 | 1,06 | 44,76 |
| Cross-modal - EPI | MCC | 3,19 | −0,03 | 3,37 | −1,30 |

Moleculas (SMolInstruct):

| Tarea | Metrica | MKB-1.5 (397B) | MKB (~11B) | LlaSMol |
|---|---:|---:|---:|---:|
| BBBP | Acc | 93,91 | **96,95** | 74,60 |
| HIV | Acc | 95,54 | **97,00** | 96,70 |
| SIDER | Acc | **72,10** | 71,00 | 70,70 |
| ClinTox | Acc | 90,97 | 92,36 | **93,10** |
| ESOL | RMSE ↓ | 0,6532 | **0,550** | 1,150 |
| Lipophilicity | RMSE ↓ | **0,6251** | 0,628 | 1,010 |

Lenguaje general y vision:

| Benchmark | Metrica | MKB-1.5 (397B) | MKB (~11B) | Qwen3.5-397B-A17B |
|---|---:|---:|---:|---:|
| MMLU-Pro | 5-shot acc | 87,04 | 73,31 | 86,44 |
| AIME 2025 | Acc (30 problemas) | 83,33 | 46,67 | 76,67 |
| IFBench | Strict prompt acc | 26,00 | 32,33 | 26,33 |
| MMMU-Pro | Standard10 + Vision | 79,54 | 57,60 | 79,25 |

## Requisitos de hardware

- El repo de pesos ocupa 150,9 GB, pero la model card indica que el snapshot completo es de ~808 GB e incluye el codigo de inferencia y los modulos cientificos; los 62 shards del backbone por si solos no incluyen los modulos en `science/`.
- Inferencia en precision completa: requiere multiples aceleradores; la model card indica que los comandos de ejemplo necesitan ocho GPU en un mismo nodo con tensor parallelism 8 (TP8).
- VRAM estimada: no disponible de forma explicita; el tamano del repo (150,9 GB) y el requisito de TP8 sugieren despliegues de varios cientos de GB de VRAM.
- GPU recomendadas: no disponibles en la informacion; por tamano, requiere GPUs de clase H100/A100/B200 en configuracion multi-GPU.
- Cabe en consumer GPU: no; un modelo de 397B totales no es viable en GPUs de consumo (RTX 4090, etc.).
- Opciones de despliegue: el modelo se distribuye con codigo de inferencia propio en `inference/` (Python 3.10, script `run_examples.sh`, variable `HF_HUB_OFFLINE=1`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento biologico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MKB-1.5 | 397,13B totales / ~17B activos | no disponible | 62,67 media en 20 tareas | Apache 2.0 | Hugging Face (sais-org/MKB-1.5) |
| MKB (~11B) | ~11B | no disponible | 60,11 media | no disponible | Hugging Face (sais-org/MKB) |
| Biology-Instructions (8B) | 8B | no disponible | 37,44 media | no disponible | no disponible |
| Intern-S1-Pro (~1T) | ~1T | no disponible | 51,97 media | no disponible | no disponible |
| LlaSMol | no disponible | no disponible | Moleculas SMolInstruct (comparativa parcial) | no disponible | no disponible |

Frente al backbone base Qwen3.5-397B-A17B, MKB-1.5 mantiene el rendimiento general (MMLU-Pro 87,04 vs 86,44; MMMU-Pro 79,54 vs 79,25) y mejora AIME 2025 (83,33 vs 76,67), mientras anade capacidades cientificas no presentes en el backbone.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, riesgos de alucinacion ni limitaciones de idioma.
- En varias tareas biologicas el modelo no supera a su version anterior de ~11B: TB-H, TB-M, Protein Stability, Protein Fluorescence, Protein Solubility, BBBP, HIV, ClinTox y ESOL, lo que debe considerarse al elegir la version.
- La tarea EPI (enhancer-promoter) muestra resultados muy bajos (MCC 3,19), similar al resto de modelos evaluados; no es fiable en ese escenario.
- Tasas de alucinacion y fiabilidad en produccion no estan documentadas.
- La licencia Apache 2.0 permite uso comercial, pero la model card no detalla restricciones adicionales ni terminos de los modulos cientificos.
- El despliegue es muy exigente: snapshot ~808 GB, requisito de 8 GPU por nodo (TP8) y codigo de inferencia propio; no hay soporte declarado en frameworks estandar de servido.
- La evaluacion de rendimiento se hizo bajo protocolo propio; conviene validar en el dominio concreto antes de uso productivo.
- Los datos de contexto, cuantizaciones disponibles y latencias no estan publicados, lo que dificulta dimensionar despliegues.

## Enlaces

- Hugging Face: https://huggingface.co/sais-org/MKB-1.5
- GitHub: https://github.com/Shanghai-Academy-of-AI-For-Science/MKB-1.5
- Informe tecnico (arXiv): https://arxiv.org/pdf/2607.20557
- Modelo anterior (MKB): https://huggingface.co/sais-org/MKB
- Codigo de inferencia: https://huggingface.co/sais-org/MKB-1.5/tree/main/inference
- README de inferencia: https://huggingface.co/sais-org/MKB-1.5/blob/main/inference/README.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-397B-A17B
