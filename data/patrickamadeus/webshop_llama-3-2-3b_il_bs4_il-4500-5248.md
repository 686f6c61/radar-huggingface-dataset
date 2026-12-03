# patrickamadeus/webshop_Llama-3.2-3B_IL_bs4_IL.4500.5248

## Resumen

webshop_Llama-3.2-3B_IL_bs4_IL.4500.5248 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct orientado a actuar como agente en el entorno WebShop, un banco de pruebas de compra electrónica simulada donde el modelo debe navegar un catálogo, buscar productos y completar objetivos sintéticos en varios pasos. Lo desarrolla el usuario patrickamadeus y se distribuye bajo la licencia comunitaria llama3.2. El modelo parte de la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con 3.606.752.256 parámetros reales según los pesos en safetensors y un contexto de entrenamiento de 4.096 tokens.

La relevancia de esta ficha es acotada: no es un modelo de propósito general, sino un artefacto de investigación sobre aprendizaje de agentes mediante la metodología "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), entrenado con imitación sobre las filas expertas del dataset osunlp/early-experience. El checkpoint publicado corresponde a la actualización 4.500 de un schedule de 5.248, es decir, 1,15 épocas sobre 15.678 filas de entrenamiento, y reporta una tasa de éxito del 38,7% en un conjunto de test de 256 episodios.

Su interés práctico es limitado fuera del ámbito de la investigación en agentes: no hay datos publicados de benchmarks generales, no se declaran idiomas soportados y el autor advierte que el conjunto de test se usó también para comparar checkpoints, por lo que la métrica es optimista. Aun así, resulta útil como referencia reproducible de un fine-tune de agente sobre una base Llama 3.2 3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento); contexto nativo de Llama 3.2 3B no confirmado en la informacion disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors en bf16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (licencia comunitaria de Meta) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo (todos los parámetros) de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso de aproximadamente 3.600 millones de parámetros. El entrenamiento se realizó con LlamaFactory en modo supervisado (SFT), en bf16 y con gradient checkpointing, sobre 4 GPU A100 de 40 GB con DeepSpeed ZeRO-2 en paralelo de datos. Se usó el optimizador paged AdamW de 8 bits, learning rate de 1e-05, schedule coseno con 3% de warmup, semilla 0 y un batch de 4 filas por actualización (una por GPU), con longitud máxima de 4.096 tokens. La pérdida se calcula sobre todos los turnos del asistente, de modo que en las filas multiturno cada respuesta es un objetivo.

Los datos de entrenamiento son las filas expertas del dataset osunlp/early-experience (subconjunto webshop/), es decir, 15.678 filas procedentes de demostraciones humanas sobre el catálogo completo de WebShop. El checkpoint publicado corresponde a la actualización 4.500 de un schedule de 5.248, equivalente a 1,15 épocas. La metodología sigue el trabajo "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que estudia cómo los agentes pueden aprender de experiencia temprana antes de la interacción real. No se menciona RLHF ni DPO en la información disponible; el entrenamiento es puramente de imitación supervisada sobre trayectorias expertas.

## Capacidades

- Navegación de entornos web simulados: el modelo está entrenado para emitir acciones de búsqueda y clic dentro del entorno WebShop y completar objetivos de compra en un máximo de 15 pasos por episodio.
- Razonamiento multistep orientado a objetivos: gestiona trayectorias de varios turnos en las que cada respuesta del asistente es un objetivo de entrenamiento.
- Comprensión de instrucciones en lenguaje natural: hereda la capacidad instruct de Llama 3.2 3B Instruct, aunque el ajuste está especializado en el dominio WebShop.
- Generación de texto: capacidad general de la base, no evaluada específicamente en esta ficha.
- Tool calling / function calling: no documentado en la información disponible.
- Capacidades multilingües: no documentadas; los idiomas soportados figuran como no disponibles.
- Capacidades especiales (visión, audio, modo thinking): no disponibles.
- Modo agente: sí, es su función principal, con acciones discretas sobre el entorno WebShop.

## Casos de uso

- Investigación en aprendizaje de agentes: sirve como checkpoint de referencia para reproducir o comparar la metodología de early experience sobre WebShop, ya que el autor documenta framework, hiperparámetros y datos exactos.
- Evaluación de agentes de compra simulada: se puede desplegar contra el entorno WebShop para medir tasas de éxito con la misma configuración de test (256 episodios, semillas 1000+, temperatura 0.4, top-p 1.0) y comparar con otros checkpoints.
- Estudio de imitación supervisada en dominios de interacción: permite analizar cómo un fine-tune de 3B parámetros sobre demostraciones humanas se comporta en tareas de navegación con horizonte corto (15 pasos).
- Base para experimentos de continuación de entrenamiento: al ser un fine-tune completo en bf16, puede servir como punto de partida para RL, DPO u otras técnicas sobre el mismo entorno.
- Pruebas de despliegue de agentes pequeños: con 3,6B parámetros, es viable en una sola GPU para prototipos de pipelines de agentes con llamadas a herramientas simuladas.
- Docencia y divulgación: ejemplo concreto y reproducible de cómo se construye y evalúa un agente basado en LLM sobre un benchmark académico.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Tasa de exito en WebShop | 38,7% | 256 episodios, semillas 1000+, catalogo de 1.000 productos, maximo 15 pasos, temperatura 0.4, top-p 1.0 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor advierte que no existe un conjunto de validación separado: los checkpoints se compararon sobre el mismo conjunto de test, por lo que la puntuación del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos (el repositorio ocupa 7,2 GB); con overhead de activaciones y caché KV, se recomienda al menos 12-16 GB para contextos de 4.096 tokens.
- GPU recomendadas: A100 40GB u H100 para entrenamiento o evaluación a gran escala; para inferencia, RTX 4090 (24 GB) o RTX 3090 (24 GB) son suficientes en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más en bf16; con cuantización a 8 bits o 4 bits cabría en GPUs de 8-12 GB, aunque no se distribuyen pesos cuantizados.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (previa conversión a GGUF), y transformers con LlamaFactory para evaluación. No se documentan configuraciones oficiales.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IL (este) | 3,6B | 4.096 (entrenamiento) | Agente WebShop | llama3.2 | Hugging Face, 34 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (nativo) | Propósito general instruct | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de agente WebShop de referencia (p. ej., los de verl-agent) | no disponible | no disponible | Agente WebShop | no disponible | no disponible |

La comparación con alternativas de la misma categoría (agentes WebShop) no está disponible en la información proporcionada; el autor solo menciona verl-agent como referencia para la construcción del conjunto de test.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado exclusivamente sobre filas expertas de WebShop; su rendimiento fuera de ese entorno no está evaluado y probablemente sea deficiente.
- Métrica optimista: no hay conjunto de validación separado, y los checkpoints se compararon sobre el mismo test, por lo que el 38,7% de éxito sobreestima la generalización.
- Desajuste entre entrenamiento y test: las filas de entrenamiento provienen de demostraciones humanas sobre el catálogo completo, mientras que el test usa objetivos sintéticos sobre un catálogo de 1.000 productos.
- Checkpoint incompleto: los pesos corresponden a la actualización 4.500 de 5.248; el schedule no finalizó y no se incluye el estado del optimizador.
- Idiomas no declarados: no se especifican idiomas soportados, lo que impide garantizar un comportamiento multilingüe fiable.
- Riesgo de alucinación: al ser un modelo de 3B parámetros ajustado para imitación, puede generar acciones o textos plausibles pero incorrectos dentro del entorno.
- Sesgos: no se documentan análisis de sesgos; hereda los de la base Llama 3.2 3B Instruct.
- Licencia: la licencia comunitaria llama3.2 impone condiciones para uso comercial y requiere cumplir la política de uso aceptable de Meta; conviene revisarla antes de cualquier despliegue en producción.
- Sin datos de benchmarks generales ni de cuantización: no hay evidencia publicada sobre su calidad fuera de WebShop.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IL_bs4_IL.4500.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper de la metodología: Agent Learning via Early Experience (Zhang et al.), arXiv 2510.08558 — https://arxiv.org/abs/2510.08558
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Framework de entrenamiento: LlamaFactory — https://github.com/hiyouga/LLaMA-Factory
- Entorno de evaluación de referencia: verl-agent — https://github.com/langfengQ/verl-agent
