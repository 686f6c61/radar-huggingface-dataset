# richmondsin/Qwen3.5-4B-RLVB-EM

## Resumen

Qwen3.5-4B-RLVB-EM es un modelo multimodal de tipo image-text-to-text obtenido al fusionar (merge) un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario richmondsin. No se trata de un entrenamiento desde cero ni de un modelo oficial de Alibaba/Qwen, sino de una variante derivada publicada en Hugging Face con 4.659.865.088 parámetros totales (aproximadamente 4,66 mil millones) y un repositorio de 9,3 GB en formato safetensors.

El modelo hereda la arquitectura del Qwen3.5-4B original, un transformer multimodal capaz de procesar entradas de imagen y texto y generar respuestas conversacionales. La modificación introducida por el autor consiste en la fusión de un adaptador LoRA con rango 16, alpha 32 y 200 módulos LoRA, aplicando la regla de merge W <- W + (lora_alpha / r) * B @ A con escala 2, calculada en fp32 y almacenada en bf16. El resultado es un checkpoint completo listo para cargar con transformers sin necesidad de aplicar el adaptador por separado.

La relevancia de esta ficha es acotada: se trata de un modelo de nicho con 97 descargas y 2 likes en el momento de la consulta, sin model card extensa, sin benchmarks publicados y sin información sobre licencia o idiomas. Resulta útil para quienes quieran reproducir o inspeccionar el efecto de un ajuste LoRA concreto sobre Qwen3.5-4B, pero no debe confundirse con un modelo oficial ni asumirse validado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) heredada de Qwen3.5-4B; no se detalla en la model card |
| Parametros totales | 4.659.865.088 (aproximadamente 4,66 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen3.5-4B, un modelo multimodal de la familia Qwen3.5 que acepta entradas de imagen y texto (pipeline image-text-to-text) y genera texto conversacional. La model card de esta variante no describe la arquitectura interna (número de capas, dimensión oculta, mecanismo de atención, tokenizador visual, etc.), por lo que esos detalles deben consultarse en la model card del modelo base. El checkpoint publicado contiene 4.659.865.088 parámetros, coherente con un modelo denso de aproximadamente 4,7 mil millones de parámetros.

El único entrenamiento documentado es el ajuste LoRA fusionado: rango 16, alpha 32, 200 módulos LoRA, con escala efectiva de 2 (lora_alpha / r = 32 / 16). La fusión se realizó en fp32 y el resultado se almacenó en bf16, aplicando la regla estándar W <- W + (lora_alpha / r) * B @ A sobre cada módulo. El autor proporciona el sha256 del adaptador original (f6ffede7954dc331641fdbdba9f8acba9601569dd2dfb1b230a9b8c7c2997e5d), lo que permite verificar la procedencia del ajuste. No se especifican el dataset de entrenamiento del LoRA, el número de tokens, la composición de datos ni si hubo RLHF, DPO o cualquier otra etapa de alineación adicional. Tampoco se documentan innovaciones técnicas propias más allá del merge del adaptador.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3.5-4B.
- Procesamiento de imágenes y texto combinados (pipeline image-text-to-text), lo que permite tareas de descripción de imágenes, respuesta a preguntas visuales y diálogo sobre contenido gráfico.
- Razonamiento y generación de código y matemáticas en la medida en que lo soporte el modelo base; no hay evaluación específica publicada para esta variante.
- Soporte de tool calling / function calling: no confirmado en la información disponible para esta variante; debe verificarse contra el modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado en esta variante.
- Capacidades multilingües: no disponibles; la model card no enumera idiomas.
- Capacidades especiales (modo thinking, audio, etc.): no documentadas en esta variante.

## Casos de uso

- Evaluación de ajustes LoRA sobre modelos multimodales: este checkpoint permite comparar directamente el comportamiento de Qwen3.5-4B con y sin el adaptador fusionado, usando el sha256 del adaptador como referencia de trazabilidad en experimentos de ablación.
- Prototipado de asistentes visuales: al aceptar imagen y texto, puede emplearse para construir demos de descripción de imágenes o respuesta a preguntas visuales en entornos de investigación con recursos limitados, dado su tamaño de 4,66 mil millones de parámetros.
- Reproducción de pipelines de merge: el autor documenta la regla exacta de fusión (escala 2, fp32 a bf16), lo que lo convierte en un caso práctico para validar herramientas de mergeo de LoRA en flujos propios.
- Fine-tuning posterior como punto de partida: el checkpoint fusionado puede servir como base para nuevos ajustes con PEFT, evitando tener que aplicar el adaptador manualmente en cada experimento.
- Investigación sobre procedencia y verificación de modelos: la presencia de hash del adaptador y de reglas de merge explícitas permite estudiar técnicas de auditoría de checkpoints derivados en Hugging Face.
- Despliegue experimental en inference endpoints: la etiqueta endpoints_compatible sugiere compatibilidad con los endpoints de Hugging Face, útil para pruebas de integración a pequeña escala antes de comprometerse con un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4,66 mil millones de parámetros en bf16, el peso ocupa aproximadamente 9,3 GB, por lo que se necesitan al menos 10-12 GB de VRAM para inferencia en bf16 sin cuantizar, más el overhead de activaciones y del procesador visual.
- En cuantización de 8 bits, la huella se reduce a unos 5 GB; en 4 bits, a unos 2,5-3 GB, aunque no se han publicado cuantizaciones oficiales para esta variante.
- GPU recomendadas: A100 (40/80 GB) o H100 para despliegues cómodos en bf16 con lotes mayores; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para inferencia en bf16 con una sola petición; GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080) pueden funcionar con cuantización.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más en bf16, y en tarjetas de 8-12 GB con cuantización de 4-8 bits.
- Opciones de despliegue: transformers (librería declarada), y por compatibilidad con el ecosistema Qwen, potencialmente vLLM, TGI y llama.cpp/Ollama si se generan cuantizaciones GGUF, aunque no se documentan en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| richmondsin/Qwen3.5-4B-RLVB-EM | 4,66 mil millones | no disponible | image-text-to-text | no disponible | Hugging Face (97 descargas) |
| Qwen/Qwen3.5-4B (modelo base) | no disponible en la informacion | no disponible | image-text-to-text | no disponible en la informacion | Hugging Face (modelo oficial) |
| Otras variantes LoRA de Qwen3.5-4B | variable | no disponible | image-text-to-text | depende del autor | Hugging Face |

La comparación cuantitativa con alternativas no es posible con los datos disponibles: no se han publicado benchmarks de esta variante ni se dispone de métricas del modelo base en la información proporcionada. La diferencia principal frente al modelo base es la fusión del adaptador LoRA, que altera los pesos pero no el tamaño ni la arquitectura.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del checkpoint ni la del modelo base en la información disponible, lo que impide confirmar si el uso comercial está permitido. Es imprescindible verificar la licencia de Qwen/Qwen3.5-4B antes de cualquier despliegue productivo.
- Sin benchmarks: no hay evaluación publicada del efecto del LoRA sobre el rendimiento del modelo base, por lo que se desconoce si el ajuste mejora, degrada o deja intactas las capacidades originales.
- Dataset de entrenamiento desconocido: no se documenta qué datos se usaron para el adaptador, lo que impide evaluar sesgos introducidos, riesgo de sobreajuste o contaminación.
- Idiomas no declarados: no se puede asumir un soporte multilingüe concreto sin consultar el modelo base.
- Riesgo de alucinación: inherente a los modelos generativos de este tamaño; sin evaluación específica no puede cuantificarse.
- Modelo de nicho: 97 descargas y 2 likes indican poca validación por parte de la comunidad; no hay evidencia de uso en producción.
- Trazabilidad parcial: el autor proporciona el sha256 del adaptador y la regla de merge, lo que facilita la auditoría, pero no se incluyen los pesos del adaptador por separado en la información disponible.
- Contexto desconocido: se desconoce la longitud máxima de contexto efectiva de esta variante, lo que limita su uso en tareas de contexto largo sin verificación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richmondsin/Qwen3.5-4B-RLVB-EM
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
