# patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4_ILSR.4000.5248

## Resumen

webshop_Llama-3.2-3B_SRreal_bs4_ILSR.4000.5248 es un ajuste fino completo (full fine-tune) de meta-llama/Llama-3.2-3B-Instruct especializado como agente para el entorno WebShop, un banco de pruebas de compra electrónica en el que el modelo debe navegar un catálogo, buscar productos y completar objetivos sintéticos mediante acciones textuales. Lo publica el usuario patrickamadeus como artefacto experimental dentro de la línea de investigación "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), y su interés radica en que aplica esa metodología a un modelo pequeño y abierto, lo que permite reproducir y auditar el entrenamiento con recursos modestos.

El modelo parte de la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con 3.606.752.256 parámetros reales según los pesos safetensors, y se ha entrenado con supervisión completa sobre 20.992 filas (15.678 filas expertas del dataset osunlp/early-experience más 5.314 filas de reflexión generadas por el propio modelo base). El checkpoint liberado corresponde a la actualización 4.000 de un calendario de 5.248, es decir, 0,76 épocas, y solo incluye pesos, no el estado del optimizador.

Su relevancia es acotada pero clara: demuestra que un modelo de 3B puede alcanzar una tasa de éxito del 34,8% en WebShop con un ajuste fino barato (4 x A100 40GB, DeepSpeed ZeRO-2, bf16), y sirve como referencia para quien investigue agentes con auto-reflexión o quiera partir de un checkpoint ya entrenado en ese entorno. No es un modelo de propósito general: está pensado para el benchmark WebShop y su uso fuera de él no está validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento; el modelo base soporta más, pero el ajuste se hizo a 4.096) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en bf16; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (no se declara ninguna lista; hereda el multilingüismo del modelo base, sin evaluar) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (repo de 7,2 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct sin modificaciones estructurales: transformer decoder-only con atención causal estándar, ajustado a texto completo (full parameters) en bf16 con gradient checkpointing mediante LlamaFactory. El entrenamiento se ejecutó en 4 x A100 40GB con DeepSpeed ZeRO-2 en paralelo de datos, optimizador paged AdamW de 8 bits, learning rate 1e-5, schedule coseno con 3% de warmup, semilla 0 y batch de 4 filas por actualización (una por GPU), con longitud máxima de 4.096 tokens. La pérdida se calcula sobre cada turno del asistente, de modo que en las filas multiturno cada respuesta es un objetivo.

Los datos combinan 15.678 filas expertas procedentes de las demostraciones humanas publicadas en osunlp/early-experience (`webshop/`) con 5.314 filas de reflexión generadas por el propio modelo base: para cada estado experto, el modelo propuso acciones alternativas, cada una se ejecutó en el entorno y el modelo escribió cinco reflexiones con el prompt del artículo (sección 4.3); se conservó una reflexión si era completa, evitaba las palabras prohibidas del release y llevaba al mismo modelo a la acción experta, descartándose los estados sin ninguna válida. El checkpoint publicado está en la actualización 4.000 de 5.248 (0,76 épocas sobre 20.992 filas) e incluye solo pesos. No hay innovaciones de decodificación ni de atención: el interés técnico está en el pipeline de generación de datos de reflexión, no en la arquitectura.

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Llama 3.2 3B Instruct.
- Actuación como agente en el entorno WebShop: interpretar observaciones del entorno, emitir acciones de búsqueda y selección de producto y completar objetivos de compra sintéticos.
- Razonamiento multi-paso dentro de un episodio de hasta 15 pasos (límite de la evaluación).
- Auto-reflexión sobre acciones alternativas, adquirida mediante las filas de reflexión del entrenamiento.
- Seguimiento de instrucciones y formato de turnos multiturno del modelo base.
- Soporte de tool calling / function calling: no disponible de forma específica; no se documenta ni se evalúa en esta ficha.
- Capacidades multilingües: no evaluadas; el modelo base es multilingüe, pero este ajuste se entrena solo con datos de WebShop en inglés.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación en agentes con auto-reflexión: sirve como checkpoint de partida o de comparación para reproducir el método de "early experience" en WebShop, ya que el autor documenta el pipeline de generación de reflexiones y las condiciones de filtrado.
- Evaluación de agentes de compra electrónica: permite medir tasas de éxito en WebShop con un modelo de 3B y contrastar con modelos mayores, usando el protocolo del autor (256 episodios, semillas 1000+, 15 pasos, temperatura 0,4, top-p 1,0).
- Prototipado de asistentes de navegación de catálogo: el modelo puede emitir acciones de búsqueda y selección sobre un catálogo de productos, útil para validar pipelines de agente antes de escalar a modelos mayores.
- Generación de datos sintéticos de trayectorias: al estar entrenado en el entorno, puede producir rollouts que sirvan como datos de entrenamiento o de evaluación para otros agentes.
- Estudio de ajuste fino completo en hardware modesto: con 4 x A100 40GB y ZeRO-2 se puede reproducir o continuar el entrenamiento, lo que lo hace útil como caso práctico de SFT a escala 3B.
- Análisis de sesgos y robustez en agentes: al ser un modelo pequeño y abierto, facilita experimentos controlados sobre cómo el ajuste en un entorno concreto afecta al comportamiento del modelo base.
- Base para destilación o currículos de agente: el checkpoint a 0,76 épocas puede servir de inicialización para continuar el calendario hasta 5.248 actualizaciones o para entrenar variantes con otras estrategias de reflexión.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| WebShop (validacion sintetica de verl-agent) | Tasa de exito | 34,8% | 256 episodios, semillas 1000+, catalogo de 1.000 productos, maximo 15 pasos, temperatura 0,4, top-p 1,0 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible. El autor advierte que no hay conjunto de validación separado y que los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuación del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo para pesos, más overhead de activaciones y caché KV; con contexto de 4.096 tokens conviene reservar 10-12 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 3,6-4 GB de pesos; en 4 bits, alrededor de 2-2,5 GB (no se publican GGUF, habría que convertir los safetensors).
- GPU recomendadas: A100 40GB u 80GB, H100, L40S para despliegue en bf16; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para inferencia en bf16 con contexto completo.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso en GPUs de 12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir a GGUF, y transformers con accelerate para uso directo de los safetensors.
- Latencia y throughput estimados: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRreal_bs4_ILSR.4000.5248 | 3,6B | 4.096 (entrenamiento) | Agente WebShop | llama3.2 | Hugging Face, 36 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128K (modelo base) | Propósito general | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de la línea early-experience sobre otros tamaños | no disponible | no disponible | Agente WebShop | no disponible | no disponible |

No se dispone de datos de rendimiento de los modelos comparables en WebShop dentro de la información proporcionada, por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está ajustado para WebShop y no se ha evaluado su calidad como modelo de propósito general; usarlo fuera de ese entorno puede degradar el comportamiento respecto al modelo base.
- Evaluación optimista: no hay conjunto de validación separado y los checkpoints se comparan sobre el mismo test, por lo que la tasa de éxito del 34,8% está sesgada al alza.
- Desajuste entre entrenamiento y test: el entrenamiento usa demostraciones humanas sobre el catálogo completo y el test usa objetivos sintéticos sobre un catálogo de 1.000 productos, lo que limita la generalización de la métrica.
- Checkpoint incompleto: corresponde a la actualización 4.000 de 5.248 (0,76 épocas) y no incluye el estado del optimizador, por lo que reanudar el entrenamiento exacto no es posible.
- Riesgo de alucinación: como todo modelo de 3B, puede generar acciones o productos inexistentes en el catálogo; el entorno WebShop penaliza esas acciones, pero en producción habría que validar las salidas.
- Idiomas: no se declara ni se evalúa el multilingüismo; los datos de entrenamiento son de WebShop en inglés.
- Sesgos: no se documentan análisis de sesgos; al derivar de Llama 3.2 Instruct, hereda los sesgos del modelo base, agravados por el ajuste en un dominio muy concreto.
- Licencia llama3.2: el uso comercial está sujeto a la licencia de Llama 3.2, que impone restricciones y obligaciones de atribución; conviene revisarla antes de cualquier despliegue productivo.
- Madurez: 36 descargas y 0 likes indican un artefacto de investigación sin validación comunitaria; no hay garantías de soporte ni mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4_ILSR.4000.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper del método: Agent Learning via Early Experience (Zhang et al.), https://arxiv.org/abs/2510.08558
- Dataset: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://llama.meta.com/llama3_2/license/
