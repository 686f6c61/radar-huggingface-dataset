# skad32/Tomos-9B

## Resumen

Tomos-9B es un modelo de visión-lenguaje (VLM) denso de 9.409.813.744 parámetros (9,41B), ajustado a partir de Qwen/Qwen3.5-9B por ADIA Lab y publicado bajo la cuenta skad32. Está orientado a comprensión de imagen biomédica en 11 modalidades: radiología (rayos X, TC, RM, ecografía), patología y microscopía (luz, fluorescencia, electrónica), endoscopia, oftalmología y dermatología. Resuelve tareas de clasificación, recuento, detección con coordenadas en píxeles y percepción estructurada de metadatos visuales.

Es el modelo de mayor tamaño de la familia Tomos, junto a Tomos-0.8B (0,64B) y Tomos-4B (4,54B), todos derivados de la línea Qwen3.5. Su relevancia radica en ofrecer un único modelo multimodal abierto bajo Apache-2.0 que cubre varias modalidades clínicas con localización espacial calibrada a la geometría de la imagen original. El repo ocupa 56,5 GB (incluye pesos en BF16 de 17,55 GiB más otros artefactos) y se sirve con la librería transformers y el pipeline image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (visión-lenguaje), derivada de Qwen3.5-9B |
| Parametros totales | 9.409.813.744 (9,41B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; el repo ocupa 56,5 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Tomos-9B parte de Qwen/Qwen3.5-9B, un modelo base multimodal de tipo transformer denso, y se somete a un post-entrenamiento visual-lenguaje en varias etapas sobre conjuntos de datos biomédicos públicos curados y deduplicados que cubren 11 modalidades de imagen. El autor indica que los detalles metodológicos completos y los ablations se publicarán en un informe técnico, y que la procedencia de datos, los límites de partición y los controles de contaminación están documentados en DATA_SPLITS.md.

La innovación técnica principal está en el procesador: un envoltorio ligero (processing_mmbu.py y image_size.py) que subclasifica Qwen3VLProcessor para añadir las dimensiones originales de la imagen como texto ("Image size: <W> x <H> pixels") antes del redimensionado visual. Esto mantiene calibrada la localización en espacio de píxeles respecto a la geometría de entrada. Los pesos se cargan con AutoModelForImageTextToText estándar, aunque el procesador requiere trust_remote_code=True. No se indica en la documentación disponible si hubo RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Comprensión de imagen biomédica en múltiples modalidades: radiología (rayos X, TC, RM, ecografía), patología y microscopía (luz, fluorescencia, electrónica), endoscopia, oftalmología y dermatología.
- Clasificación de hallazgos y tareas de recuento de objetos en imagen.
- Detección de objetos con coordenadas en píxeles y localización calibrada a las dimensiones originales de la imagen.
- Percepción de metadatos visuales estructurados.
- Generación de texto conversacional en formato multimodal (entrada imagen + texto, salida texto), con plantilla de chat aplicable mediante apply_chat_template.
- Compatibilidad declarada con endpoints (tag endpoints_compatible).
- Capacidades de tool calling, agentes, modo de razonamiento (etiquetas think) o audio: no disponibles en la información proporcionada.

## Casos de uso

- Triaje de radiografía de tórax: el modelo recibe la radiografía y un prompt de salida estructurada (por ejemplo, JSON con la respuesta) para identificar el hallazgo primario y clasificarlo; su post-entrenamiento en múltiples modalidades radiológicas lo hace adecuado para preclasificación no diagnóstica y priorización de estudios.
- Apoyo a recuento celular en microscopía: ante imágenes de patología o microscopía de luz, el modelo puede contar estructuras y devolver resultados estructurados; es adecuado porque fue entrenado específicamente en tareas de counting y clasificación sobre estas modalidades.
- Localización de hallazgos con coordenadas: gracias al procesador que inyecta las dimensiones originales de la imagen, el modelo puede devolver coordenadas en píxeles alineadas con la imagen de entrada, útil en detección de lesiones en dermatoscopia o endoscopia.
- Anonimización y catalogación de archivos de imagen médica: el modelo puede generar metadatos visuales estructurados (modalidad, tipo de imagen, hallazgos básicos) para indexación y etiquetado en investigación retrospectiva.
- Evaluación y benchmark de sistemas de visión biomédica: como checkpoint de referencia de 9,41B con configuración de evaluación documentada (MMBU_EVAL.md, mmbu_eval.yaml), sirve para comparar pipelines de investigación en las mismas condiciones.
- Investigación educativa y de divulgación: análisis explicativo de imágenes biomédicas en entornos de formación no clínica, con generación de texto descriptivo multi-turno, gracias al comportamiento conversacional del base Qwen3.5-9B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a MMBU_EVAL.md y mmbu_eval.yaml para la configuración de evaluación, pero no incluye cifras de rendimiento (MMLU, HumanEval, GSM8K ni métricas multimodales).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 17,55 GiB de pesos más activaciones y caché KV; en la práctica se requiere una GPU de al menos 24 GB para imagen y contexto moderados.
- GPU recomendadas: A100 40/80 GB y H100 80 GB para inferencia con contexto amplio y batching; L40S/A6000 (48 GB) como opción intermedia para una sola tarjeta con margen.
- Consumer GPU: en BF16 no cabe en tarjetas de 16 GB; en GPU de 24 GB (RTX 4090, RTX 3090) es viable con una sola imagen y generación corta, sin gran paralelismo. La cuantización a 8 bits o 4 bits reduciría el requisito a aproximadamente 10 GB y 5-6 GB respectivamente, pero los tipos de cuantización publicados no están disponibles.
- Opciones de despliegue: transformers (con transformers==5.17.0 y trust_remote_code=True según la model card), vLLM, TGI, llama.cpp y Ollama no están confirmados en la documentación disponible; el pipeline declarado es image-text-to-text.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tomos-9B | 9,41B | No disponible | No disponible | Apache-2.0 | Hugging Face (skad32/Tomos-9B) |
| Tomos-4B | 4,54B | No disponible | No disponible | No disponible | Hugging Face (skad32/Tomos-4B) |
| Tomos-0.8B | 0,64B (vocab 40k) | No disponible | No disponible | No disponible | Hugging Face (skad32/Tomos-0.8B) |
| Qwen/Qwen3.5-9B (modelo base) | ~9B | No disponible | No disponible | No disponible | Hugging Face (Qwen/Qwen3.5-9B) |

Los modelos comparables de la misma familia Tomos difieren en tamaño y precisión, siendo Tomos-9B la variante de mayor precisión según el autor. No se dispone de benchmarks ni de otras alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Uso estrictamente de investigación: la model card indica que no es un dispositivo médico y que no debe emplearse para diagnóstico, pronóstico ni decisiones de tratamiento.
- Riesgo de alucinación en descripciones y clasificaciones visuales: no se han publicado evaluaciones cuantitativas de fiabilidad; cualquier salida debe verificarse por personal cualificado.
- Sesgos: no disponibles; los datos de entrenamiento son conjuntos públicos biomédicos, con sesgos potenciales de procedencia y composición demográfica no documentados.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles en la documentación.
- Licencia Apache-2.0: permite uso comercial según la licencia, pero la model card añade la restricción declarativa de uso únicamente en investigación; conviene revisar ambas condiciones antes de producción.
- Requiere confiar en código remoto: el procesador exige trust_remote_code=True (processing_mmbu.py e image_size.py), lo que implica revisar y auditar el código antes de su ejecución.
- Fecha de creación muy reciente (31 de diciembre de 2026), con 0 descargas y 0 likes: no existe validación comunitaria ni evidencia de uso en producción.
- Tamaño del repo (56,5 GB) mayor que los pesos BF16 (17,55 GiB): conviene revisar qué artefactos adicionales contiene antes de descargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skad32/Tomos-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo de la familia Tomos-0.8B: https://huggingface.co/skad32/Tomos-0.8B
- Modelo de la familia Tomos-4B: https://huggingface.co/skad32/Tomos-4B
- Documentación de datos y particiones: DATA_SPLITS.md (en el repositorio del modelo)
- Documentación de evaluación: MMBU_EVAL.md y mmbu_eval.yaml (en el repositorio del modelo)
- Licencia: LICENSE (en el repositorio del modelo, Apache-2.0)
- Informe técnico: anunciado como pendiente de publicación, no disponible
