# Vu74269/vietocr-animesub-finetune-v2

## Resumen

VietSubOCR es un modelo de reconocimiento óptico de caracteres (OCR) para vietnamita, desarrollado por el usuario Vu74269 y publicado en Hugging Face con el identificador `Vu74269/vietocr-animesub-finetune-v2`. Se trata de un fine-tuning del modelo VietOCR en su configuración `vgg_transformer`, que combina un extractor de características VGG con un Transformer para el reconocimiento de secuencias de texto. El objetivo principal es reconocer texto vietnamita incrustado (hardsub) en episodios de anime.

El modelo se entrenó sobre un conjunto de datos personalizado de 104.216 muestras extraídas de episodios de anime con subtítulos incrustados, con una gran variedad de fuentes tipográficas, principalmente en blanco o amarillo, con distintos estilos de contorno y sombra. Su relevancia radica en que cubre un nicho específico: el OCR de subtítulos en vietnamita sobre fondos de vídeo complejos, donde los modelos genéricos suelen degradarse.

El repositorio ocupa 0,2 GB y el modelo se distribuye como pesos de PyTorch compatibles con la librería VietOCR. La licencia es Apache 2.0, lo que permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VGG (extractor de características) + Transformer (reconocimiento de secuencias) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo OCR de secuencia, no LLM) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en precisión nativa; no se documentan versiones GGUF u ONNX) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (compatible con VietOCR); tamano del repo 0,2 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `vgg_transformer` de VietOCR: una red VGG actúa como backbone convolucional para extraer mapas de características de la imagen de entrada, y un Transformer encoder-decoder realiza el reconocimiento de la secuencia de caracteres. Esta configuración es la más precisa de las disponibles en VietOCR, a costa de un mayor coste computacional que las variantes basadas en CNN-RNN.

El entrenamiento parte de los pesos preentrenados de VietOCR y se afina sobre un dataset propio de 104.216 imágenes de subtítulos incrustados en anime, dividido en 90 % de entrenamiento y 10 % de validación. No se documenta el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO, algo esperable en un modelo OCR. La innovación principal es la especialización en fuentes y estilos visuales típicos de fansubs de anime (texto blanco o amarillo con contornos y sombras), que difieren de los documentos escaneados habituales en los que se entrenan los OCR genéricos.

## Capacidades

- Reconocimiento de texto vietnamita en imágenes (image-to-text), incluyendo diacríticos y caracteres propios del vietnamita.
- Especialización en subtítulos incrustados (hardsub) de anime, con fuentes blancas o amarillas y distintos estilos de contorno y sombra.
- Extracción de texto de líneas individuales o regiones de imagen recortadas.
- Integración con la librería VietOCR para inferencia en PyTorch.
- No dispone de tool calling, soporte de agentes, modo de razonamiento ni capacidades multimodales más allá de la lectura de imagen.
- No se documenta soporte multilingüe: el modelo está orientado exclusivamente al vietnamita.

## Casos de uso

- Digitalización de archivos de fansubs: extraer los subtítulos incrustados de episodios de anime para generar ficheros de subtítulos editables (SRT/ASS), aprovechando el entrenamiento específico sobre ese tipo de fuentes y estilos.
- Indexación y búsqueda de contenido en vídeo: procesar fotogramas de episodios para construir un índice de texto que permita búsquedas por diálogo dentro de una colección de anime.
- Traducción automática de subtítulos: como paso previo a un pipeline de traducción vietnamita a otro idioma, el modelo convierte los fotogramas en texto con un CER del 0,54 % y un WER del 1,74 % según la evaluación del autor.
- Accesibilidad y subtitulado: generar subtítulos para personas con discapacidad auditiva a partir de vídeos que solo tienen el texto incrustado en la imagen.
- Control de calidad de localización: verificar automáticamente que los subtítulos incrustados en una release coinciden con el guion previsto, detectando erratas o líneas faltantes.
- Archivado de material audiovisual: extraer metadatos textuales de vídeos antiguos o sin pista de subtítulos separada para su catalogación en bases de datos.
- Investigación en OCR: servir como punto de partida para fine-tuning en otros dominios con fuentes y fondos similares, dado que la licencia Apache 2.0 permite modificarlo y redistribuirlo.

## Benchmarks y rendimiento

El autor publica métricas de evaluación sobre el conjunto de validación del dataset propio (no se especifica el conjunto exacto ni si es el split del 10 %):

| Metrica | Valor |
|---|---|
| Full Sequence Accuracy | 93,91 % |
| Per Character Accuracy | 99,11 % |
| WER | 1,74 % |
| CER | 0,54 % |

No se han publicado resultados de benchmarks en la informacion disponible frente a modelos comparables (por ejemplo, VietOCR base o PaddleOCR) sobre conjuntos estándar como ICDAR o el benchmark de VietOCR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,2 GB, por lo que la inferencia en FP32 debería caber holgadamente en GPUs con 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el modelo es lo suficientemente pequeño para ejecutarse en GPUs de consumo como GTX 1650, RTX 3050 o superiores. No requiere A100 ni H100.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna con 4 GB o más; también es viable en CPU para procesamiento por lotes de baja latencia.
- Opciones de despliegue: la librería VietOCR (PyTorch) es la vía principal; no se documentan exportaciones a ONNX, TensorRT, llama.cpp ni Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Contexto / entrada | Rendimiento documentado |
|---|---|---|---|---|---|
| VietSubOCR (este modelo) | VGG + Transformer | Vietnamita | Apache 2.0 | Imagen de línea de texto | CER 0,54 %, WER 1,74 % (dataset propio) |
| VietOCR `vgg_transformer` base | VGG + Transformer | Vietnamita | Apache 2.0 | Imagen de línea de texto | No disponible en esta ficha |
| PaddleOCR (modelos vietnamitas) | CNN + atención / CRNN | Multilingüe | Apache 2.0 | Imagen de línea o página | No disponible en esta ficha |

La comparativa se limita a alternativas de la misma categoría (OCR para vietnamita). No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- El rendimiento puede degradarse cuando las imágenes contienen fuentes o colores que difieren significativamente de los datos de entrenamiento (subtítulos blancos o amarillos con contornos y sombras sobre fondos de anime).
- Está orientado a líneas de texto recortadas; no se documenta su comportamiento sobre páginas completas o documentos con maquetación compleja.
- Solo soporta vietnamita; no se ha evaluado en otros idiomas.
- Riesgo de alucinación de caracteres en imágenes de baja calidad, con fondos muy texturizados o con texto parcialmente ocluido, aunque no se documenta una tasa específica.
- No se documentan sesgos demográficos ni de otro tipo, pero al entrenarse sobre un corpus de fansubs de anime, la distribución de fuentes y estilos está sesgada hacia ese dominio.
- La licencia Apache 2.0 permite uso comercial, pero exige incluir el aviso de licencia y la atribución correspondiente.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en noviembre de 2026; no hay evidencia de validación por parte de la comunidad.
- No se documenta el número de parámetros ni los requisitos exactos de memoria, lo que dificulta planificar el despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Vu74269/vietocr-animesub-finetune-v2
- Repositorio VietOCR: https://github.com/pbcquoc/vietocr
- Licencia Apache 2.0: http://www.apache.org/licenses/LICENSE-2.0
