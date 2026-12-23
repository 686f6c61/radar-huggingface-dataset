# XYR222/belief-opd-alfworld-1.7b-checkpoints

## Resumen

`XYR222/belief-opd-alfworld-1.7b-checkpoints` es un conjunto de checkpoints de destilación on-policy (OPD, *on-policy distillation*) sobre el modelo base Qwen/Qwen3-1.7B, entrenados específicamente para la tarea de agente en el entorno ALFWorld. El autor (XYR222) publica seis ejecuciones independientes de 250 pasos cada una, cada una con checkpoints en los pasos 25, 125 y 250, donde un estudiante Qwen3-1.7B se destila a partir de un profesor congelado Qwen3-32B que puntúa las respuestas generadas por el propio estudiante.

El interés de este repositorio no reside en el modelo en sí, sino en la comparación sistemática de distintas definiciones de contexto de estudiante y profesor: historial completo (H), historial con acciones ejecutadas (I) y variantes de memoria resumida (M1, M2 legacy y M2 emparejada), con y sin resúmenes generados por el profesor. Los resultados en ALFWorld (tareas resueltas sobre 274, 140 vistas y 134 no vistas) muestran diferencias notables entre configuraciones, lo que convierte al repositorio en un material de referencia para investigar cómo afecta la gestión de contexto a la destilación de agentes.

El repositorio ocupa 73,2 GB, no declara licencia ni idiomas soportados, y requiere autenticación para su descarga. Cada subcarpeta de modelo es una exportación independiente para inferencia con Transformers, sin estado del optimizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) |
| Parametros totales | 1,7 mil millones (modelo base Qwen/Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (exportación Transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por destilación on-policy del Qwen3-1.7B, un transformer decoder-only de 1,7 mil millones de parámetros. El procedimiento de entrenamiento utiliza un profesor congelado Qwen3-32B que puntúa exactamente la respuesta muestreada por el estudiante, de modo que la señal de destilación se calcula sobre la política del propio estudiante y no sobre datos offline. Se realizaron seis ejecuciones de 250 pasos en hardware Helios con dos nodos GH200, cada una variando la definición de contexto del estudiante y del profesor.

Las variantes de contexto son: H (historial completo de usuario y asistente más el turno actual), I (historial de usuario completo pero cada respuesta histórica del asistente se reduce a la acción ejecutada), M (memoria resumida que se refresca cada seis turnos completos, con resúmenes generados por el profesor en M2 o por el estudiante en M1) y las variantes legacy, emparejada y raw de M. En las ejecuciones M2 el profesor redacta resúmenes factuales con un prompt específico que prohíbe inventar hechos o predecir observaciones futuras; en HI-explicit se añade al prompt del actor la instrucción de escribir el razonamiento antes de emitir la acción, con el modo de pensamiento nativo desactivado.

## Capacidades

- Generación de texto y razonamiento orientado a agentes en entornos de texto.
- Toma de decisiones secuenciales en ALFWorld: navegación, manipulación de objetos y cumplimiento de tareas domésticas.
- Soporte de contexto largo mediante historial completo o resúmenes de memoria (hasta 250 pasos de entrenamiento con ventanas de seis turnos).
- Razonamiento explícito en la variante HI-explicit, que emite el razonamiento antes de la acción.
- Capacidad multilingüe: no disponible (no declarada).
- Tool calling / function calling: no disponible (no declarado).
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Investigación en destilación on-policy para agentes: el repositorio permite comparar directamente seis configuraciones de contexto de estudiante y profesor sobre la misma tarea y el mismo modelo base, lo que facilita estudiar el efecto de la memoria resumida en la calidad de la política destilada.
- Evaluación de gestión de contexto en agentes de texto: las variantes H, I y M ofrecen puntos de comparación controlados para medir cómo la compresión de historial afecta a la tasa de éxito en tareas de 274 episodios.
- Desarrollo de agentes domésticos simulados: el checkpoint HI-explicit (126/274 tareas resueltas) puede servir como política base para entornos tipo ALFWorld donde se requiera razonamiento explícito antes de actuar.
- Reproducción de experimentos de memoria con resúmenes: las variantes M2 legacy y M2 raw permiten reproducir el efecto de resúmenes generados por profesor con y sin límite de tokens (256 frente a sin tope), con resultados de 139 y 130 tareas resueltas respectivamente.
- Estudio de la brecha entre contextos de estudiante y profesor: las ejecuciones HI (estudiante H, profesor I) cuantifican el coste de destilar con un contexto de profesor más pobre que el del estudiante (100 frente a 126 tareas en HI-explicit).
- Punto de partida para ajuste fino posterior en tareas de planificación: al ser exportaciones Transformers estándar, los checkpoints pueden cargarse con `AutoModelForCausalLM` y continuar el entrenamiento con datos propios de ALFWorld u otros entornos.

## Benchmarks y rendimiento

Los resultados publicados corresponden a tareas resueltas en ALFWorld sobre 274 episodios (140 vistos y 134 no vistos), evaluados en el paso 250 salvo indicación contraria.

| Ejecucion | Contexto estudiante / profesor | Resultado ALFWorld (paso 250) |
|---|---|---|
| HH | H / H | 91 (40 vistos + 51 no vistos); repeticiones: 94, 98 |
| HM2-raw | H / M2 emparejada | 132 (57 + 75); M1 estudiante: 112; M2 profesor: 113 |
| M2M2-legacy | M2 legacy / M2 legacy | 139 (72 + 67); H: 100; M2 JSON emparejada: 148 (256 tokens), 146 (sin tope) |
| M2M2-raw | M2 emparejada / M2 emparejada | 130 (60 + 70); M1 estudiante: 113; H: 97 |
| HI-original | H / I | 100 (48 + 52); I: 91 |
| HI-explicit | H / I | 126 (57 + 69); I: 119 (52 + 67) |

Resultados intermedios de HH: paso 25 con H = 26 (9 + 17); paso 125 con H = 70 (36 + 34). El resto de evaluaciones intermedias no están reportadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; para un modelo de 1,7 mil millones de parámetros en fp16 se sitúa habitualmente en torno a 3,4 GB de pesos más overhead de contexto y KV cache, pero el autor no publica cifras.
- GPU recomendadas: no disponible; el entrenamiento se realizó en Helios con dos nodos GH200.
- Compatibilidad con GPU de consumo: no confirmada por el autor; por tamaño de parámetros, los checkpoints de 1,7B son candidatos razonables para GPU de consumo con cuantización, pero no hay datos publicados.
- Opciones de despliegue: Transformers (`AutoModelForCausalLM.from_pretrained` con `subfolder`), según la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| belief-opd-alfworld-1.7b (este) | 1,7B | no disponible | 91-148 / 274 segun variante | no disponible | Hugging Face, requiere autenticacion |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3-32B (profesor) | 32B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de resultados de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa se limita al tamaño y al papel de cada modelo en el pipeline de destilación.

## Limitaciones y advertencias

- Licencia no declarada: no se especifican términos de uso comercial ni restricciones, lo que impide asumir su uso en producción sin consultar al autor.
- Idiomas no declarados: no hay garantía de comportamiento multilingüe más allá del modelo base.
- Especialización estrecha: los checkpoints están entrenados exclusivamente para ALFWorld; su rendimiento fuera de ese entorno no está evaluado.
- Requiere autenticación para descargar los pesos, lo que condiciona la reproducibilidad y el despliegue automatizado.
- Repositorio de 73,2 GB con seis ejecuciones y tres checkpoints cada una; es necesario seleccionar la subcarpeta concreta (`subfolder="HI-explicit/step-250"`, por ejemplo) para cargar un modelo.
- Los resultados varían notablemente entre variantes de contexto (de 91 a 148 tareas resueltas), por lo que la elección de checkpoint afecta de forma crítica al rendimiento.
- Riesgo de alucinación en las tareas de agente: la model card advierte explícitamente en el prompt de resumen contra inventar hechos o predecir observaciones futuras, lo que indica que el modelo puede incurrir en ese comportamiento.
- No se publican evaluaciones intermedias completas ni datos de sesgo; la información disponible es insuficiente para caracterizar sesgos sistemáticos.

## Enlaces

- Hugging Face: https://huggingface.co/XYR222/belief-opd-alfworld-1.7b-checkpoints
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
