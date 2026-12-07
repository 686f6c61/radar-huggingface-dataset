# RenatoMAP77/mmarco-mMiniLMv2-L12-H384-v1-onnx

## Resumen

mmarco-mMiniLMv2-L12-H384-v1-onnx es una exportación a ONNX con cuantización dinámica de pesos a uint8 del modelo cross-encoder/mmarco-mMiniLMv2-L12-H384-v1, un reranker multilingüe basado en la arquitectura MiniLM (variante destilada de XLM-RoBERTa) con 12 capas y dimensión oculta de 384. Lo publica el usuario RenatoMAP77 como artefacto listo para ejecutarse en el navegador mediante Transformers.js con backend WebAssembly, orientado a tareas de reordenación (reranking) de pasajes en pipelines de recuperación aumentada por generación (RAG).

El modelo original, desarrollado por el equipo de cross-encoder, es un cross-encoder entrenado sobre el corpus mMARCO (versión multilingüe de MS MARCO) que puntúa pares consulta-documento para estimar su relevancia. Esta exportación no introduce fine-tuning adicional: los pesos son idénticos al modelo base salvo por la cuantización a 8 bits, lo que reduce el tamaño del repositorio a aproximadamente 0,1 GB y permite su despliegue en entornos sin GPU.

Su relevancia actual reside en la posibilidad de ejecutar un reranker multilingüe de calidad directamente en el cliente (navegador), sin infraestructura de servidor, lo que simplifica arquitecturas RAG ligeras y aplicaciones educativas como EstudaIA, el asistente de estudio para el que fue creado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MiniLM, destilado de XLM-RoBERTa), 12 capas, dimension oculta 384 |
| Parametros totales | no disponible (repo de 0,1 GB tras cuantizacion uint8) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (los cross-encoder MiniLM suelen limitarse a 512 tokens, pero no se confirma en la informacion proporcionada) |
| Tipos de cuantizacion | uint8 dinamica (dtype q8 en Transformers.js) |
| Idiomas soportados | portugues y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (exportado para Transformers.js) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer encoder de tipo MiniLM con 12 capas y dimensión oculta de 384, destilado a partir de XLM-RoBERTa. El modelo base cross-encoder/mmarco-mMiniLMv2-L12-H384-v1 se entrena como cross-encoder sobre mMARCO, la versión multilingüe de MS MARCO, para la tarea de ranking de pasajes: recibe un par (consulta, documento) y produce una puntuación de relevancia. Esta exportación concreta no añade entrenamiento ni ajuste fino; únicamente aplica cuantización dinámica de pesos a uint8 y convierte el grafo a ONNX para su ejecución con Transformers.js sobre WebAssembly.

No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente a un cross-encoder de ranking). La innovación destacable de esta versión es la cuantización uint8 dinámica combinada con la exportación ONNX, que habilita inferencia en navegador con un consumo de memoria reducido.

## Capacidades

- Clasificación de pares texto-texto: puntuación de relevancia entre una consulta y un pasaje (text-classification con text_pair).
- Reranking multilingüe: reordenación de candidatos recuperados por un retriever previo en pipelines RAG.
- Ejecución en navegador: compatible con Transformers.js y backend WebAssembly, sin necesidad de servidor.
- Soporte multilingüe: entrenado sobre mMARCO, con cobertura de múltiples idiomas (el tag de idioma principal es portugués).
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un encoder de clasificación, no un modelo generativo.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Reranking en RAG ligero del lado del cliente: dado un conjunto de fragmentos recuperados por búsqueda vectorial, el modelo puntúa cada par consulta-fragmento y reordena los resultados antes de pasarlos al generador, todo dentro del navegador.
- Asistente de estudio (EstudaIA): uso documentado por el autor para seleccionar los pasajes más relevantes de apuntes y materiales de estudio antes de responder al usuario.
- Búsqueda semántica en aplicaciones web estáticas: integración en sitios sin backend que necesiten mejorar la precisión de resultados de búsqueda sobre documentación local.
- Filtrado de contexto en chatbots educativos: descartar fragmentos irrelevantes para reducir alucinaciones del modelo generador que consume el contexto.
- Evaluación de relevancia en anotación de datos: puntuar pares consulta-documento para priorizar revisiones humanas en conjuntos de datos multilingües.
- Prototipado rápido sin GPU: validación de pipelines de recuperación en entornos de desarrollo con recursos limitados gracias a la cuantización uint8 y la ejecución WASM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo cuantizado a uint8 ocupa aproximadamente 0,1 GB en disco y puede ejecutarse en CPU vía WebAssembly.
- GPU recomendadas: no aplica para el caso de uso previsto (navegador); en servidor podría ejecutarse en cualquier CPU o GPU con soporte ONNX Runtime.
- Cabe en cualquier dispositivo con un navegador moderno compatible con WebAssembly, incluidos portátiles y móviles de gama media.
- Opciones de despliegue: Transformers.js (backend WebAssembly), ONNX Runtime (web, Node.js o nativo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Ejecucion en navegador |
|---|---|---|---|---|---|
| RenatoMAP77/mmarco-mMiniLMv2-L12-H384-v1-onnx | no disponible (repo 0,1 GB) | no disponible | Apache-2.0 | ONNX uint8 | Si (Transformers.js) |
| cross-encoder/mmarco-mMiniLMv2-L12-H384-v1 | no disponible | no disponible | Apache-2.0 | safetensors/PyTorch | No (requiere conversion) |
| cross-encoder/ms-marco-MiniLM-L-6-v2 | no disponible | no disponible | Apache-2.0 | safetensors/PyTorch | No (requiere conversion) |

## Limitaciones y advertencias

- No es un modelo generativo: solo produce puntuaciones de relevancia para pares de textos; no puede responder preguntas ni generar contenido.
- Alucinación: no aplica en sentido estricto, pero puede asignar puntuaciones altas a pasajes irrelevantes si el dominio difiere del corpus de entrenamiento (mMARCO).
- Limitaciones de idioma: aunque es multilingüe, el tag principal es portugués y el rendimiento puede variar por idioma; no se documentan métricas por lengua.
- Sesgos: no se documentan análisis de sesgo en la información disponible; al derivar de MS MARCO/mMARCO puede heredar sesgos de ese corpus.
- Licencia Apache-2.0: permite uso comercial, pero conviene conservar los avisos de atribución del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: escasa validación comunitaria; conviene verificar la integridad del artefacto antes de usarlo en producción.
- La cuantización uint8 puede introducir una ligera degradación en la precisión de las puntuaciones frente al modelo original en float32; no se publican métricas comparativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RenatoMAP77/mmarco-mMiniLMv2-L12-H384-v1-onnx
- Modelo base: https://huggingface.co/cross-encoder/mmarco-mMiniLMv2-L12-H384-v1
- Transformers.js: https://github.com/huggingface/transformers.js
- Proyecto EstudaIA: https://github.com/RenatoMAP77/estuda-ia
