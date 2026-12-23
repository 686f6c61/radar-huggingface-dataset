# WindyTranslate/translate-windy-hplt-uk-en

## Resumen

`translate-windy-hplt-uk-en` es un modelo de traduccion automatica neuronal bilingue (ucraniano a ingles) publicado por WindyTranslate (Windstorm Labs) dentro de su catalogo abierto de modelos. Deriva del modelo base `HPLT/translate-uk-en-v2.0-hplt_opus` del proyecto HPLT, entrenado con arquitectura Marian (transformer encoder-decoder), y se distribuye convertido a CTranslate2 con cuantizacion INT8, lo que reduce el peso del repositorio a unos 0,1 GB y permite inferencia eficiente en CPU.

El modelo incorpora un ajuste fino LoRA minimo (rank 8, alpha 16, 50 pasos, 2000 pares de frases de `opus100_uk-en`) fusionado en los pesos base, con un delta maximo absoluto de 3,596e-05 y 36 tensores modificados. La model card documenta un incidente de recuperacion: una conversion previa a formato transformers corrompio los pesos y produjo salidas intraducibles; el modelo se recupero el 26 de julio de 2026 convirtiendo el `.npz` original con el conversor oficial de Marian.

Su relevancia practica es doble: por un lado, ofrece un modelo de traduccion ucraniano-ingles ligero y desplegable en entornos sin GPU; por otro, documenta de forma ejemplar la trazabilidad (hashes SHA-256 del artefacto cuantizado) y la reproducibilidad del ajuste. La licencia CC-BY-4.0 permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder Marian (modelo base HPLT v2.0) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | ucraniano (uk) a ingles (en), direccion unica |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`); el base HPLT se publica en `.npz` + `.spm` + `.vocab` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder estandar para traduccion automatica neuronal, heredado del modelo base `HPLT/translate-uk-en-v2.0-hplt_opus`. Sobre esos pesos se aplico un ajuste fino LoRA deliberadamente minimo ("windy hallmark") con rango 8 y alpha 16, tasa de aprendizaje 2,5e-06, 50 pasos, modulos objetivo `q_proj` y `v_proj`, semilla 42 (reproducible) y 2000 pares de frases del corpus `opus100_uk-en`. El LoRA se fusiono en los pesos base: se modificaron 36 tensores con un delta maximo absoluto de 3,596e-05, lo que indica un ajuste muy conservador que apenas desplaza la distribucion original.

La model card documenta la procedencia con hashes SHA-256 verificados sobre el artefacto cuantizado descargable (`model.bin` base: `bd6038fa...f4562a`; `model.bin` de este modelo: `03611cd2...f0411`). Tambien detalla que una conversion anterior a formato transformers corrompio los pesos y que la recuperacion se hizo con el conversor oficial de Marian desde el `.npz` original. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Traduccion automatica bilingue de ucraniano a ingles, unica direccion soportada.
- Inferencia optimizada mediante CTranslate2 con cuantizacion INT8, apta para CPU.
- Decodificacion con busqueda por haz (la evaluacion usa beam 4).
- Tokenizacion basada en SentencePiece (`.spm`) heredada del modelo base HPLT.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No dispone de capacidades de vision, audio ni generacion de codigo.
- No es un modelo multilingue general: solo cubre el par uk-en.

## Casos de uso

- Traduccion de documentacion tecnica ucraniana a ingles en pipelines de localizacion: el modelo puede procesar lotes de frases con CTranslate2 en CPU y su tamano de 0,1 GB facilita su inclusion en contenedores ligeros.
- Traduccion de articulos periodisticos y contenido enciclopedico: es el dominio de FLORES-200, donde el modelo obtiene 36,85 spBLEU, por lo que es adecuado para prosa informativa y divulgativa.
- Subtitulado y traduccion de transcripciones: al ser un modelo ligero, puede desplegarse junto a un sistema de reconocimiento de voz en el mismo servidor sin GPU.
- Traduccion en entornos con recursos limitados (edge computing, servidores sin GPU): la cuantizacion INT8 y el formato CTranslate2 permiten ejecucion en CPU con latencia baja para frases cortas.
- Procesamiento por lotes de corpus uk-en para investigacion: util como linea base rapida en experimentos de traduccion automatica o para generar datos paralelos preliminares.
- Integracion en aplicaciones web de traduccion (como la mencionada Windy Traveler): el modelo puede servir como backend de un traductor de navegador para usuarios que necesiten convertir texto ucraniano a ingles.
- Filtrado y normalizacion de contenido ucraniano en sistemas de moderacion o analisis: traducir a ingles antes de aplicar clasificadores entrenados en ese idioma.

## Benchmarks y rendimiento

Evaluacion en FLORES-200 devtest, 200 frases, beam 4, CTranslate2 INT8 en CPU. Metricas: spBLEU (tokenizador `flores200`) y chrF (`word_order=0`).

| Modelo | spBLEU | chrF |
|---|---:|---:|
| Este modelo | 36,85 | 61,17 |
| Upstream HPLT (pre-fog) | 36,08 | no disponible |

El ajuste LoRA aporta una mejora de 0,77 puntos de spBLEU respecto al modelo upstream en la misma evaluacion. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,1 GB en INT8, por lo que el modelo cabe holgadamente en cualquier GPU consumer y en memoria RAM de CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en practicamente cualquier modelo (GTX 1050, RTX 3060, etc.).
- Opciones de despliegue: CTranslate2 (libreria nativa del modelo), con bindings de Python; tambien puede servirse mediante el servidor de CTranslate2 o integrarse en frameworks que lo soporten. No se distribuye en GGUF ni en formato transformers.
- Latencia y throughput estimados: no disponibles; la evaluacion se realizo en CPU con beam 4 sobre 200 frases, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translate-windy-hplt-uk-en | no disponible | no disponible | 36,85 spBLEU (FLORES-200 devtest) | CC-BY-4.0 | Hugging Face, CTranslate2 INT8 |
| HPLT/translate-uk-en-v2.0-hplt_opus | no disponible | no disponible | 36,08 spBLEU (FLORES-200 devtest) | CC-BY-4.0 | Hugging Face, Marian `.npz` |
| Otros modelos uk-en de Marian o NLLB | no disponible | no disponible | no disponible | variable | Hugging Face |

La comparativa se limita al modelo upstream, del que este deriva; no se dispone de datos de benchmarks de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Un solo par de idiomas y una sola direccion (ucraniano a ingles); no traduce en sentido inverso.
- La evaluacion se realizo unicamente sobre FLORES-200, que es prosa periodistica y enciclopedica; el rendimiento en registros conversacionales, coloquiales o tecnicos especializados no esta medido.
- No se realizo evaluacion humana, por lo que la calidad percibida en produccion puede diferir de las metricas automaticas.
- Riesgo de alucinacion y de traducciones literales en frases ambiguas o con terminologia especializada, comun en modelos Marian de este tamano.
- La licencia CC-BY-4.0 permite uso comercial y modificacion, pero exige atribucion al proyecto HPLT y a WindyTranslate; es obligatorio conservar el aviso de licencia y la procedencia.
- El modelo base fue marcado como `inference: false` en su repositorio original; la conversion a CTranslate2 es la via practica de uso.
- Se documenta un incidente previo de conversion corrupta a formato transformers; conviene usar exclusivamente el artefacto CTranslate2 publicado y verificar su hash SHA-256.
- No se dispone de informacion sobre sesgos linguisticos especificos ni sobre el tratamiento de variantes dialectales del ucraniano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-uk-en
- Modelo base HPLT: https://huggingface.co/HPLT/translate-uk-en-v2.0-hplt_opus
- Catalogo de modelos de WindyTranslate: https://windytranslate.com/models/translate-windy-hplt-uk-en
- Aplicacion Windy Traveler: https://windytraveler.com
