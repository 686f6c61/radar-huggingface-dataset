# TrojEnv/trojenv-nemotron-3-nano-4b-defender-grpo-r1

## Resumen

TrojEnv/trojenv-nemotron-3-nano-4b-defender-grpo-r1 es un ajuste fino del modelo NVIDIA-Nemotron-3-Nano-4B-BF16 desarrollado por el usuario TrojEnv. Se trata de un modelo especializado en el rol de "defender" (defensor) dentro del marco de la White Circle Halo Competition, una competición de la comunidad centrada en entornos de seguridad adversaria (trojenv). El entrenamiento combina SFT completo (Full SFT) con una etapa de Offline GRPO R1, técnicas habituales de alineamiento por refuerzo.

El modelo hereda la arquitectura Nemotron-H del modelo base de NVIDIA, un transformer híbrido con aproximadamente 3.970 millones de parámetros, lo que lo sitúa en la categoría de modelos pequeños (4B) optimizados para despliegue eficiente. Su propósito no es la generación de texto generalista, sino responder de forma robusta ante escenarios de manipulación o inyección de comportamiento malicioso, actuando como contraparte defensiva en un entorno de evaluación competitivo.

La relevancia de esta ficha es acotada: se trata de un checkpoint experimental de competición con cero descargas y sin documentación técnica detallada en la model card. No obstante, resulta de interés para investigadores que trabajen en robustez adversarial y en dinámicas de ataque-defensa sobre modelos de lenguaje de tamaño reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (transformer híbrido, etiqueta `nemotron_h` en el Hub) |
| Parametros totales | 3.973.556.832 (~3,97 B) |
| Parametros activos | no disponible (no se indica configuración MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente BF16 por el modelo base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (con código personalizado, `custom_code`) |

## Arquitectura y entrenamiento

El modelo parte de nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16, un transformer de la familia Nemotron-H con cerca de 4.000 millones de parámetros. La etiqueta `nemotron_h` y la presencia de `custom_code` indican que la implementación requiere código específico del autor para cargarse correctamente, algo habitual en arquitecturas híbridas que combinan atención con componentes de estado recurrente. No se dispone de detalles sobre número de capas, dimensión oculta ni configuración de atención en la información proporcionada.

El entrenamiento se realizó con la herramienta Halo para la pista `ft-nemotron` de la White Circle Halo Competition. El rol asignado es `defender` y el proceso combina Full SFT (ajuste supervisado sobre todos los parámetros) seguido de Offline GRPO R1, una variante de optimización por política proximal con recompensas grupales aplicada en modo offline. El dataset de entrenamiento es hyungjoochae/trojenv-halo-datasets, verificado con "0-overlap" respecto al conjunto de evaluación hyungjoochae/trojenv-halo-eval, lo que sugiere una separación estricta entre datos de entrenamiento y de test para evitar contaminación. No se especifican el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base Nemotron-3-Nano-4B.
- Comportamiento defensivo especializado: el ajuste está orientado a resistir o neutralizar entradas adversariales en el contexto de la competición trojenv.
- Razonamiento multi-paso: la etapa Offline GRPO R1 sugiere entrenamiento con cadenas de razonamiento (estilo R1) y etiquetas think, aunque la model card no lo detalla explícitamente.
- Capacidades multilingües: no disponibles en la información proporcionada; dependen del modelo base.
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades especiales (visión, audio, thinking mode): no disponibles.

## Casos de uso

- Investigación en robustez adversarial: el modelo sirve como defensor de referencia en experimentos de ataque-defensa sobre LLMs, permitiendo medir la tasa de éxito de ataques de inyección de comportamiento frente a un modelo entrenado específicamente para resistirlos.
- Evaluación comparativa en competiciones de seguridad: útil para reproducir la pista `ft-nemotron` de la White Circle Halo Competition y comparar resultados con otros participantes usando el suite hyungjoochae/trojenv-halo-eval.
- Estudio de alineamiento con GRPO offline: investigadores interesados en técnicas de RLHF/GRPO pueden analizar cómo la etapa Offline GRPO R1 modifica el comportamiento del modelo base frente al SFT puro.
- Filtrado o moderación de contenido en pipelines internos: un modelo de 4B con sesgo defensivo puede emplearse como clasificador secundario o guardián en entornos controlados, siempre con validación adicional.
- Base para nuevos ajustes en entornos adversarios: al ser un checkpoint pequeño y abierto en formato safetensors, puede servir de punto de partida para experimentos de trojenv con recursos limitados.
- Docencia y demostraciones de seguridad en IA: adecuado para talleres prácticos sobre ataques de troya en modelos de lenguaje, dado su tamaño manejable y su propósito didáctico-competitivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 8 GB solo para pesos (3,97 B × 2 bytes), más overhead de activaciones y KV cache. En cuantización de 8 bits, ~4 GB; en 4 bits, ~2-2,5 GB (estimaciones teóricas, no verificadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en BF16 con contexto largo; RTX 4090 (24 GB) y RTX A6000 (48 GB) sobradas para el modelo en BF16.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en BF16; en RTX 3060 12 GB o RTX 4060 Ti 16 GB probablemente en cuantización de 8 o 4 bits.
- Opciones de despliegue: al requerir `custom_code` (arquitectura `nemotron_h`), es probable que necesite `trust_remote_code=True` en Transformers y que vLLM/TGI requieran soporte específico para Nemotron-H; llama.cpp y Ollama dependen de la disponibilidad de una implementación GGUF de dicha arquitectura, no confirmada en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| TrojEnv/trojenv-nemotron-3-nano-4b-defender-grpo-r1 | ~3,97 B | no disponible | no disponible | Hugging Face (0 descargas) | Checkpoint de competición, requiere custom_code |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | ~4 B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (modelo base) | Modelo generalista de NVIDIA |
| Qwen2.5-3B / Llama-3.2-3B | ~3 B | 32k / 128k (según variante) | Apache 2.0 / Llama Community | Amplia | Alternativas generalistas de tamaño comparable |

La comparación con modelos generalistas no es directa: este checkpoint está especializado en defensa adversarial y no está pensado para tareas de propósito general. Los datos de los modelos alternativos se incluyen solo como referencia de categoría; no se dispone de comparativas de rendimiento entre ellos y este modelo.

## Limitaciones y advertencias

- Modelo experimental de competición: sin descargas, sin likes y sin documentación técnica sobre hiperparámetros, datos o métricas. No debe usarse en producción sin una evaluación propia exhaustiva.
- Licencia no especificada: la ausencia de licencia impide determinar si el uso comercial está permitido; hay que consultar con el autor y con la licencia del modelo base de NVIDIA.
- Riesgo de alucinación: inherente a los modelos de ~4 B; el ajuste defensivo no elimina este comportamiento en tareas generales.
- Sesgos: desconocidos, pero heredados del dataset de entrenamiento trojenv y del modelo base; no se documenta ningún proceso de mitigación.
- Idiomas: no declarados; probablemente limitado al inglés o a los idiomas presentes en el dataset de la competición.
- Dependencia de código personalizado: la carga requiere `custom_code`, lo que añade riesgo de seguridad y dificulta el despliegue en infraestructuras estándar.
- Contexto: no documentado, lo que impide planificar su uso en aplicaciones con ventanas largas.
- Sobreajuste al entorno de competición: su comportamiento defensivo puede no generalizar fuera de los escenarios de trojenv.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TrojEnv/trojenv-nemotron-3-nano-4b-defender-grpo-r1
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-datasets
- Suite de evaluación: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-eval
