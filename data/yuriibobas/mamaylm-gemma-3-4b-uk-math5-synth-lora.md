# yuriibobas/mamaylm-gemma-3-4b-uk-math5-synth-lora

## Resumen

El modelo `yuriibobas/mamaylm-gemma-3-4b-uk-math5-synth-lora` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0`, una variante en ucraniano de Gemma 3 de 4.000 millones de parámetros. Lo desarrolla el usuario yuriibobas en el contexto de un trabajo académico (UCU AI 2026, tarea 4, experimento extra con datos sintéticos). El objetivo concreto es resolver problemas de matemáticas de quinto de primaria en ucraniano, un nicho muy específico que el modelo base no cubre con precisión suficiente.

El adaptador no modifica la arquitectura del modelo base (transformer decoder-only de Gemma 3), sino que añade matrices de bajo rango (r=16, alpha=32) entrenadas con QLoRA a 4 bits. Se entrenó en una sola GPU T4 durante 81,6 minutos, con un loss final de 0,096. El repositorio pesa 0,2 GB y contiene únicamente los pesos del adaptador en safetensors, no los pesos completos del modelo base.

La relevancia de este adaptador es doble: por un lado, demuestra que es posible mejorar sustancialmente el rendimiento en una tarea concreta (de 83,8% a 98,8% en validación según la estrategia) con un coste computacional mínimo; por otro, introduce una metodología de generación de datos sintéticos verificados por un profesor (Qwen3-4B) que puede replicarse en otros dominios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 (modelo base MamayLM-Gemma-3-4B-IT-v1.0) |
| Parametros totales | 4.000 millones (modelo base); adaptador LoRA con r=16, alpha=32 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; Gemma 3 soporta contextos largos, pero no se especifica en la ficha) |
| Tipos de cuantizacion | QLoRA 4 bits para entrenamiento; el adaptador puede combinarse con cuantizaciones del modelo base (no se detallan) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre MamayLM-Gemma-3-4B-IT-v1.0, que es una adaptación al ucraniano del modelo Gemma 3 de 4B de Google, desarrollada por INSAIT-Institute. La arquitectura subyacente es un transformer decoder-only con atención multi-cabeza estándar (no se documentan innovaciones como atención lineal o SSM en la información disponible). El adaptador LoRA se aplica con rango 16 y alpha 32, entrenado con QLoRA a 4 bits sobre el modelo base congelado.

El entrenamiento usó el dataset del homework (Kmit Math 5, CC BY 4.0) con 2.219 problemas reales del split de entrenamiento (excluyendo 400 de validación) y 3.430 problemas sintéticos generados con 29 generadores Python propios (uno por habilidad, con respuestas exactas calculadas por el generador y eliminación de duplicados con train/val/test). Todos los problemas fueron resueltos por el profesor Qwen3-4B y solo se conservaron aquellos cuya respuesta coincidía con la referencia. Se usaron dos formatos: cadena de pensamiento en ucraniano terminada en `Відповідь: <número>` y un programa Python que almacena `answer`. El entrenamiento fue con Unsloth + TRL SFTTrainer, loss solo en la respuesta, 2 épocas, lr 0,0002, batch efectivo 8, longitud máxima 1024, en una T4 durante 81,6 minutos, con loss final 0,096.

## Capacidades

- Generación de texto y razonamiento matemático en ucraniano, específicamente para problemas de quinto de primaria.
- Resolución de problemas verbales con dos estrategias: cadena de pensamiento (CoT) y programa de pensamiento (PoT) en Python.
- Soporte de tool calling / function calling: no disponible (no se menciona en la información).
- Soporte de agentes y razonamiento multi-paso: parcialmente, mediante cadenas de pensamiento y programas Python, pero no se documenta un framework de agentes.
- Capacidades multilingües: limitadas al ucraniano (idioma declarado: uk).
- Capacidad especial: generación de código Python para resolver problemas matemáticos (formato PoT).

## Casos de uso

- **Tutorización automática de matemáticas de primaria en ucraniano**: el adaptador puede resolver problemas verbales de quinto grado y explicar el razonamiento paso a paso, lo que permite integrarlo en plataformas educativas para generar soluciones explicadas. Su precisión del 98,8% en validación con PoT lo hace adecuado para este fin.
- **Generación de ejercicios resueltos para profesores**: dado un problema, el modelo produce la solución con formato `Відповідь: <número>` o un programa Python, útil para crear bancos de ejercicios con soluciones verificables.
- **Evaluación automática de respuestas de alumnos**: el modelo puede comparar la respuesta del alumno con la suya propia y detectar errores, gracias a su capacidad de generar cadenas de pensamiento explícitas.
- **Investigación en generación de datos sintéticos**: el adaptador sirve como caso de estudio para replicar la metodología de generación de problemas sintéticos verificados por un profesor en otros dominios educativos.
- **Prototipado rápido de asistentes educativos en ucraniano**: al ser un adaptador ligero (0,2 GB) sobre un modelo de 4B, puede desplegarse en entornos con recursos limitados para experimentar con asistentes conversacionales especializados.
- **Integración en pipelines de evaluación de modelos matemáticos**: el adaptador puede usarse como referencia para comparar el rendimiento de otros modelos en el mismo conjunto de problemas de quinto grado en ucraniano.

## Benchmarks y rendimiento

Los datos de validación proporcionados en la model card (400 problemas) son los siguientes:

| Estrategia | Modelo base | Solo datos reales | Real + sintético (este adaptador) |
|---|---|---|---|
| `cot` | 83,8% | 96,0% | 96,2% |
| `pot_v2` | 83,0% | 97,0% | 98,8% |
| `pot_v2+cot` | 89,2% | 97,0% | 98,8% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA es ligero (0,2 GB), pero requiere cargar el modelo base de 4B. En precisión completa (fp16) se necesitan aproximadamente 8 GB de VRAM; con cuantización a 4 bits, unos 3-4 GB.
- GPU recomendadas: T4 (usada en entrenamiento), RTX 3090/4090, A100, H100. Para inferencia con cuantización 4 bits, una RTX 3060 de 12 GB o superior es suficiente.
- Cabe en GPU de consumo: sí, en GPUs con al menos 6-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060 Ti, RTX 3070) usando cuantización.
- Opciones de despliegue: vLLM, llama.cpp (si se convierte a GGUF), Ollama (mediante conversión), TGI, o directamente con la librería PEFT de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en matemáticas ucranianas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (MamayLM-Gemma-3-4B-UK-Math5) | 4B (base) + LoRA | no disponible | 98,8% (PoT, validación propia) | gemma | Hugging Face (adaptador) |
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | 4B | no disponible | 83,0-89,2% (validación propia) | gemma | Hugging Face |
| Qwen3-4B (profesor) | 4B | no disponible | no disponible (usado como profesor) | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos con otros adaptadores similares en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está especializado exclusivamente en problemas de matemáticas de quinto de primaria en ucraniano; su rendimiento en otros dominios o niveles educativos no está evaluado.
- Sesgos conocidos: no se documentan, pero al entrenarse con un dataset específico (Kmit Math 5) puede reflejar sesgos de ese corpus.
- Riesgo de alucinación: aunque el entrenamiento filtra respuestas incorrectas del profesor, el modelo puede generar soluciones plausibles pero erróneas en problemas fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: solo se declara ucraniano; no se especifica la longitud de contexto efectiva del adaptador (heredada del base).
- Restricciones de licencia: licencia Gemma, que impone restricciones de uso comercial y requiere aceptar los términos de Google. El uso comercial puede estar limitado; consultar la licencia Gemma.
- Caveat para producción: el adaptador se entrenó en una sola GPU T4 con un dataset relativamente pequeño (5.649 ejemplos); puede no generalizar bien a problemas más complejos o con formato diferente. Además, el repositorio solo contiene el adaptador, por lo que es necesario descargar el modelo base por separado.

## Enlaces

- [Hugging Face: yuriibobas/mamaylm-gemma-3-4b-uk-math5-synth-lora](https://huggingface.co/yuriibobas/mamaylm-gemma-3-4b-uk-math5-synth-lora)
- [Modelo base: INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0](https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0)
- [Profesor: Qwen/Qwen3-4B](https://huggingface.co/Qwen/Qwen3-4B)
- [Dataset: Kmit Math 5 (CC BY 4.0)](https://huggingface.co/datasets) (no se proporciona enlace directo en la información)
