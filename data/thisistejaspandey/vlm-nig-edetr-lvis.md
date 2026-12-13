# thisistejaspandey/vlm-nig-edetr-lvis

## Resumen

VLM-EDETR + NIG (OV-LVIS, CLIP RN50) es un detector de objetos de vocabulario abierto (open-vocabulary) desarrollado por el usuario thisistejaspandey, publicado en Hugging Face con licencia Apache 2.0. El modelo combina un backbone visual CLIP RN50 congelado con un decoder tipo DETR al que se le añaden dos cabezas de incertidumbre: una cabeza evidencial Beta por consulta y clase que produce una puntuación de clasificación junto con su incertidumbre, y una cabeza Normal-Inverse-Gamma (NIG) que modela el error de cada coordenada de caja como una distribución Student-t.

El modelo está entrenado sobre el dataset LVIS con 1203 clases, y el checkpoint incluye los embeddings de texto de esas 1203 clases. La innovación principal es la cuantificación explícita de dos tipos de incertidumbre: la de clasificación (mediante aprendizaje profundo evidencial) y la de localización (mediante la cabeza NIG). Esto permite filtrar detecciones por fiabilidad, algo relevante en aplicaciones donde los falsos positivos tienen coste alto.

El repositorio ocupa 0,5 GB y se distribuye en formato safetensors y PyTorch (.pth). No se dispone de información sobre el número de parámetros totales ni sobre la longitud de contexto (no aplica, al ser un modelo de visión). Es un modelo de nicho, con 0 descargas y 1 like en el momento de la consulta, orientado a investigación en detección con incertidumbre más que a producción a gran escala.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DETR con backbone CLIP RN50 congelado, cabeza evidencial Beta (clasificación) y cabeza NIG (localización) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en precisión original) |
| Idiomas soportados | no disponible (prompts de texto mediante CLIP, principalmente inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y PyTorch (.pth) |

## Arquitectura y entrenamiento

El modelo sigue la estirpe DETR: un encoder de imagen (CLIP RN50 congelado) seguido de un decoder transformer con consultas de objeto. Sobre cada consulta se aplican dos cabezas. La primera es una cabeza evidencial Beta que, para cada par (consulta, clase), predice los parámetros de una distribución Beta y deriva la puntuación y la incertidumbre mediante `u = 2 / S`, siguiendo el enfoque de VLM-EDETR. La segunda es una cabeza NIG compartida entre las capas del decoder (almacenada una sola vez como `nig_embed.0`) que predice los parámetros `(ν, α, β)` por consulta y coordenada de caja, de modo que el error de cada coordenada se modela como una Student-t con `df = 2α` y escala `s = √(β(1 + ν) / (να))`. La función de pérdida de la cabeza NIG es la log-verosimilitud negativa de dicha distribución.

El entrenamiento se realiza sobre LVIS (1203 clases), y el checkpoint incorpora los embeddings de texto CLIP de esas clases. El encoder de texto CLIP no se incluye en el checkpoint: se descarga por separado mediante el paquete `clip`. El modelo permite sustituir `text_embeddings` por los embeddings CLIP de cualquier prompt para detección de vocabulario abierto fuera de las clases de LVIS. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el uso de RLHF/DPO (no aplicable en este contexto).

## Capacidades

- Detección de objetos de vocabulario abierto: acepta prompts de texto arbitrarios y devuelve cajas y puntuaciones para las categorías indicadas.
- Cuantificación de incertidumbre de clasificación mediante cabeza evidencial Beta (puntuación más incertidumbre `u = 2 / S`).
- Cuantificación de incertidumbre de localización mediante cabeza NIG: intervalo de confianza al 90 % por coordenada de caja a partir de la Student-t predicha.
- Puntuación ponderada por incertidumbre (`score_type="uncertainty_weighted"`) en el postprocesador.
- Detección multi-clase en una sola pasada con 100 consultas por imagen.
- Integración con CLIP para construir embeddings de texto a partir de prompts libres.
- No soporta tool calling, agentes, razonamiento multi-paso, visión-lenguaje generativa, audio ni modo thinking; es exclusivamente un detector.

## Casos de uso

- Filtrado de detecciones en entornos críticos: usar la incertidumbre Beta y el intervalo NIG para descartar cajas con alta incertidumbre antes de enviar resultados a un sistema de decisión, reduciendo falsos positivos en inspección industrial o videovigilancia.
- Anotación asistida de datasets: generar propuestas de cajas con su incertidumbre para que anotadores humanos revisen primero las detecciones de baja confianza, acelerando el etiquetado de nuevas categorías mediante prompts de texto.
- Detección de clases no vistas en LVIS: sustituir `text_embeddings` por embeddings CLIP de categorías propias (por ejemplo, tipos de defectos en una línea de producción) sin reentrenar el modelo.
- Localización con control de calidad geométrico: usar los intervalos de confianza de las coordenadas para decidir si una caja es suficientemente precisa para tareas de medición o seguimiento.
- Investigación en aprendizaje evidencial: servir como referencia reproducible para comparar cabezas Beta y NIG frente a cabezas softmax convencionales en detección.
- Prototipado en cuadernos Colab: el repositorio incluye `notebook.ipynb` y `gradio_demo.py` para probar prompts sobre imágenes propias con visualización de la incertidumbre de cajas.
- Detección zero-shot en imágenes aéreas o médicas: al ser open-vocabulary, permite definir categorías específicas del dominio mediante texto, siempre que CLIP RN50 las represente razonablemente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 0,5 GB, por lo que en FP32 la inferencia cabe holgadamente en GPUs consumer de 8 GB o más.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) para inferencia en FP32; A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 8 GB o más.
- Opciones de despliegue: PyTorch nativo (carga con `safetensors.torch.load_file`), demo Gradio incluida, cuaderno Colab. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Vocabulario | Incertidumbre | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VLM-EDETR + NIG (este) | DETR + CLIP RN50 | Abierto (prompts CLIP) | Beta (clasificación) + NIG (localización) | Apache 2.0 | Hugging Face, 0 descargas |
| Grounding DINO | DETR + texto | Abierto | No explícita | Apache 2.0 (variantes) | Amplia |
| OWL-ViT | ViT + texto | Abierto | No explícita | Apache 2.0 | Amplia |
| GLIP | Detección con grounding | Abierto | No explícita | MIT (variantes) | Amplia |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación se limita a características estructurales.

## Limitaciones y advertencias

- Modelo de nicho con 0 descargas y 1 like: no hay evidencia de validación por la comunidad ni de uso en producción.
- No se han publicado métricas (AP, AP50, etc.) sobre LVIS ni sobre otros datasets, por lo que el rendimiento real es desconocido.
- El backbone CLIP RN50 es relativamente pequeño; la precisión en clases raras o fine-grained puede ser limitada.
- Los prompts de texto dependen de CLIP, entrenado principalmente en inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación en el sentido de detecciones espurias: el modelo puede proponer cajas para prompts que no aparecen en la imagen; la incertidumbre Beta y NIG ayudan a filtrarlas, pero no las eliminan.
- La incertidumbre está calibrada sobre la distribución de LVIS; su validez fuera de ese dominio no está verificada.
- Licencia Apache 2.0 permite uso comercial, pero el checkpoint incorpora pesos de CLIP RN50 de OpenAI bajo licencia MIT; hay que conservar los avisos de copyright correspondientes.
- El encoder de texto CLIP se descarga por separado, lo que añade una dependencia externa en el despliegue.
- No es un modelo generativo: no admite conversación, tool calling ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/thisistejaspandey/vlm-nig-edetr-lvis
- Repositorio de código: https://github.com/thisistejaspandey/e-detr
- Demo Colab: https://huggingface.co/thisistejaspandey/vlm-nig-edetr-lvis/colab
- OpenAI CLIP: https://github.com/openai/CLIP
- Dataset LVIS: no se proporciona enlace directo en la información disponible
- Imagen de ejemplo (Gavin Anderson, CC BY-SA 2.0): https://www.flickr.com/photos/andersondotcom/4911867169/
