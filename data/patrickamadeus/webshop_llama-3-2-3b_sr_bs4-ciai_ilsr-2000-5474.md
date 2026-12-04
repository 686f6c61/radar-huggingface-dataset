# patrickamadeus/webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.2000.5474

## Resumen

webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.2000.5474 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face, orientado a la tarea de agente en el entorno WebShop. El modelo no es un modelo de propósito general nuevo, sino un checkpoint intermedio de un entrenamiento supervisado de 5.474 actualizaciones, del que se publican los pesos correspondientes a la actualización 2.000 (aproximadamente 0,37 épocas sobre 21.894 filas de entrenamiento). Resuelve el problema de dotar a un modelo de 3B de parámetros de capacidad para ejecutar episodios de compra simulada en WebShop mediante razonamiento multi-paso y autoevaluación (self-reflection).

La relevancia de esta publicación es fundamentalmente metodológica: sigue el enfoque "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558) y se apoya en el conjunto de datos osunlp/early-experience, mezclando filas expertas (demostraciones humanas) con filas de reflexión generadas por el propio modelo. El resultado reportado es una tasa de éxito del 15,6% en 256 episodios de validación sintética sobre un catálogo de 1.000 productos, con un máximo de 15 pasos por episodio.

Arquitectónicamente es un transformer decoder-only de la familia Llama 3.2, con 3.606.752.256 parámetros reales según los safetensors del repositorio (7,2 GB en total). No incorpora visión ni audio; su interés está en el ajuste para agentes con tool calling implícito sobre el entorno WebShop y en la documentación detallada del proceso de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento); contexto nativo de Llama 3.2 3B Instruct: 128.000 tokens |
| Tipos de cuantizacion | no disponible en el repositorio (pesos en bf16); compatible con cuantización posterior a GGUF/AWQ mediante herramientas externas |
| Idiomas soportados | no disponible (heredados de Llama 3.2, sin evaluación específica) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (7,2 GB de repositorio) |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only con atención por grupos (GQA) y RoPE, y se ajusta con LlamaFactory en modo de ajuste fino completo de todos los parámetros, en bf16 y con gradient checkpointing. El entrenamiento se ejecutó en 4 GPU A100 de 40 GB con DeepSpeed ZeRO-2 en paralelo de datos, optimizador paged AdamW de 8 bits, learning rate de 1e-05, schedule coseno con 3% de warmup y semilla 0. El tamaño de lote efectivo fue de 4 filas por actualización (1 por GPU) y la longitud máxima de secuencia de 4.096 tokens. La pérdida se calcula sobre todos los turnos del asistente, de modo que en filas multi-turno cada respuesta es un objetivo de entrenamiento.

Los datos provienen del conjunto osunlp/early-experience, concretamente de la carpeta webshop/: 15.678 filas expertas procedentes de demostraciones humanas y 6.216 filas de reflexión del propio modelo, sumando 21.894 filas. El checkpoint publicado corresponde a la actualización 2.000 de una programación de 5.474, es decir, 0,37 épocas. No se incluye el estado del optimizador. La evaluación se realizó sobre 256 episodios generados con la validación de verl-agent (semillas 1000+), con objetivos sintéticos sobre un catálogo de 1.000 productos, un máximo de 15 pasos y muestreo con temperatura 0,4 y top-p 1,0. No existe conjunto de validación separado: los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuación del mejor checkpoint es optimista.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a la resolución de tareas de compra en el entorno WebShop.
- Ejecución de acciones sobre el entorno WebShop (búsqueda de productos, selección de artículos, elección de opciones) mediante instrucciones en lenguaje natural.
- Autoevaluación y reflexión: el modelo fue entrenado con filas de reflexión propias, lo que le permite revisar y corregir decisiones intermedias dentro de un episodio.
- Soporte de tool calling implícito: las acciones del entorno se representan como llamadas estructuradas dentro del bucle del agente.
- Capacidad de operar en episodios de hasta 15 pasos con contexto de 4.096 tokens.
- Capacidades multilingües heredadas de Llama 3.2, no evaluadas en este ajuste.
- Sin capacidades de visión, audio ni thinking mode explícito.

## Casos de uso

- Investigación en aprendizaje de agentes: sirve como checkpoint de referencia para reproducir el método "Early Experience" y comparar la mezcla de filas expertas y de reflexión en entornos WebShop.
- Evaluación de agentes de compra simulada: permite medir tasas de éxito con el protocolo de verl-agent sobre catálogos de 1.000 productos y objetivos sintéticos.
- Estudio de la curva de aprendizaje: al publicarse un checkpoint intermedio (actualización 2.000 de 5.474), es útil para analizar cómo evoluciona la tasa de éxito a lo largo del entrenamiento.
- Baseline para ajustes finos posteriores: al ser un full fine-tune de Llama 3.2 3B Instruct, puede servir de inicialización para recetas con más épocas o más datos expertos.
- Experimentos de self-reflection: el modelo permite estudiar el efecto de las filas de reflexión generadas por el propio modelo frente a las demostraciones humanas.
- Prototipado de agentes ligeros en hardware modesto: con 3,6B de parámetros y pesos bf16, puede desplegarse en una sola GPU para pruebas de bucle de agente sin infraestructura de gran escala.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| WebShop success rate | 15,6% | 256 episodios, catálogo de 1.000 productos, máx. 15 pasos, temperatura 0,4, top-p 1,0 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar para este checkpoint. La única métrica reportada es la tasa de éxito en WebShop, y el autor advierte que es optimista al haberse seleccionado el checkpoint sobre el mismo conjunto de test.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 10 y 12 GB para secuencias de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: en torno a 4 GB para pesos; en 4 bits, en torno a 2,5 GB.
- GPU recomendadas: A100 40GB u 80GB para reproducir el entrenamiento; para inferencia basta una RTX 4090 (24 GB) o incluso una RTX 3090/4080 en cuantización de 8 o 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090, 4080, 3090 y modelos con al menos 12 GB en bf16, o 8 GB en cuantización de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama para pesos cuantizados, y transformers con PyTorch para bf16.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WebShop success rate | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.2000.5474 | 3,6B | 4.096 (entrenamiento) | 15,6% | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128.000 | no disponible en esta ficha | llama3.2 | Hugging Face |
| Checkpoints finales de la misma receta (actualización 5.474) | 3,6B | 4.096 | no disponible en esta ficha | llama3.2 | no disponible |

La comparación con otros agentes WebShop publicados no puede realizarse con los datos disponibles, ya que no se aportan resultados de modelos alternativos bajo el mismo protocolo de evaluación.

## Limitaciones y advertencias

- El checkpoint es intermedio (actualización 2.000 de 5.474), por lo que su rendimiento está por debajo del que alcanzaría la receta completa.
- La tasa de éxito del 15,6% se midió sobre el mismo conjunto usado para seleccionar el checkpoint, sin validación separada; el autor lo califica explícitamente de optimista.
- Los objetivos de test son sintéticos y el catálogo de evaluación tiene solo 1.000 productos, mientras que el entrenamiento usa demostraciones humanas sobre el catálogo completo; existe una brecha de distribución.
- Riesgo de alucinación en las acciones del agente: el modelo puede emitir acciones no válidas o productos inexistentes dentro del entorno.
- Sesgos heredados de Llama 3.2 Instruct y de las demostraciones humanas de WebShop, no evaluados ni mitigados en este ajuste.
- Licencia llama3.2: uso comercial permitido bajo los términos de la Llama 3.2 Community License, con obligaciones de atribución y restricciones de uso aceptable; conviene revisar la licencia completa antes de producción.
- No se incluye el estado del optimizador, por lo que no es posible reanudar el entrenamiento exactamente desde este punto.
- No hay evaluación multilingüe ni de capacidades generales; el modelo está especializado en WebShop y no debe usarse como sustituto de un modelo de propósito general.
- El repositorio tiene muy poca tracción (29 descargas, 0 likes), sin garantías de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.2000.5474
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Conjunto de datos: https://huggingface.co/datasets/osunlp/early-experience
- Paper del método (Agent Learning via Early Experience): https://arxiv.org/abs/2510.08558
- Repositorio verl-agent (protocolo de evaluación): no disponible como enlace directo en la información proporcionada
- LlamaFactory (framework de entrenamiento): no disponible como enlace directo en la información proporcionada
