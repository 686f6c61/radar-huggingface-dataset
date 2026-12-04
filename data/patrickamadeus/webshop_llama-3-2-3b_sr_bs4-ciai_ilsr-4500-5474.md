# patrickamadeus/webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.4500.5474

## Resumen

webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.4500.5474 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en actuar como agente en el entorno WebShop, un benchmark de compras online en el que el agente debe navegar por un catálogo de productos y completar objetivos sintéticos de compra. No se trata de un modelo de propósito general, sino de un artefacto de investigación orientado a experimentos de aprendizaje por refuerzo y experiencia temprana (early experience) en agentes.

El entrenamiento se realizó con LlamaFactory en modo supervisado (SFT) sobre parámetros completos, en bf16, con gradient checkpointing y DeepSpeed ZeRO-2 sobre 4 GPU A100 de 40 GB. Se usaron 15.678 filas de demostraciones expertas y 6.216 filas de reflexión del dataset osunlp/early-experience, con un total de 21.894 filas de entrenamiento y una longitud máxima de 4.096 tokens. El checkpoint publicado corresponde a la actualización 4.500 de un calendario de 5.474 actualizaciones (0,82 épocas).

La relevancia de este modelo es acotada: sirve como referencia reproducible para investigar cómo el auto-reflejo y la mezcla de datos expertos afectan al rendimiento de agentes LLM en tareas de navegación web. Su tasa de éxito reportada es del 38,3% en un conjunto de test de 256 episodios, un dato que el propio autor advierte que es optimista porque no se usó un conjunto de validación separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento); contexto nativo de Llama 3.2 3B: 128K tokens |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en bf16) |
| Idiomas soportados | no disponibles (heredados del modelo base, principalmente inglés) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con 3.606 millones de parámetros, atención por grupos (GQA) y contexto nativo de 128.000 tokens. El ajuste fino se realizó sobre todos los parámetros (no LoRA ni adaptadores), en precisión bf16, con gradient checkpointing y DeepSpeed ZeRO-2 en modo de paralelismo de datos sobre 4 A100 de 40 GB. El optimizador fue paged AdamW de 8 bits con learning rate 1e-05, calendario coseno con 3% de warmup y semilla 0. El batch efectivo fue de 4 filas por actualización (una por GPU) y la longitud máxima de secuencia de 4.096 tokens.

Los datos de entrenamiento provienen del dataset osunlp/early-experience, concretamente de la partición webshop/: 15.678 filas de demostraciones expertas humanas y 6.216 filas de reflexión generadas por el propio modelo. La pérdida se calcula sobre todos los turnos del asistente en cada fila, de modo que en las filas multiturno cada respuesta es un objetivo de entrenamiento. El checkpoint publicado corresponde a la actualización 4.500 de 5.474 programadas, es decir, 0,82 épocas sobre las 21.894 filas. No se incluye el estado del optimizador. La metodología sigue el trabajo Agent Learning via Early Experience (Zhang et al., arXiv 2510.08558).

## Capacidades

- Generación de texto y razonamiento multi-turno en el contexto de tareas de agente.
- Navegación de entornos web simulados: el modelo está ajustado para emitir acciones (búsquedas, clics, selección de productos) en el entorno WebShop.
- Auto-reflejo: entrenado con filas de reflexión, puede generar razonamientos sobre sus propias acciones previas.
- Seguimiento de objetivos sintéticos de compra dentro de un catálogo de 1.000 productos.
- Capacidad de operar en episodios de hasta 15 pasos con temperatura 0,4 y top-p 1,0.
- Capacidades generales del modelo base (Llama 3.2 3B Instruct) potencialmente preservadas, aunque no evaluadas de forma independiente en la información disponible.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Vision, audio o modo thinking: no disponibles.

## Casos de uso

- Investigación en agentes LLM para comercio electrónico: el modelo sirve como punto de partida reproducible para estudiar cómo distintas mezclas de datos expertos y de reflexión afectan a la tasa de éxito en WebShop, con una línea base del 38,3%.
- Evaluación de metodologías de early experience: permite comparar recetas de entrenamiento (por ejemplo, variantes bs4 frente a bs16) sobre el mismo entorno y conjunto de test.
- Reproducción de experimentos académicos: al publicarse los pesos y documentarse el calendario de actualizaciones, otros grupos pueden reanudar el ajuste fino o evaluar checkpoints intermedios.
- Generación de trayectorias sintéticas para destilación: las acciones y reflexiones del modelo pueden usarse como datos adicionales para entrenar agentes más pequeños en entornos de compra simulados.
- Estudio de auto-reflejo en agentes: las filas de reflexión mezcladas con datos expertos permiten analizar si el modelo aprende a corregir sus propias decisiones a lo largo de un episodio.
- Prototipado de asistentes de compra en entornos controlados: útil para validar pipelines de agente (observación, acción, recompensa) antes de trasladarlos a catálogos reales, dado que el modelo está entrenado sobre un catálogo sintético de 1.000 productos.
- Análisis de robustez y alucinación en agentes: permite medir con qué frecuencia el modelo emite acciones inválidas o productos inexistentes en el entorno WebShop.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| WebShop (256 episodios, seeds 1000+, 1.000 productos, máx. 15 pasos, temp. 0,4, top-p 1,0) | Tasa de éxito | 38,3% |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor advierte que la tasa de éxito es optimista porque los checkpoints se compararon sobre el mismo conjunto de test y no se reservó un conjunto de validación separado.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para secuencias de hasta 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2 GB, aunque el repo no publica versiones cuantizadas.
- GPU recomendadas: A100 40GB u H100 para entrenamiento o inferencia a gran escala; RTX 4090 (24 GB) para inferencia en bf16 sin problemas; RTX 3090 (24 GB) igualmente viable.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 para contextos moderados; en 4 bits cabría en GPU de 6-8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF), Ollama (requiere conversión), Transformers con accelerate.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.4500.5474 | 3,6B | 4.096 (entrenamiento) / 128K (nativo) | Agente WebShop | llama3.2 | Hugging Face, 29 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K | Propósito general | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de agente WebShop comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada para establecer una comparación cuantitativa de rendimiento en WebShop.

## Limitaciones y advertencias

- El modelo está especializado en el entorno WebShop con un catálogo sintético de 1.000 productos; su rendimiento fuera de ese entorno no está evaluado y probablemente sea deficiente.
- La tasa de éxito del 38,3% es optimista: no se reservó conjunto de validación y los checkpoints se compararon sobre el mismo test.
- El checkpoint publicado corresponde al 82% del calendario de entrenamiento (4.500 de 5.474 actualizaciones); no es el modelo final de la receta.
- No se incluye el estado del optimizador, lo que limita la reanudación exacta del entrenamiento.
- Riesgo de alucinación: el modelo puede generar acciones o productos inexistentes en el catálogo, especialmente en episodios largos.
- Sesgos conocidos: no documentados en la información disponible; hereda los del modelo base Llama 3.2 3B Instruct.
- Limitaciones de idioma: el entrenamiento se realizó sobre datos en inglés (WebShop); el soporte multilingüe no está evaluado.
- Restricciones de licencia: licencia llama3.2, que impone condiciones de uso comercial y requiere cumplir la política de uso aceptable de Meta; es necesario revisar los términos antes de un despliegue comercial.
- El modelo tiene 29 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- No se han publicado resultados en benchmarks generales (MMLU, HumanEval, GSM8K), por lo que no se puede garantizar que las capacidades del modelo base se hayan preservado tras el ajuste fino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.4500.5474
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Paper de metodología: Agent Learning via Early Experience (Zhang et al., arXiv 2510.08558), https://arxiv.org/abs/2510.08558
- Repositorio verl-agent (entorno de evaluación): no disponible en la información proporcionada
- Repositorio LlamaFactory: no disponible en la información proporcionada
