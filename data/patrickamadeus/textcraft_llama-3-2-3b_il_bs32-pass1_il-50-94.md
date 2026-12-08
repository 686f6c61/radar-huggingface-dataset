# patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32-pass1_IL.50.94

## Resumen

textcraft_Llama-3.2-3B_IL_bs32-pass1_IL.50.94 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en TextCraft, un entorno de tareas basadas en texto en el que el modelo debe ejecutar acciones (recetas de crafteo) a partir de objetivos expresados en lenguaje natural. Se trata, por tanto, de un modelo de investigación orientado a imitación de comportamiento experto (imitation learning) y no de un modelo conversacional de propósito general.

El entrenamiento parte de 2.992 trayectorias expertas del conjunto osunlp/early-experience (textcraft/expert_sft.jsonl), con una fila por paso de decisión (estado -> acción). El checkpoint publicado corresponde al paso 50 de un calendario de 94 pasos, es decir, aproximadamente 0,53 épocas sobre esos datos, lo que indica que los pesos son una instantánea tomada a mitad del entrenamiento y no un modelo final convergido.

Con 3.606.752.256 parámetros reales en safetensors y un repositorio de 7,2 GB, el modelo es relevante para quienes investigan agentes basados en LLM en entornos de planificación y ejecución de acciones, así como para estudiar el efecto del número de pasos de imitación en el rendimiento de tareas específicas. Su licencia llama3.2 y su naturaleza de derivado de Llama 3.2 condicionan su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo del modelo base |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento); contexto nativo del modelo base no especificado en la información disponible |
| Tipos de cuantizacion | no disponible (el repositorio solo contiene safetensors en bf16) |
| Idiomas soportados | no disponible (heredados del modelo base Llama 3.2, no declarados por el autor) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Llama 3.2, con 3.606.752.256 parámetros, inicializado desde meta-llama/Llama-3.2-3B-Instruct y sometido a un ajuste fino completo (no LoRA ni adaptadores). El entrenamiento se realizó con LlamaFactory en modo SFT, con learning rate 1e-5, scheduler coseno con un 3 % de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

La etapa documentada es de imitation learning sobre filas (estado -> acción) de 2.992 trayectorias expertas del conjunto textcraft/expert_sft.jsonl, con un tamaño de lote efectivo de 32 filas por paso. El checkpoint publicado es el paso 50 de 94, equivalente a 0,53 épocas sobre dichas filas; según la propia convención de nombres del autor, al ser los dos números distintos (50 frente a 94), los pesos son una instantánea intermedia y no el resultado de un calendario completado. No se documentan etapas de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Ejecución de acciones en el entorno TextCraft: el modelo genera la siguiente acción a partir del estado actual y el objetivo, siguiendo el formato de las trayectorias expertas.
- Planificación multi-paso: las evaluaciones se realizan con 20 rondas por episodio, por lo que el modelo está entrenado para cadenas de decisiones encadenadas.
- Razonamiento sobre recetas y dependencias: capacidad implícita de manejar relaciones entre ingredientes y objetos del juego de texto.
- Generación de texto y comprensión de instrucciones: heredadas del modelo base Llama-3.2-3B-Instruct.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada; el formato de acciones de TextCraft no equivale a un protocolo de function calling estándar.
- Capacidades multilingües: no declaradas por el autor; dependen del modelo base.
- Modo de razonamiento extendido (thinking), visión o audio: no disponibles.

## Casos de uso

- Investigación en imitation learning: reproducir y extender el experimento comparando checkpoints intermedios (paso 50 frente al paso 94) para estudiar cómo evoluciona la tasa de éxito con el número de actualizaciones.
- Evaluación de agentes en entornos de texto: usar el modelo como política de referencia en TextCraft para medir la brecha frente a políticas expertas o frente a modelos de mayor tamaño.
- Estudio de ajuste fino completo en modelos pequeños: analizar el impacto de un full fine-tune con lr 1e-5 y bf16 sobre un modelo de 3B en una tarea estrecha, como base para comparar con enfoques LoRA.
- Generación de trayectorias sintéticas: emplear el modelo para producir episodios adicionales en TextCraft que puedan filtrarse y reutilizarse como datos de entrenamiento.
- Línea base en pipelines de evaluación de agentes: integrar el modelo como baseline en un banco de pruebas junto con otros modelos y entornos, dado su formato de pesos estándar safetensors.
- Experimentos de planificación con contexto limitado: probar el efecto de recortar el historial a 4.096 tokens en la calidad de la planificación multi-paso en tareas de crafteo.

## Benchmarks y rendimiento

El autor reporta un único resultado en la model card: evaluación en TextCraft sobre los 170 objetivos sin trayectoria publicada, un episodio por objetivo, 20 rondas y temperatura 0,4.

| Benchmark | Condicion | Resultado |
|---|---|---|
| TextCraft (170 objetivos sin trayectoria) | 1 episodio por objetivo, 20 rondas, temperatura 0,4, pesos en la actualización 50 de 94 | 45,3 de éxito |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks en la información disponible, ni comparaciones numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 7,2 GB solo para pesos, más memoria para el contexto y el estado del optimizador si se entrena; para inferencia con 4.096 tokens de contexto conviene reservar 10-12 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, en torno a 2,5 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100 (40/80 GB) o H100 para entrenamiento o evaluación a gran escala; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para inferencia en bf16.
- GPU de consumo: cabe en tarjetas con 12 GB o más en bf16 y en tarjetas de 8 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF; el repositorio solo distribuye safetensors, por lo que la conversión es responsabilidad del usuario.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_IL_bs32-pass1_IL.50.94 | 3,6 B | 4.096 (entrenamiento) | TextCraft, imitation learning | llama3.2 | Hugging Face, 39 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K (modelo base) | Conversacional general | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de la familia Qwen2.5 de 3-4 B | no disponible en la información proporcionada | no disponible | General | no disponible | no disponible |

La comparación cuantitativa de rendimiento con alternativas no está disponible: el autor solo publica el resultado en TextCraft de su propio checkpoint, sin evaluar el modelo base ni otros modelos bajo el mismo protocolo.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 50 de 94 (0,53 épocas), por lo que no representan un modelo convergido y su rendimiento puede mejorar o degradarse con más entrenamiento.
- Especialización estrecha: el ajuste está orientado a TextCraft; su uso como modelo conversacional general no está validado y probablemente degrade las capacidades originales del modelo base.
- Riesgo de alucinación: en tareas de planificación, el modelo puede generar acciones inválidas o secuencias de crafteo inconsistentes con el estado del entorno.
- Contexto limitado: la longitud máxima de entrenamiento es de 4.096 tokens, muy inferior al contexto nativo de Llama 3.2, lo que puede truncar historiales largos de episodios.
- Idiomas no declarados: el autor no especifica qué idiomas soporta el ajuste; los datos de entrenamiento son trayectorias de un entorno en inglés.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia de Llama 3.2, que impone restricciones y obligaciones de atribución; conviene revisarla antes de cualquier despliegue en producción.
- Sin datos de sesgo ni evaluaciones de seguridad: no se han publicado análisis de sesgos, robustez ni evaluaciones de seguridad.
- Repositorio con muy poca tracción: 39 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni versiones cuantizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32-pass1_IL.50.94
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de trayectorias expertas citado: osunlp/early-experience (textcraft/expert_sft.jsonl), referencia en la model card
- LlamaFactory (framework de entrenamiento citado): https://github.com/hiyouga/LLaMA-Factory
- No se han encontrado en la información proporcionada papers, blogs, repositorios ni demos adicionales asociados a este modelo.
