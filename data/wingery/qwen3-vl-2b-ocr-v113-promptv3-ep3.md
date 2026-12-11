# Wingery/qwen3-vl-2b-ocr-v113-promptv3-ep3

## Resumen
Wingery/qwen3-vl-2b-ocr-v113-promptv3-ep3 es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base unsloth/Qwen3-VL-2B-Instruct, un modelo multimodal de visión y lenguaje de 2.000 millones de parámetros desarrollado originalmente por Alibaba Qwen. El adaptador está orientado, por el nombre del repositorio y la configuración de entrenamiento, a tareas de reconocimiento óptico de caracteres (OCR) y extracción de texto a partir de imágenes, si bien la model card no documenta explícitamente el dataset ni los objetivos de entrenamiento.

El modelo se distribuye como pesos de adaptador en formato safetensors (0,2 GB), lo que implica que para su uso es necesario cargar el modelo base Qwen3-VL-2B-Instruct y aplicar el adaptador mediante la librería PEFT. Es relevante para desarrolladores que necesiten un modelo pequeño de OCR multimodal desplegable en hardware modesto, aunque la ausencia de documentación, benchmarks y licencia explícita limita seriamente su adopción en producción.

La ficha se ha elaborado a partir de los metadatos de Hugging Face y del contenido de la model card, que en su mayor parte contiene plantillas sin rellenar. Cualquier dato no documentado se indica como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje) del modelo base Qwen3-VL-2B-Instruct; el artefacto publicado es un adaptador LoRA |
| Parametros totales | 2.000 millones en el modelo base (aproximado, según nomenclatura Qwen3-VL-2B); el adaptador LoRA no declara su número de parámetros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizaciones habituales, no documentadas aquí) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento
El artefacto es un adaptador LoRA sobre Qwen3-VL-2B-Instruct, un modelo de la familia Qwen3-VL que combina un codificador visual con un decodificador de lenguaje transformer. El adaptador se ha entrenado con SFT (supervised fine-tuning) empleando las librerías TRL y Unsloth, según las etiquetas del repositorio y la versión de PEFT declarada (0.22.0). El nombre del repositorio sugiere una versión de datos de OCR (v113), un formato de prompt concreto (promptv3) y 3 épocas de entrenamiento (ep3).

No se documenta el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF/DPO ni ninguna innovación técnica adicional. La model card mantiene las secciones de plantilla sin rellenar ("More Information Needed") en todos los apartados de detalles, datos y procedimiento de entrenamiento.

## Capacidades
- Generación de texto condicionada por imagen, heredada del modelo base Qwen3-VL-2B-Instruct.
- Reconocimiento óptico de caracteres (OCR) y extracción de texto de imágenes, presumiblemente el objetivo del ajuste según el nombre del repositorio.
- Comprensión de imágenes y respuesta a preguntas visuales, en la medida en que lo soporte el modelo base.
- Soporte de tool calling y function calling: no documentado para este adaptador; el modelo base Qwen3-VL lo soporta según su familia, pero no se confirma aquí.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no documentadas.
- Modo thinking, visión o audio adicionales: no documentados.

## Casos de uso
- Digitalización de documentos escaneados: el adaptador puede aplicarse sobre Qwen3-VL-2B-Instruct para extraer texto de facturas, recibos o formularios, aprovechando su especialización declarada en OCR y su reducido tamaño para despliegue en servidores modestos.
- Extracción de texto en aplicaciones móviles o edge: con 2.000 millones de parámetros en el modelo base, es viable cuantizarlo y ejecutarlo en dispositivos con recursos limitados para tareas de lectura de texto en imágenes.
- Procesamiento por lotes de archivos PDF convertidos a imagen: al ser un modelo pequeño, permite alto throughput en pipelines de digitalización masiva, siempre que se valide su calidad con benchmarks propios.
- Preprocesado para sistemas RAG: extracción de texto de capturas o documentos visuales antes de indexarlos en una base vectorial, usando el adaptador como componente de OCR dentro del pipeline.
- Prototipado rápido de asistentes de accesibilidad: lectura en voz alta de texto contenido en imágenes para usuarios con discapacidad visual, con la ventaja de un modelo ligero que puede ejecutarse localmente.
- Investigación en ajuste fino multimodal: el adaptador sirve como ejemplo reproducible de SFT con LoRA y Unsloth sobre Qwen3-VL-2B, útil para estudiar técnicas de entrenamiento eficiente en modelos visión-lenguaje pequeños.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el modelo base de 2.000 millones de parámetros requiere aproximadamente 4-5 GB en fp16 y en torno a 2-3 GB en cuantización de 4 bits, más el overhead del codificador visual y del adaptador LoRA (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: NVIDIA RTX 3060/4060 con 8 GB o superiores para fp16; A100 o H100 no son necesarias para este tamaño, aunque pueden usarse para servir múltiples instancias.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4090, así como en GPUs integradas con suficiente memoria unificada.
- Opciones de despliegue: transformers + PEFT para cargar el adaptador; vLLM, llama.cpp u Ollama para el modelo base fusionado, si se convierte a GGUF (no documentado por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Wingery/qwen3-vl-2b-ocr-v113-promptv3-ep3 (este) | 2B (base) + LoRA | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen3-VL-2B-Instruct (modelo base) | 2B | no disponible en esta ficha | según licencia Qwen (no verificada aquí) | Hugging Face, ampliamente disponible |
| Alternativas OCR multimodales de tamaño similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias
- La model card está prácticamente vacía: no se documentan datos de entrenamiento, evaluación, sesgos ni uso previsto, lo que impide validar su calidad.
- Riesgo elevado de alucinación y de errores de OCR no cuantificados, al no existir benchmarks publicados.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; además, la licencia del adaptador puede estar condicionada por la del modelo base Qwen3-VL.
- Idiomas soportados no documentados; el rendimiento en castellano es desconocido.
- Longitud de contexto no documentada, lo que limita la planificación de pipelines con documentos largos.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso o validación por la comunidad.
- Al ser un adaptador LoRA, requiere cargar el modelo base y aplicar PEFT, lo que añade complejidad de despliegue frente a un modelo fusionado.
- No se especifica si el adaptador está entrenado solo para OCR o si conserva las capacidades generales del modelo base; posibles olvidos catastróficos no evaluados.

## Enlaces
- Hugging Face: https://huggingface.co/Wingery/qwen3-vl-2b-ocr-v113-promptv3-ep3
- Modelo base: https://huggingface.co/unsloth/Qwen3-VL-2B-Instruct
- Paper de referencia citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental: https://mlco2.github.io/impact#compute
