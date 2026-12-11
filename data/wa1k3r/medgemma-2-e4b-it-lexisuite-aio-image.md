# Wa1k3r/medgemma-2-E4B-it-LexiSuite-AIO-Image

## Resumen

MedGemma 2 E4B con LexiSuite es una imagen de arranque completa (USB o disco) que empaqueta el modelo médico multimodal MedGemma 2 E4B de Google junto con un sistema operativo de propósito específico, un motor de inferencia propio escrito en Rust (LexiEngine), un panel de control (LexiPanel) y modelos auxiliares de voz. El modelo base, google/medgemma-2-E4B-it, es un modelo de imagen-texto a texto orientado a aplicaciones de salud, derivado de la familia Gemma 4, con cuantización Q4_K_M para su despliegue en GPUs de consumo.

La relevancia de esta publicación no reside en el modelo en sí, sino en el empaquetado: permite arrancar una máquina desde un USB de 16 GB o más y disponer de un asistente médico multimodal local, sin instalación ni conexión a servicios en la nube, sobre GPUs AMD RDNA3 (probado en una Radeon RX 7900 XTX de 24 GB) mediante Vulkan. Incluye el codificador de imagen en bf16, el modelo de texto cuantizado a Q4_K_M y los modelos de voz Kokoro (texto a voz) y Moonshine (reconocimiento de voz en streaming).

El repositorio tiene un tamaño de 19 GB, 9 descargas y 1 like en el momento de la consulta, y se distribuye bajo la licencia Health AI Developer Foundations de Google, que restringe el uso clínico directo. La información técnica disponible sobre el modelo base es limitada en esta ficha, por lo que varios parámetros se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto a texto), familia Gemma 4; detalles no disponibles |
| Parametros totales | No disponible (la denominación E4B sugiere aproximadamente 4 mil millones efectivos, sin confirmar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (modelo de texto); bf16 (codificador de visión) |
| Idiomas soportados | Inglés (en) |
| Licencia | Health AI Developer Foundations (Google); uso no clínico |
| Formato de pesos | GGUF (texto: 5.538.381.888 bytes; visión: 338.740.128 bytes) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base google/medgemma-2-E4B-it en la documentación proporcionada. La model card del empaquetado indica que se trata de un modelo de la familia Gemma 4 con capacidad de entrada de imagen y texto, y que el codificador visual se ejecuta en la GPU mediante un fichero mmproj separado en formato GGUF (bf16). El modelo de texto se distribuye cuantizado a Q4_K_M, lo que reduce el peso a aproximadamente 5,5 GB.

El componente diferencial del repositorio es LexiSuite: un motor de inferencia (LexiEngine), un panel de control (LexiPanel), un sistema operativo de arranque (LexiOS), un kernel adaptado (LexiKernel) y un agente (LexiAgent), todo escrito en Rust y orientado a GPUs AMD con backend Vulkan. La imagen incorpora además los modelos Kokoro y Moonshine para síntesis y reconocimiento de voz. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en el dominio médico, orientado a desarrolladores de aplicaciones de salud.
- Comprensión de imágenes: acepta PNG o JPEG en el chat o como data URL `image_url` en `/v1/chat/completions`; el codificador visual se activa con `LEXI_GEMMA4_VISION=1` y `--mmproj`.
- Interfaz compatible con la API de chat de OpenAI (`/v1/chat/completions`) a través de LexiPanel.
- Síntesis de voz (Kokoro) y reconocimiento de voz en streaming (Moonshine) integrados en la imagen.
- Ejecución local completa sin dependencia de servicios en la nube.
- Soporte de Secure Boot mediante certificado de desarrollo incluido.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Asistente clínico de apoyo para desarrolladores: el modelo puede procesar imágenes médicas junto con texto para generar descripciones o resúmenes orientativos, siempre con validación humana posterior y sin uso diagnóstico directo.
- Demostraciones y prototipado en ferretería aislada: arrancar desde USB en una máquina con GPU AMD RDNA3 permite disponer de un entorno reproducible para evaluar el modelo sin instalar software ni configurar dependencias.
- Formación y docencia en informática médica: el empaquetado all-in-one facilita desplegar un entorno de práctica con modelo multimodal, voz y panel web en aulas o laboratorios con hardware de consumo.
- Investigación sobre inferencia local en GPUs de consumo: LexiEngine con backend Vulkan sobre una RX 7900 XTX sirve como banco de pruebas para medir latencia y throughput de modelos médicos cuantizados.
- Asistentes por voz en entornos sin conectividad: la combinación de Moonshine (ASR) y Kokoro (TTS) con el modelo permite construir interfaces habladas locales para triaje o consulta de información.
- Evaluación comparativa de cuantizaciones: el fichero Q4_K_M incluido permite estudiar el impacto de la cuantización en tareas de imagen-texto médico frente a pesos en mayor precisión.
- Integración en pipelines de desarrollo: la API compatible con OpenAI permite conectar el modelo a herramientas existentes que ya consumen ese formato, apuntando al endpoint local de LexiPanel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo de texto Q4_K_M ocupa unos 5,5 GB y el codificador visual bf16 unos 0,34 GB; se recomienda al menos 8-12 GB de VRAM para margen de contexto y overhead del motor.
- GPU probada: AMD Radeon RX 7900 XTX (24 GB, RDNA3) con backend Vulkan.
- GPUs compatibles declaradas: familia Radeon RDNA3 con Vulkan; no se documenta soporte para NVIDIA ni para GPUs de consumo de gama baja.
- Cabe en GPU de consumo: sí, al menos en la RX 7900 XTX probada; no se especifican otros modelos verificados.
- Almacenamiento: USB de 16 GB o superior para la imagen completa (11,7 GB tras descomprimir).
- Opciones de despliegue: arranque directo desde USB (LexiOS), instalación en disco Linux existente mediante el instalador del stick, y panel web con API compatible con OpenAI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MedGemma 2 E4B (este empaquetado) | No disponible (E4B) | No disponible | Health AI Developer Foundations | GGUF Q4_K_M + bf16 mmproj | Enfoque médico multimodal, ejecución local en RDNA3 |
| google/medgemma-2-E4B-it (base) | No disponible (E4B) | No disponible | Health AI Developer Foundations | Safetensors (presumible) | Modelo original sin cuantizar ni empaquetar |
| Alternativas médicas multimodales | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos verificados en la información proporcionada |

## Limitaciones y advertencias

- No apto para uso clínico: la model card indica explícitamente que no es un diagnóstico, consejo de tratamiento ni sustituto de un profesional sanitario, y que debe validarse para cualquier aplicación.
- Licencia restrictiva: Health AI Developer Foundations de Google impone condiciones de uso; revisar los términos antes de cualquier despliegue comercial.
- Solo inglés: no se declara soporte de otros idiomas, lo que limita su uso en castellano.
- Riesgo de alucinación: inherente a los modelos generativos; en dominio médico el impacto potencial es alto y exige supervisión humana.
- Estado de desarrollo: la imagen se marca como "development" y solo ha superado las nueve comprobaciones de arranque en máquina virtual; ninguna máquina física ha arrancado esta versión según la model card.
- Seguridad: requiere inscribir un certificado de desarrollo en la base de datos de Secure Boot o desactivar Secure Boot; el panel sirve HTTPS con certificado autofirmado en la entrada Linux y texto claro en la entrada LexiKernel.
- Visión desactivada por defecto: hay que arrancar el motor con variables de entorno y ruta mmproj específicas.
- Ecosistema limitado: soporte documentado únicamente para GPUs AMD RDNA3 con Vulkan; sin datos de rendimiento publicados.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Wa1k3r/medgemma-2-E4B-it-LexiSuite-AIO-Image
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Repositorio LexiSuite sin modelo: https://huggingface.co/Wa1k3r/LexiSuite
- Notas de versión (wiki): https://github.com/W61k3r/LexiSuite-Releases/wiki/Release-Notes
- Términos de licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
