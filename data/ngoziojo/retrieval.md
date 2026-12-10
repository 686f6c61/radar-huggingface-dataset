# ngoziojo/retrieval

## Resumen

`ngoziojo/retrieval` es un prototipo de investigación publicado en Hugging Face por el usuario ngoziojo que implementa una arquitectura EfficientFormer orientada a tareas de retrieval (recuperación de información multimodal). El repositorio se presenta explícitamente como un punto de partida experimental: el checkpoint incluido (`model.safetensors`) es una inicialización válida para pruebas de humo, no un modelo entrenado ni evaluado en benchmarks. El autor declara una escala "giant" en la configuración, con atención dilatada, fusión mediante cross attention, activación GELU y normalización RMSNorm.

El interés de esta ficha es limitado desde el punto de vista de producción: no hay métricas publicadas, no hay datos de entrenamiento documentados y el propio autor advierte que el checkpoint no ha sido auditado en robustez, equidad ni transferencia de dominio. Resulta relevante únicamente como artefacto de referencia para quien quiera inspeccionar la implementación, el formato de configuración o el pipeline de entrenamiento propuesto (optimizador Novograd con schedule coseno).

El número de parámetros reportado en los safetensors es de 33.088, un valor anómalo para una escala "giant" y que sugiere que el fichero de pesos contiene únicamente un subconjunto de tensores o una inicialización parcial. Cualquier uso debe hacerse con esa cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientFormer (variante con atención dilatada y fusión por cross attention) |
| Parametros totales | 33.088 (según safetensors; incoherente con la escala "giant" declarada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors en fp32/fp16 presumiblemente; no confirmado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint de inicialización) |

## Arquitectura y entrenamiento

La arquitectura declarada es EfficientFormer, una familia de redes eficientes para visión que combina etapas convolucionales con atención. En esta configuración concreta el autor especifica atención dilatada, fusión mediante cross attention, activación GELU y normalización RMSNorm. La escala indicada es "giant", aunque el recuento de parámetros del checkpoint no es consistente con esa etiqueta.

No se documenta ningún proceso de entrenamiento real: no hay número de tokens, composición del dataset, ni fases de RLHF o DPO. El repositorio incluye `training_args.json` con una receta por defecto (optimizador Novograd, schedule coseno), pero el propio autor aclara que son valores iniciales del script y no evidencia de una ejecución completada. Tampoco se describe ninguna innovación técnica adicional más allá de la combinación de atención dilatada y cross attention para la tarea de retrieval.

## Capacidades

- Recuperación de información (retrieval): la tarea objetivo declarada, presumiblemente texto-imagen dado el origen EfficientFormer y la sugerencia de evaluar en Flickr30k.
- Extracción de representaciones: al ser un modelo de retrieval, se espera que produzca embeddings, aunque no se documenta la dimensionalidad ni la normalización aplicada.
- Generación de texto: no disponible; no es un modelo generativo.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no documentadas; la arquitectura base es de visión, pero el repositorio no confirma el pipeline de entrada.

## Casos de uso

- Pruebas de humo de pipelines de retrieval: usar el checkpoint de inicialización para verificar que el código de carga, preprocesado y cálculo de similitudes funciona antes de entrenar un modelo real.
- Referencia de implementación de EfficientFormer con atención dilatada: inspeccionar `run.py` como ejemplo de cómo combinar atención dilatada y cross attention en PyTorch.
- Base para experimentos de investigación en recuperación multimodal: partir de la receta Novograd + coseno incluida y sustituir el checkpoint por uno entrenado con datos propios.
- Evaluación comparativa de arquitecturas eficientes: usar el script como baseline de capacidad similar en experimentos controlados con Flickr30k, tal como sugiere el autor.
- Docencia y formación: mostrar la estructura de un repositorio de modelo (config, training args, pesos, script de ejecución) en un contexto de investigación.
- Integración en pipelines de CI para validar formatos: comprobar que herramientas de serialización safetensors y cargadores genéricos gestionan correctamente el checkpoint antes de adoptar arquitecturas similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no reclama ninguna puntuación y que una evaluación útil requeriría Flickr30k con al menos tres semillas y una baseline de capacidad equivalente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con rigor; con 33.088 parámetros en safetensors el checkpoint es trivial en memoria, pero no representa el modelo "giant" declarado.
- GPU recomendadas: no disponible; cualquier GPU consumer moderna (por ejemplo, RTX 3060 en adelante) sería suficiente para cargar el checkpoint actual, pero no para un modelo giant real.
- Cabe en GPU consumer: sí, para el checkpoint publicado; incierto para la configuración giant completa.
- Opciones de despliegue: PyTorch nativo mediante `run.py`; el autor advierte que las APIs genéricas de carga automática requieren un adaptador explícito. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ngoziojo/retrieval | 33.088 (safetensors) | no disponible | sin benchmarks | Apache 2.0 | Hugging Face, 13 descargas |
| CLIP (OpenAI) | ~150M–1.7B según variante | 77 tokens de texto | benchmarks públicos en retrieval | MIT / Apache 2.0 según variante | ampliamente disponible |
| SigLIP (Google) | ~90M–1.1B según variante | variable | benchmarks públicos | Apache 2.0 en variantes abiertas | ampliamente disponible |
| EfficientFormer (original) | 1.3M–261M según variante | n/a (clasificación) | benchmarks públicos en ImageNet | Apache 2.0 | ampliamente disponible |

La comparación es asimétrica: los modelos de referencia cuentan con checkpoints entrenados y evaluados, mientras que `ngoziojo/retrieval` es una inicialización sin entrenamiento. No debe considerarse un competidor directo de CLIP o SigLIP en retrieval.

## Limitaciones y advertencias

- El checkpoint no ha sido entrenado; no produce embeddings útiles para retrieval real.
- No hay auditoría de robustez, sesgos ni equidad; el autor lo declara explícitamente.
- El recuento de parámetros (33.088) es incoherente con la escala "giant" declarada, lo que sugiere un checkpoint parcial o mal serializado.
- No se documentan idiomas soportados ni dominio de aplicación.
- No hay información sobre datos de entrenamiento, por lo que no se puede evaluar el cumplimiento de licencias de datos externos.
- La licencia Apache 2.0 permite uso comercial del código y pesos, pero el autor recomienda revisar los términos de los datos fuente si se combina con datasets externos.
- Las APIs genéricas de carga automática no funcionan sin adaptador; requiere usar `run.py` o implementar uno propio.
- Riesgo de alucinación no aplica al no ser generativo, pero sí hay riesgo de interpretar erróneamente las salidas como embeddings válidos.
- No apto para producción en su estado actual.

## Enlaces

- Hugging Face: https://huggingface.co/ngoziojo/retrieval
- Repositorio sin paper, blog, demo ni repositorio adicional referenciado en la información disponible.
