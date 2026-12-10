# webmp3/Sakura-OvisOCR3-GGUF

## Resumen

Sakura-OvisOCR3-GGUF es una cuantización comunitaria en formato GGUF del modelo ATH-MaaS/OvisOCR3, un modelo multimodal especializado en OCR (reconocimiento óptico de caracteres) construido a partir de Qwen/Qwen3.5-0.8B mediante fine-tuning. La publica el usuario webmp3 bajo el paraguas "Sakura" y no constituye un lanzamiento oficial del autor original. Con 752.393.024 parámetros totales (aproximadamente 0,9 B según la model card) y una arquitectura identificada como `qwen35`, el modelo combina un backbone de lenguaje de tipo transformer con un proyector visual que permite procesar imágenes junto con texto.

El interés de esta ficha reside en que ofrece el modelo original en múltiples niveles de cuantización (de Q2_K a Q8_0) con tamaños que van de 0,4 GB a 0,8 GB, lo que lo hace desplegable en hardware muy modesto, incluidas GPUs de consumo e incluso entornos de CPU. El repositorio incluye además el proyector visual `mmproj-f16.gguf` (0,2 GB) copiado del repositorio GGUF de mradermacher, necesario para habilitar la entrada de imágenes.

La relevancia práctica es doble: por un lado, permite ejecutar una tarea de OCR especializada con herramientas estándar de llama.cpp, Ollama o LM Studio sin necesidad de infraestructura de servidor; por otro, la trazabilidad del proceso de cuantización (hashes SHA-256, commits fijados, verificación de inferencia real) es inusualmente rigurosa para una cuantización comunitaria. No obstante, el autor advierte explícitamente de que la entrada de imágenes no ha sido probada en esta release y de que no se reclama ningún resultado de benchmark o de calidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `qwen35` (transformer de lenguaje con proyector visual multimodal) |
| Parámetros totales | 752.393.024 (≈0,9 B según model card) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de servidor usa `-c 8192`) |
| Tipos de cuantización | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (requantizados desde un GGUF F16) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (más proyector visual `mmproj-f16.gguf`) |

## Arquitectura y entrenamiento

El modelo base ATH-MaaS/OvisOCR3 se declara como un fine-tuning de Qwen/Qwen3.5-0.8B, por lo que hereda la arquitectura `qwen35` de dicho backbone: un transformer decoder de aproximadamente 0,9 B de parámetros. A esta base se le añade un proyector visual que transforma características de imagen en tokens que el modelo de lenguaje puede consumir, configurando así un pipeline multimodal imagen-texto orientado a tareas de OCR. La model card no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron etapas de RLHF o DPO.

La aportación de esta ficha concreta es el proceso de cuantización: se trata de una **requantización de un GGUF existente** (el fichero `OvisOCR3.Q8_0.gguf` de mradermacher/OvisOCR3-GGUF, con SHA-256 verificado), no de una conversión directa desde safetensors/BF16. El autor indica que no se ejecutó calibración con matriz de importancia (no disponible para la ruta cualificada) y que se usó cuantización normal. Los ficheros conservan ciertos tensores en mayor precisión (por ejemplo, 133 tensores F32 en todos los presets), de modo que la etiqueta del quant refleja el preset de llama.cpp y no el tipo real de cada tensor. La verificación reportada incluye estructura GGUF válida y una prueba de inferencia real con generación de texto para cada fichero.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes, tarea principal para la que fue ajustado el modelo base.
- Procesamiento multimodal imagen-texto mediante el proyector visual `mmproj-f16.gguf`.
- Generación de texto conversacional, heredada del backbone Qwen3.5-0.8B.
- Soporte de conversación multi-turno (tag `conversational` en Hugging Face).
- Compatibilidad con endpoints OpenAI a través de `llama-server` (`/v1`).
- Capacidades multilingües limitadas a inglés y chino según la model card.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, audio ni modo thinking en la información disponible.

## Casos de uso

- Digitalización de documentos en inglés y chino: el modelo puede extraer texto de imágenes de páginas escaneadas, facturas o formularios, aprovechando su ajuste específico para OCR y su reducido tamaño para procesar lotes en CPU o GPU modesta.
- Extracción de texto en aplicaciones móviles o de escritorio: con cuantizaciones de 0,4–0,8 GB, puede integrarse en herramientas locales que necesiten leer capturas de pantalla o fotos sin enviar datos a la nube, lo que resulta útil por privacidad.
- Preprocesado de pipelines RAG sobre documentos escaneados: el modelo actuaría como primer eslabón convirtiendo imágenes en texto que luego se indexa en una base vectorial, ejecutándose en el mismo servidor que el resto del pipeline.
- Automatización de archivo y clasificación documental: combinado con `llama-server` y su API compatible con OpenAI, puede insertarse en flujos existentes que ya hablan el protocolo de OpenAI para etiquetar o transcribir documentos entrantes.
- Prototipado e investigación en OCR multimodal: al ser una requantización verificada con hashes y commits fijados, sirve para reproducir experimentos de OCR en entornos con recursos limitados y comparar el impacto de distintas cuantizaciones.
- Asistentes de accesibilidad: lectura en voz alta de texto presente en imágenes capturadas por cámara, ejecutándose localmente en un portátil con GPU de consumo o incluso solo CPU.
- Despliegue en entornos edge o embebidos: el tamaño mínimo de 0,4 GB (Q2_K) permite ejecutarlo en dispositivos con poca memoria, siempre que se acepte la pérdida de calidad asociada a esa cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card declara explícitamente que no se reclama ningún benchmark de código, perplejidad ni puntuación de calidad salvo que se liste un valor medido, y no se lista ninguno.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5–1,0 GB para los pesos según cuantización (Q2_K 0,4 GB, Q8_0 0,8 GB), más 0,2 GB del proyector visual y el espacio de contexto/KV cache; en la práctica, entre 1 y 2 GB de memoria total para uso multimodal con contexto moderado.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tarjetas de consumo como GTX 1650, RTX 3050, RTX 4060 o superiores son más que suficientes. Para mayor throughput, A100/H100 no aportan ventaja significativa dado el tamaño del modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna de consumo e incluso en iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli` para imágenes, `llama-server` con API OpenAI), LM Studio y Ollama. Se requiere una build de llama.cpp que soporte la arquitectura `qwen35`.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones. Por el tamaño del modelo, se espera una latencia baja en GPU de consumo, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Sakura-OvisOCR3-GGUF (esta ficha) | ≈0,9 B | no disponible | en, zh | apache-2.0 | GGUF | Requantización comunitaria de OvisOCR3; OCR multimodal |
| ATH-MaaS/OvisOCR3 (original) | ≈0,9 B | no disponible | en, zh | apache-2.0 | safetensors | Modelo base sin cuantizar; fine-tuning de Qwen3.5-0.8B |
| mradermacher/OvisOCR3-GGUF | ≈0,9 B | no disponible | en, zh | apache-2.0 | GGUF | Cuantizaciones GGUF de referencia desde las que se requantizó esta release |
| Qwen/Qwen3.5-0.8B | ≈0,8 B | no disponible | no disponible | no disponible | safetensors | Backbone de lenguaje sin capacidades visuales ni ajuste OCR |

## Limitaciones y advertencias

- La entrada de imágenes **no ha sido probada** en esta release según el propio autor; el uso multimodal es funcional en teoría pero no verificado.
- No se reclama ningún benchmark, perplejidad ni puntuación de calidad; el rendimiento real en OCR es desconocido.
- La requantización parte de un GGUF ya cuantizado (Q8_0), por lo que se acumula pérdida de precisión respecto al checkpoint original en safetensors.
- No se ejecutó calibración con matriz de importancia, lo que puede degradar la calidad de los presets bajos (Q2_K, Q3_K_M) más de lo habitual.
- Idiomas limitados a inglés y chino; no hay soporte declarado de castellano ni de otras lenguas.
- Riesgo de alucinación inherente a los modelos de lenguaje de pequeño tamaño, especialmente en textos densos o imágenes de baja calidad.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia apache-2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base y del backbone Qwen3.5-0.8B, cuyo dato no está disponible en esta ficha.
- Requiere builds recientes de llama.cpp, LM Studio u Ollama compatibles con la arquitectura `qwen35`; versiones antiguas fallarán al cargar.
- El proyecto es una cuantización comunitaria no oficial; no hay garantía de mantenimiento ni soporte del autor original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-OvisOCR3-GGUF
- Modelo original: https://huggingface.co/ATH-MaaS/OvisOCR3
- Model card del original en el commit fijado: https://huggingface.co/ATH-MaaS/OvisOCR3/blob/17f255e2c8ae6d18d5d5edb0a474bd4ed39aef90/README.md
- Backbone declarado: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio GGUF de origen: https://huggingface.co/mradermacher/OvisOCR3-GGUF
