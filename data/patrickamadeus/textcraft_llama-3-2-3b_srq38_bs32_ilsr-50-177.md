# patrickamadeus/textcraft_Llama-3.2-3B_SRq38_bs32_ILSR.50.177

## Resumen

textcraft_Llama-3.2-3B_SRq38_bs32_ILSR.50.177 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado como agente para TextCraft, un entorno de texto basado en recetas de Minecraft en el que el agente debe planificar y ejecutar acciones multi-paso. No se trata de un modelo de propósito general, sino de un checkpoint experimental de investigación sobre aprendizaje de agentes mediante "experiencia temprana" (early experience), siguiendo el método de Zhang et al. (arXiv 2510.08558).

El entrenamiento combina 2.992 pasos expertos liberados del dataset osunlp/early-experience con 2.657 filas de reflexión generadas por Qwen3.8-27B a partir de resultados reales de acciones alternativas del modelo base. El checkpoint publicado corresponde a la actualización 50 de un calendario de 177 actualizaciones, lo que equivale a 0,28 épocas sobre 5.649 filas de entrenamiento. El resultado declarado por el autor es una tasa de éxito del 38,2% en un conjunto de test de 170 objetivos de TextCraft sin trayectoria de entrenamiento liberada.

Por su naturaleza, es un artefacto de investigación con muy poca tracción (33 descargas, 0 likes) y sin documentación de benchmarks estándar. Su interés radica en el método de destilación de reflexiones y en la reproducibilidad del pipeline de ajuste fino con LlamaFactory y DeepSpeed, no en su uso como modelo de producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 (3,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento); contexto nativo del base no especificado en la información disponible |
| Tipos de cuantizacion | no disponible (repo solo con safetensors en bf16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repo | 7,2 GB |
| Framework de entrenamiento | LlamaFactory (SFT, full parameters, bf16, gradient checkpointing) |
| Hardware de entrenamiento | 4 x A100 40GB, DeepSpeed ZeRO-2 |
| Optimizador | paged AdamW 8-bit, lr 5e-06, cosine con 3% warmup, seed 0 |
| Batch | 32 filas por actualización (8 por GPU) |
| Checkpoint | actualización 50 de 177 (0,28 épocas sobre 5.649 filas) |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only de 3,6B parámetros con atención causal estándar. El ajuste es completo (todos los parámetros), en bf16, con gradient checkpointing y DeepSpeed ZeRO-2 sobre 4 A100 de 40GB. La pérdida se calcula sobre cada turno del asistente en cada fila, de modo que en filas multi-turno cada respuesta es objetivo de entrenamiento. El batch es de 32 filas por actualización (8 por GPU), con longitud máxima de 4.096 tokens, optimizador paged AdamW 8-bit, learning rate 5e-06, schedule cosine con 3% de warmup y semilla 0.

Los datos de entrenamiento son 5.649 filas en total: 2.992 pasos expertos liberados del split `textcraft/` de osunlp/early-experience (374 trayectorias expertas de AgentTraj-L de AgentGym, una fila por paso) más 2.657 filas de reflexión escritas por Qwen3.8-27B. Para generar estas reflexiones, el modelo base propuso acciones alternativas en cada estado experto, cada una se ejecutó en el entorno y Qwen3.8-27B (sin modo thinking) redactó tres reflexiones por estado con el prompt de la sección 4.3 del paper. Se conservó una reflexión si era completa, evitaba las palabras prohibidas del release y llevaba al modelo base a la acción experta; se usó la primera válida y se descartó el estado si ninguna lo era. El dataset resultante está en patrickamadeus/early-experience-srr_Qwen3.8-27B. El método sigue "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558).

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a planificación de acciones en entornos de texto.
- Ejecución de tareas de agente en TextCraft: interpretar el estado del entorno, elegir acciones (obtener, fabricar, etc.) y encadenarlas hasta cumplir un objetivo.
- Aprendizaje por reflexión: el modelo ha sido entrenado con reflexiones sobre acciones alternativas, lo que favorece la corrección de trayectorias.
- Soporte de conversaciones multi-turno con hasta 4.096 tokens de contexto de entrenamiento.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo thinking explícito en la información disponible.
- Capacidades multilingües: no documentadas; el entrenamiento se limita a datos de TextCraft en inglés.

## Casos de uso

- Investigación en aprendizaje de agentes: reproducir o extender el pipeline de early experience con reflexiones destiladas de un modelo mayor (Qwen3.8-27B) sobre un modelo pequeño (3B), comparando tasas de éxito en TextCraft.
- Evaluación de métodos de destilación de reflexiones: usar el checkpoint como referencia para medir cuánto aporta la mezcla de filas de reflexión frente a solo pasos expertos.
- Baseline para entornos tipo TextCraft: servir como punto de partida para experimentos con planificadores simbólicos o agentes basados en búsqueda en el mismo entorno.
- Estudio de checkpoints intermedios: al publicarse la actualización 50 de 177, permite analizar la evolución del rendimiento a lo largo del entrenamiento.
- Ajuste fino posterior sobre tareas de agente: al ser un full fine-tune de Llama-3.2-3B-Instruct, puede reutilizarse como inicialización para dominios con estructura similar de acciones y estados.
- Docencia y divulgación: ejemplo compacto y reproducible de SFT con LlamaFactory y DeepSpeed ZeRO-2 en 4 A100, útil para explicar pipelines de entrenamiento de agentes.

## Benchmarks y rendimiento

El único dato publicado por el autor es la tasa de éxito en el conjunto de test de TextCraft: 170 objetivos sin trayectoria de entrenamiento, un episodio por objetivo, máximo 20 rondas, temperatura 0,4 y top-p 1,0. El autor advierte que no hay conjunto de validación separado y que los checkpoints se comparan sobre el mismo test, por lo que la puntuación del mejor checkpoint es optimista.

| Metrica | Valor | Conjunto |
|---|---|---|
| Tasa de éxito | 38,2% | 170 objetivos TextCraft held-out, 20 rondas, temp 0,4, top-p 1,0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo para pesos, más overhead de activaciones y KV cache; con 4.096 tokens de contexto conviene reservar 10-12 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, alrededor de 2 GB. No se distribuyen GGUF en el repo, por lo que habría que convertir los safetensors.
- GPU recomendadas: A100 40GB u H100 para entrenamiento o inferencia de referencia; RTX 4090 (24 GB), RTX 3090 (24 GB) y RTX 4080 (16 GB) son suficientes para inferencia en bf16 o cuantizada.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores con cuantización 8/4 bits; en bf16 requiere al menos 12-16 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras conversión a GGUF, y transformers con el tokenizer de Llama 3.2.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_SRq38_bs32_ILSR.50.177 | 3,6B | 4.096 (entrenamiento) | Agente TextCraft (early experience) | llama3.2 | Hugging Face, 33 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (nativo) | Propósito general, instrucciones | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1B | 32K | Propósito general, multilingüe | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128K | Propósito general, razonamiento | MIT | Hugging Face |

La comparación directa con los modelos de propósito general no es homogénea: este checkpoint está especializado en un único entorno y no se han publicado evaluaciones en benchmarks generales. Frente al Llama-3.2-3B-Instruct base, la diferencia principal es el ajuste completo sobre datos de TextCraft y la ventana efectiva de 4.096 tokens usada en entrenamiento.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado exclusivamente para TextCraft; su rendimiento fuera de ese entorno no está evaluado y probablemente sea inferior al del base.
- Sin conjunto de validación: el autor reconoce que la tasa de éxito del 38,2% es optimista porque los checkpoints se seleccionan sobre el mismo test.
- Checkpoint intermedio: corresponde a la actualización 50 de 177; no es el modelo final del calendario de entrenamiento.
- Riesgo de alucinación: como todo modelo de 3B ajustado, puede generar acciones o estados inexistentes en el entorno; no se han publicado evaluaciones de robustez.
- Sesgos: no documentados; hereda los del modelo base Llama-3.2-3B-Instruct y los de los datos de TextCraft.
- Idiomas: no se documenta soporte multilingüe; el entrenamiento se limita a datos en inglés.
- Licencia: Llama 3.2 Community License, con restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); revisar los términos antes de cualquier despliegue en producción.
- Estado del repo: solo se publican pesos, sin estado del optimizador; no se incluyen archivos GGUF ni cuantizaciones listas para usar.
- Madurez: 33 descargas y 0 likes indican un artefacto de investigación sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_SRq38_bs32_ILSR.50.177
- Dataset de reflexiones: https://huggingface.co/datasets/patrickamadeus/early-experience-srr_Qwen3.8-27B
- Dataset base: https://huggingface.co/datasets/osunlp/early-experience
- Paper del método: https://arxiv.org/abs/2510.08558 (Zhang et al., "Agent Learning via Early Experience")
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
