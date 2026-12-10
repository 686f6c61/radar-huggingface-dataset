# Uwasgesa/Sovereign-3

## Resumen

Sovereign-3 es un ajuste fino (fine-tune) del modelo multimodal moonshotai/Kimi-K3, publicado por el usuario Uwasgesa en Hugging Face. Se distribuye con la etiqueta de arquitectura `kimi_k3`, requiere código personalizado (`custom_code`) y está orientado a tareas de imagen-a-texto (`image-text-to-text`), lo que lo sitúa en la categoría de modelos multimodales de gran escala. El repositorio tiene un tamaño de 1561 GB y un recuento de parámetros en safetensors de 2.779.931.837.184 (aproximadamente 2,78 billones), lo que lo convierte en un modelo de escala extrema, muy por encima de los modelos densos convencionales.

El modelo se publica bajo licencia Apache 2.0, aunque el acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face para poder descargarlo. La información pública disponible es muy limitada: no se detallan idiomas soportados, no hay model card con datos de entrenamiento y las descargas son muy bajas (13 en el momento de la consulta), lo que sugiere un lanzamiento reciente y de nicho.

La relevancia de esta ficha radica en documentar con rigor lo que se sabe y, sobre todo, lo que no se sabe de un modelo de este tamaño. Al tratarse de un fine-tune de Kimi-K3, hereda la arquitectura y gran parte de las capacidades del modelo base, pero los detalles concretos del ajuste, los datos utilizados y el rendimiento específico no están publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | kimi_k3 (hereda la del modelo base moonshotai/Kimi-K3; requiere custom_code) |
| Parametros totales | 2.779.931.837.184 (aprox. 2,78 billones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (etiqueta del repo); otras no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con custom_code; requiere transformers) |

## Arquitectura y entrenamiento

La arquitectura declarada es `kimi_k3`, es decir, la del modelo base moonshotai/Kimi-K3, del que Sovereign-3 es un fine-tune. El repositorio incluye código personalizado (`custom_code`), lo que implica que la carga del modelo requiere confiar en la implementación incluida en el repo o en la del modelo base, y no únicamente en clases estándar de transformers. El pipeline declarado es `image-text-to-text`, lo que confirma que se trata de un modelo multimodal con entrada de imagen y salida de texto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de ajuste, ni sobre si se aplicaron técnicas de RLHF, DPO u otras fases de alineación posteriores al preentrenamiento. Tampoco se documentan innovaciones técnicas específicas del fine-tune. Todo lo relativo al proceso de entrenamiento debe considerarse no disponible en la información proporcionada.

## Capacidades

- Generación de texto y conversación multimodal: el pipeline `image-text-to-text` indica capacidad de procesar imágenes junto con texto y generar respuestas textuales.
- Razonamiento y respuesta a partir de imágenes: al derivar de Kimi-K3, se espera herencia de las capacidades del base, aunque no se documentan explícitamente.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (los idiomas no están declarados).
- Capacidades especiales (modo thinking, visión, audio): se confirma visión por el pipeline; otras capacidades no disponibles.

## Casos de uso

- Análisis de documentos escaneados con imagen y texto: el modelo puede recibir una imagen de un documento y generar una descripción o extracción textual, aprovechando su naturaleza image-text-to-text.
- Descripción automática de imágenes en catálogos: generación de pies de foto y metadatos a partir de imágenes de producto, adecuado por su capacidad multimodal.
- Asistencia en accesibilidad: conversión de imágenes en descripciones textuales para lectores de pantalla, usando el pipeline declarado.
- Moderación de contenido visual: clasificación y descripción de imágenes para revisión, apoyándose en la generación de texto condicionada por imagen.
- Investigación sobre fine-tuning de modelos masivos: el modelo sirve como caso de estudio de ajuste sobre Kimi-K3 con licencia Apache 2.0, útil para equipos que estudian la viabilidad de fine-tunes a gran escala.
- Prototipos de asistentes multimodales: integración en entornos de investigación donde se acepta el acceso restringido y se dispone de infraestructura de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; con 2,78 billones de parámetros, incluso en 8-bit el requisito es de escala de centro de datos (varios TB de memoria agregada).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, se requerirían clústeres multi-GPU de gama alta (A100/H100 o superiores), sin datos concretos.
- ¿Cabe en GPU de consumo? No, según el recuento de parámetros y el tamaño del repo (1561 GB).
- Opciones de despliegue: transformers (librería declarada) con custom_code; otras opciones (vLLM, llama.cpp, Ollama, TGI) no disponibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Sovereign-3 | ~2,78 billones | no disponible | Apache 2.0 | Restringido (gated) | Fine-tune de Kimi-K3, multimodal |
| moonshotai/Kimi-K3 (base) | no disponible | no disponible | no disponible | no disponible | Modelo base del que deriva |
| Otros fine-tunes de Kimi-K3 | no disponible | no disponible | no disponible | no disponible | No se dispone de comparables documentados |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de la descarga.
- Documentación mínima: no hay model card con datos de entrenamiento, idiomas ni evaluación, lo que dificulta validar su comportamiento en producción.
- Riesgo de alucinación: inherente a los modelos generativos de gran escala; no cuantificado para este fine-tune.
- Sesgos conocidos: no documentados; al derivar de Kimi-K3, podrían heredarse sesgos del base, pero no hay información al respecto.
- Limitaciones de contexto e idioma: no disponibles; no se declaran idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia y condiciones del modelo base Kimi-K3, así como el acuerdo de acceso.
- Caveat de producción: el uso de `custom_code` implica revisar el código incluido antes de ejecutarlo en entornos de producción, por motivos de seguridad y reproducibilidad.
- Escala extrema: 2,78 billones de parámetros y 1561 GB de repo hacen inviable el despliegue en hardware convencional.

## Enlaces

- Hugging Face: https://huggingface.co/Uwasgesa/Sovereign-3
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3
