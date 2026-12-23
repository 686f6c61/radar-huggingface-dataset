# WindyTranslate/translate-windy-hplt-en-fa

## Resumen

`translate-windy-hplt-en-fa` es un modelo de traducción automática neuronal bilingüe inglés-persa (en→fa), derivado de `HPLT/translate-en-fa-v2.0-hplt_opus` del proyecto HPLT y redistribuido por WindyTranslate (Windstorm Labs). Se distribuye en formato CTranslate2 con cuantización INT8, lo que reduce el tamaño del repositorio a 0,1 GB y permite inferencia en CPU con baja latencia.

El modelo parte de una arquitectura Marian (transformer encoder-decoder) y añade un ajuste fino LoRA deliberadamente mínimo, denominado "windy hallmark", fusionado en los pesos base. Su relevancia práctica radica en que ofrece una alternativa ligera, reproducible y con procedencia verificable para traducción en→fa en entornos sin GPU, con licencia CC-BY-4.0 que permite uso comercial con atribución.

En FLORES-200 devtest (200 frases, beam 4, INT8 en CPU) obtiene 32,9 spBLEU y 51,94 chrF, ligeramente por encima del modelo upstream previo al ajuste (32,79 spBLEU).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | ingles (en) y persa (fa), solo direccion en→fa |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`), derivado de Marian `.npz` |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de tipo Marian, la arquitectura estándar de la familia OPUS-MT/HPLT para traducción neuronal. El modelo base fue entrenado por el proyecto HPLT sobre datos OPUS y publicado en formato Marian nativo (`.npz`, `.spm`, `.vocab`); WindyTranslate lo convirtió posteriormente a CTranslate2 con cuantización INT8.

Sobre los pesos base se aplicó un ajuste fino LoRA mínimo: rango 8, alpha 16, tasa de aprendizaje 2,5e-06, 50 pasos, módulos objetivo `q_proj` y `v_proj`, semilla 42 (reproducible) y 2000 pares de frases de `Helsinki-NLP/opus-100` en-fa. El ajuste modificó 36 tensores con una delta absoluta máxima de peso de 4,309e-05, por lo que el efecto sobre el comportamiento del modelo es marginal y medible. La model card documenta un incidente de conversión previo a transformers que corrompió los pesos y fue recuperado el 2026-07-26 convirtiendo el `.npz` original con el conversor oficial de Marian.

## Capacidades

- Traducción automática bilingüe inglés→persa (en→fa), un único par de idiomas y una sola dirección.
- Inferencia optimizada para CPU mediante CTranslate2 con cuantización INT8.
- Decodificación con búsqueda por haz (beam search), configurable (evaluado con beam 4).
- Sin soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Sin capacidades multimodales (visión, audio) ni modo de razonamiento.
- Sin soporte multilingüe más allá del par en→fa.

## Casos de uso

- Traducción de documentación técnica en inglés a persa en pipelines por lotes: el modelo puede procesar corpus completos en CPU con CTranslate2, sin necesidad de GPU, gracias a su tamaño reducido (0,1 GB).
- Localización de sitios web y aplicaciones: integrado como microservicio de traducción en→fa para contenido estático, con latencia baja en CPU y huella de memoria mínima.
- Traducción de titulares y artículos de prensa: el modelo está evaluado en FLORES-200, un corpus de noticias y prosa enciclopédica, por lo que su rendimiento es más fiable en este registro.
- Preprocesado de datos para entrenamiento de modelos en persa: traducción automática de corpus ingleses a persa para aumentar datasets de entrenamiento o evaluación.
- Traducción en entornos con recursos limitados: despliegue en contenedores pequeños o dispositivos edge donde no hay GPU disponible, aprovechando la cuantización INT8.
- Traducción de consultas y mensajes en aplicaciones de atención al usuario: para mensajes cortos en inglés que deban mostrarse en persa, siempre que se valide el registro conversacional (no evaluado).
- Base para ajuste fino adicional: al ser un modelo Marian pequeño con licencia CC-BY-4.0, puede servir como punto de partida para adaptaciones de dominio con LoRA.

## Benchmarks y rendimiento

Evaluación en FLORES-200 devtest, 200 frases, beam 4, CTranslate2 INT8 en CPU. Métricas: spBLEU (tokenizador `flores200`) y chrF (`word_order=0`).

| Modelo | spBLEU | chrF |
|---|---:|---:|
| translate-windy-hplt-en-fa | 32,9 | 51,94 |
| upstream, pre-fog | 32,79 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo es exclusivamente de traducción.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el artefacto distribuido (INT8 en CPU); el repositorio ocupa 0,1 GB, por lo que la memoria RAM necesaria es del orden de cientos de MB.
- GPU recomendadas: no disponible; el modelo está optimizado para CPU con CTranslate2. Puede ejecutarse en GPU si se dispone de CTranslate2 con soporte CUDA, pero no hay datos de rendimiento publicados.
- Cabe en cualquier GPU consumer y en CPU sin GPU dedicada.
- Opciones de despliegue: CTranslate2 (librería nativa del artefacto) y, potencialmente, servidores compatibles con CTranslate2; no hay artefactos GGUF ni safetensors publicados en este repositorio.
- Latencia y throughput estimados: no disponible; solo se documenta la configuración de evaluación (beam 4, INT8, CPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translate-windy-hplt-en-fa | no disponible | no disponible | 32,9 spBLEU / 51,94 chrF (FLORES-200) | CC-BY-4.0 | CTranslate2 INT8, 0,1 GB |
| HPLT/translate-en-fa-v2.0-hplt_opus | no disponible | no disponible | 32,79 spBLEU (FLORES-200, pre-fog) | CC-BY-4.0 | Marian nativo (`.npz`) |
| Otros modelos en→fa de la familia OPUS-MT | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base upstream, ya que no se han proporcionado datos de otros modelos comparables de traducción en→fa.

## Limitaciones y advertencias

- Un solo par de idiomas (en→fa) y una sola dirección; no traduce persa→inglés.
- FLORES-200 es prosa periodística y enciclopédica; el rendimiento en registro conversacional o coloquial no está caracterizado.
- No se realizó evaluación humana; las métricas son automáticas (spBLEU y chrF) sobre 200 frases.
- Riesgo de alucinación y errores de traducción inherente a los modelos Marian pequeños, especialmente en dominios especializados.
- Licencia CC-BY-4.0: permite uso comercial y modificación, pero exige atribución; la model card incluye el aviso de atribución al proyecto HPLT.
- Windstorm Labs no entrenó el modelo base; cualquier garantía sobre los datos de entrenamiento originales depende del proyecto HPLT.
- El ajuste LoRA aplicado es de efecto mínimo (delta máxima 4,309e-05), por lo que no debe esperarse una mejora sustancial frente al modelo upstream.
- La procedencia se verificó mediante hashes SHA-256 del `model.bin` cuantizado descargado, no solo de los pesos internos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-en-fa
- Modelo base: https://huggingface.co/HPLT/translate-en-fa-v2.0-hplt_opus
- Ficha y puntuaciones en WindyTranslate: https://windytranslate.com/models/translate-windy-hplt-en-fa
- Aplicación web Windy Traveler: https://windytraveler.com
- Dataset de ajuste: https://huggingface.co/datasets/Helsinki-NLP/opus-100
