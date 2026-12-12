# WiTi4Bit/Unlimited-SVG-qnm

## Resumen

Unlimited-SVG-qnm es una versión cuantizada del modelo multimodal baidu/Unlimited-SVG, desarrollada por el usuario WiTi4Bit. El modelo original combina un codificador visual serial DeepEncoder (SAM-ViT-B seguido de CLIP-L y un proyector lineal de 2048 a 1280) con un modelo de lenguaje DeepSeek-V2 MoE, y está especializado en la conversión de imágenes a código SVG. Esta variante aplica un esquema de cuantización propio denominado QnM, que persigue hacer viable la inferencia en CPU sin dependencia de GPU.

La relevancia de esta ficha radica en su enfoque poco habitual: en lugar de optimizar para GPU mediante formatos estándar como GGUF o GPTQ, empaqueta los pesos en tensores U8 de Safetensors con bloques QnM y una política de precisión mixta. Las capas sensibles (torre de visión, proyector, normalizaciones, biases y tokens especiales) se mantienen en INT8, mientras que las matrices del modelo de lenguaje MoE se cuantizan a INT4 por defecto, con variantes de Q2M a Q12M.

El modelo cuenta con aproximadamente 2.097 millones de parámetros y un repositorio de 4,2 GB. Su licencia es Apache 2.0 y se distribuye bajo la librería transformers con pipeline image-text-to-text, aunque requiere un runtime específico para su deserialización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | deepseek_vl_v2 (UnlimitedSVGForCausalLM): DeepEncoder serial (SAM-ViT-B + CLIP-L + proyector lineal 2048->1280) + LM DeepSeek-V2 MoE |
| Parametros totales | 2.096.922.640 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QnM con precisión mixta: INT8 para visión, proyector, normas, biases y tokens especiales; INT4 por defecto para matrices MoE y embeddings (variantes Q2M-Q12M); bloques de 32 elementos (18 bytes/bloque) o de 8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Safetensors con tensores U8 y layout de bloques QnM ([scale f16 2 bytes][payload empaquetado]) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Unlimited-SVG original: un DeepEncoder serial compuesto por SAM-ViT-B seguido de CLIP-L, con un proyector lineal que mapea de 2048 a 1280 dimensiones, acoplado a un modelo de lenguaje DeepSeek-V2 con mezcla de expertos (MoE). Esta combinación está orientada a la extracción de características visuales de alta fidelidad para su posterior traducción a código SVG vectorial.

Sobre el entrenamiento no se dispone de información en la documentación proporcionada (número de tokens, composición del dataset, uso de RLHF/DPO). La innovación técnica destacable de esta variante es el esquema de cuantización QnM: separación automática de precisión por tensor, uso de rutas de conversión exactas Q64.64 (INT128) y Q128.128 (INT256), y redondeo determinista round-to-nearest-even y round-half-up sin ruido estocástico. Cada bloque QnM almacena una escala float16 calculada como max(|v_bloque|)/2^(bits-1) seguida del payload empaquetado.

## Capacidades

- Conversión de imagen a SVG: tarea principal del modelo, orientada a generar código vectorial a partir de entradas visuales.
- Procesamiento multimodal image-text-to-text mediante el pipeline declarado.
- Extracción de características visuales con doble torre (SAM-ViT-B y CLIP-L) y proyector lineal.
- Inferencia en CPU sin GPU, gracias al runtime QnM específico.
- Cuantización configurable de Q2M a Q12M para ajustar el equilibrio precisión/memoria.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, audio, etc.): no disponible.

## Casos de uso

- Vectorización de logotipos e iconos: el modelo recibe una imagen de un logotipo y genera código SVG editable, útil en flujos de diseño que necesitan assets vectoriales a partir de bocetos rasterizados.
- Digitalización de planos y diagramas técnicos: conversión de capturas o escaneos de esquemas a SVG para su posterior edición en herramientas CAD o de ilustración vectorial.
- Generación de ilustraciones vectoriales para web: creación de SVG ligeros y escalables a partir de referencias visuales, adecuados para su inclusión directa en HTML.
- Procesamiento en entornos sin GPU: al ejecutarse en CPU mediante el runtime QnM, encaja en servidores de bajo coste, portátiles o dispositivos edge donde no hay acelerador gráfico disponible.
- Automatización de pipelines de diseño: integración como paso de conversión imagen a vector dentro de flujos de producción gráfica que requieran SVG como formato intermedio.
- Prototipado y experimentación en investigación: estudio del comportamiento de esquemas de cuantización agresivos (INT4 con capas sensibles en INT8) sobre modelos multimodales MoE en hardware de consumo.
- Despliegue en entornos con restricciones de memoria: el formato empaquetado U8 con bloques de 32 elementos reduce la huella respecto a pesos en bfloat16, lo que facilita su uso en máquinas con RAM limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica de forma directa, ya que el modelo está diseñado para ejecutarse en CPU. El repositorio ocupa 4,2 GB en disco.
- GPU recomendadas: no disponible; el modelo no está pensado para GPU y requiere el runtime QnM para CPU.
- ¿Cabe en GPU de consumo? No es el objetivo del modelo; no se documenta soporte GPU.
- Opciones de despliegue: exclusivamente el runtime CPU oficial (https://github.com/WiTi4Bit/WiTi4Bit-Unlimited-SVG-qnm). No es compatible con AutoModelForCausalLM.from_pretrained() de Hugging Face sin el motor de dequantización QnM. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| WiTi4Bit/Unlimited-SVG-qnm | 2.097 M | no disponible | QnM (INT8/INT4 mixta) | apache-2.0 | Imagen a SVG en CPU |
| baidu/Unlimited-SVG (modelo base) | no disponible | no disponible | BF16 (original) | no disponible | Imagen a SVG |
| Alternativas de imagen a SVG | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables documentados en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Requiere un runtime propietario (QnM) para cargar los pesos; no funciona con las utilidades estándar de Hugging Face ni con frameworks de inferencia convencionales.
- El formato de pesos U8 con bloques QnM no es estándar y dificulta la portabilidad a otras herramientas del ecosistema.
- La cuantización INT4 por defecto en las matrices MoE puede degradar la calidad de generación de SVG frente al modelo original en BF16; no se documentan métricas de esta pérdida.
- No se dispone de información sobre sesgos, riesgo de alucinación o comportamiento en idiomas distintos del inglés.
- La model card está redactada en indonesio, lo que puede dificultar la verificación de detalles técnicos por parte de la comunidad hispanohablante.
- El repositorio tiene muy pocas descargas (29) y ningún like, lo que sugiere escasa validación por parte de la comunidad.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia del modelo base baidu/Unlimited-SVG antes de un uso comercial en producción.
- No se documentan límites de contexto, por lo que no puede garantizarse el manejo de imágenes de alta resolución o secuencias largas.

## Enlaces

- Hugging Face: https://huggingface.co/WiTi4Bit/Unlimited-SVG-qnm
- Runtime CPU oficial: https://github.com/WiTi4Bit/WiTi4Bit-Unlimited-SVG-qnm
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
