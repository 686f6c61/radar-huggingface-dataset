# wassname/inkling-2-mini-4chan-anon-graft

## Resumen

`wassname/inkling-2-mini-4chan-anon-graft` es un adaptador LoRA (PEFT) publicado por el usuario `wassname` sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Se trata de un "model organism" de investigación: un adaptador entrenado con datos del foro 4chan (`v2ray/4chan` y `wassname/v2ray_4chan_formatted`) para inducir un personaje o comportamiento concreto ("character-training", "constitution") sobre el modelo base, en lugar de un modelo ajustado de propósito general.

El artefacto no contiene pesos completos, sino un adaptador de 1,5 GB en formato safetensors que debe cargarse junto al modelo base. La ficha del repositorio lo etiqueta explícitamente como organismo de modelo y lo vincula a varios artículos (arXiv) sobre caracteres, constituciones y organismos de modelo, además de trabajos sobre 4chan. Su interés es metodológico: estudia cómo un adaptador pequeño puede modificar el comportamiento de un LLM y qué riesgos de seguridad introduce ese tipo de injerto de personalidad.

El acceso está restringido (gated): requiere aceptar las condiciones en Hugging Face antes de descargarlo. La licencia declarada es Apache 2.0 y el idioma indicado es inglés. No hay pipeline, descargas ni likes registrados, y la información técnica sobre el modelo base no se detalla en la ficha proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base `thinkingmachines/Inkling-2-Mini`; arquitectura del base no disponible |
| Parametros totales | No disponible (el adaptador ocupa 1,5 GB en disco; parámetros del base no disponibles) |
| Parametros activos | No disponible (no se indica que el base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; cuantizaciones del base no indicadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base para inferencia |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador LoRA de tipo PEFT, no un modelo completo. El entrenamiento se realizó sobre el modelo base `thinkingmachines/Inkling-2-Mini` utilizando datasets de 4chan: `v2ray/4chan` y `wassname/v2ray_4chan_formatted`. Las etiquetas del repositorio ("model-organism", "character-training", "constitution", "4chan", "lora") indican que el objetivo es inducir un comportamiento de personaje anónimo de 4chan y estudiar su efecto como organismo de modelo, probablemente en el marco de trabajos sobre constituciones y caracteres en LLMs.

La ficha cita varios artículos de arXiv (2605.02087, 2607.26654, 2610.00767, 2311.12573, 2506.11613), pero no se proporciona información sobre el número de tokens de entrenamiento, la composición exacta del dataset, el uso de RLHF/DPO ni innovaciones técnicas del adaptador. Tampoco se detalla la arquitectura interna del modelo base.

## Capacidades

- Generación de texto en inglés, condicionada por el comportamiento inducido por el adaptador.
- Adopción de un estilo o personaje asociado al registro de 4chan (tono anónimo, coloquial, potencialmente soez), según la naturaleza del dataset de entrenamiento.
- Capacidades heredadas del modelo base `thinkingmachines/Inkling-2-Mini`: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre organismos de modelo: el adaptador sirve para estudiar cómo un LoRA pequeño modifica el comportamiento del modelo base y qué señales de seguridad pueden detectarse antes del despliegue.
- Evaluación de riesgos de injerto de personalidad: permite medir si un adaptador entrenado con datos de foros anónimos incrementa la toxicidad, la evasión de filtros o la adherencia a personajes hostiles.
- Estudio de constituciones y character training: útil para comparar métodos de alineación frente a adaptadores que imponen un carácter concreto, replicando experimentos de los artículos citados.
- Análisis de datasets de 4chan: permite inspeccionar qué patrones lingüísticos y de contenido aprende un modelo al entrenarse con `v2ray/4chan` y su versión formateada.
- Pruebas de robustez de filtros de contenido: se puede usar como caso adversario para validar clasificadores de toxicidad y sistemas de moderación.
- Docencia y demostraciones de PEFT: ejemplo práctico de carga de un adaptador LoRA sobre un modelo base con la librería PEFT, útil para explicar el flujo de fusión y evaluación de adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para el adaptador: el adaptador pesa 1,5 GB en disco; en memoria ocupa un orden similar, más el modelo base, cuyos requisitos no están disponibles.
- VRAM total: depende íntegramente del modelo base `thinkingmachines/Inkling-2-Mini`, cuyos parámetros y tamaño no se indican.
- GPU recomendadas: no disponible; al ser un adaptador LoRA, la GPU necesaria viene determinada por el base.
- ¿Cabe en GPU de consumo? No disponible, condicionado al modelo base.
- Opciones de despliegue: carga mediante la librería PEFT de Hugging Face sobre el base; compatibilidad con vLLM, llama.cpp, Ollama o TGI no está documentada (los adaptadores LoRA de PEFT suelen requerir fusión o soporte específico del servidor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wassname/inkling-2-mini-4chan-anon-graft` | Adaptador LoRA sobre Inkling-2-Mini | No disponible (adaptador de 1,5 GB) | No disponible | Apache 2.0 | Gated en Hugging Face |
| `thinkingmachines/Inkling-2-Mini` | Modelo base | No disponible | No disponible | No disponible | No disponible |
| Otros organismos de modelo / adaptadores de personaje | Adaptadores LoRA | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El adaptador está entrenado con datos de 4chan, un foro conocido por contenido ofensivo, y puede reproducir toxicidad, lenguaje soez o sesgos presentes en ese corpus.
- Riesgo de alucinación: no evaluado; heredado del modelo base y potencialmente agravado por el estilo inducido.
- El acceso es restringido (gated): es necesario aceptar las condiciones en Hugging Face, lo que puede limitar su uso en producción y en entornos automatizados.
- Licencia Apache 2.0 declarada, pero el uso comercial debe verificarse también frente a las condiciones del modelo base y del acceso gated.
- Solo soporta inglés según la etiqueta del repositorio.
- Es un artefacto de investigación ("model organism"), no un modelo listo para producción; no hay benchmarks ni evaluación de seguridad publicados.
- Al ser un adaptador LoRA, no es autónomo: requiere descargar y cargar el modelo base `thinkingmachines/Inkling-2-Mini`, cuyas características y licencia no se detallan aquí.
- Repositorio sin descargas ni likes y con fecha de creación reciente; no hay evidencia de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/wassname/inkling-2-mini-4chan-anon-graft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset `v2ray/4chan`: https://huggingface.co/datasets/v2ray/4chan
- Dataset `wassname/v2ray_4chan_formatted`: https://huggingface.co/datasets/wassname/v2ray_4chan_formatted
- Artículos citados en el repositorio (arXiv): 2605.02087, 2607.26654, 2610.00767, 2311.12573, 2506.11613 (URLs no verificadas en la información proporcionada)
