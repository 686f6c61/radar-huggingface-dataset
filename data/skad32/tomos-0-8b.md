# skad32/Tomos-0.8B

## Resumen
Tomos-0.8B es un modelo de vision-lenguaje (VLM) denso de dominio biomédico desarrollado por ADIA Lab y publicado bajo el usuario skad32. Con 639.666.240 parámetros, está construido como un fine-tune de Qwen/Qwen3.5-0.8B mediante un pipeline de post-entrenamiento multimodal sobre conjuntos de datos biomédicos públicos curados y deduplicados que cubren 11 modalidades de imagen (radiología con rayos X, TC, RM y ecografía; patología y microscopía de luz, fluorescencia y electrones; endoscopia; oftalmología; dermatología).

Su interés principal reside en que ofrece capacidades de comprensión visual médica en un formato radicalmente compacto: el autor reporta 1,19 GiB en disco en BF16 y ~1,38 GiB de memoria GPU pico, lo que permite inferencia en una única GPU de gama baja o en dispositivos edge. Adicionalmente aplica una poda de vocabulario segura respecto al cierre de tokens BPE (de 248.320 a 40.000 tokens) manteniendo una tasa de UNK de 0. Soporta clasificación, conteo, detección de objetos con coordenadas en píxeles y percepción de metadatos visuales estructurados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language model denso basado en Qwen/Qwen3.5-0.8B (transformers, AutoModelForImageTextToText) |
| Parámetros totales | 639.666.240 (0,64B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (los pesos se publican en BF16; no se documentan formatos cuantizados) |
| Idiomas soportados | No disponible (la model card conserva el vocabulario inglés/biomédico tras la poda) |
| Licencia | Apache-2.0 (uso estrictamente de investigación) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Tomos-0.8B es un modelo denso de la familia Qwen3.5 (etiqueta `qwen3_5` en el Hub) de 639,7 millones de parámetros, adaptado para entrada imagen-texto. El preprocesador incluye un wrapper ligero (`processing_mmbu.py` y `image_size.py`) que hereda de `Qwen3VLProcessor` para anteponer las dimensiones originales de la imagen (`Image size: <W> x <H> pixels`) antes del redimensionado, de modo que la localización en espacio de píxeles quede calibrada a la geometría del original. Los pesos se cargan con `AutoModelForImageTextToText` estándar.

El post-entrenamiento se realizó en varias etapas sobre datasets biomédicos públicos curados y deduplicados de 11 modalidades de imagen, y se aplicó una poda de vocabulario de 248.320 a 40.000 tokens respetando el cierre de tokens BPE, preservando los tokens especiales, byte-level y el vocabulario inglés/biomédico esencial con tasa de UNK nula. No se han publicado aún los detalles metodológicos completos, las ablaciones, el número de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO; el autor remite a un informe técnico pendiente y a `DATA_SPLITS.md` para la procedencia, los splits y los controles de contaminación.

## Capacidades

- Comprensión de imagen médica multimodal en 11 modalidades: radiología (rayos X, TC, RM, ecografía), patología y microscopía (luz, fluorescencia, electrónica), endoscopia, oftalmología y dermatología.
- Clasificación de hallazgos visuales y conteo de objetos en la imagen.
- Detección de objetos con salida de coordenadas en espacio de píxeles.
- Percepción de metadatos visuales estructurados (por ejemplo, dimensiones de la imagen, atributos del estudio).
- Conversación imagen-texto multi-turno con plantilla de chat nativa.
- Generación de texto estructurado controlada por formato (el ejemplo de la model card muestra una salida JSON con la clave `answer`).
- Uso de `processor.apply_chat_template` con mensajes multimodales imagen + texto.
- No se documentan capacidades de tool calling, agentes, vision-based video, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Clasificación triaje de radiografías en prototipos de investigación: el modelo recibe una radiografía de tórax y devuelve un hallazgo principal en formato JSON; es adecuado por su tamaño reducido (1,38 GiB de memoria GPU pico) para ejecutarse en un único equipo de investigación.
- Detección y conteo de elementos en imágenes de microscopía: con soporte de coordenadas en píxeles, permite contar células o estructuras marcadas en muestras de luz, fluorescencia o microscopía electrónica y devolver las cajas delimitadoras.
- Análisis exploratorio de estudios de dermatología y oftalmología: el modelo puede describir lesiones o hallazgos en imágenes clínicas y estructurar la salida para análisis masivos por lotes sin necesidad de GPUs de gama alta.
- Procesamiento en dispositivos edge y entornos con memoria limitada: con ~1,38 GiB de VRAM pico en BF16 cabe en GPU consumer de 4-8 GB, lo que habilita investigación en centros clínicos con hardware modesto.
- Extracción de metadatos visuales y dimensiones de imagen para pipelines de datos médicos: el preprocesador inyecta las dimensiones originales y el modelo puede explotar esa información para localización calibrada.
- Evaluación comparativa de modelos biomédicos de distinto tamaño: Tomos-0.8B, 4B y 9B comparten familia y base Qwen3.5, por lo que sirve como referencia ligera en experimentos de escalado en comprensión biomédica.
- Investigación educativa sobre VLMs médicos: al publicarse código de carga con transformers y una licencia permisiva (investigación), puede usarse como base para experimentos docentes de fine-tuning multimodal.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card remite a un informe técnico pendiente y a `MMBU_EVAL.md` y `mmbu_eval.yaml` para la configuración de evaluación, pero no incluye cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~1,38 GiB de memoria GPU pico según reporta el autor.
- Tamaño en disco: 1,19 GiB por copia de pesos según la model card (el repo reporta 6,7 GiB, lo que sugiere archivos adicionales o duplicados).
- GPU recomendadas: cualquier GPU con ≥2 GB de VRAM libre, desde RTX 3050/4050, RTX 3060/4060 hasta A100 o H100 (sobre GPUs de gama alta el cuello de botella no será el modelo).
- GPU consumer: sí, cabe cómodamente en cualquier razonable (RTX 3090, RTX 4090, RTX 4070, RTX 3060, incluso GPUs de 4 GB).
- Opciones de despliegue: `transformers==5.17.0` con `trust_remote_code=True` y `AutoModelForImageTextToText`. El tag `endpoints_compatible` sugiere compatibilidad con los endpoints del Hub. No se documentan opciones específicas de vLLM, llama.cpp, Ollama o TGI; al ser un VLM con wrapper de procesador personalizado, no se garantiza su uso directo en esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Base | Contexto | Licencia | Enfoque |
|---|---:|---|---|---|---|
| Tomos-0.8B | 639,7M | Qwen/Qwen3.5-0.8B | No disponible | Apache-2.0 (investigación) | VLM biomédico ultra-compacto |
| Tomos-4B | 4.539,3M | Qwen/Qwen3.5-4B | No disponible | Apache-2.0 (según familia) | VLM biomédico de escala media |
| Tomos-9B | 9.409,8M | Qwen/Qwen3.5-9B | No disponible | Apache-2.0 (según familia) | VLM biomédico insignia |
| Qwen/Qwen3.5-0.8B | ~0,64B | Base no biomédica | No disponible | No disponible en la información | Modelo base generalista |

Los únicos modelos directamente comparables en la información proporcionada son los otros miembros de la familia Tomos (4B y 9B) y el modelo base Qwen/Qwen3.5-0.8B del que deriva. No se dispone de datos de benchmarks para establecer comparaciones de rendimiento con terceros.

## Limitaciones y advertencias

- Uso estrictamente de investigación: la model card indica que no es un dispositivo médico y no debe usarse para diagnóstico, pronóstico ni decisiones de tratamiento.
- Aviso de riesgo clínico: cualquier aplicación en entorno sanitario real requiere validación regulatoria independiente y no está cubierta por la licencia ni por el autor.
- Uso comercial restringido de facto: aunque la licencia es Apache-2.0, el autor limita la ejecución a investigación.
- Idioma: los idiomas soportados no están documentados; la poda de vocabulario a 40.000 tokens conserva tokens especiales, byte-level y vocabulario inglés/biomédico, por lo que la cobertura multilingüe más allá del inglés es incierta.
- Longitud de contexto no especificada en la información proporcionada; conviene verificar el límite real antes de usarlo con historiales o informes largos.
- Riesgo de alucinación no cuantificado: no se han publicado benchmarks ni tasas de error; en dominio clínico cualquier salida requiere revisión humana.
- Dependencia de `trust_remote_code=True`: la carga requiere ejecutar código del repositorio (el wrapper del procesador), lo que introduce un vector de confianza en entornos de producción.
- Repo de 6,7 GB frente a 1,19 GiB de pesos en BF16: hay archivos adicionales que deben inspeccionarse antes de desplegar en entornos con cuota de almacenamiento.
- Al ser un fine-tune de un modelo base con 0 descargas y 0 likes en el Hub, no existe evidencia comunitaria de robustez; la evaluación debe realizarse de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/skad32/Tomos-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Tomos-4B: https://huggingface.co/skad32/Tomos-4B
- Tomos-9B: https://huggingface.co/skad32/Tomos-9B
- Documentación de datasets y splits (referenciada en la model card): DATA_SPLITS.md en el repositorio
- Documentación de evaluación (referenciada en la model card): MMBU_EVAL.md y mmbu_eval.yaml en el repositorio
