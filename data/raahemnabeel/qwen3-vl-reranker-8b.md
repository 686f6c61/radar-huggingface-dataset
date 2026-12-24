# raahemnabeel/qwen3-vl-reranker-8b

## Resumen

`raahemnabeel/qwen3-vl-reranker-8b` es un port del modelo multimodal de reranking Qwen3-VL-Reranker-8B de Qwen (Alibaba) para hardware Tenstorrent Blackhole (p100, p150 y p300), empaquetado mediante `tt-model-manager` 0.1.0 y publicado como contenedor servible con `tt serve`. El modelo puntúa la relevancia de un documento respecto a una consulta, admitiendo texto, imágenes, capturas de pantalla, vídeo o combinaciones de ellos en cualquiera de los dos lados. No es un modelo generativo: devuelve una puntuación de relevancia por candidato.

La arquitectura combina una torre de texto Qwen3-VL de 36 capas con un ViT de 27 capas con DeepStack, y calcula la puntuación como la diferencia entre los logits de "yes" y "no" tras el prompt oficial de reranking. Se expone como API HTTP `/v1/rerank` con el esquema de Cohere, Jina y vLLM, de modo que puede sustituir a otros rerankers en pipelines de RAG sin cambiar el cliente. Cada chip Tenstorrent aloja una copia completa del modelo en paralelo de datos, por lo que añadir chips multiplica los documentos procesados por segundo en lugar de reducir la latencia individual.

Su relevancia actual radica en dos factores: cubre el reranking multimodal de segunda etapa (texto, imagen, vídeo, más de 30 idiomas) y demuestra un despliegue de inferencia no-GPU sobre aceleradores Tenstorrent con perfiles de servicio documentados (p150, p100, p300, p300x2, p150x2, p150x4). El repositorio ocupa 2,1 GB y los pesos son los del modelo base sin modificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Torre de texto Qwen3-VL de 36 capas + ViT de 27 capas con DeepStack (reranker multimodal) |
| Parametros totales | 8B (según nombre del modelo; desglose no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (presupuesto de píxeles oficial de 7680 tokens para vídeo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Mas de 30 idiomas (según la model card; lista concreta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos originales de Qwen/Qwen3-VL-Reranker-8B descargados en la primera ejecución; conversión a TTNN gestionada por tt-model-manager (formato exacto de los ficheros no disponible) |

## Arquitectura y entrenamiento

El modelo es un reranker multimodal construido sobre el backbone Qwen3-VL: una torre de texto de 36 capas acoplada a un ViT de 27 capas con DeepStack que inyecta características visuales en varias profundidades del codificador de texto. La puntuación de relevancia se obtiene leyendo la diferencia `logit("yes") - logit("no")` al final del prompt oficial del reranker, formato heredado del reranker de Qwen. El port a Tenstorrent reutiliza la torre de visión ViT de Blackhole procedente del bundle Ornith-1.5 (`qwen36 ViT`), según indica la model card.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF, DPO o ajuste supervisado específico para la tarea de ranking. Tampoco se detalla el proceso de entrenamiento del port: la model card indica explícitamente que los pesos no se han modificado y que el trabajo consiste en el port TTNN (`models/autoports/qwen_qwen3_vl_reranker_8b`) y su empaquetado. La innovación destacable del despliegue es la paralelización por réplica: cada chip contiene una copia completa del modelo, de modo que p300 (2 chips) duplica el rendimiento de p150 y p300x2 (4 chips) lo cuadruplica.

## Capacidades

- Reranking multimodal de segunda etapa: puntúa pares consulta-documento donde consulta y documento pueden ser texto, imagen, vídeo o mezclas.
- Entrada de imagen: base64 o data URL, en cualquier formato soportado por PIL, hasta 16 imágenes por campo.
- Entrada de vídeo: base64 de mp4/webm con muestreo configurable por `fps` (máximo 64 fotogramas, presupuesto oficial de 7680 tokens de píxeles), o lista explícita de fotogramas en base64.
- Instrucción de tarea configurable mediante el campo `instruction` (etiqueta `<Instruct>` en el prompt); valor por defecto: "Given a search query, retrieve relevant candidates that answer the query."
- API compatible con el esquema de Cohere, Jina y vLLM en `POST /v1/rerank`, con campos `query`, `documents` (de 1 a 1000 candidatos), `instruction`, `top_n`, `return_documents` y `raw_scores`.
- Multilingüe: más de 30 idiomas según la model card.
- Demostración Gradio integrada en los perfiles `demo` y `p300x2-demo`, con búsqueda sobre una biblioteca empaquetada de 61 imágenes, 42 textos multilingües, 29 fragmentos de código y 10 vídeos cortos.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso por sí mismo.

## Casos de uso

- Reranking de segunda etapa en pipelines RAG: tras recuperar los N mejores candidatos con un modelo de embeddings como Qwen3-VL-Embedding, el reranker reordena hasta 1000 documentos por consulta para mejorar la precisión del contexto que se envía al LLM generador.
- Búsqueda multimodal sobre catálogo de imágenes: dada una consulta textual, puntuar fotografías de producto, fichas escaneadas o capturas de pantalla mezcladas con descripciones textuales en una sola llamada a `/v1/rerank`.
- Búsqueda de vídeo por descripción: indexar vídeos cortos muestreando fotogramas con `fps` configurable (hasta 64 fotogramas) y reordenar los resultados según la consulta del usuario.
- Reranking de documentación técnica y código: la biblioteca de demostración incluye fragmentos de código, lo que sugiere uso para reordenar resultados de búsqueda en repositorios o documentación interna.
- Atención al cliente con base de conocimiento multilingüe: reordenar artículos de ayuda y capturas de interfaz en más de 30 idiomas antes de que un modelo generativo redacte la respuesta.
- Evaluación de calidad de recuperación en investigación: usar `raw_scores` (diferencia de logits yes/no) para calibrar umbrales de relevancia y comparar configuraciones de retrieval de forma reproducible.
- Búsqueda en archivos con OCR imperfecto: combinar capturas de pantalla o páginas escaneadas con texto extraído y dejar que el reranker puntúe la relevancia conjunta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de nDCG, MRR ni comparaciones cuantitativas con otros rerankers. El único dato de rendimiento relativo indicado es la escalabilidad por réplica: p300 (2 chips) ofrece aproximadamente el doble de rendimiento que p150 y p300x2 (4 chips) aproximadamente el cuádruple, con una copia del modelo por chip.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Blackhole (no GPU). Perfiles soportados: p100 (1 chip, 7 bancos DRAM), p150 (1 chip, perfil por defecto), p300 (2 chips), p300x2 (QuietBox 2, 4 chips), p150x2 y p150x4.
- VRAM: no aplica; el modelo se ejecuta sobre la DRAM y las matrices Tensix del acelerador Tenstorrent. No se proporciona el consumo de memoria por chip.
- Requisitos del sistema: Docker, CLI `tt` (instalable con `uv tool install tenstorrent`) o `tt-model`, 1 GB de hugepages montadas en `/dev/hugepages-1G` y aproximadamente 20 GB de disco libre para el checkpoint y los pesos convertidos.
- Despliegue: `tt serve raahemnabeel/qwen3-vl-reranker-8b` (o `tt-model serve ...`), servidor HTTP propio en el puerto 20000; el primer arranque compila kernels y tarda varios minutos.
- Latencia y throughput: no disponibles en cifras absolutas; solo las relaciones relativas de escalado por número de chips.
- No cabe en GPU de consumo: el paquete no está orientado a CUDA; para GPU habría que usar el modelo base Qwen/Qwen3-VL-Reranker-8B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| raahemnabeel/qwen3-vl-reranker-8b (este) | 8B | No disponible | Texto, imagen, vídeo | Apache 2.0 | HF, servido en Tenstorrent Blackhole |
| Qwen/Qwen3-VL-Reranker-8B | 8B | No disponible | Texto, imagen, vídeo | Apache 2.0 | HF (modelo base, pesos idénticos) |
| Rerankers de texto de dos torres (tipo BGE o Cohere Rerank) | No disponible | No disponible | Solo texto | Variable | No disponible en el material consultado |
| Qwen3-VL-Embedding (primera etapa) | No disponible | No disponible | Texto, imagen, vídeo | No disponible | HF, mencionado como recuperador asociado |

La comparativa cuantitativa de rendimiento entre estos modelos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no responde preguntas ni mantiene conversaciones; solo puntúa relevancia.
- La API expuesta no es compatible con OpenAI Chat Completions; los clientes deben adaptarse al esquema de `/v1/rerank` de Cohere, Jina o vLLM.
- Las URLs de imagen o vídeo se rechazan salvo que el servidor active una configuración específica (la model card se corta en `QWEN3_V...`); es necesario enviar los datos en base64.
- Dependencia de hardware Tenstorrent Blackhole: no se puede ejecutar en GPU NVIDIA o AMD con este paquete.
- El primer arranque requiere compilación de kernels (varios minutos) y 20 GB de disco libre; el checkpoint se descarga en la primera ejecución y no está incluido en la imagen.
- Riesgo de alucinación no aplica en el sentido generativo, pero los scores pueden estar mal calibrados para dominios fuera de distribución; la model card no publica métricas de fiabilidad.
- Sesgos conocidos no documentados; el modelo hereda los del backbone Qwen3-VL y de los datos de entrenamiento, no descritos.
- Idioma: se indica soporte de más de 30 idiomas sin evaluación publicada por idioma.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las licencias de la biblioteca de demostración empaquetada (`code/models/autoports/qwen_qwen3_vl_reranker_8b/demo/library/LICENSES.md`), que es contenido de terceros.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y ha sido actualizado recientemente (2026-12-21); la madurez del port no está contrastada por la comunidad.

## Enlaces

- [Modelo en Hugging Face (raahemnabeel/qwen3-vl-reranker-8b)](https://huggingface.co/raahemnabeel/qwen3-vl-reranker-8b)
- [Modelo base: Qwen/Qwen3-VL-Reranker-8B](https://huggingface.co/Qwen/Qwen3-VL-Reranker-8B)
- [tt-model-manager](https://github.com/tenstorrent/tt-model-manager)
- [Tenstorrent CLI: prerequisitos](https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md)
