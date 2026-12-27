# sais-org/MKB-1.5

## Resumen

MKB-1.5 (神珍1.5, Monkey King Bang 1.5) es un modelo fundacional multimodal de caracter cientifico desarrollado por sais-org (Shanghai Academy of AI for Science). Se trata de un fine-tune sobre el backbone Mixture-of-Experts Qwen/Qwen3.5-397B-A17B que unifica en un solo modelo la comprension de proteinas, ARN, ADN, moleculas pequenas, texto e imagen, ademas de la generacion texto-a-molecula en formato SMILES.

La version 1.5 escala el diseno original (aproximadamente 11B de parametros) hasta 397,13B de parametros totales con unos 17B activos por token, manteniendo el backbone Qwen3.5-397B-A17B. Su relevancia radica en que integra tareas de biologia computacional (prediccion de propiedades ADMET, deteccion de promotores, interacciones ARN-proteina, neutralizacion anticuerpo-antigeno) junto con capacidades generales de lenguaje y vision en un unico checkpoint de 808,1 GB.

El modelo declara licencia Apache 2.0, se distribuye en formato safetensors con 62 shards y requiere el codigo `inference/` y los pesos `science/` incluidos en el repositorio: cargar unicamente el checkpoint raiz con Transformers solo carga el backbone. Fue creado el 24 de diciembre de 2026 y actualizado el 25 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts sobre backbone Qwen3.5-397B-A17B |
| Parametros totales | 403.397.928.944 (metadatos Hub); 397,13B segun model card |
| Parametros activos | ~17B por token (backbone) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (62 shards, repo de 808,1 GB) |

## Arquitectura y entrenamiento

MKB-1.5 emplea una arquitectura Mixture-of-Experts (distribucion `qwen3_5_moe`) construida sobre el backbone Qwen/Qwen3.5-397B-A17B, con 397,13B parametros totales y aproximadamente 17B activos por token. Incorpora encoders cientificos nativos capaces de representar secuencias biologicas (proteinas, ARN, ADN) y grafos moleculares, incluyendo entradas emparejadas como secuencias de ARN y proteina conjuntamente. Ademas, integra un decodificador dedicado que transforma descripciones en lenguaje natural en cadenas SMILES.

El modelo fue afinado (finetune) desde el checkpoint base Qwen3.5-397B-A17B. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, la existencia de RLHF o DPO, ni innovaciones tecnicas especificas mas alla de las descritas. La evaluacion se realizo con la misma metodologia que el backbone Qwen3.5 para comparar capacidades generales.

## Capacidades

- Comprension de secuencias biologicas: proteinas, ARN y ADN, incluyendo entradas emparejadas (ARN-proteina, antigeno-anticuerpo, potenciador-promotor).
- Prediccion de propiedades moleculares (ADMET): 13 endpoints evaluados (Ames, permeabilidad barrera hematoencefalica, absorcion intestinal, biodisponibilidad oral, hepatotoxicidad, inhibicion hERG, inhibicion P-gp, sustratos e inhibidores CYP2C9, CYP2D6 y CYP3A4).
- Generacion texto-a-molecula: produccion de cadenas SMILES a partir de descripciones en lenguaje natural.
- Comprension de imagen y texto: capacidades heredadas del backbone Qwen3.5-397B-A17B.
- Razonamiento y matematicas de proposito general: evaluado en MMLU-Pro y AIME 2025.
- Seguimiento de instrucciones: evaluado mediante IFBench.
- El CLI acepta una secuencia o grafo molecular por pregunta, o un prompt de texto para generacion de moleculas; para entradas cientificas emparejadas, texto plano o imagenes se requiere la interfaz Python.
- Las imagenes y las entradas cientificas deben enviarse en peticiones separadas.

## Casos de uso

- Prediccion temprana de ADMET en descubrimiento de farmacos: el modelo evalua 13 endpoints (hepatotoxicidad, hERG, inhibicion CYP, biodisponibilidad) con AUROC/AP medios de 0,7495, lo que permite filtrar moleculas candidatas antes de sintesis o ensayos in vitro.
- Anotacion de elementos genomicos: deteccion de promotores de 300 pb (MCC 91,17), promotores core (MCC 67,14), marcas epigeneticas (MCC 73,49) y enlazadores de factores de transcripcion, util en pipelines de anotacion de secuencias.
- Diseno y cribado de ARN con funcion especifica: clasificacion de ARN no codificante (93,54% de precision), modificaciones de ARN (AUC 96,13) y cribado de guias CRISPR on-target (Spearman rho 31,43).
- Generacion texto-a-molecula: conversion automatica de descripciones terapeuticas en SMILES con 25,51% de coincidencia exacta y 89,41% de validez sobre 2.493 descripciones, util en herramientas de ideacion quimica.
- Prediccion de interacciones ARN-proteina y neutralizacion anticuerpo-antigeno: MCC de 85,87 y 55,57 respectivamente, aplicable en el diseno de anticuerpos terapeuticos y estudios de interacciones moleculares.
- Analisis multimodal de articulos cientificos: gracias a las capacidades de imagen y texto, el modelo puede procesar figuras de publicaciones acompanadas de preguntas tecnicas de biologia computacional.
- Razonamiento cientifico asistido: con MMLU-Pro de 87,04 y AIME 2025 de 83,33, el modelo sirve como asistente de resolucion de problemas matematicos y de conocimiento general en entornos cientificos.

## Benchmarks y rendimiento

### Comprension de secuencias biologicas (20 tareas)

| Tarea | Metrica | MKB-1.5 (397B) | 神珍 (~11B) | Biology-Instructions (8B) | Intern-S1-Pro (~1T) |
|---|---:|---:|---:|---:|---:|
| Media, 20 tareas | Mean | 62,67 | 59,96 | 37,44 | 51,97 |
| DNA epigenetica (EMP) | MCC | 73,49 | 71,99 | 3,64 | 14,02 |
| Promotor 300 pb (PD300) | MCC | 91,17 | 91,17 | 58,18 | 82,65 |
| Core-promoter (CPD) | MCC | 67,14 | 66,35 | 44,54 | 54,60 |
| TF binding humano (TB-H) | MCC | 53,43 | 54,01 | 24,45 | 54,11 |
| TF binding raton (TB-M) | MCC | 65,82 | 65,91 | 39,91 | 60,80 |
| Actividad potenciador (EA) | PCC | 55,84 | 52,64 | 53,28 | 55,16 |
| Funcion ARNnc (ncRNA) | Acc | 93,54 | 91,46 | 63,09 | 34,50 |
| Modificacion ARN | AUC | 96,13 | 96,03 | 59,06 | 57,77 |
| Isoformas APA | R² | 84,12 | 79,87 | 59,01 | 82,95 |
| Mean ribosome loading (MRL) | R² | 32,91 | 35,54 | 47,64 | 52,41 |
| Interruptores programables (PRS) | R² | 38,52 | 25,99 | 26,57 | 33,97 |
| CRISPR on-target | Spearman rho | 31,43 | 28,76 | -0,02 | 15,69 |
| Estabilidad proteica | Spearman rho | 68,98 | 70,63 | 60,25 | 60,82 |
| Fluorescencia proteica | Spearman rho | 68,36 | 70,12 | 2,57 | 78,14 |
| Termoestabilidad proteica | Spearman rho | 53,42 | 46,37 | 45,07 | 59,56 |
| Enzyme Commission (EC) | Set F1 / Fmax | 68,55 | 68,65 | 19,79 | 72,70 |
| Solubilidad proteica | Acc | 66,02 | 67,26 | 63,02 | 67,60 |
| RPI (ARN-proteina) | MCC | 85,87 | 76,49 | 74,26 | 58,51 |
| Neutralizacion Ab-Ag (AAN) | MCC | 55,57 | 42,96 | 1,06 | 44,76 |
| EPI (potenciador-promotor) | MCC x100 | 3,19 | -3,06 | 3,37 | -1,30 |

### Prediccion de propiedades moleculares (ADMET)

| Endpoint | Metrica | MKB-1.5 (397B) | 神珍 (~11B) |
|---|---:|---:|---:|
| Media, 13 endpoints | Mean | 0,7495 | 0,7284 |
| Ames | AUROC | 0,8067 | 0,7902 |
| Barrera hematoencefalica | AUROC | 0,9610 | 0,9549 |
| Absorcion intestinal humana | AUROC | 0,9356 | 0,9045 |
| Biodisponibilidad oral | AUROC | 0,6786 | 0,5660 |
| Hepatotoxicidad | AUROC | 0,8237 | 0,8750 |
| Inhibicion hERG | AUROC | 0,6378 | 0,6979 |
| Inhibicion P-gp | AUROC | 0,9080 | 0,8713 |
| Sustrato CYP2C9 | AP | 0,5253 | 0,4449 |
| Inhibicion CYP2C9 | AP | 0,7405 | 0,7148 |
| Sustrato CYP2D6 | AP | 0,6037 | 0,6230 |
| Inhibicion CYP2D6 | AP | 0,6064 | 0,5864 |
| Sustrato CYP3A4 | AUROC | 0,7150 | 0,6568 |
| Inhibicion CYP3A4 | AP | 0,8012 | 0,7831 |

### Generacion texto-a-molecula

| Metrica | MKB-1.5 (397B) | 神珍 (~11B) |
|---|---:|---:|
| Coincidencia exacta | 25,51% | 22,22% |
| Validez | 89,41% | 89,09% |

Evaluado sobre 2.493 descripciones.

### Lenguaje y vision generales

| Benchmark | Metrica | MKB-1.5 (397B) | 神珍 (~11B) | Qwen3.5-397B-A17B |
|---|---:|---:|---:|---:|
| MMLU-Pro | 5-shot accuracy | 87,04 | 73,31 | 86,44 |
| AIME 2025 | Accuracy (30 problemas) | 83,33 | 46,67 | 76,67 |
| IFBench | Strict prompt accuracy | 26,00 | 32,33 | 26,33 |
| MMMU-Pro | Standard10 y Vision mean | 79,54 | 57,60 | 79,25 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 397,13B parametros totales y checkpoint safetensors de 808,1 GB, la inferencia en precision completa requiere multiples GPU de 80 GB (al menos 11 A100 de 80 GB para los pesos en FP16/BF16).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Consumer GPU: no cabe en GPUs de consumo; el modelo excede ampliamente los 24 GB de una RTX 4090 incluso en cuantizaciones agresivas dados los 397B totales.
- Opciones de despliegue: no se documentan (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.
- Requisito critico de despliegue: usar el codigo `inference/` junto con los pesos `science/` y la revision indicada en `inference/requirements.txt` (no la version de exportacion de `config.json`). Descargar el snapshot completo de 808,1 GB; un snapshot parcial no puede ejecutarse.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento biologico (media 20 tareas) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| MKB-1.5 | 397,13B (17B activos) | no disponible | 62,67 | Apache 2.0 | Hugging Face |
| 神珍 (MKB v1) | ~11B | no disponible | 59,96 | no disponible | Hugging Face |
| Biology-Instructions | 8B | no disponible | 37,44 | no disponible | no disponible |
| Intern-S1-Pro | ~1T | no disponible | 51,97 | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de alucinacion: como modelo generativo aplicado a ciencias, puede producir SMILES invalidos (10,59% de invalidez en texto-a-molecula) o predicciones biologicas erroneas; se recomienda validacion experimental.
- Rendimiento dispar: MKB-1.5 no supera a su predecesor ni a Intern-S1-Pro en todos los benchmarks; por ejemplo, MRL (32,91 frente a 52,41), TC-H (53,43 frente a 54,11), fluorescencia, estabilidad y solubilidad proteica, hERG y hepatotoxicidad.
- EPI posee un rendimiento bajo (MCC x100 = 3,19) y variabilidad alta entre modelos comparados.
- Limitaciones de idioma: los idiomas soportados no estan disponibles en la informacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales especificas.
- Limitacion de despliegue: no cargar el checkpoint raiz con Transformers (solo carga el backbone); es imprescindible el codigo `inference/` y los pesos `science/`. Las imagenes y entradas cientificas deben enviarse en peticiones separadas. El CLI solo admite una secuencia o grafo molecular por pregunta.
- Tamano: 808,1 GB requieren infraestructura de multiples GPU; no apto para entornos con recursos limitados.
- Frescura del modelo: publicado en diciembre de 2026 con solo 243 descargas y 0 likes, lo que implica poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sais-org/MKB-1.5
- Repositorio GitHub: https://github.com/Shanghai-Academy-of-AI-For-Science/MKB-1.5
- Informe tecnico (arXiv): https://arxiv.org/pdf/2607.20557
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-397B-A17B
- Modelo predecesor (MKB): https://huggingface.co/sais-org/MKB
