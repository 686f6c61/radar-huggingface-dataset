# PapaJonas/ucu-hw4-mamaylm-4b-math-lora

## Resumen

ucu-hw4-mamaylm-4b-math-lora es un adaptador LoRA (QLoRA, r=16, lora_alpha=32) entrenado durante 2 épocas sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, un modelo de 4 mil millones de parámetros derivado de la familia Gemma 3. Lo desarrolla el usuario PapaJonas en el contexto de un trabajo académico (ucu-hw4) y su objetivo es especializar el modelo base en la resolución de problemas de matemáticas escolares en ucraniano mediante la técnica de program-of-thought, es decir, forzando al modelo a razonar generando y ejecutando código Python como paso intermedio.

El adaptador se entrena sobre 2.322 ejemplos: 1.122 soluciones verificadas destiladas de Qwen/Qwen3-4B y 1.200 problemas sintéticos verificados por código, diseñados específicamente para reforzar nueve habilidades matemáticas consideradas débiles en el modelo base. El resultado reportado por el autor en el split de validación (306 tareas) es una precisión del 96,08 %, con un 98,88 % en las nueve habilidades objetivo y un 94,93 % en las otras veinte.

Es relevante como ejemplo práctico de especialización eficiente de un modelo pequeño (4B) mediante LoRA para un dominio concreto y un idioma de bajos recursos como el ucraniano, con un coste de entrenamiento bajo y un repositorio de solo 0,2 GB. No obstante, se trata de un artefacto académico con muy poca adopción (31 descargas, 0 likes) y sin licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (base Gemma 3 4B IT) |
| Parametros totales | No disponible para el adaptador; modelo base de 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Gemma 3 4B, no confirmada en la informacion) |
| Tipos de cuantizacion | QLoRA en entrenamiento (cuantizacion del base); formatos de inferencia no disponibles |
| Idiomas soportados | Ucraniano (entrenamiento); idiomas del modelo base no confirmados |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA (r) | 16 |
| lora_alpha | 32 |
| Epocas de entrenamiento | 2 |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MamayLM-Gemma-3-4B-IT-v1.0, un transformer decoder-only de la familia Gemma 3 con 4 mil millones de parámetros, ajustado para instrucciones. El entrenamiento usa QLoRA con rango 16 y alpha 32 durante 2 épocas, lo que mantiene congelados los pesos del modelo base e introduce un conjunto reducido de matrices de bajo rango entrenables.

El dataset combina dos fuentes: 1.122 soluciones verificadas destiladas de Qwen/Qwen3-4B y 1.200 problemas sintéticos verificados por código, orientados a nueve habilidades matemáticas débiles identificadas previamente. La innovación metodológica es el uso de program-of-thought: el modelo aprende a emitir código Python como parte del razonamiento, lo que se refleja en una tasa de uso de la herramienta Python del 28,4 % en validación. No se documentan detalles sobre RLHF, DPO ni composición lingüística más allá del ucraniano.

## Capacidades

- Resolución de problemas de matemáticas escolares en ucraniano, con precisión reportada del 96,08 % en el split de validación.
- Razonamiento program-of-thought: generación de código Python como paso intermedio de cálculo (tasa de uso del 28,4 % en validación).
- Refuerzo específico de nueve habilidades matemáticas débiles (98,88 % de precisión en ese subconjunto).
- Herencia de las capacidades del modelo base Gemma 3 4B IT (generación de texto e instrucciones), no evaluadas de forma independiente en esta ficha.
- Soporte de tool calling, agentes o visión: no disponible en la información proporcionada.
- Capacidades multilingües: solo se documenta ucraniano.

## Casos de uso

- Tutoría de matemáticas escolares en ucraniano: el adaptador está entrenado sobre problemas de ese nivel y ese idioma, por lo que puede resolver ejercicios paso a paso con verificación mediante código Python.
- Generación de soluciones verificables: la tasa de uso de Python (28,4 %) permite integrar el modelo en un pipeline que ejecute el código emitido y valide el resultado numérico antes de mostrarlo al usuario.
- Evaluación automática de ejercicios: dado un problema y una respuesta, el modelo puede reproducir el razonamiento y comprobar el resultado, útil en plataformas educativas.
- Refuerzo de habilidades concretas: al haber sido entrenado contra nueve habilidades débiles identificadas, es adecuado para tareas de práctica focalizada en esos puntos.
- Investigación en especialización eficiente: sirve como referencia reproducible de QLoRA sobre un modelo de 4B para un dominio e idioma concretos.
- Base para nuevos ajustes: al ser un adaptador PEFT ligero (0,2 GB), puede combinarse o continuar entrenándose para otros dominios matemáticos o curriculares.

## Benchmarks y rendimiento

| Modelo | Precision validacion | Precision 9 habilidades debiles | Precision otras 20 habilidades | Tasa uso Python |
|---|---|---|---|---|
| MamayLM_SFT_Full | 0,9608 | 0,9888 | 0,9493 | 0,284 |

Los datos corresponden al split de validación de 306 tareas reportado por el autor. No se han publicado resultados de benchmarks estándar (MMLU, GSM8K, HumanEval) en la información disponible, ni comparaciones con modelos externos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de un adaptador sobre un modelo base de 4B, la inferencia requiere cargar el modelo base completo más el adaptador.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; un modelo de 4B en cuantización de 4 bits suele requerir del orden de 3-4 GB de VRAM, pero este dato no está documentado para este adaptador.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargarse junto al modelo base mediante la librería PEFT; compatibilidad con vLLM, llama.cpp, Ollama o TGI no está documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Prestaciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ucu-hw4-mamaylm-4b-math-lora | Adaptador sobre 4B | No disponible | 96,08 % en validación propia (306 tareas) | No disponible | Hugging Face (31 descargas) |
| Modelo base MamayLM-Gemma-3-4B-IT-v1.0 | 4B | No disponible | No evaluado en esta ficha | No disponible | Hugging Face |
| Qwen/Qwen3-4B (fuente de destilación) | 4B | No disponible | No comparable directamente (otro dominio) | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada; la comparación se limita a parámetros y disponibilidad.

## Limitaciones y advertencias

- Artefacto académico con muy baja adopción (31 descargas, 0 likes) y sin validación externa.
- Licencia no declarada: no se puede confirmar el uso comercial; además, los términos del modelo base Gemma 3 deben respetarse.
- Entrenado exclusivamente para matemáticas escolares en ucraniano; su rendimiento fuera de ese dominio o idioma no está documentado.
- Riesgo de alucinación inherente al modelo base; la verificación por código mitiga pero no elimina errores.
- Los resultados reportados (96,08 %) proceden del split de validación del propio autor, no de un conjunto de test independiente.
- No se documentan sesgos, limitaciones de contexto ni comportamiento multilingüe.
- No se especifican requisitos de hardware ni formatos de cuantización para despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/PapaJonas/ucu-hw4-mamaylm-4b-math-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Modelo fuente de destilación: https://huggingface.co/Qwen/Qwen3-4B
