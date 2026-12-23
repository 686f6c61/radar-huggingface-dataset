# WindyTranslate/translate-windy-hplt-en-th

## Resumen

`translate-windy-hplt-en-th` es un modelo de traduccion automatica neuronal bilingue (ingles a tailandes) desarrollado por WindyTranslate, parte del catalogo Windstorm Labs. Se trata de una conversion a CTranslate2 en cuantizacion INT8 del modelo base `HPLT/translate-en-th-v2.0-hplt_opus` del proyecto HPLT, seguida de un ajuste fino LoRA deliberadamente minimo ("windy hallmark") fusionado en los pesos.

El modelo resuelve la traduccion en->th en entornos de inferencia con recursos limitados: al estar en formato CTranslate2 INT8, ocupa aproximadamente 0,1 GB en disco y esta pensado para ejecucion en CPU. Su relevancia practica radica en la recuperacion documentada del modelo: una conversion previa a formato transformers corrompio los pesos y el modelo se dio por perdido hasta que se reconvirtio desde el `.npz` original de Marian el 26 de julio de 2026.

La arquitectura subyacente es Marian (transformer encoder-decoder de traduccion), con licencia CC-BY-4.0 que permite uso comercial y modificacion con atribucion obligatoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | ingles (en) y tailandes (th), unico par en->th |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`) |
| Tamano del repositorio | 0,1 GB |
| Libreria | ctranslate2 |
| Pipeline | translation |

## Arquitectura y entrenamiento

El modelo es una red Marian de traduccion automatica neuronal (transformer encoder-decoder) entrenada por el proyecto HPLT sobre el corpus HPLT Opus (`translate-en-th-v2.0-hplt_opus`). WindyTranslate no entreno el modelo base; partio de los artefactos nativos de Marian (`.npz`, `.spm`, `.vocab`) y los convirtio con el conversor oficial de Marian.

Sobre los pesos base se aplico un ajuste fino LoRA minimo: rango 8, alpha 16, tasa de aprendizaje 2.5e-06, 50 pasos, modulos objetivo `q_proj` y `v_proj`, semilla 42 (reproducible) y 2000 pares de frases de `opus100_th-en`. Solo se modificaron 36 tensores, con un delta absoluto maximo de peso de 4.637e-05. La huella SHA-256 del `model.bin` base es `27ee4c91025a66481d1a960bcb2caa854bc3610b54df849bce83813ec55d3faa` y la del modelo publicado es `3afe6ae190ea6a338604a075e7243d2346ba1a1ccffd9d9aa7bd0b02b58ccd9c`, verificada sobre el artefacto cuantizado que se descarga.

## Capacidades

- Traduccion automatica de ingles a tailandes (unico par de idiomas soportado).
- Inferencia en CPU mediante CTranslate2 con cuantizacion INT8.
- Decodificacion con busqueda por haz (beam 4 en la evaluacion publicada).
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada estrictamente al par en->th.

## Casos de uso

- Traduccion de documentacion tecnica en ingles a tailandes en pipelines por lotes: el modelo procesa ficheros de texto o segmentos de documentacion con CTranslate2 en CPU, sin necesidad de GPU, gracias a su huella de 0,1 GB.
- Localizacion de contenidos web y e-commerce: integrado en un servicio de traduccion que recibe cadenas en ingles y devuelve tailandes, con latencia baja al ejecutarse en CPU con INT8.
- Traduccion de noticias y textos enciclopedicos: el modelo fue evaluado en FLORES-200 (dominio noticias y prosa enciclopedica), por lo que es adecuado para ese registro concreto.
- Subtitulado y transcripcion traducida: combinado con un sistema ASR que produzca texto en ingles, el modelo traduce las lineas a tailandes en tiempo casi real en hardware modesto.
- Traduccion en dispositivos con recursos limitados: al caber en 0,1 GB y ejecutarse en CPU, puede desplegarse en servidores pequenos, contenedores o entornos edge sin GPU.
- Base para ajuste fino adicional: al estar bajo CC-BY-4.0 y en formato Marian/CTranslate2, un equipo puede aplicar nuevos LoRA o fine-tunes sobre el par en->th para dominios especializados (legal, medico, soporte tecnico).

## Benchmarks y rendimiento

Evaluacion publicada en FLORES-200 devtest, 200 frases, beam 4, CTranslate2 INT8 en CPU. Metricas: spBLEU (tokenizador `flores200`) y chrF (`word_order=0`).

| Modelo | spBLEU | chrF |
|---|---:|---:|
| Este modelo | 33.88 | 48.52 |
| Upstream (pre-fog) | 33.3 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en CPU (el modelo es INT8 y se ejecuta en CPU); en GPU el consumo es minimo, por debajo de 1 GB.
- GPU recomendadas: no se requiere GPU; cualquier GPU consumer (RTX 3060, RTX 4090) puede ejecutarlo con holgura, aunque el caso de uso principal es CPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer e incluso en CPU sin GPU.
- Opciones de despliegue: CTranslate2 (libreria nativa del modelo), servidor de traduccion de CTranslate2, y conversiones a otros formatos si se requiere.
- Latencia y throughput estimados: no disponible (no se publican cifras de latencia ni throughput).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `WindyTranslate/translate-windy-hplt-en-th` | no disponible | no disponible | spBLEU 33.88 en FLORES-200 | CC-BY-4.0 | Hugging Face |
| `HPLT/translate-en-th-v2.0-hplt_opus` | no disponible | no disponible | spBLEU 33.3 en FLORES-200 (pre-fog) | CC-BY-4.0 | Hugging Face (formato Marian nativo, `inference: false`) |
| Otros modelos Marian en->th de la familia HPLT/Opus | no disponible | no disponible | no disponible | CC-BY-4.0 (segun proyecto) | no disponible |

## Limitaciones y advertencias

- Un unico par de idiomas: ingles a tailandes. No traduce en sentido inverso ni a otros idiomas.
- La evaluacion se realizo sobre FLORES-200 (noticias y prosa enciclopedica), que dice poco sobre registro conversacional o coloquial.
- No se realizo evaluacion humana.
- Riesgo de alucinacion y errores de traduccion en dominios especializados no cubiertos por el entrenamiento.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial y modificacion, pero exige atribucion; la model card incluye el aviso de atribucion a HPLT y Windstorm Labs.
- El modelo base fue marcado `inference: false` por HPLT; este repositorio es una conversion y ajuste de terceros, no un entrenamiento original.
- La calidad del ajuste LoRA es marginal por diseno (delta maximo de peso 4.637e-05, 36 tensores), por lo que el rendimiento es esencialmente el del modelo base.
- No se dispone de datos sobre sesgos especificos del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-en-th
- Modelo base: https://huggingface.co/HPLT/translate-en-th-v2.0-hplt_opus
- Catalogo y puntuaciones: https://windytranslate.com/models/translate-windy-hplt-en-th
- Demo web (Windy Traveler): https://windytraveler.com
