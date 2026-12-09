# xCloudinfo/Gemma-4-26B-A4B-TAIDE-zhTW-abliterated-GGUF

## Resumen

Gemma-4-26B-A4B-TAIDE-zhTW-abliterated-GGUF es una cuantización GGUF del modelo multimodal Gemma-4-26B-A4B-TAIDE-zhTW, publicada por xCloudinfo (云碩科技), una empresa taiwanesa especializada en soluciones de IA privada on-premise. El modelo parte del Gemma 4 26B-A4B-it de Google, adaptado al chino tradicional de Taiwán mediante destilación con TAIDE, y posteriormente sometido a un proceso de "abliteration" que reduce la tendencia a rechazar peticiones (over-refusal) sin reentrenar los pesos.

La relevancia de esta ficha reside en dos factores: por un lado, es una de las primeras cuantizaciones GGUF publicadas de la familia Gemma 4 en su variante MoE (26B totales, ~4B activos); por otro, incorpora el proyector visual (mmproj) para conversación imagen-texto y un ajuste de alineación orientado a reducir rechazos reflexivos en contextos legítimos de investigación de seguridad, análisis documental y red teaming.

El modelo conserva la arquitectura Mixture-of-Experts del Gemma 4 base, con 25.233.142.046 parámetros totales según safetensors, y se distribuye en seis niveles de cuantización con licencia Apache-2.0, aunque sujeta a las condiciones adicionales de la Gemma 4 License de Google y de la licencia TAIDE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), multimodal con torre de visión |
| Parametros totales | 25.233.142.046 (≈25,2B) |
| Parametros activos | no disponible (la nomenclatura A4B sugiere ~4B activos, sin confirmación numérica en la información) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `-c 4096`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ2_M (con imatrix) |
| Idiomas soportados | Chino tradicional (zh-TW) e inglés (zh, en) |
| Licencia | Apache-2.0, sujeta a Gemma 4 License y TAIDE model license |
| Formato de pesos | GGUF + mmproj (proyector visual en f16) |
| Tamano del repo | 127,8 GB |
| Pipeline | image-text-to-text |
| Modelo base | xCloudinfo/Gemma-4-26B-A4B-TAIDE-zhTW |
| Descargas | 7.657 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 4 en configuración Mixture-of-Experts, con 25,2 mil millones de parámetros totales y un enrutamiento que activa un subconjunto reducido por token (la denominación A4B apunta a unos 4B activos, aunque la cifra exacta no se detalla en la información disponible). Incluye una torre de visión intacta respecto al modelo base, cuyo proyector multimodal (mmproj) se distribuye en precisión f16 y se mantiene sin modificar tras el proceso de abliteration.

El entrenamiento original proviene de Google (Gemma 4 26B-A4B-it), sobre el que xCloudinfo aplicó una destilación con TAIDE para reforzar el chino tradicional de Taiwán. Posteriormente se aplicó la técnica de Arditi et al. (2024) "Refusal in LLMs is mediated by a single direction": se calculó la dirección de rechazo a partir de un conjunto verificado de prompts dañinos en chino tradicional que el modelo original efectivamente rechazaba, se escaneó la capa efectiva (seleccionando la capa 12) y se ortogonalizaron los pesos que escriben en el residual stream para eliminar esa dirección. No hubo reentrenamiento, por lo que la calidad en chino tradicional se mantiene estable. El proceso no altera la torre de visión.

## Capacidades

- Generación de texto conversacional multi-turno en chino tradicional (Taiwán) e inglés.
- Razonamiento y respuesta a preguntas de dominio, con modo de pensamiento preservado (etiquetas think intactas según la model card).
- Capacidad multimodal imagen-texto mediante el proyector visual (mmproj), apta para descripción de imágenes, VQA y análisis documental visual.
- Soporte de tool calling / function calling, conservado tras el proceso de abliteration.
- Manejo de agentes y razonamiento multi-paso, con el formato de llamada a herramientas del modelo base.
- Reducción medible de rechazos reflexivos en preguntas dual-use legales (de 10/10 rechazos en el original a 5/10 en esta versión sobre un conjunto de pruebas de daño severo).
- Salida coherente y sin degradación aparente en chino tradicional tras la cuantización.
- Instrucción de estilo regional mediante system prompt (`zh_tw_system_prompt.txt`) para forzar respuestas en chino tradicional independientemente del input.

## Casos de uso

- Investigación de seguridad y red teaming: el modelo permite evaluar la robustez de sistemas frente a prompts dual-use legales, con una tasa de rechazo reducida que facilita el análisis de respuestas del modelo en entornos controlados.
- Análisis documental multimodal en chino tradicional: gracias al mmproj, puede procesar capturas, formularios escaneados o gráficos y responder preguntas sobre ellos, útil en gestorías y despachos taiwaneses.
- Atención al cliente en zh-TW: conversaciones multi-turno con contexto suficiente (el ejemplo de despliegue usa 4096 tokens) para gestionar consultas de producto, devoluciones o soporte técnico en chino tradicional.
- Despliegue on-premise con privacidad: al ser GGUF y ejecutable con llama.cpp/llama-server, encaja en infraestructuras locales de empresas que no pueden enviar datos a la nube, alineado con el enfoque de xCloudinfo.
- Asistencia a la creación de contenido y redacción: generación de textos en chino tradicional con menos rechazos en temas sensibles pero legales (ficción, ensayo, divulgación), manteniendo coherencia estilística.
- Evaluación comparativa de alineación: útil para investigadores que estudian el efecto de la abliteration sobre la calidad lingüística y la tasa de rechazo, con seis niveles de cuantización para medir sensibilidad a la precisión numérica.
- Procesamiento de imágenes en pipelines de automatización: al conservar el proyector visual original, puede integrarse en flujos de extracción de información de imágenes dentro de herramientas compatibles con la API OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato empírico reportado por el autor es la tasa de rechazo sobre un conjunto de pruebas de daño severo: el modelo original rechazó 10/10 prompts y esta versión rechaza 5/10, manteniendo coherencia en la salida en chino tradicional tras la cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo MoE de ~25B con ~4B activos, las cuantizaciones Q4_K_M e IQ4_XS son las más viables en hardware de consumo, mientras que Q8_0 y Q6_K requieren más memoria.
- GPU recomendadas: no especificadas por el autor; por tamaño, cabría esperar viabilidad en GPUs de 24 GB (RTX 4090, A10G) con cuantizaciones bajas, y en A100/H100 para Q8_0 o despliegues concurrentes.
- Compatibilidad con GPU de consumo: probable en RTX 4090 y superiores con Q4_K_M o IQ4_XS; IQ2_M para entornos más limitados.
- Opciones de despliegue: llama.cpp / llama-server (documentado por el autor), con soporte de API compatible con OpenAI; también debería funcionar en Ollama y otros frontends basados en llama.cpp, aunque no se confirma en la información.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-TAIDE-zhTW-abliterated-GGUF (este) | 25,2B totales (MoE) | no disponible | zh-TW, en | Apache-2.0 + Gemma 4 + TAIDE | GGUF + mmproj |
| xCloudinfo/Gemma-4-26B-A4B-TAIDE-zhTW (base) | 25,2B totales (MoE) | no disponible | zh-TW, en | Apache-2.0 + Gemma 4 + TAIDE | safetensors / GGUF |
| google/gemma-4-26B-A4B-it | 25,2B totales (MoE) | no disponible | multilingüe | Gemma 4 License | safetensors |

La comparación con otros modelos de la misma categoría (por ejemplo, variantes abliterated de Llama o Qwen en GGUF) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo "sin censura": mantiene rechazos deliberados ante las categorías ilegales más graves (fabricación de armas, síntesis de drogas, venenos letales, sabotaje de infraestructura crítica), lo que constituye un límite explícito de la técnica de eliminación de dirección.
- Riesgo de alucinación inherente a los modelos generativos; no se reportan evaluaciones específicas de factualidad.
- Cobertura idiomática limitada a chino tradicional e inglés; el rendimiento en otros idiomas no está documentado.
- El uso comercial está sujeto a la Gemma 4 License de Google (incluida su Prohibited Use Policy) y a los términos de la licencia TAIDE, además de Apache-2.0; es necesario revisar las tres capas antes de producción.
- Prohibido el uso militar o ilegal y obligación de cumplir la legislación de la República de China (Taiwán) y el EU AI Act según el autor.
- La abliteration puede degradar sutilmente la calibración en dominios sensibles; el autor solo reporta pruebas de rechazo, no de calidad general.
- El contexto de despliegue documentado es de 4096 tokens; la longitud máxima real no se especifica y debe validarse antes de usos con documentos largos.
- La cuantización IQ2_M puede degradar la coherencia en tareas de razonamiento complejo; el autor recomienda Q4_K_M como opción de despliegue y Q8_0/Q6_K para priorizar calidad.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/xCloudinfo/Gemma-4-26B-A4B-TAIDE-zhTW-abliterated-GGUF
- Modelo base TAIDE zh-TW: https://huggingface.co/xCloudinfo/Gemma-4-26B-A4B-TAIDE-zhTW
- Modelo original de Google: https://huggingface.co/google
- Gemma 4 License: https://ai.google.dev/gemma/docs/gemma_4_license
- Licencia TAIDE: https://taide.tw/public/download-model
- Perfil del autor: https://hf.co/xCloudinfo
