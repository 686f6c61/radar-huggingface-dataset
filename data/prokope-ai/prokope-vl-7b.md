# ProKope-AI/ProKope-VL-7B

## Resumen

ProKope-VL-7B es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por ProKope-AI, construido sobre la arquitectura Qwen2.5-VL y publicado bajo licencia Apache 2.0. Con 8.292.166.656 parámetros totales (aproximadamente 8,3 mil millones), el modelo está orientado a tareas de visión-lenguaje con un enfoque explícito en agentes de interfaz gráfica (GUI agents), tal como indican sus etiquetas y los benchmarks que reporta (MMMU-Pro y ScreenSpot-Pro).

El modelo se distribuye en formato safetensors para su uso con la librería transformers y es compatible con Text Generation Inference y endpoints compatibles, lo que facilita su despliegue en infraestructuras de inferencia estándar. Su naturaleza gated implica que el acceso requiere aceptar condiciones en Hugging Face antes de la descarga.

Resulta relevante por su especialización en la comprensión de pantallas e interfaces, un nicho donde los modelos generalistas suelen rendir peor, y por ofrecer esa capacidad bajo una licencia permisiva que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5-VL (transformer multimodal vision-language) |
| Parametros totales | 8.292.166.656 (aprox. 8,3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen2.5-VL, un transformer multimodal que combina un codificador visual con un decodificador de lenguaje para procesar entradas de imagen y texto y generar texto. Esta familia arquitectónica incorpora mecanismos de atención sobre representaciones visuales de resolución variable, lo que resulta adecuado para tareas de comprensión de documentos e interfaces.

No se dispone en la informacion proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales más allá de las propias de la arquitectura base Qwen2.5-VL.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text) con razonamiento sobre contenido visual.
- Comprensión de interfaces gráficas y elementos de pantalla, orientada a tareas de GUI agent.
- Evaluación en benchmarks específicos de razonamiento multimodal (MMMU-Pro) y localización de elementos en pantalla (ScreenSpot-Pro).
- Conversación multi-turno en inglés.
- Uso con transformers y despliegue mediante Text Generation Inference y endpoints compatibles.
- Capacidades de tool calling y agentes: no disponibles de forma explícita en la informacion proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos.

## Casos de uso

- Automatización de pruebas de interfaz: el modelo puede interpretar capturas de pantalla y localizar elementos (botones, campos, menús) para guiar scripts de test end-to-end, aprovechando su entrenamiento orientado a ScreenSpot-Pro.
- Agentes de navegación web: integrado en un bucle de agente, puede analizar el estado visual de una página y decidir la siguiente acción sobre la interfaz.
- Asistencia en soporte técnico con capturas: el usuario envía una imagen de su pantalla y el modelo describe el problema o indica qué elemento debe pulsar.
- Extracción de información de documentos escaneados: al ser multimodal, puede transcribir y razonar sobre formularios, facturas o capturas de aplicaciones.
- Automatización de tareas de escritorio (RPA): combinado con herramientas de control de ratón y teclado, permite construir flujos que interpretan la pantalla y actúan en consecuencia.
- Moderación y análisis de contenido visual con texto asociado: clasificación y descripción de imágenes acompañadas de instrucciones en inglés en pipelines de revisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las etiquetas del repositorio mencionan eval-results, mmmu-pro y screenspot-pro, pero no se proporcionan cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): aproximadamente 16,6 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 9-10 GB; en 4 bits: en torno a 5-6 GB (estimaciones a partir del número de parámetros, no confirmadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción; RTX 4090 (24 GB) para inferencia en BF16 ajustada.
- Cabe en GPU de consumo: sí, en RTX 4090 en BF16 y en tarjetas de 12-16 GB con cuantización.
- Opciones de despliegue: transformers, Text Generation Inference (TGI), endpoints compatibles; llama.cpp, Ollama o vLLM no están confirmados en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProKope-VL-7B | 8,3B | no disponible | GUI agent / vision-language | Apache 2.0 | gated en Hugging Face |
| Qwen2.5-VL-7B | aprox. 8B | no disponible en la informacion proporcionada | Vision-language generalista | Apache 2.0 | publico en Hugging Face |
| Modelos GUI-agent especializados de 7B | no disponible | no disponible | GUI agent | variable | no disponible |

La comparativa con alternativas concretas no puede completarse con la informacion proporcionada; los datos de rendimiento comparativo no están disponibles.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- No se han publicado cifras de benchmarks en la informacion disponible, por lo que el rendimiento real debe validarse antes de usarlo en producción.
- Al ser un modelo multimodal, existe riesgo de alucinación en la descripción de imágenes y en la localización de elementos de interfaz.
- La longitud de contexto no está especificada, lo que impide planificar tareas con entradas largas.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que puede complicar la automatización de descargas en CI/CD.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar las condiciones de acceso del repositorio gated.
- Los sesgos conocidos no se detallan en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/ProKope-AI/ProKope-VL-7B
