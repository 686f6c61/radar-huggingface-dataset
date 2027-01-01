# yscript/SegScale

## Resumen

SegScale (también referido en la model card como SegScale-9B-RL) es un modelo de visión-lenguaje para segmentación de imágenes médicas desarrollado por el autor de Hugging Face `yscript`. Se construye mediante un fine-tuning del modelo base Qwen3.5-9B y resuelve la tarea de segmentación especificada por el usuario: dada una imagen médica y un objetivo textual (por ejemplo, `liver`), el modelo traza el contorno del objetivo punto a punto y devuelve las coordenadas del polígono en formato JSON, que una secuencia de inferencia convierte en una máscara binaria a la resolución original de la imagen.

El modelo tiene 9.409.813.744 parámetros y se distribuye en formato safetensors con licencia Apache 2.0. Su relevancia actual radica en que aborda una línea de investigación sobre leyes de escalado (scaling laws) para la generalización en segmentación médica, con soporte declarado para 12 modalidades de imagen (MRI, rayos X, PET, fotografía de fondo de ojo, OCT, CT, ecografía, microscopía, endoscopia, dermoscopia, escaneo intraoral y patología) y un pipeline de inferencia compatible con vLLM.

La model card indica explícitamente que requiere entradas RGB de 1024 × 1024 píxeles y que otras resoluciones pueden reducir sustancialmente la precisión, lo que condiciona su despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de visión-lenguaje basado en Qwen3.5-9B (fine-tuning) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin cuantizaciones declaradas en la informacion disponible) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; compatible con vLLM) |

## Arquitectura y entrenamiento

SegScale es un modelo de visión-lenguaje derivado de Qwen3.5-9B mediante fine-tuning, según los metadatos del Hub (`base_model: Qwen/Qwen3.5-9B`, `base_model_relation: finetune`). La tarea se formula como generación autoregresiva de coordenadas: el modelo recibe una imagen y un objetivo textual y emite polígonos como JSON con coordenadas normalizadas en el rango 1–1000. El script de evaluación incluido en el repositorio de GitHub convierte esos polígonos en máscaras binarias a la resolución original.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineación como RLHF o DPO. El sufijo `RL` presente en el nombre SegScale-9B-RL sugiere el uso de refuerzo en el entrenamiento, pero el contenido disponible no concreta el método. El trabajo asociado (arXiv 2612.39464) se titula "SegScale: Exploring Scaling Laws for Generalizable Medical Image Segmentation" y la lista de autores incluye a Sicheng Yang, Hongqiu Wang, Haipeng Zhou, Fei Song, Jiashu Xu, Rui Tang, Long Bai, Guang Yang, Nassir Navab, Yike Guo y Lei Zhu.

## Capacidades

- Segmentación de imágenes médicas guiada por texto: recibe una imagen y un objetivo (por ejemplo, `liver`) y devuelve los polígonos del contorno.
- Generación estructurada: salida en formato JSON con coordenadas normalizadas en el rango 1–1000.
- Conversión a máscara binaria a la resolución original mediante el script de inferencia del repositorio.
- Cobertura declarada de 12 modalidades de imagen: MRI, rayos X, PET, fotografía de fondo de ojo, OCT, CT, ecografía, microscopía, endoscopia, dermoscopia, escaneo intraoral y patología.
- Pipeline conversacional de tipo imagen-texto (tag `conversational`, pipeline `image-text-to-text`).
- Compatibilidad con vLLM (versión 0.24.0 en el ejemplo de la model card) y con la librería `transformers`.
- Soporte de inferencia por lotes y evaluación según el README del repositorio de GitHub.
- No se documentan en la información disponible capacidades de tool calling, agentes, audio ni modo de razonamiento extendido.

## Casos de uso

- Segmentación asistida de órganos en CT: el modelo recibe una corte de CT con ventana ajustada y el objetivo `liver`, y devuelve el polígono del contorno, que se rasteriza a máscara binaria. Es adecuado porque la tarea está directamente alineada con el fine-tuning del modelo y el repositorio incluye un ejemplo concreto con una imagen de CT.
- Delimitación de lesiones en dermoscopia: con una imagen de dermoscopia y un objetivo como `lesion`, se obtiene el contorno normalizado y se superpone con `overlay.png` para revisión. La modalidad figura entre las 12 soportadas.
- Anotación de microscopía y patología: el modelo puede generar polígonos de estructuras de interés a partir de imágenes de microscopía o patología, útiles como preanotación para acelerar el etiquetado manual. La salida JSON facilita la integración con herramientas de anotación.
- Segmentación en ecografía: para imágenes de ecografía y objetivos blandos, el modelo produce el contorno en una sola pasada de generación. El script de inferencia gestiona automáticamente la conversión a RGB y el redimensionado bicúbico a 1024 × 1024.
- Procesamiento por lotes de estudios: el repositorio documenta inferencia por lotes, de modo que un servicio puede recorrer un directorio de imágenes y objetivos y generar `mask.png`, `polygons.json` y `predictions.jsonl` por caso de forma sistemática.
- Evaluación reproducible en investigación: el script de evaluación del repositorio permite comparar las máscaras generadas frente a máscaras de referencia en las 12 modalidades, lo que resulta adecuado para reproducir los resultados del paper de escalado.
- Integración en pipelines clínicos de imagen: gracias a la compatibilidad con vLLM y a la salida JSON estructurada, el modelo puede insertarse en un servicio de segmentación bajo demanda para modalidades como rayos X, PET, OCT o fotografía de fondo de ojo, siempre con preprocesado estricto a 1024 × 1024 RGB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra publicada. Con 9.409.813.744 parámetros en safetensors (18,8 GB de repositorio), la inferencia en BF16/FP16 requiere aproximadamente 19 GB de pesos, a lo que se suma la caché de atención y la sobrecarga de vLLM; no se especifican cuantizaciones disponibles.
- GPU recomendadas: no disponible. El ejemplo de la model card exige Python 3.12, una GPU compatible con CUDA y vLLM 0.24.0, sin enumerar modelos concretos.
- GPU de consumo: no disponible. Por el tamaño de pesos en precisión nativa, una GPU de consumo con menos de 24 GB no podría alojar los pesos sin cuantización, y no se documentan versiones cuantizadas.
- Opciones de despliegue: vLLM (v0.24.0 en el ejemplo oficial) y `transformers` (librería declarada). No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.
- Requisito de entrada: imágenes RGB de 1024 × 1024; el script redimensiona con interpolación bicúbica sin recorte ni relleno. Otras resoluciones pueden reducir sustancialmente la precisión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SegScale (yscript/SegScale) | 9.409.813.744 | no disponible | Segmentación médica guiada por texto (salida JSON) | Apache 2.0 | Hugging Face, vLLM, transformers |
| Qwen3.5-9B (modelo base) | no disponible en esta ficha | no disponible | Visión-lenguaje general | no disponible en esta ficha | Hugging Face |
| Alternativas de segmentación médica | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo permite comparar SegScale con su modelo base Qwen3.5-9B, del que no se incluyen especificaciones detalladas en esta ficha. No se dispone de datos de otros modelos comparables de segmentación médica en la información disponible.

## Limitaciones y advertencias

- Resolución obligatoria: la model card advierte de que se requiere entrada RGB de 1024 × 1024 y que otras resoluciones pueden reducir sustancialmente la precisión. No hay recorte ni relleno; el redimensionado es bicúbico.
- Sesgos conocidos: no disponible. No se documenta el sesgo de los datasets de entrenamiento ni su composición demográfica.
- Riesgo de alucinación: no disponible como análisis específico. Al ser un modelo generativo que emite polígonos, no se documentan tasas de error ni mecanismos de abstención cuando el objetivo no está presente en la imagen.
- Limitaciones de idioma: los idiomas soportados figuran como no disponibles; los ejemplos de la model card usan objetivos en inglés (`liver`).
- Uso clínico: no se declara validación regulatoria ni uso clínico; el repositorio se presenta como material de investigación con script de evaluación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del modelo base Qwen3.5-9B no se detalla en la información disponible y conviene verificarla antes de un despliegue comercial.
- Madurez: el modelo acumula 114 descargas y 2 "likes" en el Hub, con fecha de creación 2026-12-23 y actualización 2027-01-01; la documentación disponible no incluye benchmarks publicados.
- Dependencias de despliegue: el ejemplo fija vLLM 0.24.0 y Python 3.12 con GPU CUDA; no se documentan alternativas de CPU ni cuantizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/yscript/SegScale
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper (arXiv 2612.39464): https://arxiv.org/abs/2612.39464
- Repositorio GitHub: https://github.com/script-Yang/SegScale
- Script de inferencia: https://github.com/script-Yang/SegScale/blob/main/evaluation/inference.py
- Documentación de inferencia por lotes y evaluación: https://github.com/script-Yang/SegScale#batch-inference y https://github.com/script-Yang/SegScale#evaluation
