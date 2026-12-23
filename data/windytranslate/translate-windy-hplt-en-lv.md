# WindyTranslate/translate-windy-hplt-en-lv

## Resumen

`translate-windy-hplt-en-lv` es un modelo de traduccion automatica neuronal bilingue para el par ingles → leton (en-lv), desarrollado por Windstorm Labs (catalogo WindyTranslate) a partir del modelo base `HPLT/translate-en-lv-v2.0-hplt_opus` del proyecto HPLT. Se distribuye en formato CTranslate2 cuantizado a INT8, pensado para inferencia rapida en CPU sin necesidad de GPU.

El modelo parte de una arquitectura Marian (transformer encoder-decoder para traduccion) y ha sido ajustado mediante LoRA sobre 2.000 pares de frases paralelas del corpus `opus100_en-lv`, con fusion posterior de los pesos y cuantizacion a INT8. El repositorio ocupa aproximadamente 0,1 GB, lo que lo hace adecuado para despliegues ligeros en entornos con recursos limitados.

Su relevancia practica radica en que ofrece una opcion compacta y de licencia permisiva (CC-BY-4.0) para traduccion en-lv en produccion, con un rendimiento publicado de 26,36 spBLEU y 51,2 chrF en FLORES-200 devtest (200 frases, beam 4, CPU).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | ingles (en) y leton (lv), direccion en → lv |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`), cuantizado INT8 |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Marian, un transformer encoder-decoder estandar para traduccion automatica neuronal. El punto de partida es `HPLT/translate-en-lv-v2.0-hplt_opus`, del proyecto HPLT, entrenado sobre datos de alta calidad (el sufijo `opus` indica datos derivados de OPUS). Sobre ese modelo base se aplico un ajuste fino con LoRA: rango 8, alpha 16, tasa de aprendizaje 2,5e-06, 50 pasos, modulos objetivo `q_proj` y `v_proj`, semilla 42, con 2.000 pares de frases de `opus100_en-lv`. Se modificaron 36 tensores, que se fusionaron en los pesos base antes de la cuantizacion.

La innovacion tecnica del artefacto no reside en la arquitectura, sino en el pipeline de despliegue: conversion al formato CTranslate2 y cuantizacion a INT8 para maximizar el rendimiento en CPU. El autor publica hashes SHA-256 verificados tras la cuantizacion (base `e4f3a7de...` y artefacto `64dddee4...`), lo que permite reproducibilidad y trazabilidad del proceso. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Traduccion automatica bilingue ingles → leton, unica direccion soportada.
- Inferencia optimizada en CPU mediante CTranslate2 con cuantizacion INT8.
- Decodificacion con busqueda por haz (beam search); la evaluacion publicada usa beam 4.
- Procesamiento de texto en prosa periodistica y enciclopedica (dominio de FLORES-200).
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- No dispone de capacidades de vision ni audio.
- Capacidad multilingue limitada exclusivamente al par en-lv.

## Casos de uso

- Traduccion de contenido editorial y noticias del ingles al leton: el modelo esta evaluado en FLORES-200, un conjunto de prosa periodistica y enciclopedica, por lo que es adecuado para articular y publicar textos informativos en leton con un coste de infraestructura minimo.
- Traduccion en servidores sin GPU: al estar en CTranslate2 INT8 y ocupar 0,1 GB, puede ejecutarse en contenedores ligeros o funciones serverless de CPU, reduciendo costes frente a modelos transformer de mayor tamano.
- Localizacion de documentacion tecnica y productos: para cadenas y parrafos en ingles que deban publicarse en leton, el modelo ofrece una primera pasada automatica que despues puede revisar un traductor humano.
- Integracion en pipelines de procesamiento por lotes: su formato CTranslate2 permite cargar el modelo en Python y traducir grandes volumenes de frases en modo batch con bajo consumo de memoria.
- Traduccion de sitios web o aplicaciones con trafico moderado: el modelo puede servir peticiones en tiempo real en CPU con latencia baja, adecuado para pymes o proyectos con presupuesto reducido.
- Generacion de subtitulos o transcripciones traducidas: para contenido audiovisual en ingles destinado a audiencia letona, el modelo puede traducir segmentos cortos de forma secuencial.
- Prototipado e investigacion en traduccion automatica de bajo recurso: el modelo y su procedencia documentada (LoRA, dataset, hashes) sirven como punto de partida reproducible para experimentos con el par en-lv.

## Benchmarks y rendimiento

Evaluacion publicada por el autor en FLORES-200 devtest (200 frases, beam 4, CTranslate2 INT8 en CPU):

| Metrica | Valor |
|---|---:|
| spBLEU | 26,36 |
| chrF | 51,2 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible. Tampoco se ha realizado evaluacion humana segun la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (el modelo esta pensado para CPU; el repositorio ocupa 0,1 GB en disco).
- GPU recomendadas: no son necesarias; el artefacto es CTranslate2 INT8 para CPU. En caso de usar GPU, cualquier GPU con soporte CUDA puede ejecutar CTranslate2, pero no se documentan requisitos especificos.
- Compatibilidad con GPU de consumo: si, cabe en cualquier GPU de consumo e incluso en equipos sin GPU, dado su tamano reducido.
- Opciones de despliegue: CTranslate2 (libreria nativa del artefacto), con integracion en Python; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la evaluacion se realizo en CPU con beam 4, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| translate-windy-hplt-en-lv | no disponible | no disponible | spBLEU 26,36 / chrF 51,2 (FLORES-200 devtest) | CC-BY-4.0 | CTranslate2 INT8 |
| HPLT/translate-en-lv-v2.0-hplt_opus | no disponible | no disponible | no disponible | CC-BY-4.0 | Marian (original) |
| Otros modelos en-lv de OPUS/Marian | no disponible | no disponible | no disponible | variable | variable |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas. El modelo base HPLT es la referencia directa, pero no se publican sus metricas en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse con datos de OPUS y FLORES-200, puede heredar sesgos de esos corpus.
- Riesgo de alucinacion: como todo modelo de traduccion neuronal, puede producir traducciones fluidas pero incorrectas en terminologia especializada o frases ambiguas.
- Limitaciones de contexto o idioma: solo soporta la direccion en → lv; no se documenta la longitud maxima de secuencia ni el comportamiento con textos muy largos.
- Restricciones de licencia: CC-BY-4.0 exige atribucion al proyecto HPLT y a Windstorm Labs; es compatible con uso comercial siempre que se mantenga la atribucion.
- Caveat importante: el ajuste fino se realizo con solo 2.000 pares de frases y 50 pasos, por lo que la mejora respecto al modelo base puede ser marginal; no se ha realizado evaluacion humana.
- Dominio limitado: la evaluacion se basa en FLORES-200 (prosa periodistica y enciclopedica); el rendimiento en dominios tecnicos, legales o conversacionales no esta verificado.
- El modelo no incluye tokenizador ni pipeline completo en el repositorio mas alla del artefacto CTranslate2; es necesario disponer del tokenizador Marian correspondiente para su uso.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-en-lv
- Modelo base: https://huggingface.co/HPLT/translate-en-lv-v2.0-hplt_opus
- Catalogo y puntuaciones: https://windytranslate.com/models/translate-windy-hplt-en-lv
- Demo web (Windy Traveler): https://windytraveler.com
