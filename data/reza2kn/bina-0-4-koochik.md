# Reza2kn/Bina-0.4-Koochik

## Resumen

Bina 0.4 Koochik es un modelo de reconocimiento óptico de caracteres (OCR) de imagen a texto especializado en documentos en persa/farsi, desarrollado por el usuario independiente Reza2kn. Se trata de un fine-tuning de NVIDIA Nemotron-3.5-Parse que combina un backbone visual C-RADIOv4-SO400M con un decodificador de texto autorregresivo, sumando 630.800.504 parámetros. Su propósito es transcribir documentos persas con soporte adicional para rutas en inglés, matemáticas/Markdown y tablas, activadas mediante prompts de tarea.

El modelo se publica como una instantánea fija del checkpoint 18.404 de una ejecución de entrenamiento en curso, con los pesos originales sin comprimir en FP32. La relevancia actual radica en su posicionamiento competitivo en el benchmark de OCR persa de 193 recortes: según la model card, los tres modelos de la familia Bina 0.4 superan a los mejores modelos de Alibaba (Qwen 3.8 Flash, 22,53 de CER), Anthropic (Claude Opus 5 Fast, 22,62) y OpenAI (GPT-5.6 Sol, 31,75), quedando solo por detrás de modelos de Google.

El modelo está pensado para ejecutarse tanto en servidor (CUDA con BF16) como en el navegador mediante un runtime WebGPU INT4 de aproximadamente 770 MB, lo que lo convierte en una opción práctica para transcripción de documentos persas en entornos sin infraestructura de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: backbone visual C-RADIOv4-SO400M + decodificador de texto autorregresivo |
| Parametros totales | 630.800.504 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (límite de 2.048 tokens por intento de decodificación en el runner de referencia) |
| Tipos de cuantizacion | FP32 (pesos publicados); INT4 en el runtime WebGPU del Space |
| Idiomas soportados | Persa/farsi (fa), inglés (en) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (FP32 sin comprimir) |
| Modelo base | nvidia/Nemotron-3.5-Parse |
| Tamano del repositorio | 2,5 GB |
| Libreria | transformers (modelo custom, requiere trust_remote_code=True) |
| Pipeline | image-to-text |

## Arquitectura y entrenamiento

Bina 0.4 Koochik es un modelo de imagen a texto compuesto por un backbone visual C-RADIOv4-SO400M que extrae representaciones de la imagen de entrada y un decodificador de texto autorregresivo que genera la transcripción. Deriva de NVIDIA Nemotron-3.5-Parse mediante fine-tuning, orientado específicamente a la transcripción de documentos persas, con rutas adicionales para inglés, matemáticas/Markdown y tablas seleccionables mediante prompts de tarea.

La versión publicada corresponde al checkpoint 18.404 de una ejecución de entrenamiento en curso, guardada como instantánea fija (pinned release snapshot) sin sustitución silenciosa por checkpoints posteriores. La model card indica que la configuración principal de entrenamiento, optimizador, sampler y configuración no se modificó para preparar esta release, y que no se incluyen estados de optimizador, RNG ni sampler, ni imágenes de evaluación. No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO.

El runner de referencia incorpora una política de layout por regiones (layout-v2) que particiona páginas mediante barras laterales sombreadas y divisiones por filas en blanco, incluyendo cada píxel original exactamente una vez, con decodificación greedy, penalización de repetición de 1,1 y un límite de 2.048 tokens por intento. Desde el 24 de noviembre de 2026, la política por defecto para OCR plano es table-v3, que usa un modelo de layout Surya en CPU y un modelo de tablas separado para proponer celdas, aceptando una tabla solo si tiene al menos dos filas y dos columnas y una cobertura de primer plano visible de al menos el 98%.

## Capacidades

- Transcripción OCR de documentos en persa/farsi, con rutas específicas para inglés, matemáticas/Markdown y tablas mediante prompts de tarea.
- Detección y reconstrucción de tablas con salida en Markdown, con orden de columnas físico de izquierda a derecha por defecto y opción de orden RTL.
- Procesamiento de regiones de página o de página completa, con política de layout por regiones o inferencia de página completa para diagnóstico.
- Generación de texto autorregresiva con decodificación greedy, penalización de repetición y reintento de resolución de política de origen.
- Ejecución en navegador mediante runtime WebGPU INT4, con inferencia local sin subida de imágenes ni texto.
- Soporte de entrada en PNG, JPG y WebP (PDF no soportado directamente; requiere rasterización previa).
- No se ha documentado soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Digitalización de archivos administrativos persas: el modelo transcribe formularios y documentos con layout estructurado, aprovechando la partición por regiones para separar barras laterales y filas en blanco y preservar cada píxel una sola vez.
- Extracción de tablas de informes financieros o técnicos: la política table-v3 identifica regiones tabulares, propone celdas y genera Markdown con columnas físicas, adecuada para pipelines de conversión de documentos a datos estructurados.
- Procesamiento de prensa y publicaciones periódicas: la categoría de periódico del benchmark (81–92% de precisión según la model card) indica idoneidad para transcribir columnas de texto denso en publicaciones persas.
- Reconocimiento de contenido matemático y Markdown: la ruta de markup permite transcribir expresiones matemáticas y formato enriquecido en apuntes o material académico persa.
- Despliegue en el navegador para privacidad de datos: el Space público ejecuta inferencia en el dispositivo del visitante con un runtime WebGPU INT4 de unos 770 MB, útil para transcribir documentos sensibles sin enviarlos a servidores externos.
- Integración en pipelines de digitalización por lotes: el runner de referencia con CUDA y BF16 permite procesar imágenes de página o región y volcar los intentos y tokens en JSON, facilitando la auditoría y el postprocesado.
- Evaluación comparativa de OCR persa: el modelo sirve como referencia en el benchmark de 193 recortes para medir CER sin espacios tras normalización fair_text frente a modelos comerciales.

## Benchmarks y rendimiento

La model card reporta resultados en el benchmark de OCR persa de 193 recortes (dataset Reza2kn/persian-ocr-bench-submitted10-bbox-crops), con 34 entradas a 29 de noviembre de 2026. La métrica es CER sin espacios tras normalización fair_text de Bina; en el radar, la precisión equivale a 100 − CER.

| Modelo | Laboratorio | CER (menor es mejor) |
|---|---|---|
| Mejores modelos de Google (Gemini 4 Argon, Neon, Carbon, Hydrogen, Gemini 3.7 Flash, Gemma 4 31B) | Google | Inferior a la familia Bina 0.4 (valor exacto no disponible) |
| Bina 0.4 Koochik | Reza2kn | No disponible (mejor que 22,53) |
| Qwen 3.8 Flash | Alibaba | 22,53 |
| Claude Opus 5 Fast | Anthropic | 22,62 |
| GPT-5.6 Sol | OpenAI | 31,75 |

Rangos de precisión por categoría de los tres modelos Bina 0.4 (no específicos de Koochik): formularios 91–94%, pantallas 92–97%, prosa 62–69%, matemáticas 84–88%, periódico 81–92%, tablas 40–61%. Los resultados publicados están acotados al conjunto congelado de 64 elementos y no constituyen una garantía por entrada individual. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP32 ocupan aproximadamente 2,5 GB; con BF16 se reduce a unos 1,3 GB, más overhead de activaciones y del backbone visual.
- GPU recomendadas: cualquier GPU con soporte CUDA y BF16 (por ejemplo A100, H100, RTX 4090) para el runner de referencia; el modelo es lo bastante pequeño para GPUs de consumo.
- Cabe en GPU de consumo: sí, por tamaño de pesos; el Space usa un runtime WebGPU INT4 de aproximadamente 770 MB que se descarga en la primera ejecución y mantiene cuatro sesiones residentes.
- Opciones de despliegue: runner propio incluido en el repositorio (PyTorch 2.11.0 / torchvision 0.26.0 / Transformers 5.14.1, build CUDA cu130 medido), con CUDA+BF16 o CPU+FP32; runtime WebGPU INT4 en el navegador (Chrome/Edge de escritorio con WebGPU). No se garantiza compatibilidad con pipelines genéricos ni proveedores de inferencia alojados, dado que es un modelo custom que requiere trust_remote_code=True.
- Latencia y throughput estimados: no disponibles. La model card solo indica que el runner CPU FP32 transcribió ambas líneas de la imagen de demostración exactamente y alcanzó EOS sin límite ni repetición, como prueba de instalación y no como resultado de precisión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER en benchmark persa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bina 0.4 Koochik | 630.800.504 | No disponible | Mejor que 22,53 (valor exacto no disponible) | openmdw-1.1 | Hugging Face + Space WebGPU |
| Qwen 3.8 Flash | No disponible | No disponible | 22,53 | No disponible | No disponible |
| Claude Opus 5 Fast | No disponible | No disponible | 22,62 | Propietaria | API de Anthropic |
| GPT-5.6 Sol | No disponible | No disponible | 31,75 | Propietaria | API de OpenAI |

Los tres modelos Bina 0.4 (Microscopy, Rizeh y Koochik) superan a los mejores modelos de Alibaba, Anthropic y OpenAI en este benchmark, según la model card. Los únicos modelos con mejor puntuación son de Google. No se dispone de datos de parámetros ni contexto de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (18.404) de un entrenamiento en curso; no representa necesariamente el estado final del modelo.
- Los resultados del benchmark están acotados al conjunto congelado de 64 elementos y no garantizan precisión por entrada individual.
- La categoría de tablas muestra la precisión más baja (40–61% en la familia Bina 0.4), por lo que la extracción tabular requiere validación adicional.
- La prosa también presenta precisión moderada (62–69%), inferior a formularios y pantallas.
- El modelo está orientado principalmente al persa; el soporte de inglés, matemáticas y tablas depende de prompts de tarea específicos.
- No se soporta PDF directamente: es necesario rasterizar las páginas antes de pasarlas al runner.
- No hay guarda de parada por pasaje repetido, restricción de no repetición ni eliminación de texto duplicado en la política layout-v2; la model card advierte que el modelo base puede repetir texto en páginas complejas.
- Es un modelo custom de Transformers: requiere trust_remote_code=True y no se garantiza su funcionamiento con pipelines genéricos o proveedores de inferencia alojados.
- No se detallan sesgos conocidos, riesgo de alucinación específico ni restricciones comerciales concretas de la licencia openmdw-1.1 en la información disponible; conviene revisar los términos de dicha licencia antes de un uso comercial.
- El Space en navegador requiere Chrome/Edge de escritorio con WebGPU y descarga unos 770 MB en la primera ejecución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Reza2kn/Bina-0.4-Koochik
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Parse
- Dataset del benchmark: https://huggingface.co/datasets/Reza2kn/persian-ocr-bench-submitted10-bbox-crops
- Space de demostración: https://huggingface.co/spaces/Reza2kn/Bina-0.4-Koochik
- Aplicación independiente: https://reza2kn-bina-0-4-koochik.static.hf.space/index.html
- Interfaz de referencia persa: https://persianvlm.com/ocr
