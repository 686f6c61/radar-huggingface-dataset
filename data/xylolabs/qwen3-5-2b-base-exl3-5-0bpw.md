# Xylolabs/Qwen3.5-2B-Base-EXL3-5.0bpw

## Resumen

Xylolabs/Qwen3.5-2B-Base-EXL3-5.0bpw es una cuantización en formato EXL3 (ExLlamaV3) a 5,0 bits por peso (bpw) del modelo base Qwen/Qwen3.5-2B-Base, publicada por Xylolabs. El checkpoint resultante ocupa 2,70 GB en disco y conserva la arquitectura, la tokenización y la licencia Apache-2.0 del modelo original; solo se sustituyen los pesos por representaciones cuantizadas de baja precisión compatibles con el motor ExLlamaV3 y con servidores de inferencia como TabbyAPI.

La relevancia práctica de esta ficha reside en el compromiso medido entre tamaño y fidelidad: según la model card, el modelo mantiene una divergencia KL media de 0,0059 frente a los pesos BF16 originales y un acuerdo top-1 medio del 95,85 % en 160 ventanas de evaluación. Esto permite desplegar un modelo de 1.349 millones de parámetros en GPUs de consumo con un impacto de calidad medido, lo que lo hace útil para prototipado local, agentes ligeros y tareas de generación de texto en entornos con presupuesto de VRAM restringido.

El modelo base pertenece a la familia Qwen3.5, con soporte aparente de capas de visión (la model card menciona que las capas de visión elegibles se cuantizan a 6 bpw), aunque los idiomas soportados y la longitud de contexto exacta no se detallan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (detalles internos no disponibles); cuantización EXL3 de ExLlamaV3 |
| Parametros totales | 1.349.063.488 (metadatos del Hub, pesos completos del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 a 5,0 bpw en el checkpoint principal; capas de visión elegibles a 6 bpw; otros formatos derivados del modelo base no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (LuckTensors compatibles con ExLlamaV3); librería `exllamav3` |

## Arquitectura y entrenamiento

Se trata de una cuantización post-entrenamiento (PTQ) de Qwen/Qwen3.5-2B-Base (revisión `b1485b2fa6`) realizada con el formato EXL3 de ExLlamaV3. El checkpoint no incorpora reentrenamiento ni ajuste fino: hereda la arquitectura y los pesos del modelo base y los comprime a una media de 5,0 bits por peso, con un tratamiento diferenciado de 6 bpw para las capas de visión elegibles. El resultado son 1.349 millones de parámetros equivalentes con un tamaño de archivo de 2,70 GB, lo que implica una reducción sustancial respecto a los pesos BF16 originales.

El entrenamiento de los pesos subyacentes corresponde íntegramente al autor del modelo base (Qwen), y no se documenta en la información proporcionada el número de tokens, la composición del dataset ni si hubo etapas de RLHF, DPO o aprendizaje por refuerzo. La cuantización se valida mediante métricas de fidelidad frente a BF16: ExLlamaV3 1.7.5 sobre NVIDIA H200, evaluando 80 ventanas de WikiText-2, 40 ventanas de chat y 40 ventanas retenidas (held-out). También se referencia un documento `BENCHMARKS.md` y un archivo `accuracy-by-size.csv` con los detalles del procedimiento.

## Capacidades

- Generación de texto autorregresiva en inglés y otros idiomas del modelo base (los idiomas concretos no están documentados en la información disponible).
- Conversación multi-turno, dado que la pipeline declarada es `text-generation` y el modelo base es de tipo conversacional.
- Razonamiento, código y matemáticas: capacidades heredadas del modelo base Qwen3.5-2B-Base; no se publican benchmarks específicos en la información disponible.
- Soporte de capas de visión en el modelo base (se cuantizan capas de visión elegibles a 6 bpw), aunque la model card no detalla la tarea multimodal exacta.
- Integración con ExLlamaV3, lo que habilita decodificación especulativa y otras optimizaciones del motor al cargar el checkpoint.
- No se documenta explícitamente soporte de tool calling, function calling ni razonamiento multi-paso o modo extendido (etiquetas think) en la información disponible.

## Casos de uso

- Prototipado local de agentes conversacionales: cargar el checkpoint en TabbyAPI con ExLlamaV3 y exponer una API compatible con OpenAI para iterar sobre prompts y flujos de agente sin necesidad de GPUs de datacenter, gracias a los 2,70 GB de peso en disco y al soporte de cuantización de 5,0 bpw.
- Evaluación de modelos en hardware de consumo: emplear el checkpoint como aproximación barata a Qwen3.5-2B-Base en pruebas de PMS (prompt-response) antes de escalar a BF16 o FP8 en GPUs profesionales, con la ventaja de que la divergencia KL media medida (0,0059) y el acuerdo top-1 (95,85 %) acotan el error esperado.
- Generación de texto en entornos con VRAM limitada (8-12 GB): desplegar el modelo en una RTX 3060 Ti, RTX 4060 Ti o RTX 4070 para tareas de resumen, reescritura y clasificación con decodificación de ExLlamaV3, donde el peso cabe holgadamente en memoria.
- Servidores de inferencia multi-cliente de bajo coste: servir varias instancias concurrentes del modelo cuantizado en una sola GPU mediante TabbyAPI, aprovechando el menor footprint para aumentar el *batch* efectivo.
- Desarrollo de pipelines de texto con capas de visión: aprovechar las capas de visión cuantizadas a 6 bpw para tareas ligeras de descripción de imágenes o preguntas visuales, aunque la model card no especifica la precisión multimodal del modelo base.
- Evaluación de técnicas de cuantización: usar el checkpoint como referencia práctica para medir el impacto de EXL3 5,0 bpw frente a otros formatos (GGUF, AWQ, GPTQ) en tareas conversacionales, apoyándose en las métricas publicadas de KL y top-1.
- Integración en aplicaciones de escritorio o CLI: incluir el checkpoint en herramientas locales (por ejemplo, TabbyAPI con modelo local) donde el tamaño de descarga de 2,70 GB es manejable frente a un modelo BF16 de ~2,7 GB adicionales.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización (no benchmarks de capacidades como MMLU o HumanEval):

| Metrica | Valor |
|---|---:|
| Tamaño del archivo | 2,698333 GB |
| WikiText-2 KL (80 ventanas) | 0,004842904 |
| Chat KL (40 ventanas) | 0,006746765 |
| Held-out KL (40 ventanas) | 0,006111710 |
| Mean KL | 0,005900460 |
| Mean top-1 agreement con BF16 | 95,8472 % |
| Hardware de evaluación | NVIDIA H200 |
| Versión de ExLlamaV3 | 1.7.5 |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso ocupa ~2,70 GB en disco; con la caché KV y el overhead de ExLlamaV3, cabe cómodamente en GPUs con 6-8 GB de VRAM para contexto moderado. No se publican medidas exactas de VRAM en uso.
- GPUs recomendadas: NVIDIA H200 fue la plataforma usada para la evaluación de fidelidad; para inferencia práctica bastan GPUs de consumo o profesionales de gama media. No hay una recomendación explícita del autor.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 Ti/4060 Ti (8 GB), RTX 4070 (12 GB) y superiores, siempre que se use ExLlamaV3 y se ajuste la longitud de contexto.
- Opciones de despliegue: TabbyAPI (recomendado en la model card), ExLlamaV3 directamente. No se documenta compatibilidad con llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada. No se publican números de tokens/s ni de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| Xylolabs/Qwen3.5-2B-Base-EXL3-5.0bpw | 1,349 mil millones | No disponible | EXL3 5,0 bpw (safetensors) | Apache-2.0 | Cuantización cuantificada del base Qwen3.5-2B-Base con métricas KL publicadas |
| Qwen/Qwen3.5-2B-Base | 1,349 mil millones | No disponible | BF16 (safetensors) | Apache-2.0 | Modelo base sin cuantizar; referencia de calidad BF16 |
| Otras cuantizaciones del mismo base (EXL3 6,0 bpw, IE4, GGUF) | 1,349 mil millones | No disponible | Diversos | Apache-2.0 (heredada) | No disponibles en la información proporcionada |

No se han proporcionado resultados de otros modelos comparables (por ejemplo, familias Llama, Gemma o Qwen de tamaño similar) en la información disponible, por lo que no se puede realizar una comparativa de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Al ser una cuantización de 5,0 bpw, existe una degradación medible frente a BF16: divergencia KL media de 0,0059 y un 4,15 % de desacuerdo top-1. Para aplicaciones sensibles, conviene validar antes de producción.
- Riesgo de alucinación y de errores de precisión agravado por la cuantización; idealmente realizar evaluaciones sobre el dominio objetivo.
- Idiomas soportados: no disponibles en la información proporcionada, lo que impide garantizar calidad multilingüe.
- Longitud de contexto: no disponible; no se debe asumir un valor en producción.
- El checkpoint está pensado para ExLlamaV3/TabbyAPI; no es directamente convertible a otros motores sin recuantizar desde el modelo base.
- Las etiquetas y la descripción de visión (capas a 6 bpw) sugieren soporte multimodal, pero no se detallan las capacidades ni la calidad de esa rama, por lo que deben tratarse como no verificadas.
- Licencia Apache-2.0: uso comercial permitido con atribución y avisos correspondientes (véanse `LICENSE` y `NOTICE` del repositorio).
- Fecha de creación muy reciente (2027-01-01) y cero descargas; no hay evidencia de uso en producción ni comunidad de validación todavía.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-Base-EXL3-5.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base/tree/b1485b2fa6dfa1287294f269f5fb618e03d52d7c
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de precisión (BENCHMARKS.md, accuracy-by-size.csv): referenciada en la model card dentro del propio repositorio de Hugging Face
- Licencia y avisos (LICENSE, NOTICE): disponibles en el repositorio de Hugging Face
