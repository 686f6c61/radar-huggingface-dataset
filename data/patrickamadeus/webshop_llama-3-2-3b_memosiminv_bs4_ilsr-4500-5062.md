# patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.4500.5062

## Resumen

webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.4500.5062 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. Se trata de un artefacto de investigación derivado de un experimento de entrenamiento por refuerzo o imitación sobre el entorno WebShop, un benchmark de agentes que navegan una tienda online simulada para completar tareas de compra. El nombre codifica el brazo experimental: MemoSimInv, batch size 4, ILSR, paso 4.500 de una programación de 5.062 pasos.

El modelo no es un lanzamiento de producto ni una versión lista para producción: es un punto intermedio de un run de entrenamiento (run NR_RUN=srrwsmemoqinv, rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience). El autor publica únicamente los pesos, manteniendo el estado del optimizador en la máquina de entrenamiento, e incluye en la carpeta resume/ la configuración exacta, los hashes del dataset y el commit de git.

Por tanto, su relevancia es fundamentalmente reproducibilidad de investigación en agentes web y aprendizaje por refuerzo con feedback. La arquitectura subyacente es la de Llama 3.2 3B Instruct (transformer denso, 3.212.749.824 parámetros reales en safetensors) y hereda la licencia Llama 3.2. No hay model card descriptiva más allá del README mínimo ni datos de evaluación publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2 3B Instruct, decoder-only) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base, sin confirmar) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el base admite cuantizacion estandar) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atención por múltiples cabezas y normalización RMSNorm, sin mezcla de expertos. Sobre esa base, el checkpoint representa un ajuste fino orientado a tareas del entorno WebShop, presumiblemente mediante un esquema de aprendizaje por imitación o refuerzo (las siglas ILSR y el nombre del brazo MemoSimInv apuntan a una variante con memoria e inversión de simulación, aunque la model card no lo detalla).

El entrenamiento se ejecutó con batch size 4 y una programación de 5.062 pasos, de los cuales este checkpoint corresponde al paso 4.500. El run se identifica como NR_RUN=srrwsmemoqinv, rama repro/srreal del repositorio imagined-experience. No se especifican en la información disponible el número de tokens, la composición del dataset, ni si hubo RLHF o DPO; solo se indica que la carpeta resume/ contiene los hashes del dataset y el commit exacto, lo que permite reconstruir el pipeline.

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Llama 3.2 3B Instruct.
- Ejecución de tareas de agente en entornos web simulados (WebShop): navegación, búsqueda de productos y selección de acciones.
- Razonamiento multi-paso orientado a objetivos de compra dentro del entorno de entrenamiento.
- Seguimiento de instrucciones en formato chat (herencia del Instruct base).
- Soporte de tool calling y function calling: no confirmado en la información disponible para este checkpoint.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Reproducción de experimentos de agentes web: cargar el checkpoint en el pipeline de imagined-experience para replicar el run srreal y comparar el brazo MemoSimInv frente a otras variantes.
- Investigación en aprendizaje por refuerzo con feedback: usar el checkpoint como punto de partida (paso 4.500) para continuar el entrenamiento o analizar la curva de aprendizaje hasta el paso 5.062.
- Evaluación de agentes en WebShop: medir la tasa de éxito en tareas de compra simulada y contrastarla con el modelo base sin ajustar.
- Estudio de estabilidad de checkpoints intermedios: comparar el rendimiento del paso 4.500 con el checkpoint final para detectar degradación o sobreajuste.
- Ablación de hiperparámetros: el batch size 4 y la variante MemoSimInv permiten aislar el efecto de la memoria y la inversión de simulación en el comportamiento del agente.
- Docencia y formación: ejemplo práctico de fine-tuning de un modelo de 3B para tareas de agente, con configuración y hashes disponibles para auditar el proceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y KV cache (en torno a 8-10 GB en la práctica para contexto moderado).
- VRAM estimada en cuantización 8 bits: alrededor de 3,5-4 GB; en 4 bits, en torno a 2-2,5 GB.
- GPU recomendadas: A100 o H100 para entrenamiento y evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; en 4 bits también en GPUs de 8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (previa conversión a GGUF), así como transformers con accelerate.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.4500.5062 | 3.212.749.824 | no disponible | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | 128.000 tokens (según model card oficial) | llama3.2 | Hugging Face, ampliamente disponible |
| Qwen2.5-3B-Instruct | 3.090.000.000 aprox. | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3.800.000.000 aprox. | 128.000 tokens | MIT | Hugging Face |

La comparación de rendimiento con estas alternativas no está disponible: no hay benchmarks publicados para este checkpoint.

## Limitaciones y advertencias

- Checkpoint intermedio (paso 4.500 de 5.062): no es la versión final del run y puede presentar un rendimiento inferior al checkpoint completo.
- Sin model card descriptiva ni evaluación: no hay métricas de calidad, seguridad o sesgo publicadas.
- Especializado en WebShop: su comportamiento fuera del entorno de entrenamiento puede degradarse respecto al Llama 3.2 3B Instruct original.
- Riesgo de alucinación: inherente a los modelos de 3B y no mitigado de forma documentada en este ajuste.
- Idiomas soportados no documentados; se asume el multilingüismo parcial del base, sin garantías.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; revisar los términos de Meta antes de cualquier despliegue en producción.
- Sin estado del optimizador: no es posible reanudar el entrenamiento exactamente desde este checkpoint sin la configuración de resume/ y acceso a la máquina original.
- Uso previsto: investigación y reproducibilidad; no recomendado como modelo de producción sin validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.4500.5062
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Entorno WebShop (referencia del benchmark): no disponible en la información proporcionada.
