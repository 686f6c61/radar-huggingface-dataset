# patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s2_ILSR.3000.5297

## Resumen

webshop_Llama-3.2-3B_SRmemo_bs4-s2_ILSR.3000.5297 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre codifica el experimento: un entrenamiento sobre el entorno WebShop (benchmark de compra de productos en tienda web simulada) con la variante "SRmemo", batch size 4, semilla 2, y un checkpoint guardado en el paso 3.000 de un total de 5.297 pasos. Se trata, por tanto, de un artefacto de investigación más que de un modelo listo para producción.

El modelo conserva la arquitectura original de Llama 3.2 3B Instruct (transformer denso de 3.606.752.256 parámetros reales según los safetensors) y hereda su licencia Llama 3.2. El ajuste se realizó dentro del repositorio github.com/patrickamadeus/imagined-experience, en la rama repro/srreal, y el checkpoint corresponde a una de las variantes experimentales (arm SRmemo) del estudio sobre memoria en agentes.

Su relevancia es limitada para el público general, pero es interesante para investigadores que trabajen en agentes que interactúan con entornos web o en experimentos sobre memoria de largo plazo en tareas de decisión secuencial. El repositorio incluye únicamente los pesos (no el estado del optimizador) y una carpeta resume/ con la configuración exacta de entrenamiento, hashes del dataset y commit de git, lo que facilita la reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.2 3B Instruct: 128.000 tokens, no confirmado para este checkpoint) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizaciones estandar de Llama 3.2, no verificado) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama 3.2 3B Instruct, un transformer denso con atención por grupos (GQA) y las innovaciones habituales de la familia Llama 3.2. El ajuste fino se realizó sobre el entorno WebShop, un benchmark de agentes que deben navegar una tienda online simulada para comprar productos según instrucciones en lenguaje natural. El nombre del checkpoint indica un entrenamiento con batch size 4, semilla 2 y la variante "SRmemo", presumiblemente relacionada con mecanismos de memoria (memo) en el agente.

El checkpoint corresponde al paso 3.000 de un total de 5.297, por lo que no es el modelo final del entrenamiento sino un punto intermedio. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO adicionales. La carpeta resume/ del repositorio contiene la configuración exacta, hashes del dataset y el commit de git, lo que permite reproducir el experimento.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Llama 3.2 3B Instruct.
- Interacción con entornos web simulados (WebShop): el ajuste está orientado a tareas de navegación y compra en tienda online.
- Posible soporte de memoria de contexto (variante "SRmemo"), aunque no se detalla su funcionamiento en la información disponible.
- Soporte de tool calling y function calling: no confirmado para este checkpoint concreto; el modelo base lo soporta.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en agentes web: el modelo puede utilizarse como punto de partida para experimentos de navegación en entornos simulados como WebShop, evaluando cómo la memoria afecta al rendimiento en tareas de compra.
- Reproducción de experimentos: gracias a la carpeta resume/ con configuración, hashes y commit, sirve para replicar los resultados del estudio imagined-experience.
- Comparación de variantes de memoria: al ser un checkpoint intermedio (paso 3.000 de 5.297), permite analizar la evolución del aprendizaje en distintas fases del entrenamiento.
- Baseline para fine-tuning posterior: puede servir como inicialización para otros ajustes en tareas de agentes o de decisión secuencial.
- Evaluación de robustez en entornos simulados: útil para estudiar el comportamiento del modelo ante instrucciones ambiguas o productos inexistentes en la tienda.
- Docencia e investigación académica: adecuado para cursos o proyectos sobre agentes LLM, dado que el modelo es pequeño (3B) y cabe en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB (3.606 millones de parámetros × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización 8 bits: ~3,6 GB; en 4 bits: ~1,8 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas: RTX 3090, RTX 4090, A100, H100 para fp16; GPUs consumer con 8 GB o más para cuantización 4/8 bits.
- Cabe en GPU consumer: sí, en tarjetas con al menos 8 GB de VRAM usando cuantización.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI (compatibilidad no verificada para este checkpoint concreto, pero el formato safetensors es estándar).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemo (este) | 3,6B | no disponible | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 tokens | llama3.2 | Hugging Face (ampliamente usado) |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Hugging Face |

La comparativa se basa en el modelo base y alternativas de tamaño similar; no hay datos de rendimiento específicos de este checkpoint para comparar.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 3.000 de 5.297, por lo que no es el modelo final y su rendimiento puede ser inferior al de un entrenamiento completo.
- Especialización estrecha: el ajuste está orientado a WebShop; su comportamiento fuera de ese entorno puede degradarse respecto al modelo base.
- Sin datos de evaluación: no hay benchmarks publicados, por lo que se desconoce su rendimiento real en tareas generales.
- Sesgos: hereda los sesgos de Llama 3.2 3B Instruct, no evaluados en este checkpoint.
- Riesgo de alucinación: presente, como en cualquier LLM; especialmente relevante en tareas de agente donde una acción incorrecta puede fallar la tarea.
- Licencia llama3.2: impone restricciones de uso comercial y requiere cumplir la política de uso aceptable de Meta; revisar antes de usar en producción.
- Idiomas no especificados: no se confirma qué idiomas soporta el ajuste.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria; usar con cautela.
- El estado del optimizador no está incluido, solo los pesos; para reanudar el entrenamiento habría que consultar la carpeta resume/.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s2_ILSR.3000.5297
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
