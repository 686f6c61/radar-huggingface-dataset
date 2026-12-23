# software-mansion/LFM2.5-ColBERT-350M-ExecuTorch

## Resumen

LFM2.5-ColBERT-350M-ExecuTorch es la exportación a formato ExecuTorch (`.pte`) del modelo ColBERT LFM2.5-ColBERT-350M de LiquidAI, publicada por Software Mansion para su uso en la librería React Native ExecuTorch. El modelo original está orientado a similitud de frases y recuperación de información (pipeline `sentence-similarity`), aplicando la arquitectura de recuperación tardía de ColBERT sobre un backbone LFM2.5 de 350 millones de parámetros.

Esta versión no es un modelo entrenado desde cero, sino un artefacto de despliegue en dispositivo (on-device): incluye dos variantes cuantizadas, una para el backend MLX en int4 (179 MB) y otra para XNNPACK en 8da4w (355 MB), junto con el tokenizador. Es relevante porque permite ejecutar búsqueda semántica y reranking localmente en aplicaciones móviles con React Native, sin depender de servidores ni APIs externas.

La ficha se centra en el artefacto publicado por Software Mansion; los datos de entrenamiento, composición del dataset y benchmarks del modelo base no aparecen en la información disponible y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ColBERT (recuperación tardía) sobre backbone LFM2.5; exportado a ExecuTorch |
| Parametros totales | 350M (según nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (backend mlx), 8da4w (backend xnnpack) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (license_name: lfm1.0, license_link en repo upstream) |
| Formato de pesos | ExecuTorch `.pte` (variantes mlx y xnnpack), tokenizer.json |
| Runtime | ExecuTorch v1.4.1 (sin garantía de compatibilidad hacia adelante) |
| Tamano del repo | 1.9 GB |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

El modelo subyacente es LFM2.5-ColBERT-350M, un modelo de similitud de frases basado en la arquitectura ColBERT de recuperación tardía (late interaction), que genera embeddings por token y calcula la similitud mediante MaxSim. El backbone es LFM2.5 de LiquidAI, con 350 millones de parámetros según el nombre del checkpoint. Esta publicación concreta es una exportación a ExecuTorch de ese modelo, con dos variantes compiladas para backends distintos: MLX (Apple Silicon, int4) y XNNPACK (CPU, 8da4w). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El backend coreml fue exportado pero no publicado; el repositorio incluye un `NOTES.md` en `coreml/` que documenta el motivo.

## Capacidades

- Similitud de frases y recuperación de información mediante embeddings ColBERT (representaciones por token con interacción tardía).
- Reranking de documentos o pasajes en pipelines de búsqueda semántica.
- Ejecución en dispositivo (on-device) dentro de aplicaciones React Native mediante React Native ExecuTorch.
- Dos backends de ejecución: MLX (int4) y XNNPACK (8da4w).
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio; el pipeline declarado es exclusivamente `sentence-similarity`.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Búsqueda semántica local en aplicaciones móviles: integrar el modelo en una app React Native para indexar y consultar notas, correos o documentos del usuario sin enviar datos a un servidor, usando la variante XNNPACK en dispositivos Android o la MLX en Apple Silicon.
- Reranking de resultados de búsqueda: tras una recuperación inicial por palabras clave (BM25), usar los embeddings ColBERT para reordenar los candidatos por relevancia semántica en el propio dispositivo.
- Asistentes de notas y productividad: sugerir notas relacionadas o detectar duplicados en una base de conocimiento personal ejecutando la similitud de frases en local.
- Filtrado de contenido en el borde: comparar consultas o mensajes contra una lista de referencias precalculadas para moderación o clasificación rápida sin conexión.
- Recuperación aumentada en apps offline: construir un índice vectorial pequeño embebido en la app y recuperar pasajes relevantes para alimentar a un LLM local o remoto.
- Prototipado de pipelines RAG en móvil: validar la calidad de recuperación con la variante int4 de MLX en un Mac antes de portar la lógica a React Native.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: la variante MLX int4 ocupa 179 MB en disco y la XNNPACK 8da4w ocupa 355 MB; el consumo en ejecución será del orden de esas cifras más el overhead del runtime ExecuTorch.
- GPU recomendadas: la variante MLX está pensada para Apple Silicon (GPU/Neural Engine vía MLX); la variante XNNPACK para CPU en dispositivos móviles (Android e iOS).
- Cabe holgadamente en cualquier dispositivo móvil moderno y en GPUs de consumo; no requiere GPU de datacenter.
- Opciones de despliegue: React Native ExecuTorch (vía el registro de modelos de la librería) o un runtime ExecuTorch propio compatible con v1.4.1. No se publican pesos en GGUF ni safetensors en este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LFM2.5-ColBERT-350M-ExecuTorch (este) | 350M | no disponible | ExecuTorch `.pte` (mlx int4, xnnpack 8da4w) | lfm1.0 | Exportación on-device para React Native |
| LFM2.5-ColBERT-350M (upstream, LiquidAI) | 350M | no disponible | no disponible en esta ficha | lfm1.0 | Modelo base sin exportar |
| Otros modelos ColBERT de ~300-400M | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que la comparativa se limita a la relación con el modelo upstream.

## Limitaciones y advertencias

- El artefacto está compilado para ExecuTorch v1.4.1 y no hay garantía de compatibilidad hacia adelante; runtimes más antiguos pueden fallar al cargarlo.
- El backend CoreML no se publicó; si se necesita esa ruta de ejecución, hay que consultar el `NOTES.md` incluido.
- La licencia lfm1.0 es "other" y puede imponer restricciones al uso comercial; es necesario revisar el enlace de licencia del repositorio upstream antes de usarlo en producción.
- Al ser un modelo de similitud de frases y no generativo, no sirve para tareas de generación, razonamiento o agentes.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgo de alucinación específicos de este checkpoint.
- El tamaño del repositorio (1.9 GB) incluye artefactos no necesarios para la inferencia; conviene descargar solo la variante y el tokenizador requeridos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/software-mansion/LFM2.5-ColBERT-350M-ExecuTorch
- Modelo upstream: https://huggingface.co/LiquidAI/LFM2.5-ColBERT-350M
- Licencia: https://huggingface.co/LiquidAI/LFM2.5-ColBERT-350M/blob/main/LICENSE
- Nota de CoreML no publicado: https://huggingface.co/software-mansion/react-native-executorch-lfm2.5-colbert-350m/blob/main/coreml/NOTES.md
- React Native ExecuTorch (npm): https://www.npmjs.com/package/react-native-executorch
- Documentación de descarga de modelos: https://docs.swmansion.com/react-native-executorch/docs/fundamentals/downloading-models
- Nota de compatibilidad de ExecuTorch: https://github.com/pytorch/executorch/blob/main/runtime/COMPATIBILITY.md
