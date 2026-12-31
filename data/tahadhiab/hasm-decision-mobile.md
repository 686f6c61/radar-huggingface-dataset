# tahadhiab/hasm-decision-mobile

## Resumen

Hasm-decision Mobile (v1.0.0) es un paquete de enrutamiento semántico calibrado, orientado a árabe (árabe estándar moderno y dialecto yemení), exportado a ONNX para despliegue de baja latencia en CPU y dispositivos móviles. Lo desarrolla Taha Mohammed Mohammed Saleh Dhiab (usuario `tahadhiab`) y se publica bajo licencia Apache 2.0 con un tamaño de repositorio de 0,6 GB.

El modelo resuelve el problema de clasificar y enrutar decisiones de texto (etiquetas de decisión) en entornos con recursos limitados, donde no es viable servir un LLM grande. Se construye sobre el modelo de embeddings `silma-ai/silma-embedding-matryoshka-v0.1` y se evalúa con el conjunto `tahadhiab/hasm-decision-eval-ar`, con métricas de calibración y latencia verificadas.

Su relevancia actual radica en que combina un enfoque árabe-first (incluyendo dialecto yemení, poco cubierto por los modelos habituales) con un formato ONNX ejecutable en CPU, con latencias p50 de ~194 ms y un cumplimiento declarado de 5/5 puertas SLA en la suite de evaluación publicada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador semántico calibrado derivado de un modelo de embeddings; exportado a ONNX) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (empaquetado como runtime ONNX; no se detalla la precisión numérica) |
| Idiomas soportados | Árabe (MSA y dialecto yemení) e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (biblioteca `onnx`; también se menciona compatibilidad con Tencent NCNN) |

## Arquitectura y entrenamiento

La información disponible no detalla una arquitectura propia: el modelo se describe como un "pack" de enrutamiento semántico calibrado construido sobre el embedding `silma-ai/silma-embedding-matryoshka-v0.1` (con créditos adicionales a `oddadmix/laya-arabic`). El pipeline declarado es `text-classification`, y el artefacto se exporta a ONNX para inferencia de baja latencia en CPU y móvil. No se publican datos sobre número de tokens de entrenamiento, composición del dataset ni técnicas de alineación como RLHF o DPO.

La innovación destacable es el énfasis en calibración de decisiones y en métricas de SLA verificadas (puertas de evaluación y rendimiento out-of-schema), orientadas a producción en el borde. El runtime se apoya en ONNX Runtime y Tencent NCNN.

## Capacidades

- Clasificación y enrutamiento de decisiones de texto en árabe (MSA y yemení) e inglés.
- Calibración de confianza de las decisiones (relevante para sistemas de decisión automatizada).
- Ejecución en CPU y dispositivos móviles con latencias bajas declaradas (p50 ~194 ms en Linux CPU de 4 hilos con n=50).
- Empaquetado listo para servir mediante el CLI `hasm-decision` (`pull mobile`, `serve --pack onnx`).
- Soporte de evaluación de rechazo out-of-schema (`OOS = 0.0000` declarado en la suite A).
- No disponible: generación de texto libre, tool calling, agentes multi-paso, capacidades multimodales (visión/audio) o modo de razonamiento explícito.

## Casos de uso

- Enrutamiento de intenciones en apps móviles árabes: clasificar mensajes de usuario en categorías de decisión en el dispositivo, usando el pack ONNX en CPU para evitar latencia de red y costes de servidor.
- Atención al cliente en dialecto yemení: gestionar la clasificación de consultas en un dialecto árabe poco cubierto, aprovechando el soporte declarado de yemeni-arabic.
- Filtrado y moderación en el borde: aplicar una compuerta de decisión con confianza calibrada y rechazo out-of-schema (`OOS = 0.0000`) para descartar entradas fuera de dominio antes de escalar a un LLM mayor.
- Automatización de flujos documentales en árabe: clasificar campos o decisiones en pipelines de procesamiento sin GPU, con inferencia CPU de ~200 ms p50.
- Microservicio de decisión en contenedores sin GPU: desplegar con `hasm-decision serve --pack onnx --port 8080` en entornos Linux de 4 hilos, con un pico de RSS declarado de ~2,3 GB.
- Sistemas de decisión auditables: usar la calibración de confianza para registrar decisiones con probabilidad asociada y cumplir requisitos de trazabilidad.
- Preprocesado de prompts para agentes: decidir la ruta o herramienta antes de invocar un modelo generativo, reduciendo coste y latencia global.

## Benchmarks y rendimiento

Datos publicados en la model card (v1.0.0):

| Metrica | Valor |
|---|---:|
| Suite A SLA Gates | 5 / 5 PASS |
| Linux CPU limpio (4 hilos, n=50) | p50 193,94 ms / p95 354,10 ms / mean 220,92 ms |
| `peak_rss_mb` | 2324,09 MB |
| Out-of-Schema (OOS) | 0,0000 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores son de latencia y cumplimiento de SLA, no de precisión de clasificación por etiqueta.

## Requisitos de hardware

- Inferencia en CPU con ONNX Runtime; no se requiere GPU.
- Memoria: pico de RSS declarado de 2324,09 MB (~2,3 GB) en la prueba de referencia.
- Latencia de referencia: p50 ~194 ms, p95 ~354 ms con 4 hilos de CPU en Linux (n=50).
- Compatibilidad con GPU dedicadas (A100, H100, RTX 4090): no disponible, no se documenta ruta GPU.
- Despliegue: ONNX Runtime y Tencent NCNN; CLI `hasm-decision` con `pull` y `serve` sobre el pack ONNX.
- Throughput estimado: no disponible.

## Comparativa con modelos similares

No se han documentado comparativas contra modelos de la misma categoría en la información disponible. Como referencia indirecta, el propio autor cita el benchmark `nomeda-lab/arabic-decision-benchmark` como inspiración, y el modelo se basa en `silma-ai/silma-embedding-matryoshka-v0.1`, pero no se publican cifras comparativas frente a ellos.

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hasm-decision-mobile | No disponible | No disponible | SLA 5/5, p50 193,94 ms (CPU) | Apache 2.0 | Hugging Face (ONNX) |
| silma-ai/silma-embedding-matryoshka-v0.1 | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| oddadmix/laya-arabic | No disponible | No disponible | No disponible | No disponible | Citado como crédito base |

## Limitaciones y advertencias

- Cobertura lingüística limitada a árabe (MSA y yemení) e inglés; otros idiomas o dialectos árabes no están garantizados.
- Es un clasificador de decisiones, no un generador: no produce texto libre ni razonamiento abierto.
- No se publican métricas de precisión/recall por clase ni tamaño de entrenamiento, lo que dificulta evaluar la generalización fuera del conjunto de evaluación del autor.
- El conjunto de evaluación (`tahadhiab/hasm-decision-eval-ar`) y el modelo pertenecen al mismo autor; el riesgo de sesgo de evaluación es relevante.
- Consumo de memoria elevado para un modelo de borde: ~2,3 GB de RSS pico puede ser restrictivo en dispositivos móviles de gama media.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los modelos base citados (`silma-ai/silma-embedding-matryoshka-v0.1`, `oddadmix/laya-arabic`), cuyo detalle no está en la información disponible.
- Descargas declaradas: 0 al momento de la ficha; madurez de ecosistema y soporte comunitario aún no verificables.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/tahadhiab/hasm-decision-mobile
- Repositorio GitHub: https://github.com/tahadeab-ai/Hasm-decision
- Space de demostración: https://huggingface.co/spaces/tahadhiab/hasm-decision-studio
- Dataset de evaluación: https://huggingface.co/datasets/tahadhiab/hasm-decision-eval-ar
- Perfil del autor en GitHub: https://github.com/tahadeab-ai
- Perfil del autor en LinkedIn: https://www.linkedin.com/in/taha-dhiab
- Modelo base: https://huggingface.co/silma-ai/silma-embedding-matryoshka-v0.1
- Benchmark citado: https://huggingface.co/nomeda-lab/arabic-decision-benchmark (referencia en la model card; URL no verificada en la información disponible)
