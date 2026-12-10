# patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s1_ILSR.5000.5248

## Resumen

webshop_Llama-3.2-3B_SRreal_bs4-s1_ILSR.5000.5248 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un entrenamiento que abarca 5.248 pasos, del cual se publican los pesos correspondientes al paso 5.000. El nombre del repositorio sugiere que el ajuste se ha realizado sobre la tarea WebShop, un entorno de compra simulada en el que un agente debe navegar por un sitio web de comercio electrónico para adquirir productos a partir de instrucciones en lenguaje natural.

El modelo conserva la arquitectura y el tamaño del base: un transformer decoder-only de aproximadamente 3.600 millones de parámetros (3.606.752.256 según los pesos en safetensors), con un repositorio de 7,2 GB. El propósito declarado del autor no es tanto ofrecer un modelo de propósito general como documentar un experimento de investigación reproducible: la model card indica que el checkpoint forma parte de una ejecución concreta (run srrws_s1, brazo SRreal, rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience) y que la carpeta resume/ contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git.

Por su naturaleza de checkpoint de investigación, el modelo no presenta métricas de evaluación publicadas, ni una descripción detallada del dataset de ajuste, ni una guía de uso. Su relevancia es limitada para producción, pero puede interesar a quienes investigan agentes basados en modelos de lenguaje aplicados a entornos web interactivos y a la reproducibilidad de experimentos de ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el base Llama 3.2 3B-Instruct soporta 128k tokens, pero el autor no lo confirma para este checkpoint) |
| Tipos de cuantizacion | No disponible; los pesos publicados estan en safetensors sin cuantizar |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso de 3.600 millones de parámetros con atención causal estándar. Sobre esa base se ha aplicado un ajuste fino supervisado cuyo objetivo, a juzgar por el nombre del repositorio (webshop), es el entrenamiento de un agente para la tarea WebShop: un entorno en el que el modelo debe interpretar una instrucción de compra y ejecutar acciones de navegación (búsquedas, selección de productos, confirmación) sobre un sitio web simulado.

La información disponible sobre el entrenamiento es escasa. La model card indica que se publican los pesos del paso 5.000 de un calendario de 5.248 pasos, con un tamaño de batch aparente de 4 y semilla 1 (según el sufijo bs4-s1). El autor señala que el estado del optimizador permanece en la máquina de entrenamiento y que la carpeta resume/ del repositorio contiene la configuración exacta, los hashes del dataset y el commit de git. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o aprendizaje por refuerzo. Tampoco se documentan innovaciones técnicas adicionales más allá del propio ajuste fino.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base Llama-3.2-3B-Instruct.
- Ejecución de tareas de agente en entornos web simulados, presumiblemente orientada a la tarea WebShop (navegación, búsqueda de productos y selección según instrucciones).
- Seguimiento de instrucciones multi-turno, al derivar de una variante Instruct.
- Soporte de tool calling y function calling: no confirmado explícitamente para este checkpoint, aunque el base lo soporta.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido (thinking mode): no disponible.
- Capacidades de visión o audio: no disponibles (el base es solo texto).

## Casos de uso

- Investigación en agentes web: el modelo puede emplearse como política de agente en entornos tipo WebShop para estudiar cómo un LLM de 3B parámetros aprende a navegar y comprar en un sitio simulado, comparando su comportamiento con el del base sin ajustar.
- Reproducción de experimentos: dado que el autor publica la configuración y los hashes en resume/, el checkpoint sirve para replicar la ejecución srrws_s1 y validar resultados de ajuste fino sobre tareas de agente.
- Evaluación de ajuste fino con datos sintéticos: el nombre "imagined-experience" del repositorio sugiere el uso de experiencias imaginadas o generadas; el modelo puede utilizarse para estudiar el efecto de este tipo de datos en el comportamiento del agente.
- Línea base en comparativas de agentes: al ser un checkpoint intermedio, resulta útil como referencia para medir la evolución del rendimiento entre pasos de entrenamiento (por ejemplo, paso 5.000 frente al checkpoint final).
- Prototipado de asistentes de compra: en un entorno controlado y no productivo, puede probarse como asistente que interpreta una necesidad de compra y propone acciones sobre un catálogo simulado.
- Docencia y experimentación con Llama 3.2: sirve como ejemplo práctico de cómo ajustar un modelo de 3B para una tarea concreta y de los artefactos que conviene publicar (configuración, hashes, commit) para garantizar reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos moderados.
- Cuantización a 8 bits: alrededor de 4 GB de VRAM; a 4 bits (GGUF Q4_K_M): aproximadamente 2,2-2,5 GB.
- GPU recomendadas: A100, H100 o L40S para despliegues con contexto largo y concurrencia; RTX 4090, RTX 3090 o RTX 4080 para uso individual en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16 y en tarjetas con 4-6 GB si se cuantiza a 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate; los pesos están en safetensors, por lo que requiere conversión a GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRreal_bs4-s1_ILSR.5000.5248 | 3,6B | No disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint de investigación, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | llama3.2 | Hugging Face (ampliamente usado) | Modelo base, con evaluación publicada por Meta |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva y benchmarks publicados |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | Hugging Face | Alternativa de tamaño similar con licencia permisiva |

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 5.000 de 5.248, por lo que no representan el estado final del entrenamiento y pueden mostrar un rendimiento inferior al del checkpoint completo.
- Ausencia total de evaluación: no hay benchmarks, ni métricas de la tarea WebShop, ni comparación con el modelo base, lo que impide estimar su calidad real.
- Documentación mínima: la model card no describe el dataset, el número de tokens, la metodología de ajuste ni los idiomas soportados.
- Riesgo de alucinación: al derivar de un LLM generativo, puede inventar productos, precios o pasos de navegación, especialmente en entornos web no vistos durante el entrenamiento.
- Sesgos: no documentados por el autor; hereda los sesgos del base Llama 3.2, que tampoco están cuantificados aquí.
- Licencia llama3.2: el uso comercial está sujeto a la Llama 3.2 Community License, que impone restricciones (por ejemplo, para entidades con más de 700 millones de usuarios mensuales) y obliga a mantener los avisos de atribución.
- Idoneidad para producción: muy baja; se trata de un artefacto de investigación sin garantías de soporte, mantenimiento ni estabilidad.
- Dependencia del entorno: su comportamiento está ligado a la tarea WebShop; fuera de ese dominio su rendimiento puede degradarse respecto al base.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s1_ILSR.5000.5248
- Repositorio de entrenamiento (según model card): https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
