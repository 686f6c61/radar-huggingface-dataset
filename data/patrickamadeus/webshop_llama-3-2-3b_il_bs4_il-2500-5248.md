# patrickamadeus/webshop_Llama-3.2-3B_IL_bs4_IL.2500.5248

## Resumen

webshop_Llama-3.2-3B_IL_bs4_IL.2500.5248 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado como agente para el entorno WebShop, un benchmark de compras electrónicas en el que el agente debe navegar por un catálogo de productos, buscar artículos y completar pedidos a partir de instrucciones en lenguaje natural. Se trata de un checkpoint intermedio: los pesos corresponden a la actualización 2.500 de un plan de 5.248 actualizaciones, lo que equivale a 0,64 épocas sobre 15.678 filas de entrenamiento.

El entrenamiento se realizó con LlamaFactory mediante supervisión de ajuste fino (SFT) sobre las filas expertas del conjunto de datos osunlp/early-experience, siguiendo la metodología "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558). El resultado reportado por el autor es una tasa de éxito del 8,6% en un conjunto de prueba de 256 episodios generados con semillas a partir de 1000, sobre un catálogo de 1.000 productos y con un máximo de 15 pasos por episodio.

El modelo es relevante como artefacto de investigación para quienes estudian el aprendizaje por imitación en agentes LLM y la transferencia de políticas de navegación web, más que como modelo de propósito general. Su tamaño de 3.600 millones de parámetros lo hace manejable en hardware de consumo, aunque su licencia Llama 3.2 y su naturaleza de checkpoint intermedio limitan su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento; contexto nativo de Llama 3.2 3B: 128K tokens, no confirmado para este ajuste) |
| Tipos de cuantizacion | no disponible (repo solo con safetensors en bf16) |
| Idiomas soportados | no disponibles (el modelo base soporta principalmente inglés y varios idiomas, no confirmado para este ajuste) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repo | 7,2 GB |
| Checkpoint | Actualización 2.500 de 5.248 (0,64 épocas) |
| Dataset de entrenamiento | osunlp/early-experience (webshop/), 15.678 filas expertas |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.2 de 3.000 millones de parámetros en su variante Instruct, un transformer decoder-only con atención por grupos (GQA) y activaciones SwiGLU, entrenado originalmente por Meta con datos multilingües y ajuste por instrucciones. Sobre esta base se aplicó un ajuste fino completo de todos los parámetros (no LoRA ni adaptadores), en precisión bf16 y con checkpointing de gradientes, usando LlamaFactory como framework de SFT.

El entrenamiento utilizó 4 GPU A100 de 40 GB con DeepSpeed ZeRO-2 en paralelo de datos, optimizador paged AdamW de 8 bits, tasa de aprendizaje 1e-05 con schedule coseno y 3% de warmup, semilla 0, batch de 4 filas por actualización (una por GPU) y longitud máxima de 4.096 tokens. La función de pérdida se calcula sobre cada turno del asistente en las filas multiturno, de modo que todas las respuestas del agente son objetivos de entrenamiento. Los datos provienen de las demostraciones humanas expertas del conjunto WebShop publicado en osunlp/early-experience (15.678 filas), y el autor indica que no se incluyó estado del optimizador en el repositorio, solo pesos. No se reporta uso de RLHF, DPO ni decodificación especulativa en la información disponible.

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Llama 3.2 3B Instruct.
- Navegación de entornos web simulados: el modelo está especializado en el entorno WebShop, donde genera acciones de búsqueda, selección de productos y finalización de compra.
- Razonamiento multi-paso dentro de un episodio de hasta 15 pasos, con observaciones del entorno y acciones del agente.
- Aprendizaje por imitación de políticas expertas: reproduce el estilo de las demostraciones humanas del dataset early-experience.
- Soporte de tool calling / function calling: no confirmado específicamente para este ajuste, aunque el modelo base Llama 3.2 Instruct lo soporta.
- Capacidades multilingües: no confirmadas para este ajuste; el modelo base tiene soporte multilingüe limitado.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en aprendizaje por imitación de agentes: el modelo sirve como política de referencia para comparar variantes de SFT, checkpoints intermedios y métodos de early experience en WebShop, ya que el autor publica el checkpoint en la actualización 2.500 de 5.248 para estudiar la curva de aprendizaje.
- Evaluación de agentes de compra electrónica: se puede desplegar en el entorno WebShop con 1.000 productos y objetivos sintéticos para medir tasa de éxito, número de pasos y calidad de las acciones, replicando el protocolo del autor (semillas 1000+, temperatura 0,4, top-p 1,0, máximo 15 pasos).
- Baseline para ajuste con RL: al ser un checkpoint de SFT, puede utilizarse como inicialización para métodos de refuerzo (PPO, GRPO) sobre WebShop, comparando si el punto intermedio ofrece mejor exploración que el checkpoint final.
- Estudio de sobreajuste y generalización: el autor advierte que no hay conjunto de validación separado, por lo que este modelo permite analizar cómo varía la tasa de éxito entre checkpoints evaluados sobre el mismo conjunto de prueba.
- Generación de trayectorias sintéticas: las respuestas del agente en WebShop pueden recolectarse como datos adicionales para destilación o para ampliar el conjunto de demostraciones expertas.
- Docencia y demostraciones de agentes LLM: su tamaño de 3,6B parámetros permite ejecutarlo en una GPU de consumo para clases prácticas sobre navegación web y planificación con LLM.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| WebShop (256 episodios, semillas 1000+, catálogo 1.000 productos, máx. 15 pasos, temp. 0,4, top-p 1,0) | Tasa de éxito | 8,6% |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor advierte que, al no existir un conjunto de validación separado, la puntuación del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 10-12 GB para secuencias de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (no se publican versiones cuantizadas en el repo, habría que generarlas).
- GPU recomendadas: A100 40GB u H100 para reproducir el entrenamiento; para inferencia basta una RTX 3090, RTX 4090, L4 o A10G.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) sin cuantizar, y en GPUs de 8-12 GB con cuantización 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras conversión a GGUF), Ollama (tras conversión) y transformers con accelerate.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IL_bs4_IL.2500.5248 | 3,6B | 4.096 (entrenamiento) | Agente WebShop (SFT, checkpoint intermedio) | llama3.2 | Hugging Face, 38 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K | Propósito general, instrucciones | llama3.2 | Hugging Face, ampliamente usado |
| Modelos de agente WebShop de referencia (p. ej. los publicados en osunlp/early-experience) | no disponible | no disponible | Agente WebShop | no disponible | no disponible |

No se dispone de datos de rendimiento comparables de otros agentes WebShop en la información proporcionada, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden a la actualización 2.500 de 5.248, no al modelo final; el rendimiento puede no ser representativo del entrenamiento completo.
- Tasa de éxito baja: 8,6% en el conjunto de prueba del autor, insuficiente para uso comercial real en tareas de compra.
- Sin conjunto de validación separado: la puntuación reportada es optimista y no hay garantía de generalización a otros catálogos o distribuciones de objetivos.
- Dominio muy restringido: entrenado solo con filas expertas de WebShop; no es un modelo de propósito general fiable fuera de ese entorno.
- Riesgo de alucinación: heredado de Llama 3.2 3B; puede generar acciones o productos inexistentes en el catálogo.
- Sesgos: no documentados por el autor; se heredan los del modelo base y los de las demostraciones humanas del dataset.
- Idiomas: no confirmados; el entrenamiento se realizó sobre datos en inglés de WebShop, por lo que el rendimiento en castellano es incierto.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos de Meta antes de cualquier despliegue.
- Repositorio sin pipeline declarado ni versiones cuantizadas: requiere conversión manual para despliegue en llama.cpp u Ollama.
- Fecha de creación futura (2026-12-02) en los metadatos de Hugging Face: conviene verificar la integridad y procedencia del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IL_bs4_IL.2500.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset: https://huggingface.co/datasets/osunlp/early-experience
- Paper de metodología: Zhang et al., "Agent Learning via Early Experience", arXiv 2510.08558 (https://arxiv.org/abs/2510.08558)
- Framework de entrenamiento: https://github.com/hiyouga/LLaMA-Factory
- Entorno WebShop (verl-agent): no disponible enlace directo en la información proporcionada
