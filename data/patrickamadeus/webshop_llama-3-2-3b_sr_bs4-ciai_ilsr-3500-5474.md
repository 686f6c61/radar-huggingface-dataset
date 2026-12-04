# patrickamadeus/webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.3500.5474

## Resumen

webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.3500.5474 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en actuar como agente dentro de WebShop, un entorno de compras online simulado donde el agente debe navegar un catálogo de productos, interpretar objetivos sintéticos y ejecutar acciones (búsquedas, clics, selección de variantes) para completar tareas de compra. La receta combina filas de expertos (demostraciones humanas) con filas de autorreflexión (self-reflection) del propio release, siguiendo el método "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558).

El checkpoint publicado corresponde a la actualización 3.500 de un schedule de 5.474 actualizaciones, es decir, 0,64 épocas sobre 21.894 filas de entrenamiento. El entrenamiento se realizó con LlamaFactory en modo supervisado, bf16, gradient checkpointing, paged AdamW 8-bit, learning rate 1e-05 y un batch de 4 filas por actualización sobre 4 x A100 40GB con DeepSpeed ZeRO-2. El resultado reportado por el autor es una tasa de éxito del 30,5% en un conjunto de test de 256 episodios.

Se trata de un artefacto de investigación muy específico, no de un modelo de propósito general: su relevancia radica en documentar un experimento reproducible de entrenamiento de agentes con experiencia temprana, no en ofrecer capacidades conversacionales amplias. El repo pesa 7,2 GB y contiene únicamente pesos (sin estado del optimizador), con 3.606.752.256 parámetros reales en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo supervisado |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (repo solo con safetensors en bf16) |
| Idiomas soportados | no disponible (hereda el comportamiento del base, sin evaluación específica) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only con 3.606 millones de parámetros. El ajuste es completo (todos los parámetros), no LoRA ni QLoRA, en bf16 con gradient checkpointing. El framework empleado es LlamaFactory en modo supervised fine-tuning, con paged AdamW 8-bit, learning rate 1e-05, schedule coseno con 3% de warmup, semilla 0 y batch de 4 filas por actualización (una por GPU) sobre 4 x A100 40GB con DeepSpeed ZeRO-2 en paralelo de datos. La pérdida se calcula sobre cada turno del asistente en las filas multi-turno, de modo que cada respuesta es objetivo de entrenamiento. La longitud máxima de secuencia es de 4.096 tokens.

Los datos provienen del release osunlp/early-experience, carpeta webshop/: 15.678 filas de expertos (demostraciones humanas) y 6.216 filas de autorreflexión (reflection rows) del propio release, sumando 21.894 filas. El checkpoint publicado está en la actualización 3.500 de 5.474, lo que equivale a 0,64 épocas. El método subyacente es "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que combina experiencia de expertos con reflexión propia del agente. No se menciona RLHF ni DPO. El autor advierte que no hay conjunto de validación separado: los checkpoints se comparan sobre el mismo conjunto de test, por lo que la métrica del mejor checkpoint es optimista.

## Capacidades

- Actuación como agente en el entorno WebShop: interpreta objetivos de compra sintéticos y emite acciones sobre un catálogo de 1.000 productos.
- Razonamiento multi-paso acotado: el entorno limita los episodios a un máximo de 15 pasos, y el modelo fue entrenado para operar dentro de ese horizonte.
- Formato de turnos de asistente: la pérdida se aplica a cada turno del asistente, lo que refuerza la generación de respuestas sucesivas dentro de una trayectoria.
- Autorreflexión: el entrenamiento incluye filas de reflexión, lo que orienta al modelo a producir razonamiento sobre sus propias acciones previas.
- Generación de texto general: hereda las capacidades del base Llama-3.2-3B-Instruct, aunque no se han evaluado de forma independiente en este checkpoint.
- Soporte de tool calling / function calling: no disponible de forma explícita; el modelo emite acciones de WebShop, no llamadas a funciones genéricas.
- Capacidades multilingües: no evaluadas; el entrenamiento se realizó sobre datos de WebShop presumiblemente en inglés.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en aprendizaje de agentes: reproducir o extender el experimento de "early experience" comparando este checkpoint con otros del mismo schedule (actualizaciones 500, 1.000, etc.) para estudiar la curva de aprendizaje.
- Evaluación de agentes en WebShop: usar el modelo como política de referencia en el benchmark WebShop con los mismos parámetros de evaluación del autor (256 episodios, semillas 1000+, temperatura 0,4, top-p 1,0, máximo 15 pasos).
- Estudio de autorreflexión en agentes: analizar cómo las filas de reflexión mezcladas con expertos afectan la tasa de éxito frente a entrenar solo con expertos.
- Baseline para ajustes finos posteriores: servir como punto de partida para experimentos de RL o DPO sobre tareas de compra, dado que es un full fine-tune del base Instruct.
- Análisis de robustez de políticas: medir la degradación del 30,5% de éxito al cambiar el catálogo, los objetivos o el número de pasos, para estudiar generalización fuera de distribución.
- Docencia y divulgación: ilustrar un pipeline completo de LlamaFactory + DeepSpeed ZeRO-2 + datos de agente en un caso acotado y reproducible.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| WebShop success rate | 30,5% | 256 episodios, semillas 1000+, catálogo de 1.000 productos, objetivos sintéticos, máx. 15 pasos, temperatura 0,4, top-p 1,0 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor advierte que la métrica es optimista porque el checkpoint se seleccionó sobre el mismo conjunto de test usado para reportarla.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 9-11 GB para secuencias de hasta 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,2 GB, aunque el repo no publica versiones cuantizadas.
- GPU recomendadas: A100 40GB u H100 para entrenamiento o evaluación a gran escala; RTX 4090, RTX 3090 o A6000 suficientes para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y RTX 3090 (24 GB) en bf16; en GPUs de 12-16 GB requeriría cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama para inferencia local; LlamaFactory o DeepSpeed para reentrenamiento.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.3500.5474 | 3,6B | 4.096 | Agente WebShop (30,5% éxito) | llama3.2 | Hugging Face, 30 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K | Instrucciones generales | llama3.2 | Hugging Face, ampliamente usado |
| Otros checkpoints del mismo schedule | 3,6B | 4.096 | Agente WebShop en distintas actualizaciones | llama3.2 | No listados en la información disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada para establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para WebShop y no se ha evaluado como asistente general; su uso fuera de ese entorno no está validado.
- Métrica optimista: el checkpoint se seleccionó sobre el mismo conjunto de test que se reporta, sin validación separada, por lo que el 30,5% de éxito sobreestima el rendimiento real.
- Desajuste de distribución: el entrenamiento usa demostraciones humanas sobre el catálogo completo, mientras que el test usa objetivos sintéticos sobre un catálogo de 1.000 productos.
- Checkpoint incompleto: corresponde a 0,64 épocas de un schedule de 5.474 actualizaciones; el modelo no ha completado el entrenamiento previsto.
- Sesgos: no documentados por el autor; al heredar el base Llama-3.2-3B-Instruct, arrastra los sesgos de sus datos de preentrenamiento.
- Riesgo de alucinación: presente como en cualquier modelo de lenguaje; en WebShop puede traducirse en acciones inválidas o búsquedas sin resultado.
- Idiomas: no evaluados; los datos de WebShop están presumiblemente en inglés y no se garantiza un comportamiento correcto en castellano.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos completos antes de cualquier despliegue en producción.
- Sin estado del optimizador: el repo contiene solo pesos, por lo que no es posible reanudar el entrenamiento desde este checkpoint.
- Uso en producción: no recomendado sin una evaluación propia sobre el entorno y catálogo objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.3500.5474
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Paper del método: https://arxiv.org/abs/2510.08558
- Framework de entrenamiento: https://github.com/hiyouga/LLaMA-Factory
- Entorno y evaluación WebShop (verl-agent): https://github.com/langfengQ/verl-agent
- Licencia Llama 3.2: https://llama.meta.com/llama3_2/license/
