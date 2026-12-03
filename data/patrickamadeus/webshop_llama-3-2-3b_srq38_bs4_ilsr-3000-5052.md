# patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4_ILSR.3000.5052

## Resumen

webshop_Llama-3.2-3B_SRq38_bs4_ILSR.3000.5052 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct orientado a actuar como agente en el entorno WebShop, un banco de pruebas de compra online simulada. Lo publica el usuario patrickamadeus en Hugging Face y se enmarca en la metodología "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que combina demostraciones expertas con reflexiones generadas por un modelo mayor sobre las consecuencias reales de acciones alternativas.

El modelo tiene 3.606.752.256 parámetros y se distribuye únicamente en safetensors (7,2 GB de repositorio), sin estado del optimizador. El checkpoint liberado corresponde a la actualización 3.000 de un calendario de 5.052, es decir, 0,59 épocas sobre 20.207 filas de entrenamiento. No es un modelo de propósito general: es un artefacto de investigación para evaluar políticas de agente en una tarea concreta.

Su relevancia es acotada pero específica: sirve como referencia reproducible de cómo el ajuste fino supervisado con datos de "experiencia temprana" (demostraciones humanas más reflexiones sintéticas filtradas) afecta a la tasa de éxito en WebShop, con un resultado declarado del 21,5 % en el conjunto de test del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2, derivado de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento); contexto nativo de Llama 3.2 3B: 128.000 tokens |
| Tipos de cuantizacion | no disponible en la model card (los pesos se publican en bf16; al ser safetensors estándar admiten cuantización posterior con herramientas habituales) |
| Idiomas soportados | no disponible (heredados del modelo base, sin evaluación declarada) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only denso con 3.606 millones de parámetros, y se somete a un ajuste fino completo (todos los parámetros, no LoRA) con LlamaFactory en bf16 y gradient checkpointing. El entrenamiento se ejecutó en 4 GPU A100 de 40 GB con DeepSpeed ZeRO-2 en paralelo de datos, optimizador paged AdamW de 8 bits, learning rate 1e-05 con schedule coseno y 3 % de warmup, semilla 0, batch de 4 filas por actualización (una por GPU) y longitud máxima de 4.096 tokens. La pérdida se calcula sobre todos los turnos del asistente en cada fila, de modo que en las filas multiturno cada respuesta es objetivo.

Los datos combinan 15.678 filas expertas liberadas de osunlp/early-experience (demostraciones humanas del entorno WebShop) con 4.529 filas de reflexión generadas por Qwen3.8-27B a partir de resultados reales de acciones alternativas propuestas por el modelo base y ejecutadas en el entorno. Cada reflexión se redactó con el prompt de la sección 4.3 del paper, con el modo de razonamiento desactivado, y se conservó solo si era completa, evitaba las palabras prohibidas del release y conducía al modelo base a la acción experta; se usó la primera válida y se descartó el estado si ninguna lo era. El checkpoint publicado corresponde a la actualización 3.000 de 5.052 (0,59 épocas sobre 20.207 filas) y no incluye el estado del optimizador.

## Capacidades

- Generación de texto y razonamiento de propósito general heredados de Llama-3.2-3B-Instruct, aunque el ajuste está especializado en la tarea WebShop.
- Política de agente para entornos de compra simulada: selección de acciones (búsqueda, clic en producto, selección de opciones, compra) a partir de observaciones textuales.
- Razonamiento multi-paso con hasta 15 pasos por episodio en la evaluación declarada.
- Formato de conversación multiturno: el modelo fue entrenado con pérdida en cada turno del asistente.
- Soporte de tool calling y function calling: no disponible de forma explícita en la información proporcionada (el modelo base lo soporta, pero no se declara ni evalúa aquí).
- Capacidades multilingües: no disponibles; no se declara evaluación por idioma.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en aprendizaje por refuerzo y agentes: el checkpoint sirve como política base reproducible para comparar variantes de "early experience" frente a ajuste fino supervisado puro en WebShop, con la misma configuración de evaluación (256 episodios, semillas 1000+, temperatura 0,4).
- Evaluación de metodologías de datos sintéticos: permite medir el efecto de mezclar reflexiones generadas por un modelo mayor (Qwen3.8-27B) con demostraciones humanas, aislando la contribución de las 4.529 filas de reflexión frente a las 15.678 expertas.
- Reproducción de experimentos: al publicarse el checkpoint intermedio (actualización 3.000) junto con el nombre codificado del schedule, se puede contrastar la curva de aprendizaje frente a checkpoints posteriores cada 500 actualizaciones.
- Agente de compra simulado en entornos de benchmark: útil para probar pipelines de evaluación de agentes (verl-agent) antes de desplegar políticas más grandes o costosas.
- Docencia y divulgación: ejemplo didáctico de ajuste fino completo de un modelo de 3B con DeepSpeed ZeRO-2 en 4 A100, con hiperparámetros y datos documentados.
- Base para posteriores ajustes: al ser un safetensors estándar derivado de Llama-3.2-3B-Instruct, puede recargarse y afinarse de nuevo para otras tareas de agente con presupuesto de cómputo moderado.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| WebShop (256 episodios, semillas 1000+, 1.000 productos, máx. 15 pasos, temperatura 0,4, top-p 1,0) | Tasa de éxito | 21,5 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor advierte que no existe conjunto de validación separado y que los checkpoints se comparan sobre el mismo test, por lo que la puntuación del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada: en bf16, aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 9 y 12 GB para inferencia con contexto moderado.
- Cuantización: al publicarse en safetensors, admite cuantización a 8 bits (≈4 GB) y 4 bits (≈2,5 GB) con herramientas estándar, aunque el autor no las declara ni evalúa.
- GPU recomendadas: A100 40 GB (usadas en entrenamiento), H100, L40S o RTX 4090 para inferencia; también cabe en RTX 3090, RTX 4080 y GPUs consumer con 12 GB o más en bf16.
- Despliegue: compatible con vLLM, TGI, llama.cpp (tras conversión a GGUF), Ollama (tras conversión) y transformers con LlamaFactory.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRq38_bs4_ILSR.3000.5052 | 3,6 B | 4.096 (entrenamiento) | Agente WebShop (early experience) | llama3.2 | Hugging Face, 37 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 | Propósito general, instrucciones | llama3.2 | Hugging Face, ampliamente disponible |
| Qwen3.8-27B (generador de reflexiones) | ~27 B (no confirmado) | no disponible | Propósito general | no disponible | Referenciado en la model card, no verificado |
| Políticas WebShop del release osunlp/early-experience | no disponible | no disponible | Agente WebShop | no disponible | Hugging Face (osunlp) |

La comparación cuantitativa de rendimiento frente a estas alternativas no está disponible en la información proporcionada; el único dato publicado es la tasa de éxito del 21,5 % de este checkpoint en su propio protocolo de test.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste está orientado a WebShop y no se han evaluado sus capacidades generales tras el fine-tuning; puede haber degradación en tareas fuera de dominio.
- Evaluación optimista: no hay conjunto de validación separado y los checkpoints se comparan sobre el mismo test, por lo que el 21,5 % no es directamente comparable con resultados de terceros.
- Desajuste de distribución: el test usa 1.000 productos con objetivos sintéticos (protocolo de verl-agent), mientras que el entrenamiento proviene de demostraciones humanas sobre el catálogo completo.
- Checkpoint intermedio: corresponde a la actualización 3.000 de 5.052; el schedule no está completo y el autor no publica el estado del optimizador, lo que impide reanudar el entrenamiento.
- Riesgo de alucinación: no evaluado en la información disponible; en tareas de agente puede generar acciones inválidas o pasos redundantes.
- Sesgos: no documentados; hereda los del modelo base y los de las demostraciones humanas de WebShop.
- Idiomas: no se declara evaluación multilingüe; el uso en idiomas distintos del inglés no está validado.
- Licencia: Llama 3.2 Community License, con restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); revisar los términos antes de cualquier despliegue en producción.
- Madurez: 37 descargas y 0 likes en el momento de la ficha; no es un artefacto con validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4_ILSR.3000.5052
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento (early-experience): https://huggingface.co/datasets/osunlp/early-experience
- Dataset de reflexiones: https://huggingface.co/datasets/patrickamadeus/early-experience-srr_Qwen3.8-27B
- Paper del método: https://arxiv.org/abs/2510.08558 (Zhang et al., "Agent Learning via Early Experience")
- Framework de ajuste: LlamaFactory (https://github.com/hiyouga/LLaMA-Factory)
- Entorno de evaluación: verl-agent (referenciado en la model card; repositorio no enlazado explícitamente)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
