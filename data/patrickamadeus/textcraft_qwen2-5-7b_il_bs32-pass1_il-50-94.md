# patrickamadeus/textcraft_Qwen2.5-7B_IL_bs32-pass1_IL.50.94

## Resumen

textcraft_Qwen2.5-7B_IL_bs32-pass1_IL.50.94 es un ajuste fino completo del modelo Qwen/Qwen2.5-7B-Instruct publicado por el usuario patrickamadeus en Hugging Face. No se trata de un modelo de propósito general, sino de un checkpoint especializado para la tarea TextCraft, un entorno de tipo agente en el que el modelo debe ejecutar acciones a partir de observaciones textuales (pares estado-acción). El entrenamiento se realizó mediante aprendizaje por imitación (imitation learning) sobre trayectorias expertas, no mediante instrucción conversacional genérica.

El nombre del repositorio codifica la receta de entrenamiento: benchmark textcraft, modelo base Qwen2.5-7B, brazo de aprendizaje por imitación (IL), batch efectivo de 32 filas por paso, y un bloque IL.50.94 que indica que los pesos son una instantánea en el paso 50 de un calendario de 94 actualizaciones del optimizador. Es decir, el checkpoint no ha completado su entrenamiento previsto: representa aproximadamente 0,53 épocas sobre 2.992 trayectorias expertas publicadas.

El modelo conserva la arquitectura y el tamaño del Qwen2.5-7B-Instruct original (7.615.616.512 parámetros reales según los safetensors, 15,2 GB de repositorio) y se distribuye bajo licencia Apache 2.0. Su relevancia es acotada: es un artefacto de investigación para evaluar agentes sobre TextCraft, con 38 descargas y ningún "like", y no debe confundirse con un modelo conversacional listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino completo del modelo base |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento; contexto nativo del base no confirmado en la información) |
| Tipos de cuantizacion | no disponible (repo en safetensors bf16; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (heredados del base Qwen2.5-7B-Instruct, sin confirmación en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only de 7.615 millones de parámetros, y se somete a un ajuste fino completo (no LoRA) con LlamaFactory SFT. La configuración reportada es: learning rate 1e-5, calendario coseno con 3 % de warmup por etapa, precisión bf16, paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El batch efectivo es de 32 filas por actualización del optimizador.

El dato de entrenamiento son 2.992 trayectorias expertas liberadas del entorno TextCraft (osunlp/early-experience, fichero expert_sft.jsonl), con una fila por paso de estado a acción. El checkpoint publicado corresponde al paso 50 de un calendario de 94 pasos, lo que equivale a unas 0,53 épocas sobre ese conjunto. No se reporta uso de RLHF, DPO ni decodificación especulativa; la innovación metodológica es el propio esquema de nomenclatura, que codifica benchmark, modelo, brazo, batch y estado del calendario de entrenamiento en el nombre del repositorio.

## Capacidades

- Ejecución de acciones sobre el entorno TextCraft: dado un estado textual, el modelo produce la siguiente acción del agente.
- Razonamiento multi-paso dentro de episodios de hasta 20 rondas, según la evaluación reportada.
- Aprendizaje por imitación de políticas expertas: reproduce el comportamiento de las trayectorias de referencia.
- Generación de texto y seguimiento de instrucciones heredados del base Qwen2.5-7B-Instruct (no evaluados en esta ficha).
- Soporte de tool calling / function calling: no disponible de forma específica; el modelo está entrenado para el esquema de acciones de TextCraft, no para APIs genéricas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en agentes sobre TextCraft: sirve como política de referencia para comparar estrategias de aprendizaje por imitación frente a aprendizaje por refuerzo en el mismo entorno.
- Evaluación de generalización a objetivos no vistos: el conjunto de test son los 170 objetivos sin trayectoria liberada, por lo que el modelo es adecuado para medir transferencia dentro del benchmark.
- Reproducción de experimentos de ajuste fino: la receta (LlamaFactory, lr 1e-5, bf16, paged AdamW 8-bit) y el nombre codificado permiten replicar el entrenamiento paso a paso.
- Línea base para ablaciones de batch y épocas: al ser una instantánea intermedia (paso 50 de 94), permite estudiar el efecto del número de actualizaciones sobre el éxito en la tarea.
- Estudio de sobreajuste en dominios estrechos: con 2.992 filas y 0,53 épocas, es un caso útil para analizar cuánto dato experto necesita un modelo de 7B para una tarea de agente concreta.
- Docencia y experimentación con agentes textuales: su tamaño de 7B y licencia Apache 2.0 facilitan su uso en entornos académicos con GPU de gama alta de consumo.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| TextCraft (170 objetivos sin trayectoria liberada) | Tasa de exito | 49,4 | 1 episodio por objetivo, 20 rondas, temperatura 0,4, pesos en la actualización 50 de 94 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 15-16 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB para contexto completo de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: aproximadamente 8-9 GB de pesos; en 4 bits, en torno a 4-5 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue concurrente; RTX 4090 (24 GB) para inferencia en bf16 con contexto moderado; RTX 3090/4080 para cuantizado.
- Cabe en GPU de consumo: sí, en RTX 4090 en bf16 y en GPUs de 12-16 GB con cuantización, siempre que se genere una cuantización propia.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF; al ser un transformer Qwen2 estándar, es compatible con el ecosistema habitual.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Qwen2.5-7B_IL_bs32-pass1_IL.50.94 | 7,6B | 4.096 (entrenamiento) | Ajuste por imitación para TextCraft | Apache 2.0 | Hugging Face, 38 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | 32.768 tokens (nativo del base) | Instruct general | Apache 2.0 | Hugging Face, ampliamente usado |
| Modelos de agente para TextCraft (p. ej. variantes de la familia early-experience) | Variable | no disponible | Aprendizaje por imitación o RL sobre el mismo entorno | no disponible | no disponible |

La comparación directa con alternativas del mismo benchmark no está disponible en la información proporcionada; el base Qwen2.5-7B-Instruct es el punto de referencia natural, pero no se han publicado sus resultados en TextCraft dentro de esta ficha.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 50 de 94, por lo que el entrenamiento no ha finalizado y el rendimiento puede no ser el máximo alcanzable con la receta completa.
- Especialización estrecha: el modelo está ajustado para el esquema de acciones de TextCraft; su uso como asistente conversacional general puede degradar el comportamiento del base.
- Riesgo de alucinación: al ser un ajuste por imitación sobre un entorno concreto, puede generar acciones no válidas fuera de la distribución de estados observada.
- Sin datos de sesgos: no se han publicado evaluaciones de sesgo, toxicidad ni seguridad para este checkpoint.
- Idiomas no confirmados: la model card no declara idiomas soportados; se heredan del base pero no están verificados tras el ajuste.
- Contexto limitado a 4.096 tokens en entrenamiento, inferior a la ventana nativa del base.
- Sin cuantizaciones oficiales ni pipeline declarado en Hugging Face, lo que añade trabajo de conversión para despliegue.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluaciones de seguridad desaconseja su despliegue en producción sin auditoría previa.
- Popularidad mínima (38 descargas, 0 likes): no hay validación comunitaria independiente del rendimiento reportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Qwen2.5-7B_IL_bs32-pass1_IL.50.94
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset de trayectorias expertas citado en la model card: osunlp/early-experience (textcraft/expert_sft.jsonl)
- LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
