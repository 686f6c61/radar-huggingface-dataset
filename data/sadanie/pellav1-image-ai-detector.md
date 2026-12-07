# Sadanie/pellav1-image-ai-detector

## Resumen

Pellav1 Image es un clasificador de imágenes diseñado para determinar si una imagen ha sido generada o editada por inteligencia artificial. Lo desarrolla Sadanie (Pella Research) y se publica en Hugging Face bajo el identificador `Sadanie/pellav1-image-ai-detector`. El modelo aborda el problema creciente de la detección de contenido sintético y deepfakes en un contexto en el que los generadores de imágenes han alcanzado un realismo difícil de distinguir a simple vista.

Técnicamente, el modelo combina dos codificadores visuales preentrenados: SigLIP2 y DINOv3. Analiza cada imagen bajo dos vistas simultáneas, la imagen completa y hasta 16 mosaicos (tiles) a resolución nativa, y fusiona las puntuaciones de ambos codificadores en una única probabilidad de que la imagen sea artificial. Cuenta con 744 millones de parámetros y admite imágenes de cualquier tamaño.

Es relevante por su enfoque de fusión multimodal de codificadores y por su licencia permisiva para uso comercial (sujeta a la licencia DINOv3), lo que lo hace apto para integrarse en pipelines de moderación de contenido, verificación periodística o plataformas de publicación de imágenes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Doble codificador visual (SigLIP2 + DINOv3) con fusión de puntuaciones |
| Parámetros totales | 744 millones |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de clasificación de imágenes) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (tarea visual, sin dependencia de idioma declarada) |
| Licencia | DINOv3 License (con componente SigLIP2 bajo Apache 2.0) |
| Formato de pesos | safetensors (1,5 GB) |

## Arquitectura y entrenamiento

El modelo es un clasificador binario de imágenes que emplea dos codificadores de visión: SigLIP2 y DINOv3. Para cada imagen se generan dos representaciones: una de la imagen completa y otra de hasta 16 mosaicos a resolución completa. Ambos codificadores puntúan las dos vistas y las puntuaciones se fusionan mediante pesos configurables (definidos en `config.json`) en una probabilidad única de contenido artificial. El umbral de decisión por defecto es 0,5: por encima se etiqueta como AI, por debajo como REAL.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se detalla el procedimiento exacto de entrenamiento de la cabeza de clasificación ni los pesos de fusión. La innovación principal declarada es el enfoque de doble vista (global más mosaicos) y la fusión de dos codificadores con sesgos inductivos distintos.

## Capacidades

- Clasificación binaria de imágenes: distingue entre imágenes reales y generadas o editadas por IA.
- Detección de deepfakes y contenido sintético.
- Análisis multi-vista: evalúa la imagen completa y hasta 16 mosaicos a resolución nativa, lo que permite detectar artefactos locales que se diluyen en la vista global.
- Fusión de dos codificadores (SigLIP2 y DINOv3) para robustecer la decisión.
- Admite imágenes de cualquier tamaño y resolución.
- Salida con probabilidad (`p_ai`) además de la etiqueta, lo que permite umbrales ajustables.
- Soporte de tool calling / function calling: no disponible (no es un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no aplica (tarea puramente visual).
- No dispone de modo thinking, visión generativa, audio ni otras capacidades generativas.

## Casos de uso

- Moderación de contenido en plataformas: integración en pipelines de subida de imágenes para marcar automáticamente contenido sintético antes de su publicación, usando el umbral configurable de 0,5 como punto de partida.
- Verificación periodística: comprobación rápida de imágenes recibidas por redacciones o agencias antes de su difusión, aprovechando la salida de probabilidad para priorizar la revisión humana.
- Detección de deepfakes en redes sociales: análisis por lotes de imágenes de perfiles o publicaciones para señalar cuentas que difunden contenido generado.
- Investigación sobre desinformación: recopilación de métricas de prevalencia de imágenes sintéticas en corpus de imágenes, con la probabilidad `p_ai` como variable continua.
- Automatización de flujos de verificación de identidad o KYC: filtrado previo de documentos o selfies que puedan haber sido manipulados con IA, derivando los casos dudosos a revisión manual.
- Integración en herramientas de edición o publicación: aviso al usuario cuando una imagen que se va a subir parece generada por IA, mediante la API o el script de inferencia incluido.
- Auditoría de datasets: detección de imágenes sintéticas contaminantes en conjuntos de datos de entrenamiento de otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño de pesos: 1,5 GB en safetensors, lo que corresponde a 744 millones de parámetros en precisión de 16 bits.
- VRAM estimada para inferencia: aproximadamente 2-3 GB en FP16, más el espacio para las activaciones de los dos codificadores y los hasta 16 mosaicos por imagen; se recomienda al menos 6-8 GB para procesar lotes.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM; una RTX 4090 o A100/H100 ofrecen margen para procesar lotes grandes y mosaicos a alta resolución.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o superiores.
- Opciones de despliegue: el repositorio incluye el script `pella_image_infer.py` con la clase del modelo; los pesos se descargan del Hub en el primer uso. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos generativos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas con otros detectores de imágenes IA en la información proporcionada. Como referencia cualitativa, el modelo se sitúa en la categoría de clasificadores visuales de doble codificador, con 744 millones de parámetros y licencia DINOv3, frente a alternativas como detectores basados en CLIP o en clasificadores específicos de deepfakes, para los que no se dispone de cifras comparables en esta ficha.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pellav1 Image | 744 M | No aplica | DINOv3 License | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo ni sobre su comportamiento diferencial según tipo de imagen, resolución o generador utilizado.
- Riesgo de falsos positivos y falsos negativos: el umbral por defecto de 0,5 puede no ser adecuado para todos los dominios; conviene calibrarlo con datos propios.
- El rendimiento frente a generadores de imágenes muy recientes o desconocidos durante el entrenamiento no está documentado.
- No se especifican los idiomas soportados ni la composición del dataset de entrenamiento, lo que dificulta evaluar su cobertura.
- La licencia es la DINOv3 License, que permite uso comercial según la model card, pero impone condiciones que deben revisarse en el archivo `DINOv3_LICENSE`; el componente SigLIP2 está bajo Apache 2.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente.
- No se documentan requisitos de preprocesado (normalización, tamaño de mosaico) más allá de lo que implementa el script de inferencia.
- Para producción, se recomienda validar el modelo con un conjunto de imágenes representativo del dominio de despliegue y monitorizar la tasa de error.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sadanie/pellav1-image-ai-detector
- Licencia DINOv3: https://huggingface.co/Sadanie/pellav1-image-ai-detector/blob/main/DINOv3_LICENSE
- Contacto del autor: info@pellaresearch.com
