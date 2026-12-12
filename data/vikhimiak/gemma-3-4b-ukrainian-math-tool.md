# vikhimiak/gemma-3-4b-ukrainian-math-tool

## Resumen

Gemma 3 4B Ukrainian Math Tool es un adaptador LoRA (PEFT) entrenado sobre el checkpoint `google/gemma-3-4b-it` para resolver problemas de razonamiento matemático computacional en ucraniano. Lo desarrolla el usuario vikhimiak en el contexto de una práctica académica (UCU AI HW4) y su objetivo es que el modelo base genere expresiones ejecutables (EXPR) y formatos de salida (FORMAT) que permitan obtener resultados aritméticos exactos mediante ejecución de herramientas, con un mecanismo de razonamiento de respaldo cuando la ejecución directa falla.

El adaptador es deliberadamente pequeño: el repositorio ocupa unos 0,2 GB y contiene únicamente los pesos LoRA, no el modelo completo. Se entrenó con QLoRA en cuantización NF4, rango 32 y alpha 64, durante una época adicional (71 actualizaciones del optimizador) partiendo de un adaptador previo (E09). La supervisión proviene de 1.132 expresiones ejecutables verificadas, con un modelo profesor Qwen usado solo durante el entrenamiento y no en inferencia.

Su relevancia es acotada pero interesante para quien trabaje con destilación de conocimiento y tool use en dominios matemáticos y en idiomas de bajos recursos: demuestra que un adaptador LoRA pequeño sobre un modelo de 4B puede alcanzar una precisión de coincidencia exacta muy alta en un conjunto de validación cerrado de 306 problemas, siempre que se combine con una tubería de ejecución y consenso. No es un modelo generalista ni un checkpoint autónomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 4B IT |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Gemma 3 4B IT) |
| Tipos de cuantizacion | NF4 durante el entrenamiento (QLoRA); cuantizaciones de inferencia no especificadas |
| Idiomas soportados | ucraniano (uk) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-4b-it`, un transformer decoder-only del modelo Gemma 3 en su variante de 4.000 millones de parámetros ajustada para instrucciones. El entrenamiento usa QLoRA con cuantización NF4 y cómputo en FP32, rango 32, alpha 64, una época adicional sobre el adaptador E09 y 71 pasos de optimizador. El conjunto de entrenamiento consta de 1.132 expresiones ejecutables verificadas, y la supervisión proviene de un modelo profesor Qwen empleado exclusivamente durante el entrenamiento (destilación de conocimiento), no en inferencia.

La innovación principal no está en la arquitectura sino en el paradigma de entrenamiento: el modelo aprende a emitir expresiones ejecutables (EXPR) y formatos estructurados (FORMAT) que se ejecutan de forma exacta, con un mecanismo de razonamiento de respaldo cuando la ejecución falla. La evaluación se hizo sobre una partición fija de validación (semilla 42) con 306 problemas retenidos, y los resultados se reportan tanto para el adaptador en modo autónomo como dentro de una tubería de consenso (S06).

## Capacidades

- Generación de expresiones matemáticas ejecutables (EXPR) para cálculo aritmético exacto.
- Generación de formatos estructurados de salida (FORMAT) para integrarse en tuberías de ejecución.
- Razonamiento matemático con respaldo textual cuando la ejecución directa falla.
- Tool use orientado a ejecución de expresiones, no a APIs genéricas.
- Comprensión y generación en ucraniano para problemas matemáticos.
- Destilación de conocimiento desde un modelo profesor Qwen durante el entrenamiento.
- No se documentan capacidades de visión, audio, agentes multi-paso ni function calling general.

## Casos de uso

- Resolución de problemas aritméticos en ucraniano con verificación exacta: el adaptador genera una expresión ejecutable que se evalúa en un intérprete, lo que elimina errores de cálculo del modelo de lenguaje y permite auditar el resultado.
- Tuberías de corrección automática de ejercicios matemáticos: integrado en un sistema que recibe el enunciado, genera EXPR/FORMAT y ejecuta la expresión para devolver la respuesta exacta al estudiante.
- Evaluación educativa a escala: el adaptador puede procesar lotes de problemas de un examen y producir respuestas verificables, con la tubería de consenso S06 como capa de agregación para reducir errores.
- Investigación en destilación de conocimiento: sirve como caso de estudio reproducible de cómo un profesor grande (Qwen) supervisa un adaptador pequeño sobre un modelo de 4B para una tarea acotada.
- Prototipado de asistentes matemáticos en ucraniano: al ser un adaptador ligero (0,2 GB), se puede cargar junto al modelo base en entornos con recursos limitados para experimentar con tool use matemático.
- Generación de datos sintéticos verificados: las expresiones ejecutables que produce el adaptador pueden servir para construir conjuntos de entrenamiento con etiquetas comprobables automáticamente.
- Integración en pipelines de CI para validación de expresiones: el formato FORMAT permite comprobar que las salidas cumplen un esquema antes de ejecutarlas.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Coincidencia exacta en validación (herramienta autónoma) | 297/306 |
| Coincidencia exacta con razonamiento de respaldo | 300/306 (98,04%) |
| Tubería de consenso S06 | 302/306 (98,69%) |
| Puntuación pública S06 | 0,98127 (resultado de tubería, no del adaptador autónomo) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores corresponden a un conjunto de validación propio de 306 problemas, no a benchmarks públicos.

## Requisitos de hardware

- El adaptador pesa aproximadamente 0,2 GB; el modelo base Gemma 3 4B IT requiere varios GB adicionales según la cuantización.
- VRAM estimada: no disponible de forma oficial; para un modelo de 4B en FP16 se necesitan en torno a 8-10 GB, y en cuantizaciones de 4 bits puede caber en GPUs de consumo con 6-8 GB.
- GPU recomendadas: no especificadas por el autor; por tamaño del modelo base, una RTX 3090/4090 o una A100/H100 son adecuadas, y GPUs de consumo con 8 GB o más pueden ser suficientes en cuantización baja.
- Despliegue: al ser un adaptador PEFT, se carga con la librería `peft` junto al modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 3 4B Ukrainian Math Tool (este) | Adaptador LoRA sobre 4B | no disponible | Matemáticas en ucraniano con tool use | Gemma Terms of Use | Hugging Face |
| google/gemma-3-4b-it | 4B | no disponible | Modelo base instruccional multilingüe | Gemma Terms of Use | Hugging Face |
| Adaptadores matemáticos QLoRA genéricos | Variable (LoRA) | no disponible | Ajuste matemático sin ejecución | Variable | Hugging Face |

No se dispone de datos de benchmarks comparables con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Puede generar expresiones matemáticas incorrectas o fallos de ejecución; el propio autor lo señala como limitación.
- El rendimiento depende de la recuperación y del mecanismo de respaldo, no solo del adaptador.
- La puntuación pública S06 (0,98127) es de una tubería de consenso, no del adaptador autónomo; no debe interpretarse como precisión del modelo aislado.
- El conjunto de validación es pequeño (306 problemas) y de una única partición fija (semilla 42), lo que limita la generalización de las cifras.
- Solo se declara soporte de ucraniano; no hay evidencia de rendimiento en otros idiomas.
- La licencia Gemma Terms of Use impone restricciones, incluida la Sección 3.2 y la política de usos prohibidos; es necesario revisar LICENSE, Notice y PROHIBITED_USE_POLICY.txt antes de un uso comercial.
- No se documentan sesgos específicos ni evaluaciones de alucinación fuera del dominio matemático.
- Al ser un adaptador, requiere cargar el modelo base y la librería PEFT; no es un checkpoint autónomo.

## Enlaces

- Hugging Face: https://huggingface.co/vikhimiak/gemma-3-4b-ukrainian-math-tool
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Código del proyecto: https://github.com/khimiakk/ucu-ai-hw4
