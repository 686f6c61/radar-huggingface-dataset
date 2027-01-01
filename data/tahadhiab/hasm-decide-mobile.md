# tahadhiab/hasm-decide-mobile

## Resumen

Hasm-decision Mobile (v1.0.0) es un paquete de enrutamiento semántico calibrado, orientado a árabe (árabe estándar moderno y dialecto yemení), exportado a ONNX para inferencia en CPU y dispositivos móviles. Lo desarrolla Taha Mohammed Mohammed Saleh Dhiab (tahadhiab) y se deriva del modelo de embeddings `silma-ai/silma-embedding-matryoshka-v0.1`, con atribución adicional a `oddadmix/laya-arabic`. El pipeline declarado en Hugging Face es `text-classification` y el paquete combina un modelo ONNX de 520,63 MiB con un cabezal de decisión (`head_weights.safetensors`, 6,76 MiB) cuantizado.

El problema que resuelve es la clasificación y el enrutamiento de decisiones con umbrales calibrados en árabe, con baja latencia en entornos sin GPU. Según la model card, el paquete supera las cinco puertas SLA de la "Suite A" y reporta una tasa de fuera de esquema (`OOS`) de 0,0000. Su relevancia actual radica en que cubre un nicho poco atendido, el árabe dialectal yemení, con un formato de despliegue pensado para móvil y edge (ONNX Runtime y NCNN), aunque el repositorio tiene un historial de adopción mínimo (0 descargas y 1 like en el momento de la consulta).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de embeddings con cabezal de clasificación/decisión exportado a ONNX (no se detalla la arquitectura interna del backbone) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Pesos del cabezal en safetensors y grafo ONNX `model_fp32.onnx`; la model card no detalla esquemas de cuantización adicionales |
| Idiomas soportados | Árabe (`ar`, incluido yemení) e inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_fp32.onnx`, 520,63 MiB) y safetensors (`head_weights.safetensors`, 6,76 MiB) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo deriva de `silma-ai/silma-embedding-matryoshka-v0.1`, un modelo de embeddings con truncamiento matryoshka, sobre el que se ha construido un cabezal de decisión calibrado y se ha exportado el conjunto a ONNX para ejecución en CPU y móvil. La model card cita también `oddadmix/laya-arabic` como modelo base y `nomeda-lab/arabic-decision-benchmark` como inspiración para la evaluación, además de ONNX Runtime y Tencent NCNN como pilas de ejecución.

No se publican en la información proporcionada datos sobre volumen de tokens de entrenamiento, composición del dataset de entrenamiento, uso de RLHF/DPO ni innovaciones técnicas internas del backbone. Sí se menciona una calibración de umbrales de decisión como componente central del sistema ("calibrated decision system") y un conjunto de evaluación propio, `tahadhiab/hasm-decision-eval-ar`, con el que se verifican las puertas SLA.

## Capacidades

- Clasificación de texto y enrutamiento semántico de decisiones en árabe (árabe estándar moderno y dialecto yemení) con umbrales calibrados.
- Detección de entradas fuera de esquema (`OOS`), con una tasa reportada de 0,0000.
- Soporte de inglés como segundo idioma declarado.
- Inferencia en CPU y en dispositivos móviles mediante exportación ONNX, con baja latencia según las métricas publicadas.
- Despliegue como servicio HTTP a través de la CLI `hasm-decision serve`.
- No se documentan capacidades de generación de texto, razonamiento multi-paso, uso de herramientas, visión ni audio.

## Casos de uso

- Enrutamiento de consultas en un asistente de atención al cliente en árabe: el modelo clasifica la intención o categoría de la consulta y decide a qué flujo o agente derivarla, con la ventaja de cubrir tanto árabe estándar como dialecto yemení.
- Filtrado previo en aplicaciones móviles sin conexión: al ejecutarse en ONNX Runtime sobre CPU, puede clasificar mensajes o peticiones en el propio dispositivo antes de contactar con un servidor.
- Moderación o triaje de contenido en árabe yemení: la detección de fuera de esquema (`OOS` con tasa 0,0000 reportada) permite rechazar entradas no cubiertas por el esquema de decisión.
- Servicio de decisión en backend con la CLI `hasm-decision serve` (`--pack onnx --port 8080`): integrable como microservicio HTTP en pipelines de procesamiento de texto árabe.
- Enrutamiento semántico en pipelines RAG multilingües: clasificar la consulta del usuario antes de recuperar o responder, con un coste de inferencia bajo en hardware modesto.
- Investigación y evaluación en PNL árabe: el paquete incluye un dataset de evaluación (`hasm-decision-eval-ar`) y una suite de puertas SLA reutilizables para medir decisiones calibradas en dialectos árabes.

## Benchmarks y rendimiento

La model card publica métricas de rendimiento y de la suite de evaluación propia, no resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.):

| Métrica | Valor |
|---|---|
| Suite A SLA Gates | 5 / 5 PASS |
| Latencia en CPU Linux (4 hilos, n=50) | p50 193,94 ms / p95 354,10 ms / media 220,92 ms |
| `peak_rss_mb` | 2324,09 MB |
| Fuera de esquema (`OOS`) | 0,0000 |

No se han publicado resultados de benchmarks en la información disponible más allá de estas métricas.

## Requisitos de hardware

- VRAM: no aplica en el modo de despliegue principal, que es CPU (ONNX Runtime); no se publica requisito de VRAM para ejecución en GPU.
- Memoria RAM: la model card reporta un `peak_rss_mb` de 2324,09 MB en CPU Linux con 4 hilos.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU y móvil, y se cita Tencent NCNN como stack de ejecución móvil.
- Cabe en GPU de consumo: no se documenta; por tamaño del grafo ONNX (520,63 MiB) sería apto para cualquier GPU de consumo, pero no hay datos oficiales.
- Opciones de despliegue: ONNX Runtime vía `hasm-decision serve --pack onnx --pack-dir ./models/mobile --port 8080`; descarga del paquete con `hasm-decision pull mobile --dest ./models/mobile`; tencent NCNN para móvil.
- Latencia y throughput: latencia p50 de 193,94 ms y p95 de 354,10 ms en CPU Linux con 4 hilos (n=50). El throughput no está disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tahadhiab/hasm-decision-mobile | No disponible | No disponible | Suite A 5/5 PASS; p50 193,94 ms CPU (4 hilos) | Apache-2.0 | ONNX + safetensors en HF; CLI y GitHub |
| silma-ai/silma-embedding-matryoshka-v0.1 (base) | No disponible | No disponible | No disponible | No disponible | HF |
| oddadmix/laya-arabic (base) | No disponible | No disponible | No disponible | No disponible | HF |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos base en la información proporcionada, por lo que la comparativa se limita a la relación de derivación y licencia de este paquete.

## Limitaciones y advertencias

- Ámbito lingüístico limitado: la información solo declara árabe (árabe estándar y yemení) e inglés; otros dialectos árabes no están verificados.
- Adopción practicamente nula: 0 descargas y 1 like en el momento de la consulta, lo que reduce la evidencia externa de calidad en producción.
- Datos de arquitectura y entrenamiento ausentes: no se publican parámetros, longitud de contexto, tokens de entrenamiento ni composición del dataset, lo que dificulta estimar generalización y riesgos de sesgo.
- Las métricas de evaluación son propias (Suite A y dataset `hasm-decision-eval-ar`), sin comparación externa con benchmarks estándar; la cifra de `OOS` 0,0000 debe interpretarse en ese contexto.
- Consumo de memoria elevado para un modelo "móvil": `peak_rss_mb` de 2324,09 MB en CPU, a tener en cuenta en dispositivos con poca RAM.
- Los pesos del cabezal están declarados como `head_weights.safetensors`, pero la exportación principal es el grafo ONNX; verificar la reproducibilidad de checksums al desplegar.
- Licencia Apache-2.0: permite uso comercial con atribución; conviene revisar las licencias de los modelos base citados (`silma-ai/silma-embedding-matryoshka-v0.1` y `oddadmix/laya-arabic`).
- No se documentan capacidades de generación ni razonamiento; el uso debe limitarse a clasificación y enrutamiento de decisiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahadhiab/hasm-decision-mobile
- Repositorio GitHub: https://github.com/tahadeab-ai/Hasm-decision
- Space de demostración: https://huggingface.co/spaces/tahadhiab/hasm-decision-studio
- Dataset de evaluación: https://huggingface.co/datasets/tahadhiab/hasm-decision-eval-ar
- Modelo base: `silma-ai/silma-embedding-matryoshka-v0.1` (en Hugging Face)
- Modelo base citado: `oddadmix/laya-arabic` (en Hugging Face)
- Benchmark de inspiración: `nomeda-lab/arabic-decision-benchmark` (en Hugging Face)
- Autor en GitHub: https://github.com/tahadeab-ai
- Autor en LinkedIn: https://www.linkedin.com/in/taha-dhiab
