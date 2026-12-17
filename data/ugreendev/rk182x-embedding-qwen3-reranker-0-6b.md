# UGREENDEV/RK182X-EMBEDDING-Qwen3-Reranker-0.6B

## Resumen

RK182X-EMBEDDING-Qwen3-Reranker-0.6B es una conversión a formato RKNN del modelo Qwen/Qwen3-Reranker-0.6B, publicada por UGREENDEV para su ejecución en las NPU Rockchip RK1820 y RK1828. El modelo original es un reranker de texto de 0,6B parámetros derivado de la familia Qwen3, diseñado para puntuar la relevancia de pasajes candidatos frente a una consulta, una pieza clave en pipelines de recuperación aumentada (RAG) y búsqueda semántica.

La relevancia de esta publicación radica en que traslada un reranker de 0,6B a hardware de borde con aceleración NPU, con una cuantización w4a16, 8 núcleos NPU y una ventana de contexto de 2048 tokens, lo que permite ejecutar la etapa de re-ranking en dispositivos embebidos sin depender de GPUs dedicadas ni de la nube. El repositorio ocupa aproximadamente 0,6 GB e incluye los artefactos convertidos, sumas de verificación SHA-256 y documentación de configuración.

Se trata de un derivado cuantizado de los pesos originales, no de los pesos sin modificar, y mantiene la licencia Apache 2.0 del modelo base. La publicación está orientada a desarrolladores que integran búsqueda y RAG en equipos con NPU Rockchip RK182X.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), convertido a RKNN para NPU |
| Parametros totales | 0,6B (modelo base Qwen3-Reranker-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (2k) |
| Tipos de cuantizacion | w4a16 (pesos 4 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN (artefactos convertidos); el repo incluye también etiquetas GGUF |
| Runtime | RKNN Runtime v1.1.0 |
| Chips soportados | RK1820, RK1828 (etiqueta RK182X) |
| Nucleos NPU | 8 |
| KVCache | fp16 |
| Longitud maxima de texto | 2048 tokens |
| Tamano del repositorio | ~0,6 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-Reranker-0.6B, un transformer decoder-only de la familia Qwen3 con 0,6B parámetros, afinado como reranker de texto: recibe una consulta y un conjunto de documentos candidatos y produce puntuaciones de relevancia para ordenarlos. La versión publicada aquí no es un entrenamiento nuevo, sino una conversión de los pesos del modelo base a RKNN, con cuantización w4a16 y configuración de 8 núcleos NPU y contexto de 2048 tokens.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento del modelo base, el número de tokens utilizados, ni si hubo etapas de RLHF o DPO. La conversión incluye un archivo NOTICE con la atribución y las modificaciones aplicadas respecto a los pesos originales, y el repositorio proporciona sumas SHA-256 para verificar la integridad de los artefactos antes del despliegue.

## Capacidades

- Re-ranking de textos: puntúa la relevancia de pasajes candidatos frente a una consulta y devuelve puntuaciones de relevancia.
- Búsqueda semántica y recuperación: adecuado como segunda etapa de re-ranking en pipelines de RAG.
- Procesamiento de texto con ventana de contexto de 2048 tokens.
- Ejecución en NPU Rockchip RK1820 y RK1828 mediante RKNN Runtime v1.1.0.
- Compatible con endpoints (etiqueta endpoints_compatible) y con el pipeline text-ranking de Hugging Face.
- No se documentan capacidades de generación libre, tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Re-ranking en pipelines RAG: el modelo recibe la consulta del usuario y los fragmentos recuperados por un retriever (por ejemplo, búsqueda vectorial) y reordena los candidatos por relevancia antes de pasarlos al LLM generador, mejorando la precisión de las respuestas con una ventana de 2048 tokens.
- Búsqueda documental en dispositivos de borde: al ejecutarse en NPU RK1820/RK1828, permite reordenar resultados de búsqueda local en equipos embebidos sin conexión a la nube ni GPU dedicada.
- Atención al cliente automatizada: integrado en un sistema de FAQ o base de conocimiento, puntúa las respuestas candidatas para seleccionar la más relevante a la consulta del usuario en un flujo multi-turno.
- Filtrado de resultados en motores de búsqueda internos: como etapa de precisión tras la recuperación inicial, ordena documentos corporativos por relevancia semántica frente a la consulta.
- Sistemas de recomendación de contenido textual: puntúa artículos, noticias o fichas de producto frente a los intereses expresados por el usuario para ordenar el feed.
- Clasificación y priorización de tickets de soporte: el reranker puntúa la similitud entre el ticket entrante y una base de incidencias conocidas para enrutarlo al equipo o solución adecuados.
- Evaluación de calidad de recuperación: en entornos de investigación, se usa para medir y comparar el rendimiento de distintos retrievers mediante las puntuaciones de relevancia generadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Rockchip RK1820 y RK1828 (etiqueta RK182X), con 8 núcleos NPU configurados.
- Runtime: RKNN Runtime v1.1.0 y driver correspondiente; verificar la versión en el dispositivo con `rknn-smi -v` antes de ejecutar.
- VRAM/RAM: no disponible de forma explícita; el repositorio ocupa ~0,6 GB y la cuantización w4a16 reduce el peso de los pesos a 4 bits.
- GPU consumer: no aplica; el modelo está convertido para NPU Rockchip, no para GPU NVIDIA/AMD.
- Opciones de despliegue: RKNN Runtime sobre los chips soportados; el repositorio incluye además la etiqueta GGUF, aunque la documentación de la model card se centra en el despliegue RKNN.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RK182X-EMBEDDING-Qwen3-Reranker-0.6B (este) | 0,6B | 2048 tokens | RKNN (w4a16) | Apache 2.0 | Hugging Face, orientado a NPU RK182X |
| Qwen/Qwen3-Reranker-0.6B | 0,6B | no disponible en esta ficha | safetensors (modelo base) | Apache 2.0 | Hugging Face |
| Otros rerankers de ~0,6B | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base Qwen/Qwen3-Reranker-0.6B es la alternativa directa para entornos con GPU o CPU; esta versión RKNN añade la ventaja de ejecución en NPU Rockchip a cambio de una ventana de contexto reducida a 2048 tokens y de la dependencia del runtime RKNN v1.1.0.

## Limitaciones y advertencias

- Ventana de contexto limitada a 2048 tokens, lo que restringe la longitud de consultas y documentos que pueden puntuarse en una sola pasada.
- Dependencia estricta del hardware: solo funciona en chips RK1820 y RK1828 con RKNN Runtime v1.1.0 y driver compatible; no es desplegable en GPU convencionales.
- Los artefactos son derivados convertidos de los pesos originales, no los pesos sin modificar; están sujetos a la licencia Apache 2.0 del modelo base y a las restricciones de uso indicadas en NOTICE.
- Las licencias del RKNN Toolkit y del RKNN Runtime también aplican; las librerías de runtime no se incluyen en el paquete.
- La cuantización w4a16 puede introducir degradación en la precisión de las puntuaciones de relevancia respecto al modelo base en fp16/bf16; no se han publicado evaluaciones comparativas.
- Idiomas soportados no documentados en la información disponible.
- Riesgo de sesgos y alucinación heredado del modelo base; no se documentan análisis específicos.
- Verificar las sumas SHA-256 con `sha256sum -c SHA256SUMS` antes del despliegue y usar conjuntamente los archivos de la configuración seleccionada.
- El repositorio tiene un número muy bajo de descargas (222) y ningún "like", lo que indica una adopción limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/UGREENDEV/RK182X-EMBEDDING-Qwen3-Reranker-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- Configuración incluida: `Qwen3-Reranker-0.6B-w4a16-8-2048/` (README.md, README_CN.md, config.json, SHA256SUMS) dentro del repositorio
- Descarga: `hf download UGREENDEV/EMBEDDING-Qwen3-Reranker-0.6B-T20 --revision v1.1.0 --local-dir ./EMBEDDING-Qwen3-Reranker-0.6B-T20`
