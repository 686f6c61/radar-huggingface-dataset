# voicort/sn92-generalist-r2-i

## Resumen

voicort/sn92-generalist-r2-i es un modelo multimodal de tipo image-text-to-text publicado por el usuario voicort en Hugging Face bajo licencia Apache 2.0, con acceso restringido que requiere aceptar condiciones en la plataforma. El repositorio contiene 31.273.088.876 parámetros en formato safetensors (62,6 GB), lo que lo sitúa en la categoría de modelos de aproximadamente 31.000 millones de parámetros. La model card lo etiqueta como "decision-model" y "reax", y la pipeline declarada es text-classification, aunque sus tags incluyen image-text-to-text y gemma4, lo que sugiere una base derivada de la familia Gemma.

El modelo está diseñado aparentemente para tareas de decisión y clasificación de texto, con capacidad declarada de procesar entradas de imagen y texto. Su relevancia es limitada por el momento: apenas 12 descargas y 0 likes desde su creación el 28 de noviembre de 2026, sin documentación pública disponible sobre datos de entrenamiento, benchmarks o composición del dataset. La ficha que sigue se basa exclusivamente en los metadatos del repositorio y en las convenciones de la familia Gemma para los apartados donde no hay información explícita, indicando en cada caso cuando un dato no está disponible.

Se trata, por tanto, de un modelo de nicho, con escasa trazabilidad y sin resultados publicados, que debe evaluarse con cautela antes de cualquier uso en producción. La información disponible no permite confirmar idiomas soportados, contexto máximo ni proceso de alineación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (tags: gemma4, image-text-to-text); detalles no disponibles |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline declarada | text-classification |
| Tamano del repositorio | 62,6 GB |
| Acceso | restringido (gated) |
| Libreria | transformers |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna más allá de los tags del repositorio, que apuntan a "gemma4" e "image-text-to-text". Esto sugiere una base derivada de la familia Gemma de Google con adaptación multimodal para entrada de imagen y texto, pero no es posible confirmar la configuración exacta de capas, dimensiones ocultas, mecanismo de atención ni si incorpora componentes de mezcla de expertos. El número de parámetros (31.273 millones) es consistente con un transformer denso de gran tamaño, aunque no se especifica.

Tampoco hay datos sobre el corpus de entrenamiento: número de tokens, composición del dataset, proporción de datos multimodales, uso de RLHF, DPO u otras técnicas de alineación. Los tags "decision-model" y "reax" no van acompañados de explicación en la información disponible, por lo que se desconoce si "reax" designa un método de razonamiento propietario, una etapa de entrenamiento o una convención interna del autor. No se documentan innovaciones técnicas como decodificación especulativa, atención lineal o modos de pensamiento explícitos.

## Capacidades

- Clasificación de texto: la pipeline declarada es text-classification, por lo que el uso previsto principal es la asignación de etiquetas a entradas textuales.
- Procesamiento de imagen y texto: los tags image-text-to-text indican capacidad de recibir pares imagen-texto, aunque no se detalla la tarea concreta (VQA, captioning, clasificación multimodal).
- Modelo de decisión: el tag "decision-model" sugiere un uso orientado a la toma de decisiones o enrutamiento, sin especificación adicional.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Capacidades especiales (modo thinking, visión, audio): visión probable por el tag image-text-to-text; audio y modo thinking no disponibles.

## Casos de uso

- Clasificación automatizada de documentos: el modelo puede emplearse como clasificador de texto en pipelines de gestión documental, asignando categorías a correos, tickets o contratos. Es adecuado por su pipeline declarada de text-classification, aunque requiere validación previa por la ausencia de benchmarks.
- Enrutamiento de consultas en sistemas de atención al cliente: dado su tag de "decision-model", podría utilizarse para decidir a qué cola o agente derivar una consulta entrante, combinando texto e imagen adjunta del usuario.
- Moderación de contenido multimodal: con capacidad image-text-to-text, podría clasificar publicaciones que combinan imagen y texto para detectar contenido no permitido, siempre que se valide su precisión en el dominio concreto.
- Etiquetado de imágenes con contexto textual: en tareas de catalogación de productos, el modelo podría recibir la imagen y la descripción para asignar categorías de catálogo.
- Preprocesamiento en pipelines de datos: clasificación de pares imagen-texto para filtrar o enrutar datasets antes de entrenar otros modelos.
- Prototipado de investigación en clasificación multimodal: su licencia Apache 2.0 y formato safetensors facilitan la experimentación académica, aunque el acceso restringido y la falta de documentación limitan su reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 62 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 80 GB para margen operativo.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU (2× A100 40 GB con paralelismo de tensor).
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) en fp16; requeriría cuantización a 8 bits o 4 bits para acercarse, pero no se publican versiones cuantizadas.
- Opciones de despliegue: transformers es la librería declarada; vLLM, TGI o llama.cpp no están confirmados para este modelo y dependerían de la arquitectura exacta (no documentada).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Benchmarks publicados |
|---|---|---|---|---|---|
| voicort/sn92-generalist-r2-i | 31,27 B | no disponible | Apache 2.0 | Restringido (gated) | No |
| Gemma 2 27B (referencia de familia) | 27 B | 8K | Gemma license | Abierto | Sí |
| Qwen2.5-VL 32B (referencia multimodal) | 32 B | 128K | Apache 2.0 | Abierto | Sí |
| Llama 3.1 70B (referencia densa) | 70 B | 128K | Llama license | Abierto | Sí |

La comparación es orientativa: no se dispone de datos de rendimiento del modelo evaluado, y su arquitectura exacta no está confirmada. Los modelos de referencia se incluyen por tamaño y categoría, no por equivalencia funcional demostrada.

## Limitaciones y advertencias

- Ausencia total de documentación: no hay model card técnica, paper ni blog que describa entrenamiento, datos o evaluación.
- Sin benchmarks publicados: imposible estimar calidad, sesgos o robustez antes de probarlo.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y el uso en entornos automatizados.
- Idiomas no declarados: riesgo de comportamiento deficiente fuera del idioma o idiomas de entrenamiento, que se desconocen.
- Contexto no especificado: no se puede planificar su uso en tareas de contexto largo.
- Riesgo de alucinación: inherente a los modelos generativos, agravado por la falta de evaluación publicada.
- Sesgos desconocidos: al no documentarse el corpus, no es posible anticipar sesgos demográficos, culturales o lingüísticos.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated puede imponer condiciones adicionales que deben revisarse antes de desplegar en producción.
- Nombre y tags ("reax", "decision-model") sin explicación: posible terminología interna del autor que no se traduce en capacidades verificables.

## Enlaces

- Hugging Face: https://huggingface.co/voicort/sn92-generalist-r2-i
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
