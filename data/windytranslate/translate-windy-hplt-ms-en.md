# WindyTranslate/translate-windy-hplt-ms-en

## Resumen

`translate-windy-hplt-ms-en` es un modelo de traducción automática neuronal bilingüe (malayo a inglés) publicado por WindyTranslate, derivado del modelo `HPLT/translate-ms-en-v2.0-hplt_opus` del proyecto HPLT. Se distribuye en formato CTranslate2 cuantizado a INT8, lo que reduce el peso del repositorio a unos 0,1 GB y permite inferencia en CPU con baja latencia. La arquitectura subyacente es Marian, un transformer encoder-decoder estándar para traducción secuencial.

El modelo incorpora un ajuste fino LoRA mínimo (rango 8, alpha 16, 50 pasos, módulos `q_proj` y `v_proj`) fusionado en los pesos base, entrenado sobre 2000 pares de frases del corpus opus100 en-ms. El delta máximo de pesos es de 3,271e-05, por lo que el modelo es funcionalmente casi idéntico al original de HPLT. Su relevancia radica en que recupera un artefacto que había sido descartado tras una conversión defectuosa a formato transformers, y lo ofrece listo para producción en CTranslate2 con licencia CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | malayo (ms) a ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (model.bin) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder diseñado específicamente para traducción automática. El modelo base fue entrenado por el proyecto HPLT sobre datos de opus, y WindyTranslate aplicó un ajuste fino LoRA deliberadamente mínimo: rango 8, alpha 16, tasa de aprendizaje 2,5e-06, 50 pasos, semilla 42, con módulos objetivo `q_proj` y `v_proj`. Los datos de entrenamiento fueron 2000 pares de frases de opus100 en-ms. Solo se modificaron 36 tensores, con un delta absoluto máximo de 3,271e-05.

La conversión a CTranslate2 se realizó desde los archivos nativos `.npz` de Marian mediante el conversor oficial, tras un intento previo fallido de conversión a formato transformers que corrompió los pesos. El artefacto cuantizado descargable tiene hash SHA-256 `c1667db32bfb2f7cb68f32a40dfd3bf61445909380d9e603c809779085bcec19`, verificado sobre el propio artefacto cuantizado.

## Capacidades

- Traducción de texto de malayo a inglés, únicamente en ese par de idiomas.
- Inferencia en CPU mediante CTranslate2 con cuantización INT8.
- Decodificación con beam search (la evaluación usó beam 4).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües más allá del par ms-en.
- No dispone de modo de razonamiento ni capacidades de visión o audio.

## Casos de uso

- Traducción de contenidos web malayos a inglés: el modelo puede procesar artículos o páginas en malayo y producir texto en inglés con calidad de noticia o prosa enciclopédica, que es el dominio de evaluación (FLORES-200).
- Localización de documentación técnica: útil para traducir manuales o fichas de producto escritas en malayo a inglés antes de su publicación, aprovechando la cuantización INT8 para ejecutarse en servidores sin GPU.
- Procesamiento por lotes en pipelines de datos: al ser un modelo de 0,1 GB en CTranslate2, puede integrarse en flujos de limpieza o normalización de corpus malayos para investigación lingüística o entrenamiento de otros modelos.
- Traducción en entornos con recursos limitados: su tamaño reducido permite desplegarlo en contenedores pequeños o dispositivos edge con CPU, sin necesidad de GPU dedicada.
- Servicio de traducción bajo demanda en aplicaciones web: puede exponerse como microservicio que recibe texto en malayo y devuelve inglés, con latencia baja en CPU gracias a INT8.
- Evaluación comparativa de modelos de traducción: sirve como referencia reproducible (semilla 42, delta de pesos documentado) para experimentos de ajuste fino o cuantización en pares de idiomas de bajos recursos.

## Benchmarks y rendimiento

Evaluación en FLORES-200 devtest, 200 frases, beam 4, CTranslate2 INT8 en CPU. Métricas: spBLEU (tokenizador `flores200`) y chrF (`word_order=0`).

| Modelo | spBLEU | chrF |
|---|---:|---:|
| Este modelo | 42,23 | 64,08 |
| Upstream, pre-fog | 41,34 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, el modelo INT8 de 0,1 GB ocupa menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer sirve; no requiere A100 ni H100.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, incluso integradas) y en CPU.
- Opciones de despliegue: CTranslate2 (biblioteca nativa), con soporte para Python y servidor de traducción; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translate-windy-hplt-ms-en | no disponible | no disponible | spBLEU 42,23 (FLORES-200) | CC-BY-4.0 | Hugging Face, CTranslate2 INT8 |
| HPLT/translate-ms-en-v2.0-hplt_opus | no disponible | no disponible | spBLEU 41,34 (FLORES-200) | CC-BY-4.0 | Hugging Face, Marian nativo |
| Otros modelos ms-en | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo cubre el par malayo-inglés; no traduce otros idiomas.
- La evaluación se realizó únicamente sobre FLORES-200 (noticias y prosa enciclopédica), por lo que el rendimiento en registro conversacional no está medido.
- No se realizó evaluación humana.
- Riesgo de alucinación en traducción: no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles.
- La licencia CC-BY-4.0 permite uso comercial y modificación, pero exige atribución; el aviso de atribución se incluye en la model card.
- El modelo base no fue entrenado por WindyTranslate; el ajuste LoRA es mínimo y el delta de pesos es de 3,271e-05, por lo que las mejoras sobre el original son marginales.
- No se indica longitud máxima de contexto; conviene validar con frases largas antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-ms-en
- Modelo base: https://huggingface.co/HPLT/translate-ms-en-v2.0-hplt_opus
- Catálogo de modelos: https://windytranslate.com/models/translate-windy-hplt-ms-en
- Aplicación web: https://windytraveler.com
