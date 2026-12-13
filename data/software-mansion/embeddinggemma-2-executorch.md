# software-mansion/embeddinggemma-2-ExecuTorch

## Resumen

embeddinggemma-2-ExecuTorch es la exportación a formato ExecuTorch del modelo de embeddings EmbeddingGemma 2 de Google, preparada por Software Mansion para su uso en dispositivos móviles a través de la librería React Native ExecuTorch. El repositorio no contiene los pesos originales en safetensors, sino programas `.pte` ya compilados y cuantizados, listos para ejecutarse en el runtime de ExecuTorch v1.6.0 sobre Android e iOS.

El modelo resuelve el problema de llevar un encoder de texto (y, según las notas de exportación, también visión y audio) a entornos on-device sin depender de la nube. Se publican tres variantes: dos con backend MLX en int8 (una de ellas combinada con XNNPACK) y una con backend XNNPACK en cuantización 8da4w, que es la más ligera (537 MB) y la que mejor preserva la similitud de embeddings en las pruebas del autor.

Es relevante para desarrolladores de aplicaciones React Native que necesiten búsqueda semántica, similitud entre textos o recuperación de información local sin conexión. El repositorio ocupa 2,1 GB e incluye el tokenizer (32,2 MB) y los ficheros de configuración de cada backend.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/embeddinggemma-2, encoder de embeddings) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (variantes MLX), 8da4w (variante XNNPACK) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ExecuTorch `.pte` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base EmbeddingGemma 2 de Google; el repositorio solo documenta el proceso de exportación. Las notas de exportación mencionan explícitamente un backbone, un encoder de visión y un componente de audio, lo que sugiere que el modelo base es multimodal y produce embeddings a partir de varias modalidades, aunque no se especifican dimensiones de embedding ni número de capas.

El trabajo de Software Mansion se centra en la conversión a ExecuTorch mediante recetas de exportación publicadas en el repositorio executorch-export-recipes. Se aplicaron dos estrategias de cuantización: int8 para las variantes MLX y 8da4w para XNNPACK. El export completo a Vulkan falló porque la cadena de herramientas carecía de variantes de buffer de salida para dos operadores de cuantización de TorchAO; por ello se descartó Vulkan y se publicó XNNPACK para Android, tras comprobar en un Galaxy S20+ que era más rápido (1,26 s frente a 2,37–2,87 s) y preservaba mejor la similitud (0,973 frente a 0,659–0,662 de coseno). No se dispone de información sobre datos de entrenamiento, número de tokens ni técnicas de alineación como RLHF o DPO.

## Capacidades

- Extracción de características y generación de embeddings de texto (pipeline `feature-extraction`).
- Procesamiento de visión: las notas de exportación indican que las variantes incluyen un encoder de visión que requiere habilitar el backend adicional indicado en cada fichero.
- Procesamiento de audio: se menciona un componente de audio en el backbone, aunque no se detalla su uso en el repositorio.
- Ejecución on-device en Android e iOS mediante ExecuTorch, sin necesidad de servidor.
- Integración con React Native a través de la librería react-native-executorch y su registro de modelos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking, ya que se trata de un modelo de embeddings y no de un modelo generativo conversacional.

## Casos de uso

- Búsqueda semántica local en aplicaciones móviles: el modelo genera embeddings de documentos y consultas en el propio dispositivo, lo que permite ordenar resultados por similitud de coseno sin enviar datos a un servidor y sin conexión a internet.
- Clasificación y agrupamiento de textos en el cliente: agrupar notas, mensajes o artículos por similitud usando los embeddings generados on-device, con la variante XNNPACK de 537 MB como opción más ligera para Android.
- Detección de duplicados y near-duplicates: comparar embeddings de registros locales para identificar contenido repetido en una app de notas o gestor documental.
- Recomendación de contenido en apps React Native: calcular similitud entre el perfil del usuario y catálogos de artículos o productos almacenados localmente, aprovechando la integración nativa con la librería de Software Mansion.
- Procesamiento de imágenes en el dispositivo: las variantes incluyen encoder de visión, por lo que pueden emplearse para búsqueda visual o comparación de fotos en iOS con backend MLX (requiere dispositivo físico).
- Filtrado previo a la nube en pipelines de RAG: usar el embedding local para descartar documentos irrelevantes antes de enviar solo los candidatos más prometedores a un modelo mayor en servidor, reduciendo coste y latencia.
- Aplicaciones de privacidad estricta: escenarios donde el texto del usuario no puede salir del dispositivo, como búsqueda en historiales médicos o diarios personales, gracias a la ejecución completamente local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí documenta una prueba interna de similitud de embeddings sobre una foto en un Galaxy S20+:

| Variante | Tiempo (s) | Similitud de coseno frente al modelo original |
|---|---|---|
| Vulkan (visión) | 2,37–2,87 | 0,659–0,662 |
| XNNPACK 8da4w | 1,26 | 0,973 |

## Requisitos de hardware

- VRAM/RAM estimada: no aplica VRAM de GPU de escritorio; el modelo está pensado para memoria unificada de móvil. El fichero más ligero (XNNPACK 8da4w) ocupa 537 MB; las variantes MLX ocupan 764 MB y 800 MB.
- GPU recomendadas: no aplica; la ejecución es en CPU/NPU/GPU integrada del dispositivo móvil mediante los backends XNNPACK y MLX.
- Compatibilidad con GPU de consumo: no procede, ya que el formato `.pte` está orientado a dispositivos móviles y no a GPUs de escritorio como RTX 4090 o A100.
- Opciones de despliegue: runtime ExecuTorch v1.6.0 (sin garantía de compatibilidad hacia delante) y la librería react-native-executorch. No se soportan vLLM, llama.cpp, Ollama ni TGI con este formato.
- Latencia y throughput: en la prueba del autor, 1,26 s para una inferencia de encoder de visión con XNNPACK 8da4w en un Galaxy S20+; no se proporcionan datos de throughput para texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| embeddinggemma-2-ExecuTorch (este) | no disponible | no disponible | ExecuTorch `.pte` | apache-2.0 | Hugging Face, React Native ExecuTorch |
| google/embeddinggemma-2 (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de embeddings on-device | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente sobre modelos comparables de la misma categoría (embeddings on-device en formato ExecuTorch) para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- El repositorio contiene únicamente programas `.pte` compilados; no incluye pesos en safetensors ni GGUF, por lo que no puede usarse con toolchains de inferencia convencionales.
- Compatibilidad estricta con ExecuTorch v1.6.0: el runtime no garantiza compatibilidad hacia delante y versiones anteriores pueden fallar al cargar los ficheros.
- Las variantes MLX requieren un dispositivo iOS físico; no funcionan en simulador.
- El export a Vulkan se descartó por limitaciones de la cadena de herramientas y por peor calidad de embedding en las pruebas; no hay variante Vulkan publicada.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas del modelo base en la información disponible.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base google/embeddinggemma-2, cuya licencia no se detalla en este repositorio.
- El uso en producción requiere validar la calidad de los embeddings cuantizados frente al modelo original, ya que la cuantización 8da4w introduce una pérdida de similitud (0,973 de coseno en la prueba publicada).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/software-mansion/embeddinggemma-2-ExecuTorch
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Librería React Native ExecuTorch: https://www.npmjs.com/package/react-native-executorch
- Documentación de descarga de modelos: https://docs.swmansion.com/react-native-executorch/docs/fundamentals/downloading-models
- Nota de compatibilidad de ExecuTorch: https://github.com/pytorch/executorch/blob/main/runtime/COMPATIBILITY.md
- Receta de exportación: https://github.com/software-mansion-labs/executorch-export-recipes/tree/8c5c44af0b87af5947588abcbe78e4f9e41dae33/exporter_models/embeddinggemma_2
