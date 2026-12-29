# tysirai/UrFound

## Resumen

UrFound es un modelo fundacional de retina que genera embeddings de imagen (extracción de características visuales) a partir de fotografías del fondo de ojo. Lo desarrollan Yu et al. y se presenta en el paper "UrFound: Towards Universal Retinal Foundation Models via Knowledge-Guided Masked Modeling" (MICCAI 2024). Esta ficha corresponde al empaquetado `tysirai/UrFound` v1, una versión "hosted" publicada por TysirAI que expone el checkpoint original como un grafo ejecutable en su propia librería.

El modelo se basa en un ViT-B/16 preentrenado mediante modelado enmascarado guiado por conocimiento, y su checkpoint sigue el formato de RETFound. La salida es un vector de 768 dimensiones obtenido a partir de la media de los tokens de parche y la capa `fc_norm`, lo que lo hace adecuado como extractor de características congelado para tareas posteriores de clasificación, segmentación o recuperación en imagen médica retiniana.

Es relevante ahora porque ofrece un backbone de visión específico para retina bajo licencia MIT, reutilizable en pipelines de investigación sin necesidad de entrenar desde cero, si bien está restringido a uso de investigación y no a diagnóstico clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/16 (Vision Transformer, preentrenado con knowledge-guided masked modeling) |
| Parametros totales | no disponible (backbone ViT-B, aproximadamente 86 M en la configuración estándar; no confirmado en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; dimensión de entrada 256 x 320 según el conjunto de fidelidad) |
| Tipos de cuantizacion | no disponible (pesos en safetensors/PyTorch; no se listan cuantizaciones) |
| Idiomas soportados | no aplica (entrada de imagen) |
| Licencia | MIT (código y pesos); datos de entrenamiento: varios, datasets públicos del paper FLAIR |
| Formato de pesos | safetensors (empaquetado hosted); checkpoint original en `.pth` en el repositorio `yyyyk/UrFound` |

## Arquitectura y entrenamiento

UrFound es un Vision Transformer de tamaño base con parches de 16 x 16 (ViT-B/16). El preentrenamiento se realiza mediante modelado enmascarado guiado por conocimiento (*knowledge-guided masked modeling*), una variante que incorpora señales de conocimiento sobre la anatomía retiniana para guiar la reconstrucción de parches ocultos. El checkpoint resultante adopta el formato de RETFound, un backbone médico retiniano ampliamente utilizado como punto de partida.

El preentrenamiento utiliza los conjuntos de datos públicos empleados por el paper FLAIR. En esta versión empaquetada, la extracción de características toma los tokens de parche, calcula su media (equivalente a `global_pool` del código de fine-tuning) y aplica la capa `fc_norm`, que conserva sus valores iniciales; el codificador de texto del checkpoint original se excluye. Los pesos no se copian en el repositorio de TysirAI: el grafo los carga desde el repositorio `yyyyk/UrFound` en un commit concreto y verifica su SHA-256.

## Capacidades

- Extracción de embeddings de imagen de retina: produce un vector de 768 dimensiones por imagen a partir de fotografías del fondo de ojo.
- Preentrenamiento específico para dominio médico retiniano (herencia de formato RETFound).
- Representaciones reutilizables para fine-tuning descendente o clasificación lineal con modelo congelado.
- Salida determinista empaquetada: coincide con la implementación original (fidelidad atol 0.001) en un conjunto de 8 imágenes sintéticas de 256 x 320.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües (es un modelo puramente de visión).
- No incluye el codificador de texto del checkpoint original.

## Casos de uso

- Clasificación de enfermedades retinianas: usar los embeddings como características para entrenar un clasificador (por ejemplo, retinopatía diabética o glaucoma) con un número reducido de imágenes etiquetadas, aprovechando el preentrenamiento específico de dominio.
- Recuperación por similitud de imágenes (image retrieval): indexar embeddings en una base vectorial para encontrar casos de retina morfológicamente parecidos y apoyar la revisión de estudios previos.
- Segmentación con adaptación ligera: congelar el backbone y entrenar una cabeza de segmentación sobre parches de retina, reduciendo costo de anotación frente a entrenamiento desde cero.
- Investigación en modelos fundacionales: usarlo como línea base reproducible (con SHA-256 verificado y fidelidad comprobada) para comparar estrategias de preentrenamiento guiado por conocimiento.
- Evaluación de pipelines de extracción de características: banco de pruebas para medir consistencia y latencia de un ViT-B/16 en flujos de imagen médica, al exponerse con interfaz `images -> features`.
- Prototipado de cribado asistido (no clínico): generar embeddings y explorar clustering de cohortes retinianas en estudios epidemiológicos o de investigación.
- Integración como backend en sistemas de telesalud de investigación: alimentar tuberías de análisis automatizado con un backbone abierto y libre de coste de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una comprobación de fidelidad frente a la implementación original: diferencia máxima de 0.0e+00 en un conjunto de 8 imágenes sintéticas de 256 x 320 (con atenúación `atol` 0.001), lo que cuantifica equivalencia numérica, no calidad predictiva.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; un ViT-B/16 en precisión fp16/fp32 opera cómodamente por debajo de 1-2 GB de VRAM para lotes pequeños, aunque este dato no figura en la información.
- GPU recomendadas: no disponible en la model card; cualquier GPU con al menos 2-4 GB de VRAM debería ser suficiente para inferencia de un ViT-B/16 por lotes reducidos (estimación orientativa, no publicada).
- ¿Cabe en GPU de consumo?: probablemente sí en tarjetas de consume como GTX/RTX con >= 4 GB, pero sin confirmación oficial en la información.
- Opciones de despliegue: la vía documentada es la librería `tysirai` (cargando `hf://tysirai/UrFound@v1`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que además son orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UrFound (este, `tysirai/UrFound` v1) | ViT-B/16, knowledge-guided masked modeling | 256 x 320 (conjunto de fidelidad) | Fidelidad al original (atol 0.001); sin benchmarks publicados | MIT | Hugging Face (hosted) + repo `yyyyk/UrFound` |
| RETFound | ViT (formato equivalente) | Impulso autorregresivo retiniano; checkpoints de distinta vigencia | Ampliamente reportado en la literatura | MIT (según el checkpoint referenciado) | Hugging Face (`yyyyk/...) |
| FLAIR | Modelo fundacional retinal (basado en datasets propios) | No especificado | Referencia en el paper FLAIR | No verificada | Repositorio FLAIR |

Nota: la tabla se apoya en la información del propio README (formato RETFound y datasets FLAIR); no se dispone de métricas cuantitativas comparadas, por lo que la comparativa es cualitativa y las cifras exactas de los alternativos no están disponibles.

## Limitaciones y advertencias

- Uso de investigación únicamente: la model card indica explícitamente "Research use only; not for diagnosis".
- Los datos de entrenamiento provienen de datasets públicos que pueden contener sesgos demográficos y de adquisición (equipos, poblaciones) no caracterizados en la información.
- Riesgo de alucinación o sesgo inherente a modelos fundacionales de imagen médica; la salida es un embedding, no una etiqueta clínica.
- No incluye el codificador de texto del checkpoint original.
- Los pesos no se alojan en TysirAI; dependen de un commit concreto en `yyyyk/UrFound`, por lo que la reproducibilidad depende de la disponibilidad de ese repositorio.
- La fidelidad se ha verificado solo en un conjunto sintético reducido (8 imágenes de 256 x 320), no en datos clínicos reales.
- Licencia MIT en código y pesos, pero los datos de entrenamiento tienen licencias variadas (datasets públicos de FLAIR) que deben respetarse.
- Modelo de visión: no apto para texto, diálogo ni tareas multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/UrFound
- Checkpoint original: https://huggingface.co/yyyyk/UrFound/resolve/44c2700f9225518259cc18d1e3246478f20af8d0/urfound_mm.pth
- Repositorio original (código): https://github.com/yukkai/UrFound
- Paper citado: Yu et al., "UrFound: Towards Universal Retinal Foundation Models via Knowledge-Guided Masked Modeling", MICCAI 2024 (enlace directo no disponible)
- Ejemplo de entrada: https://github.com/tysirai/examples/blob/samples-v1/samples/retina/normal.jpg
- Fuente y licencias del ejemplo: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
