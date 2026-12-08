# Vishva007/LightOnOCR-3-0.8B-W4A16-AutoRound

## Resumen

LightOnOCR-3-0.8B-W4A16-AutoRound es una versión cuantizada a INT4 del modelo LightOnOCR-3-0.8B desarrollado por LightOn, un modelo vision-language de extremo a extremo orientado a la transcripción de documentos, comprensión de layout, grounding visual y extracción estructurada de figuras y tablas. Esta variante concreta ha sido publicada por el usuario Vishva007 aplicando Intel AutoRound con esquema W4A16 (pesos INT4, activaciones BF16), preservando la torre de visión y el proyector multimodal en BF16 para no degradar las capacidades de OCR y grounding.

El modelo base se construye sobre la arquitectura Qwen3.5 adaptada a tareas documentales y opera en dos modos: transcripción plana a Markdown (prompt vacío) y modo grounding (prompt "grounding") que devuelve cajas delimitadoras normalizadas en el rango [0, 1000] junto con etiquetas semánticas como texto, título, tabla, imagen o gráfico. Está pensado para pipelines de digitalización documental donde el coste de inferencia y la huella de memoria importan.

La relevancia actual de esta ficha reside en que combina un modelo compacto (435,5 millones de parámetros reales en safetensors) con una cuantización de alta fidelidad (group size 32, simetría, 1200 iteraciones y 512 muestras de calibración), lo que permite desplegarlo en GPUs de consumo manteniendo la precisión de transcripción. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language basado en Qwen3.5 (torre de visión + proyector multimodal + LLM) |
| Parametros totales | 435.562.560 (dato real de safetensors); el nombre comercial indica 0.8B |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | hasta 8192 tokens en despliegue vLLM (--max-model-len 8192); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | INT4 W4A16 (pesos INT4, activaciones BF16), group size 32, simetría, 1200 iteraciones, 512 muestras de calibración; torre de visión y proyector en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (AutoRound nativo para Transformers); variantes GPTQ/Marlin y LLM-Compressor para vLLM |

## Arquitectura y entrenamiento

El modelo base LightOnOCR-3-0.8B es un vision-language de extremo a extremo construido sobre Qwen3.5, con una torre de visión que procesa la imagen, un proyector multimodal que la alinea con el espacio del LLM y un decodificador de lenguaje que genera la transcripción o las cajas de grounding. Esta variante cuantizada aplica Intel AutoRound con esquema W4A16: los pesos del LLM se comprimen a INT4 con group size 32 y simetría, mientras que las activaciones se mantienen en BF16. El calibrado se realizó con 512 muestras de longitud 4096 y 1200 iteraciones de optimización, y se forzó `quant_nontext_module=False` para mantener la torre de visión y el proyector en BF16, evitando la degradación típica en tareas de OCR y localización visual.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO en el modelo base. La model card indica que el modelo está optimizado con el modo de razonamiento desactivado (`enable_thinking=False`), por lo que las etiquetas think no forman parte del flujo de inferencia recomendado. La cuantización no introduce cambios arquitectónicos, solo de precisión numérica.

## Capacidades

- Transcripción de documentos a Markdown preservando el layout, en modo de prompt vacío.
- Grounding visual: devuelve cajas delimitadoras normalizadas [0, 1000] con etiquetas semánticas (texto, título, tabla, imagen, gráfico, etc.).
- Comprensión de layout documental: detección y estructuración de tablas, formularios y figuras.
- Extracción estructurada de información de recibos, facturas y formularios.
- Procesamiento de imágenes y documentos escaneados o renderizados desde PDF.
- Generación de texto conversacional en formato chat template.
- No se documenta soporte explícito de tool calling ni function calling.
- No se documenta soporte de agentes multi-paso.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento desactivado de forma recomendada (`enable_thinking=False`); no se recomienda activar las etiquetas think.

## Casos de uso

- Digitalización masiva de facturas y recibos: el modelo transcribe a Markdown y, en modo grounding, devuelve las coordenadas de cada campo, lo que permite mapear importes y fechas a un esquema estructurado sin post-procesado geométrico complejo.
- Extracción de tablas de informes financieros: el etiquetado semántico de tablas y la salida Markdown facilitan la reconstrucción de filas y columnas para su carga en bases de datos.
- Procesamiento de formularios administrativos: el grounding con etiquetas permite identificar campos, títulos y áreas de firma, útil en pipelines de gestión documental.
- Enriquecimiento de archivos PDF corporativos: renderizado a 400 DPI con dimensión máxima 2048 px y transcripción a Markdown para indexación en motores de búsqueda internos.
- Análisis de documentos científicos: extracción de figuras, gráficos y títulos con sus cajas delimitadoras para alimentar sistemas de revisión o resumen.
- Despliegue en GPUs de consumo para prototipado: al ser un modelo de 435 millones de parámetros en INT4, cabe en tarjetas con poca VRAM, lo que permite iterar localmente antes de escalar a producción.
- Servicio de OCR como API: con vLLM y la variante LLM-Compressor o GPTQ se puede servir a través de un endpoint compatible con la API de chat completions de OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,0 GB en safetensors; con overhead de activaciones BF16 y torre de visión en BF16, se estima un consumo de inferencia en torno a 2-4 GB de VRAM, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU con al menos 8 GB de VRAM debería ser suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y similares, dado el tamaño del modelo.
- Opciones de despliegue: Transformers (AutoModelForImageTextToText con `device_map="auto"`), vLLM (variante LLM-Compressor o GPTQ, con `--trust-remote-code --dtype bfloat16 --max-model-len 8192`), AutoGPTQ/Marlin. No se documenta soporte de llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.
- Requisitos de software: `transformers>=5.5.4`, `auto-round`, `pillow`, `torchvision`.
- Preprocesado recomendado: renderizar a 400 DPI con dimensión máxima 2048 px, mantener la relación de aspecto original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LightOnOCR-3-0.8B-W4A16-AutoRound (este) | 435,5 M (INT4) | hasta 8192 en vLLM | Apache 2.0 | safetensors AutoRound | Cuantización W4A16 con visión en BF16 |
| lightonai/LightOnOCR-3-0.8B | no disponible | no disponible | Apache 2.0 | safetensors BF16 | Modelo base sin cuantizar; mayor huella de memoria |
| OpenTensorLab/LightOnOCR-3-0.8B-W4A16-AutoRound | mismos | mismos | Apache 2.0 | safetensors AutoRound | Variante equivalente del mismo proceso de cuantización |
| OpenTensorLab/LightOnOCR-3-0.8B-W4A16-AutoRound-GPTQ | mismos | mismos | Apache 2.0 | GPTQ/Marlin | Orientada a AutoGPTQ y Marlin |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No se han documentado sesgos conocidos del modelo base ni de esta variante cuantizada.
- Riesgo de alucinación inherente a los modelos generativos: en documentos con baja calidad de escaneo o tipografías atípicas puede producir texto plausible pero incorrecto.
- La cuantización INT4, aunque de alta fidelidad, puede introducir degradaciones menores frente al modelo en BF16; la preservación de la torre de visión en BF16 mitiga el impacto en OCR y grounding, pero no lo elimina por completo.
- El modelo está optimizado con el razonamiento desactivado; activar las etiquetas think puede degradar la calidad de salida.
- La precisión de las cajas delimitadoras depende de mantener la relación de aspecto original de la imagen; estirar o recortar imágenes invalida las coordenadas.
- Idiomas soportados no documentados: no se puede garantizar cobertura multilingüe sin evaluación previa.
- Contexto máximo práctico de 8192 tokens en vLLM; documentos muy extensos requerirán segmentación.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de las dependencias (AutoRound, transformers).
- El repositorio tiene muy pocas descargas (49) y un solo like, lo que sugiere escasa validación comunitaria; se recomienda evaluar en el dominio propio antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Vishva007/LightOnOCR-3-0.8B-W4A16-AutoRound
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-0.8B
- Variante AutoRound nativa: https://huggingface.co/OpenTensorLab/LightOnOCR-3-0.8B-W4A16-AutoRound
- Variante GPTQ/Marlin: https://huggingface.co/OpenTensorLab/LightOnOCR-3-0.8B-W4A16-AutoRound-GPTQ
- Variante LLM-Compressor para vLLM: https://huggingface.co/OpenTensorLab/LightOnOCR-3-0.8B-W4A16-AutoRound-LLM-Compressor
- Intel AutoRound: https://github.com/intel/auto-round
- Paper referenciado (arXiv 2601.14251): https://arxiv.org/abs/2601.14251
- Paper referenciado (arXiv 2309.05516): https://arxiv.org/abs/2309.05516
- Imagen de ejemplo SROIE: https://huggingface.co/datasets/hf-internal-testing/fixtures_ocr/resolve/main/SROIE-receipt.jpeg
