# patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.1500.5248

## Resumen

webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.1500.5248 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. El nombre codifica el experimento: un entrenamiento sobre el entorno WebShop (tarea de compra en tienda online simulada) con una variante metodológica denominada IWM (probablemente "imagined world model" o "internal world model", a partir del repositorio imagined-experience), tamaño de batch 4 y una ventana de memoria/contexto de 4.728 tokens. Se trata de un artefacto de investigación, no de un modelo de propósito general listo para producción.

El checkpoint corresponde al paso 1.500 de un schedule total de 5.248 pasos, por lo que los pesos publicados son intermedios y no el resultado final del entrenamiento. El repositorio contiene únicamente los pesos (no el estado del optimizador, que permanece en la máquina de entrenamiento) y una carpeta `resume/` con la configuración exacta, hashes del dataset y el commit de git. Esta información es relevante para reproducibilidad, pero no se documenta en la model card ninguna evaluación de rendimiento.

El modelo hereda la arquitectura y las capacidades base de Llama 3.2 3B Instruct (transformer decoder-only con 3.606.752.256 parámetros), pero su utilidad práctica está acotada al dominio de la tarea WebShop y al marco experimental del autor. No hay descargas ni likes, y la model card es mínima, por lo que muchos datos técnicos deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el nombre sugiere ventana de 4.728 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | no disponibles (heredados del modelo base, no documentados) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con normalización RMSNorm, activación SwiGLU, atención con RoPE y un vocabulario multilingüe de 128.256 tokens. El modelo base fue entrenado por Meta con datos públicos y ajustado con preferencias (RLHF/DPO) para seguir instrucciones; el checkpoint aquí descrito parte de esa versión Instruct.

El ajuste fino lo realizó patrickamadeus sobre el entorno WebShop, una tarea de agente que requiere navegar un catálogo de productos, seleccionar artículos y completar compras simuladas. El identificador del run (`srrwsabmemo`, rama `repro/srreal` del repositorio github.com/patrickamadeus/imagined-experience) y la etiqueta IWM apuntan a una metodología basada en "experiencia imaginada" o modelado de mundo interno, con batch de 4 y un schedule de 5.248 pasos del que se publica el paso 1.500. No se documentan en la model card el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO adicionales. Tampoco se describen innovaciones de decodificación o atención.

## Capacidades

- Generación de texto e instrucciones heredadas del modelo base Llama 3.2 3B Instruct.
- Razonamiento de agente orientado a la tarea WebShop: selección de productos y navegación en un entorno de compra simulado.
- Soporte de tool calling y function calling heredado del modelo base (no verificado tras el ajuste fino).
- Capacidades multilingües heredadas del modelo base, no evaluadas en este checkpoint.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Investigación en agentes de compra: usar el checkpoint como línea base para estudiar cómo un ajuste fino sobre WebShop modifica la política de selección de productos en entornos simulados.
- Reproducibilidad de experimentos: la carpeta `resume/` permite replicar el entrenamiento con la misma configuración, hashes de dataset y commit de git.
- Evaluación de metodologías de "experiencia imaginada": comparar este run (IWM) con otros brazos del mismo repositorio para medir el efecto del modelado de mundo interno en tareas de agente.
- Estudio de checkpoints intermedios: al ser el paso 1.500 de 5.248, permite analizar la evolución de la política durante el entrenamiento frente al checkpoint final.
- Prototipado de asistentes de compra en dominio restringido: con validación adicional, podría integrarse en un pipeline de simulación de decisiones de compra.
- Docencia y experimentación con Llama 3.2: sirve como ejemplo de fine-tuning de un modelo de 3B con licencia Llama 3.2 para tareas de agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV.
- Cuantización a 8 bits: alrededor de 3,6 GB; a 4 bits: alrededor de 1,8-2,2 GB (estimación teórica, no se publican pesos cuantizados).
- GPU recomendadas para FP16: NVIDIA A100, H100, L40S; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) con margen amplio.
- Cabe en GPU consumer de 8-12 GB si se cuantiza a 8 o 4 bits (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070).
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, aunque al no publicarse GGUF habría que convertir los safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (webshop_Llama-3.2-3B_IWM...) | 3,6B | no disponible (nombre sugiere 4.728) | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigación |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K | llama3.2 | Hugging Face, ampliamente usado | Modelo base, propósito general |
| Qwen2.5-3B-Instruct | 3,1B | 32K | Apache 2.0 | Hugging Face | Alternativa de propósito general con licencia permisiva |
| Gemma-2-2B-it | 2,6B | 8K | Gemma | Hugging Face | Alternativa de tamaño similar de Google |

La comparación de rendimiento con estos modelos no está disponible para este checkpoint, al no haberse publicado evaluaciones.

## Limitaciones y advertencias

- Checkpoint intermedio (paso 1.500 de 5.248): no representa el resultado final del entrenamiento y puede tener un rendimiento inferior al modelo base en tareas generales.
- Model card mínima: no se documentan datos de entrenamiento, evaluación, sesgos ni limitaciones específicas.
- Riesgo de alucinación y de sobreajuste al dominio WebShop, con posible degradación de capacidades generales.
- Idiomas soportados no documentados; el ajuste fino puede haber reducido el multilingüismo del modelo base.
- Licencia llama3.2: uso comercial sujeto a los términos de la licencia de Meta, incluida la política de uso aceptable y los requisitos de atribución ("Built with Llama").
- No se publican pesos cuantizados ni GGUF, lo que limita el despliegue en entornos con poca VRAM sin conversión previa.
- Sin descargas ni validación comunitaria: no hay evidencia externa de su calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.1500.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del autor: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
