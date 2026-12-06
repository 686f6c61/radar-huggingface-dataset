# postrational/Qwen3.8-27B

## Resumen

Satyrn Qwen3.8-27B es un ajuste fino (fine-tune) del modelo `unsloth/Qwen3.8-27B`, desarrollado por el equipo de Satyrn y publicado bajo el identificador `postrational/Qwen3.8-27B`. Se trata de un modelo multimodal de tipo image-text-to-text, es decir, acepta entradas de imagen y texto y genera texto, construido sobre la arquitectura Qwen3.5 (etiqueta `qwen3_5` en el repositorio). Con 27.781.427.952 parámetros totales (aproximadamente 27,8 mil millones), se posiciona en la gama de modelos de tamaño medio-grande orientados a despliegues con requisitos de hardware significativos pero no extremos.

El modelo se ha entrenado mediante el pipeline de Satyrn Models sobre Unsloth, con la configuración `experiment/py3.15-qwen3.8-27b-agentic`, lo que sugiere un enfoque en capacidades agénticas (uso de herramientas, razonamiento multi-paso). Para esta release se desactivó la etapa de dataset de RL (`datasets.rl=null`), por lo que el ajuste se basa únicamente en las etapas supervisadas del pipeline. La licencia Apache 2.0 y el formato safetensors lo hacen directamente utilizable en producción con Transformers.

Es relevante ahora porque combina un modelo base reciente de la familia Qwen con un ajuste orientado a agentes, publicado con trazabilidad completa del entrenamiento (run de MLflow, configuración Hydra, commit de Git). El repositorio ocupa 55,6 GB, coherente con pesos en precisión completa o bf16 para 27,8B parámetros. El idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5 (etiqueta `qwen3_5`) |
| Parametros totales | 27.781.427.952 (aproximadamente 27,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5, un transformer multimodal que procesa entradas de imagen y texto (pipeline `image-text-to-text`) y genera texto. El repositorio declara la etiqueta `qwen3_5` y el modelo base `unsloth/Qwen3.8-27B`, del que hereda la arquitectura y los pesos preentrenados. No se detalla en la información disponible el número de capas, dimensión oculta, mecanismo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa.

El entrenamiento se realizó con el pipeline de Satyrn Models sobre Unsloth, usando la configuración `experiment/py3.15-qwen3.8-27b-agentic` y la rama `main` en el commit `f4e8f25fbc77754aa54be5d6e06ffaea0076d152`. Se aplicaron los overrides `pre_model_eval=true` y `push_to_hub=true`. La etapa de RL fue desactivada explícitamente (`datasets.rl=null`), de modo que el ajuste se limita a las etapas supervisadas del pipeline. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en esta release. El nombre de la configuración (`agentic`) y la fecha de creación (2026-11-30) indican un ajuste orientado a tareas de agente.

## Capacidades

- Generación de texto conversacional con plantilla de chat (`apply_chat_template`), tal como muestra el ejemplo de uso de la model card.
- Procesamiento de entradas image-text-to-text: el pipeline declarado es `image-text-to-text`, lo que implica capacidad de recibir imágenes junto con texto.
- Generación de código: el ejemplo oficial pide una función Python que fusione dos listas ordenadas, lo que sugiere soporte para tareas de programación.
- Orientación agéntica: la configuración de entrenamiento se denomina `agentic`, lo que apunta a capacidades de razonamiento multi-paso y uso de herramientas, aunque no se detalla el soporte explícito de tool calling o function calling en la información disponible.
- Capacidades multilingües: limitadas al inglés según el campo `language` del repositorio.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistencia en programación: el modelo puede generar funciones y fragmentos de código Python a partir de instrucciones en lenguaje natural, como demuestra el ejemplo oficial de fusión de listas ordenadas; es adecuado para integrarse en asistentes de IDE o pipelines de revisión de código.
- Automatización de tareas agénticas: al haber sido ajustado con una configuración orientada a agentes, puede emplearse en flujos de razonamiento multi-paso donde el modelo descompone una tarea y ejecuta subtareas secuenciales.
- Procesamiento de documentos con imágenes: gracias a su pipeline image-text-to-text, puede extraer y razonar sobre información contenida en capturas, diagramas o documentos escaneados combinados con instrucciones textuales.
- Generación de respuestas conversacionales: con la plantilla de chat y `max_new_tokens` configurable (el ejemplo usa 4096), sirve para construir asistentes conversacionales de dominio general en inglés.
- Prototipado de investigación: al publicarse con trazabilidad completa (MLflow, Hydra, commit), es útil como punto de partida reproducible para experimentos de ajuste fino sobre la familia Qwen3.5.
- Evaluación comparativa de fine-tunes: al derivar de `unsloth/Qwen3.8-27B`, permite comparar el efecto del ajuste de Satyrn frente al modelo base en tareas de código y agentes.
- Despliegue con Transformers y TGI: las etiquetas `text-generation-inference` y `transformers` indican compatibilidad con esos runners para servir el modelo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27,8B parámetros, en bf16 se requieren aproximadamente 55,6 GB solo para los pesos (coincide con el tamaño del repositorio), más overhead de activaciones y caché KV; en cuantización de 8 bits, alrededor de 28 GB; en 4 bits, alrededor de 14-16 GB (estimaciones, no confirmadas por el autor).
- GPU recomendadas: para bf16, GPUs con 80 GB como A100 o H100; para cuantizaciones de 8 bits, A100 40 GB o dos RTX 4090; para 4 bits, una RTX 4090 (24 GB) o RTX 3090 podrían ser suficientes para los pesos, con margen limitado para contexto largo.
- Cabe en GPU de consumo: probablemente en RTX 4090/3090 con cuantización de 4 bits, aunque no se han publicado cuantizaciones GGUF oficiales en la información disponible.
- Opciones de despliegue: Transformers (`AutoModelForCausalLM` con `device_map="auto"`), text-generation-inference (etiqueta `text-generation-inference`), y potencialmente llama.cpp/Ollama si se generan cuantizaciones GGUF (no confirmado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Satyrn Qwen3.8-27B (este) | 27,8B | no disponible | Apache 2.0 | Fine-tune agéntico multimodal de Qwen3.8-27B |
| unsloth/Qwen3.8-27B (base) | no disponible | no disponible | no disponible | Modelo base del que deriva este fine-tune |
| Alternativas de ~27B de la familia Qwen | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Idioma: el modelo declara únicamente inglés (`en`); su rendimiento en castellano u otros idiomas no está garantizado y probablemente sea inferior.
- Contexto: no se especifica la longitud máxima de contexto, por lo que debe validarse empíricamente antes de usarlo con documentos largos.
- Etapa de RL desactivada: al haberse desactivado `datasets.rl=null`, el modelo no ha pasado por la etapa de refuerzo del pipeline, lo que puede afectar a la calidad del razonamiento agéntico frente a la configuración completa.
- Riesgo de alucinación: como todo modelo generativo, puede producir información falsa o inventada, especialmente en tareas de código o datos factuales; requiere validación en producción.
- Sesgos: no se documentan sesgos conocidos en la información disponible; al derivar de un modelo base preentrenado con datos web, es previsible que herede sesgos de esos datos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `unsloth/Qwen3.8-27B` y de la familia Qwen subyacente.
- Multimodalidad: aunque el pipeline es image-text-to-text, no se detalla el procesador ni las capacidades exactas de visión; debe probarse antes de asumir un rendimiento concreto en imágenes.
- Madurez: el repositorio tiene 245 descargas y 0 likes en el momento de la consulta, lo que indica una adopción aún muy limitada y poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/postrational/Qwen3.8-27B
- Modelo base: https://huggingface.co/unsloth/Qwen3.8-27B
- Web de Satyrn: https://satyrn.ai/
- Repositorio de Satyrn Models: https://github.com/satyrn-ai/satyrn-models
- Configuración de entrenamiento: https://github.com/satyrn-ai/satyrn-models/blob/f4e8f25fbc77754aa54be5d6e06ffaea0076d152/trainer/unsloth/configs/experiment/py3.15-qwen3.8-27b-agentic.yaml
- Run de MLflow: https://mlflow.satyrn.ai/#/experiments/11/runs/c09305aa3974477e9bcb14d31e917c5c
- Equipo de Satyrn: https://satyrn-ai.github.io/team-compass/team/
- Unsloth: https://github.com/unslothai/unsloth
