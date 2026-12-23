# software-mansion/all-MiniLM-L6-v2-ExecuTorch

## Resumen

`software-mansion/all-MiniLM-L6-v2-ExecuTorch` es la exportación a formato ExecuTorch (`.pte`) del conocido modelo de embeddings de frases `all-MiniLM-L6-v2` de Sentence Transformers, publicada por Software Mansion para su uso en la librería React Native ExecuTorch. El objetivo es permitir la ejecución en dispositivo (on-device) de un modelo de similitud semántica en aplicaciones móviles React Native, sin depender de una API remota.

El modelo subyacente es un transformer MiniLM de 6 capas y ~22,7 millones de parámetros que genera embeddings de 384 dimensiones, con una longitud máxima de contexto de 256 tokens. Esta versión distribuye cinco variantes compiladas para distintos backends (CoreML, Vulkan y XNNPACK) en precisión fp32, fp16 e int8, lo que permite adaptar el despliegue al hardware disponible en el dispositivo.

Su relevancia radica en que traslada un estándar de facto en búsqueda semántica y RAG a entornos móviles con latencia baja y sin conexión, algo poco común en la oferta de modelos de embeddings ejecutables en dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MiniLM (6 capas, encoder) |
| Parametros totales | ~22,7 millones (modelo base all-MiniLM-L6-v2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (modelo base) |
| Tipos de cuantizacion | fp32, fp16, int8 (activaciones int8 dinámicas y pesos int8 por canal, con tabla de embeddings int8 en la variante XNNPACK int8) |
| Idiomas soportados | No disponible (el modelo base está entrenado principalmente en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pte` (ExecuTorch), con `tokenizer.json` y `config.json` por backend |

## Arquitectura y entrenamiento

El modelo base `all-MiniLM-L6-v2` es un encoder transformer MiniLM de 6 capas destilado a partir de modelos mayores (BERT/RoBERTa) mediante destilación de conocimiento y entrenado con objetivos de similitud de frases (contrastivos y de ranking) sobre pares de oraciones. Produce un vector de 384 dimensiones por texto, pensado para tareas de similitud semántica, búsqueda y clustering.

Esta publicación no reentrena el modelo: exporta los pesos a ExecuTorch mediante compilación AOT (ahead-of-time) para tres backends. La variante XNNPACK int8 aplica cuantización de 8 bits con activaciones dinámicas int8 y pesos int8 por canal en las capas lineales, además de una tabla de embeddings int8. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están detallados en la información disponible.

## Capacidades

- Generación de embeddings de frases de 384 dimensiones para similitud semántica.
- Búsqueda semántica y recuperación de pasajes (passage retrieval).
- Clustering y deduplicación de textos por proximidad vectorial.
- Ejecución on-device en React Native mediante React Native ExecuTorch.
- Compatibilidad con backends CoreML (iOS), Vulkan y XNNPACK (multiplataforma).
- No es un modelo generativo: no produce texto, no soporta tool calling ni agentes.
- Capacidades multilingües: no disponibles (el modelo base está orientado al inglés).

## Casos de uso

- Búsqueda semántica en aplicaciones móviles offline: el modelo genera embeddings en el dispositivo para indexar y consultar notas, correos o documentos locales sin enviar datos a la nube, gracias a su tamaño reducido (21,8 MB en int8).
- RAG local en React Native: se usa para recuperar pasajes relevantes de una base documental embebida en la app antes de pasarlos a un LLM, con la ventaja de que la recuperación funciona sin conexión.
- Deduplicación de contenido en el cliente: al calcular embeddings de elementos de una lista (por ejemplo, contactos o artículos), se detectan duplicados por similitud coseno antes de sincronizar con el servidor.
- Clasificación y enrutado de textos cortos: embeddings de consultas de usuario para asignarlas a categorías o intents predefinidos mediante vecinos más cercanos.
- Moderación o filtrado semántico en dispositivo: comparación de mensajes contra una lista de patrones embebidos para detectar contenido similar sin salir del teléfono.
- Recomendación de contenido: cálculo de similitud entre ítems (noticias, productos) para generar recomendaciones básicas localmente con latencia baja.
- Detección de similitud entre preguntas frecuentes: emparejar la consulta del usuario con una FAQ precalculada en la app.

## Benchmarks y rendimiento

La model card reporta resultados de recuperación de pasajes en SQuAD v1.1 dev (2000 preguntas contra sus 315 párrafos, producto escalar) para la variante XNNPACK int8 frente a fp32:

| Variante | Top-1 | MRR |
|---|---|---|
| fp32 | 57,70 | 0,7012 |
| int8 | 58,05 | 0,7024 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre ~22 MB (int8) y ~86 MB (fp32) según la variante `.pte`; el modelo cabe holgadamente en memoria de cualquier dispositivo móvil moderno.
- GPU recomendadas: no aplica a GPU de servidor; el despliegue objetivo son dispositivos móviles con CoreML (iOS), Vulkan (Android) o XNNPACK (CPU multiplataforma).
- Cabe en GPU consumer y en móviles: sí, con margen amplio; el tamaño del repo (1,0 GB) incluye todas las variantes y no refleja el peso de una sola.
- Opciones de despliegue: React Native ExecuTorch (runtime ExecuTorch v1.4.1), o runtime ExecuTorch propio siguiendo la nota de compatibilidad.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimensiones embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| all-MiniLM-L6-v2-ExecuTorch | ~22,7 M | 256 tokens | 384 | Apache 2.0 | ExecuTorch (.pte), on-device |
| all-MiniLM-L6-v2 (original) | ~22,7 M | 256 tokens | 384 | Apache 2.0 | PyTorch/Safetensors, servidor o local |
| all-MiniLM-L12-v2 | ~33,4 M | 256 tokens | 384 | Apache 2.0 | PyTorch/Safetensors |
| all-mpnet-base-v2 | ~109 M | 384 tokens | 768 | Apache 2.0 | PyTorch/Safetensors |

La ventaja diferencial de esta versión es el formato ExecuTorch con backends móviles (CoreML, Vulkan, XNNPACK) y cuantización int8 lista para usar; las alternativas anteriores requieren conversión manual para ejecución en dispositivo.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no responde preguntas ni genera texto.
- Contexto limitado a 256 tokens; textos más largos se truncan y pierden información.
- Orientado principalmente al inglés; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Riesgo de similitud espuria en textos muy cortos o ambiguos; los embeddings no capturan negación ni matices complejos con fiabilidad.
- Los archivos `.pte` están compilados para ExecuTorch v1.4.1 y no hay garantía de compatibilidad hacia adelante; un runtime más antiguo puede fallar al cargarlos.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base upstream.
- En producción, validar la variante int8 frente a fp32 en el dominio concreto, ya que la cuantización puede afectar a casos límite aunque los benchmarks reportados sean equivalentes.

## Enlaces

- Hugging Face: https://huggingface.co/software-mansion/all-MiniLM-L6-v2-ExecuTorch
- Modelo base upstream: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/tree/main
- Librería React Native ExecuTorch: https://www.npmjs.com/package/react-native-executorch
- Documentación de descarga de modelos: https://docs.swmansion.com/react-native-executorch/docs/fundamentals/downloading-models
- Nota de compatibilidad de ExecuTorch: https://github.com/pytorch/executorch/blob/main/runtime/COMPATIBILITY.md
