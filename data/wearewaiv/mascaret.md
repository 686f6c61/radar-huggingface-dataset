# wearewaiv/mascaret

## Resumen
Mascaret es un encoder de visión especializado en patología digital, desarrollado por el laboratorio wearewaiv y publicado en Hugging Face bajo acceso restringido (gated). Es un fine-tuning del modelo base kaiko-ai/midnight, orientado a la extracción de características de imagen (image-feature-extraction) para su uso en tareas de patología computacional y clasificación histológica.

El modelo se distribuye en formato safetensors con código Python personalizado (custom_code), lo que implica que la carga en transformers requiere confiar en código del propio repositorio. Su uso principal es producir embeddings de alta calidad sobre imágenes de tejido que después se emplean en pipelines downstream (clasificación, recuperación, detección de biomarcadores, etc.).

Es relevante ahora porque representa una línea activa de modelos fundacionales para patología de código abierto, donde la disponibilidad de encoders robustos y bien entrenados sobre miles de millones de imágenes histológicas es un cuello de botella para laboratorios e investigadores. El repo ocupa 4,6 GB y tiene 338 descargas y 3 likes en el momento de la consulta, lo que refleja un uso todavía incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder en vision (fine-tuning de kaiko-ai/midnight); requiere custom_code |
| Parametros totales | 1.136.480.768 (aproximadamente 1,14 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen, no secuencia de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada multimodal de imagen, sin idioma textual declarado) |
| Licencia | other (no especificada en los metadatos; acceso restringido/gated) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Mascaret es un encoder de visión construido mediante fine-tuning del checkpoint kaiko-ai/midnight. Los metadatos del repositorio indican el tag `finetuned_encoder`, lo que confirma que su objetivo es la extracción de características y no la generación de texto. Con 1,14 mil millones de parámetros, se sitúa en la gama de encoders medianos-grandes para patología, comparable a los encoders tipo ViT entrenados sobre decenas o cientos de millones de parches histológicos.

No se dispone en la información proporcionada de datos sobre el número de tokens/parches de entrenamiento, la composición del dataset, si hubo fases de RLHF/DPO o alguna innovación técnica concreta del fine-tuning. El repositorio incluye una referencia a un artículo con identificador arXiv:2607.22861, lo que sugiere que la metodología se describe allí, aunque el contenido del artículo no forma parte de los datos disponibles.

## Capacidades
- Extracción de características de imágenes histológicas y de otro tipo (pipeline `image-feature-extraction`).
- Generación de embeddings reutilizables para clasificación, búsqueda por similitud y clustering de imágenes de tejido.
- Adecuado como backbone congelado o parcialmente descongelado en pipelines de patología computacional.
- Soporte de carga mediante la librería transformers con `trust_remote_code` activado (custom_code).
- Capacidades multilingües y de texto: no aplica / no disponibles.
- Tool calling y agentes: no disponibles (el modelo no es generativo de texto).
- Modo de razonamiento (thinking): no aplica.
- Visión: sí, es su modalidad principal.

## Casos de uso
- Clasificación de histología tumoral: se extraen embeddings de parches o imágenes completas y se entrena un clasificador lineal o MLP encima para distinguir tejido sano frente a tumoral, con la ventaja de que el encoder ya ha sido preentrenado en un corpus histológico grande.
- Búsqueda de casos similares (recuperación): los vectores de características permiten construir un índice FAISS y recuperar imágenes de ejemplo parecidas, algo útil para ayuda al diagnóstico por parte de patólogos.
- Detección de biomarcadores débilmente supervisada: con etiquetas de diapositiva completa (WSI), se agregan los embeddings por parche y se aplica atención múltiple (MIL) para predecir mutaciones o estados moleculares.
- Control de calidad de preparaciones: el encoder puede detectar artefactos de tinción, desenfoque o tejido insuficiente comparando la distribución de embeddings frente a una base de referencia de muestras válidas.
- Estudio de modelos fundacionales en investigación: extraer embeddings para analizar el espacio latente, medir correlaciones con variables clínicas o comparar con otros encoders de patología (midnight, UNI, Virchow).
- Preetiquetado y curación de datasets: usar los embeddings para filtrar duplicados o muestras atípicas antes de entrenar modelos propios, ahorrando revisión manual.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: con 1,14 B parámetros en float32 se requieren aproximadamente 4,5 GB de pesos más activaciones; en bfloat16/float16 alrededor de 2,3 GB; en int8/4-bit cabe holgadamente en GPUs de 8-16 GB (cuantización no confirmada en los metadatos).
- GPU recomendadas: A100 40/80 GB o H100 para volúmenes altos de parches; RTX 4090, RTX A6000 y RTX 3090 como opciones de un solo nodo con buena eficiencia.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8-12 GB de VRAM (RTX 3060 Ti, RTX 4070, RTX 3080) si se usa media precisión y tamaños de lote reducidos.
- Opciones de despliegue: transformers con `trust_remote_code` (imprescindible por custom_code), torch.compile y batching de parches; no se confirma soporte directo de llama.cpp/Ollama/TGI al ser un encoder de visión. Para encoders de visión en producción se recomienda un servidor tipo Triton con batch dinámico.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares
No se dispone en la información proporcionada de datos cuantitativos de benchmarks que permitan comparar rendimiento con otros encoders de patología. La siguiente tabla resume lo conocido por metadatos.

| Modelo | Parámetros | Contexto / entrada | Licencia | Acceso |
|---|---|---|---|---|
| wearewaiv/mascaret | 1,14 B | Imagen (encoder ViT) | other | Gated |
| kaiko-ai/midnight (modelo base) | no disponible | Imagen | no disponible | Público |
| Otros encoders de patología (UNI, Virchow) | no disponible | Imagen | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: al estar entrenado sobre imágenes histológicas, sus embeddings pueden no generalizar a otras modalidades (radiología, dermatología clínica, microscopía distinta) ni a coloraciones o escáneres escasamente representados en el corpus de entrenamiento.
- Riesgo de alucinación: no aplica directamente por no ser generativo, pero los embeddings pueden inducir clasificaciones erróneas si se usan sin revisión clínica humana.
- Limitaciones de contexto o idioma: la información sobre idiomas y longitudes de secuencia no está disponible; no es un modelo de texto.
- Restricciones de licencia: la licencia figura como "other" en Hugging Face, lo que implica revisar los términos exactos del autor antes de cualquier uso comercial o clínico; el repositorio es gated y requiere aceptar condiciones.
- Requiere `trust_remote_code`, lo que aumenta el riesgo de seguridad si se carga en entornos no controlados.
- Caveat para producción: cualquier uso en diagnóstico clínico debe cumplir las normativas sanitarias locales (MDR/IVDR en la UE) y validarse con datos propios del centro antes de desplegarse.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/wearewaiv/mascaret
- Modelo base kaiko-ai/midnight: https://huggingface.co/kaiko-ai/midnight
- Articulo referenciado en los metadatos: arXiv:2607.22861 (https://arxiv.org/abs/2607.22861)
