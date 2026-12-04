# patrickamadeus/alfworld_Llama-3.2-3B_IL_bs16_IL.5234.5234

## Resumen

`alfworld_Llama-3.2-3B_IL_bs16_IL.5234.5234` es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario patrickamadeus en Hugging Face, orientado a la resolución de tareas de agente en el entorno ALFWorld (manipulación de objetos en mundos domésticos simulados mediante instrucciones en lenguaje natural). No se trata de un modelo de propósito general, sino de un artefacto de investigación que encapsula un experimento de aprendizaje por imitación sobre trayectorias expertas.

El modelo parte de la arquitectura Llama 3.2 de 3B parámetros (3.606.752.256 pesos según los safetensors del repositorio) y se entrena con supervisión completa sobre 21.335 filas expertas del conjunto `osunlp/early-experience`, derivadas de las partidas de entrenamiento de ALFWorld. El checkpoint publicado corresponde a la actualización 5.234 de un calendario de 5.234, es decir, el entrenamiento completó las 3,93 épocas previstas.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de un agente de imitación en ALFWorld con una tasa de éxito reportada del 79,7% sobre 128 episodios del split `valid_seen`, y como punto de partida para quienes investigan el método "Agent Learning via Early Experience" (arXiv 2510.08558). No está pensado para uso conversacional general ni para producción fuera del dominio de agentes domésticos simulados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento; la del modelo base Llama 3.2 es mayor, pero no se documenta aquí) |
| Tipos de cuantizacion | no disponible (el repositorio solo incluye safetensors en bf16) |
| Idiomas soportados | no disponible (el modelo base soporta varios idiomas, pero el ajuste está orientado a instrucciones en inglés de ALFWorld) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repositorio | 7,2 GB |
| Framework de entrenamiento | LlamaFactory (SFT, parámetros completos, bf16, gradient checkpointing) |
| Hardware de entrenamiento | 4 x A100 40 GB, DeepSpeed ZeRO-2 |
| Optimizador | paged AdamW 8-bit, lr 1e-05, cosine con 3% warmup, seed 0 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Llama 3.2, sin modificaciones estructurales respecto al base. El ajuste es supervisado de parámetros completos (no LoRA) sobre 21.335 filas expertas del conjunto `osunlp/early-experience`, correspondientes a las partidas de entrenamiento de ALFWorld y construidas a partir de los walkthroughs dorados integrados en el propio entorno. La pérdida se calcula sobre cada turno del asistente en filas multiturno, de modo que todas las respuestas del agente son objetivos de entrenamiento.

El entrenamiento se ejecutó con LlamaFactory en bf16, gradient checkpointing y DeepSpeed ZeRO-2 sobre 4 A100 de 40 GB, con batch de 16 filas por actualización (4 por GPU) y longitud máxima de 4.096 tokens. Se completaron 5.234 actualizaciones (3,93 épocas), con checkpoints cada 500 pasos y el final. El método subyacente es "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que entrena al agente por imitación de trayectorias expertas antes de cualquier fase de refuerzo. No se documenta RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento de agente en el dominio de ALFWorld: interpretar instrucciones de tareas domésticas y emitir acciones válidas del entorno.
- Planificación multi-paso: el modelo produce secuencias de acciones (hasta 50 pasos por episodio en la evaluación) para completar tareas como localizar, coger, calentar o limpiar objetos.
- Seguimiento de instrucciones en lenguaje natural dentro de un vocabulario de acciones y observaciones acotado por el simulador.
- Aprendizaje por imitación de trayectorias expertas: reproduce estrategias de los walkthroughs dorados.
- Capacidades generales heredadas del base Llama-3.2-3B-Instruct (generación, código, matemáticas básicas), aunque el ajuste no las preserva necesariamente y no se han evaluado.
- Tool calling / function calling: no documentado específicamente para este checkpoint; el formato de acciones de ALFWorld es un protocolo textual propio, no el de function calling estándar.
- Multilingüismo: no evaluado; el entrenamiento usa instrucciones en inglés del entorno ALFWorld.

## Casos de uso

- Investigación en agentes de imitación: servir como baseline reproducible de SFT sobre ALFWorld para comparar con métodos de refuerzo o de "early experience"; el checkpoint final y las métricas (79,7% en `valid_seen`) permiten replicar el experimento.
- Evaluación de entornos de agente: usar el modelo como agente de referencia al desarrollar o depurar simuladores tipo ALFWorld, verificando que el entorno produce observaciones y recompensas consistentes.
- Estudio de currículos de datos expertos: analizar cómo varía la tasa de éxito al entrenar con subconjuntos de las 21.335 filas expertas, usando este checkpoint como punto de comparación.
- Destilación y arranque en frío: emplear el modelo como política inicial para fases posteriores de RL o para generar trayectorias sintéticas que alimenten otros entrenamientos.
- Pruebas de robustez de agentes: medir la degradación del éxito con distintas temperaturas, longitudes de episodio o variaciones de instrucciones, dado que el autor documenta la configuración exacta de evaluación (temperatura 0,4, top-p 1,0, 50 pasos).
- Docencia y demostraciones: ilustrar en un curso o tutorial el flujo completo de un agente textual (observación → acción → recompensa) con un modelo de 3B que cabe en una sola GPU de 40 GB.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| ALFWorld `valid_seen` | Tasa de exito | 79,7% | 128 episodios, maximo 50 pasos, temperatura 0,4, top-p 1,0 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor advierte que la selección del mejor checkpoint se hizo sobre el mismo conjunto de test, por lo que la cifra de 79,7% es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB de pesos, más overhead de activaciones y caché KV; en la práctica, unos 10-12 GB para contextos de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, unos 2,5 GB (cuantizaciones no publicadas por el autor, pero convertibles con herramientas estándar).
- GPU recomendadas: A100 40 GB u H100 para reproducir el entrenamiento; para inferencia basta una RTX 4090 (24 GB), L40S o A10G.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y superiores en bf16; en GPUs de 8 GB requiere cuantización a 4 bits.
- Opciones de despliegue: vLLM y TGI para serving con safetensors; llama.cpp y Ollama tras conversión a GGUF; el formato de acciones de ALFWorld exige un wrapper de prompt personalizado.
- Latencia y throughput: no disponibles; no se documentan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_IL (este) | 3,6B | 4.096 (entrenamiento) | Agente ALFWorld por imitación | llama3.2 | Hugging Face, 31 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (según model card del base) | Propósito general, instrucciones | llama3.2 | Hugging Face, ampliamente usado |
| Agentes ALFWorld con RL (p. ej., variantes de verl-agent) | variable | variable | Agente ALFWorld con refuerzo | variable | Repositorios de investigación |

No se dispone de datos de benchmarks comparativos directos entre este checkpoint y otras variantes de agente ALFWorld en la información proporcionada; la comparación con el base Llama-3.2-3B-Instruct no es significativa porque este último no está ajustado a la tarea.

## Limitaciones y advertencias

- Sesgos: no evaluados; el modelo hereda los del base Llama-3.2-3B-Instruct y los del corpus de walkthroughs de ALFWorld, que reflejan un entorno doméstico sintético en inglés.
- Riesgo de alucinación: alto fuera del dominio; el modelo puede emitir acciones no válidas o texto libre en lugar de comandos del entorno si el prompt no sigue el formato de entrenamiento.
- Limitación de contexto: el ajuste se hizo con longitud máxima de 4.096 tokens; episodios con historiales más largos pueden degradar el rendimiento.
- Limitación de idioma: entrenado con instrucciones en inglés de ALFWorld; el comportamiento en castellano no está evaluado.
- Sesgo de selección de checkpoint: el autor reconoce que no hay conjunto de validación separado y que el mejor checkpoint se eligió sobre el mismo test, por lo que el 79,7% es una estimación optimista.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial y de atribución; es necesario revisar los términos de la Llama 3.2 Community License antes de cualquier despliegue.
- Uso en producción: no recomendado fuera de investigación; es un artefacto de un experimento concreto, sin pipeline declarado ni garantías de mantenimiento.
- El repositorio incluye solo pesos; no se publica el estado del optimizador ni los datos procesados, lo que limita la reproducibilidad exacta del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IL_bs16_IL.5234.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper del método (Agent Learning via Early Experience): https://arxiv.org/abs/2510.08558
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Repositorio de evaluación mencionado (verl-agent): no disponible como enlace directo en la información proporcionada
