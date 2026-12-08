# Voltline/vimeml-multi-v1

## Resumen

VimeML Trilingual v1 (`vimeml-multi-v1`) es una familia de modelos transformer decoder-only desarrollada por Voltline para motores de entrada (IME) en chino simplificado, japones e ingles. El modelo resuelve tareas especificas de conversion y prediccion: conversion de pinyin a frase en chino, reranking de candidatos y prediccion de frases, conversion de kana a texto en japones, reranking y fusion de candidatos de AzooKey, y completado causal de palabras en ingles, todo ello en un unico backbone compartido con un vocabulario Unigram de 32.768 piezas.

La familia se publica en dos tamanos de escritorio: `vimeml-multi-v1-200m` (202.670.976 parametros) y `vimeml-multi-v1-1b` (1.041.855.232 parametros). Ambos se distribuyen como pesos PyTorch en FP32, sin paquetes Core ML, y no son modelos de chat ni implementaciones de `AutoModel` de Transformers: se trata de una implementacion propia llamada `Arch2Decoder` que no requiere `trust_remote_code`.

El modelo es relevante para desarrolladores que construyen IME multilingues y necesitan un unico modelo que cubra conversion de lecturas (pinyin, kana), reranking contextual de candidatos y completado de texto, con soporte para contextos de cambio de codigo chino-ingles y japones-ingles. Su licencia GPL-3.0 implica obligaciones de copyleft para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (implementacion propia `Arch2Decoder`), pre-norm RMSNorm, SwiGLU, sin bias, embeddings atados, RoPE (theta = 10000), GQA 4:1, QK-RMSNorm por cabeza |
| Parametros totales | 202.670.976 (`200m`) y 1.041.855.232 (`1b`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (`context_length`), empaquetado en bloques de 2048 (`pack_length`) |
| Tipos de cuantizacion | no disponible (solo se publican pesos FP32) |
| Idiomas soportados | chino simplificado (zh), japones (ja), ingles (en) |
| Licencia | GPL-3.0-or-later, con excepcion para App Store |
| Formato de pesos | PyTorch (`model.pt`), tokenizer Unigram (`tokenizer.model`), manifiestos JSON y SHA256 |

## Arquitectura y entrenamiento

Ambos checkpoints comparten una arquitectura decoder-only con pre-norm RMSNorm (epsilon 1e-5), activacion SwiGLU, ausencia de bias, embeddings atados y RoPE con theta 10000. La atencion usa grouped-query attention con relacion 4:1 y `head_dim = 64`, con QK-RMSNorm por cabeza. La longitud de contexto es de 512 tokens y el entrenamiento emplea empaquetado block-causal de 2048 tokens sobre una mezcla trilingue de ocho almacenes, con un total de 163,35B tokens empaquetados y vocabulario de 32.768 piezas.

Los datos de entrenamiento se componen de FineWeb2 `cmn_Hani` y LCCC-base para chino (`zh_web` 40,99B, `zh_colloq` 0,91B efectivo a 6x, `zh_pinyin` 15,62B), FineWeb2 `jpn_Jpan` para japones (`ja_web` 40,00B, `ja_colloq` 1,47B efectivo a 3,38x, `ja_kana` 17,30B) y FineWeb `sample/100BT` para ingles (`en_web` 50,87B, `en_colloq` 0,60B efectivo a 6x). El modelo `1b` tiene `d=2048, L=22, Q=32, KV=8, d_ff=5504` y se entreno en una pasada con 318.382 actualizaciones. El `200m` tiene `d=1024, L=15, Q=16, KV=4, d_ff=2816` y usa el esquema `multi-200m-32k-kd`, con 318.382 actualizaciones de entropia cruzada mas 40.000 actualizaciones de destilacion online desde el `1b`.

La innovacion principal es la unificacion de tareas de IME en un solo backbone mediante tokens especiales (`<CTX>`, `<ZH_PY>`, `<JA_KANA>`, `<OUT>`) y un modo de lenguaje natural sin prefijo de idioma. La decodificacion usa busqueda por haz restringida (`beam = 16`, top 10) y un rescoring de candidatos con `gen_score + 1.6 * lm_score`. Se preservan 256 piezas de fallback de bytes y 181 piezas de kana individuales.

## Capacidades

- Generacion de frases chinas a partir de pinyin, con contexto izquierdo.
- Reranking contextual de candidatos chinos y prediccion de frases.
- Conversion de kana a texto japones.
- Reranking y fusion de candidatos de AzooKey para japones.
- Completado causal de siguiente palabra y de prefijo en ingles.
- Manejo de contextos con cambio de codigo chino-ingles y japones-ingles.
- Puntuacion de lenguaje (`lm_score`) para reranking entre idiomas.
- Decodificacion restringida por tablas de lectura (`readings/vime_pinyin.dict.yaml` y `readings/kana-index.json`).
- No es un modelo de chat ni un asistente conversacional; no soporta tool calling ni razonamiento multi-paso de agentes.

## Casos de uso

- Motor de entrada chino en escritorio: el modelo convierte pinyin a frase completa usando el modo de tarea con contexto izquierdo, adecuado para integrarse en un IME que necesite prediccion de frases con busqueda por haz restringida.
- Reranking de candidatos en IME chino: dado un conjunto de candidatos generados por un motor base, el modelo los reordena con `gen_score + 1.6 * lm_score`, mejorando la tasa de acierto en el primer candidato en entradas completas, mixtas y de iniciales.
- Prediccion de frases en chino: el modo de lenguaje natural sin prefijo permite predecir la siguiente frase a partir de texto previo, util para sugerencias en aplicaciones de escritura.
- Conversion kana a texto en japones: el modelo genera texto japones a partir de lecturas en kana, pensado para IME japoneses que necesiten conversion de lectura a frase.
- Fusion de candidatos de AzooKey: el modelo rerankea y fusiona los candidatos producidos por AzooKey (20 candidatos) con 10 generados, mejorando la seleccion final en entradas japonesas formales y coloquiales.
- Completado de texto en ingles: el modo de lenguaje natural permite completar prefijos y predecir la siguiente palabra, util para autocompletado en editores o campos de texto.
- Soporte de cambio de codigo en contextos bilingues: el backbone compartido maneja contextos chino-ingles y japones-ingles, adecuado para usuarios que alternan idiomas en una misma frase.

## Benchmarks y rendimiento

Resultados confirmados en test y blind (beam = 16, topk = 10, lambda = 1.6, pruebas de signo-flip por clusters con 20.000 permutaciones, alpha bilateral 0,05).

Chino:

| Benchmark | Metrica | Baseline | `v1-200m` | `v1-1b` |
|---|---|---:|---:|---:|
| `ime-pinyin-zh-v1-r2` test (3.372) | Top-1 autorrescorado (todas / completas / mixtas / iniciales) | `v2-20m` 54,4 | 57,4 (87,6 / 56,1 / 32,3) | 61,4 (89,4 / 60,5 / 36,9) |
| `ime-pinyin-zh-colloq-v1-r2` test (4.710) | Top-1 autorrescorado (todas / completas / mixtas / iniciales) | `v2-20m` 42,4 | 40,5 (76,8 / 38,0 / 14,2) | 44,9 (80,8 / 42,7 / 17,9) |
| `ime-standard-zh-v1-r1` blind completo (1.445) | Aciertos exactos Top-1 / tasa | Rime 1.045 (72,3%), `zh-v1` 1.355 (93,8%) | 1.367 (94,60%) | 1.370 (94,81%) |
| `ime-standard-zh-v1-r1` blind abreviado (964) | Aciertos exactos Top-1 / tasa | Rime 147, `zh-v1` 337 | 330 (34,23%) | 339 (35,17%) |

Japones: la informacion disponible se interrumpe en la tabla de resultados japoneses (`ime-kana-ja-v1` test 600 y `ime-kana-ja-colloq-v1` test 600, con AzooKey 20 + 10 generados), por lo que los valores numericos de `v1-200m` y `v1-1b` para japones no estan disponibles.

## Requisitos de hardware

- VRAM estimada: no disponible; los pesos se publican en FP32 y no se documentan requisitos de memoria ni latencias de inferencia en escritorio.
- GPU recomendadas: no disponible; la model card indica "Desktop GPU (PyTorch FP32)" como objetivo, sin modelos concretos.
- Cabe en GPU de consumo: no confirmado; el tamano del repositorio es de 5,4 GB, pero no se especifica el desglose por checkpoint ni el consumo en inferencia.
- Opciones de despliegue: inferencia en PyTorch mediante `infer.py` (CLI con `--keys`, `--kana`, `--en-next`, `--en-prefix`, `--zh-predict`, `--candidate`) y verificacion con `verify_release.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no medidos en esta release, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| `vimeml-multi-v1-200m` | 202.670.976 | 512 | IME trilingue (pinyin, kana, completado) | GPL-3.0-or-later | Hugging Face |
| `vimeml-multi-v1-1b` | 1.041.855.232 | 512 | IME trilingue (pinyin, kana, completado) | GPL-3.0-or-later | Hugging Face |
| `v2-20m` (baseline chino) | no disponible | no disponible | Reranking de candidatos chinos | no disponible | no disponible |
| `zh-v1` (baseline chino) | no disponible | no disponible | Conversion pinyin a frase | no disponible | no disponible |
| Rime (baseline chino) | no disponible | no disponible | Conversion pinyin a frase | no disponible | no disponible |
| `ja-v6-20m` / `ja-v6-200m` (baselines japoneses) | no disponible | no disponible | Conversion kana y reranking | no disponible | no disponible |
| V4.2 rerank (baseline japones) | no disponible | no disponible | Reranking de candidatos japoneses | no disponible | no disponible |

No se dispone de datos de parametros, contexto ni licencia de los baselines citados en la model card.

## Limitaciones y advertencias

- No es un modelo de chat ni un asistente: es una implementacion propia (`Arch2Decoder`) que no funciona como `AutoModel` de Transformers y no soporta `trust_remote_code`.
- La longitud de contexto es de solo 512 tokens, lo que limita el contexto izquierdo disponible en tareas de IME.
- Solo cubre chino simplificado, japones e ingles; no hay soporte para otras lenguas ni para chino tradicional.
- La licencia GPL-3.0-or-later impone obligaciones de copyleft en uso comercial; existe una excepcion para App Store documentada en `LICENSE-EXCEPTION`.
- No se han publicado latencias de inferencia en escritorio ni requisitos de VRAM, lo que dificulta la planificacion de produccion.
- Los pesos se distribuyen unicamente en FP32, sin versiones cuantizadas, lo que incrementa los requisitos de memoria.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- El repositorio registra 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-08), por lo que no hay evidencia de uso en produccion.
- Los resultados de japones no estan completos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Voltline/vimeml-multi-v1
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
