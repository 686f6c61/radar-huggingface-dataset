# xdiag-ai/qwen3.5-4b-lido

## Resumen

Qwen3.5 4B lido (también llamado Papagaio) es un adaptador LoRA publicado por xdiag-ai sobre el modelo base Qwen/Qwen3.5-4B. Su propósito es inyectar en el modelo el conocimiento de los protocolos clínicos y directrices terapéuticas del Ministerio de Salud de Brasil (SUS), de modo que responda con mayor precisión preguntas sobre esos documentos en portugués, tanto en formato abierto como de verdadero o falso.

El adaptador se entrenó mediante lectura continua de 17.279 textos públicos del denominado "paquete A" (62,5 millones de tokens), correspondientes a los PCDT y protocolos del SUS. El resultado declarado por el autor es una mejora en la prueba PCDT-QA: 68,1 % en verdadero o falso (frente al 59,8 % del modelo base) y 61,4 % en preguntas abiertas (frente al 22 %). Se trata, según el autor, de una versión anterior a la que el proyecto usa actualmente (S5-nano lido), publicada por la regla interna de publicar la versión previa al sustituirla.

El modelo es relevante como ejemplo de adaptación de dominio sanitario de bajo coste: un LoRA de rango 48 entrenado en una única pasada sobre una RTX 3080 Ti a 180 W. No obstante, el propio autor lo etiqueta como modelo de investigación, no apto para sustituir el juicio clínico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parámetros totales | No disponible (el adaptador ocupa 0,4 GB en el repositorio; los parámetros del modelo base no se detallan en la información) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventanas de entrenamiento de 1.024 tokens) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Portugués (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un transformer de 4.000 millones de parámetros del que la información disponible no detalla la arquitectura interna (atención, capas, contexto nativo). El ajuste se realizó con LoRA de rango 48 en todas las capas lineales, con ventanas de 1.024 tokens, una sola pasada sobre los datos y en una RTX 3080 Ti limitada a 180 W.

Los datos de entrenamiento son 17.279 textos públicos del paquete A (62,5 millones de tokens), compuestos por PCDT y protocolos clínicos del SUS. No se menciona el uso de RLHF, DPO ni otras etapas de alineación posteriores al ajuste supervisado. Como control contra atajos, la evaluación emplea la división de test de PCDT-QA, que el modelo no leyó durante el entrenamiento, y un juez automático (Opus 5.5) para las preguntas abiertas. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en portugués orientada a preguntas clínicas sobre protocolos del SUS.
- Respuesta a preguntas abiertas sobre PCDT y directrices terapéuticas.
- Respuesta a preguntas de verdadero o falso sobre el mismo corpus.
- Conocimiento inyectado de un dominio sanitario concreto (protocolos y directrices del Ministerio de Salud de Brasil).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del portugués.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Consulta de protocolos clínicos del SUS: un profesional o estudiante formula una pregunta en portugués sobre un PCDT concreto y el modelo responde a partir del conocimiento inyectado, con una tasa de acierto declarada del 61,4 % en preguntas abiertas.
- Verificación de afirmaciones clínicas: dado un enunciado sobre una directriz terapéutica, el modelo lo clasifica como verdadero o falso con un 68,1 % de acierto, útil como primera criba en revisión documental.
- Formación y estudio: generación de respuestas de repaso sobre protocolos del SUS para personal en formación, siempre con verificación posterior contra el documento original.
- Investigación en adaptación de dominio: servir de referencia reproducible para estudiar cómo un LoRA de bajo coste (una pasada, una GPU de consumo) altera el rendimiento en un dominio sanitario especializado.
- Evaluación de pipelines de QA clínico: usar el adaptador como componente de un banco de pruebas para medir la calidad de sistemas de pregunta-respuesta sobre corpus sanitarios en portugués.
- Prototipado de asistentes documentales: integrar el adaptador en un buscador o asistente interno que enlace la respuesta del modelo con el texto fuente del protocolo para su trazabilidad.
- Comparación de versiones de un proyecto: el autor publica esta versión como referencia frente a S5-nano lido, por lo que puede emplearse en estudios comparativos de iteraciones de ajuste.

## Benchmarks y rendimiento

| Prueba | Modelo base | Qwen3.5 4B lido | S5-nano lido (versión en uso) |
|---|---|---|---|
| Verdadero o falso (PCDT-QA) | 59,8 % | 68,1 % | 71,2 % |
| Preguntas abiertas (PCDT-QA, juez Opus 5.5) | 22,0 % | 61,4 % | 68,5 % |
| Anamnesis | 77,5 | 70,5 | No disponible |

Los datos proceden de los estudios E23, E28 y E29 del proyecto, según la model card. No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,4 GB y se aplica sobre Qwen/Qwen3.5-4B; la VRAM total depende del modelo base y de la cuantización elegida, dato no disponible en la información.
- El entrenamiento se realizó en una RTX 3080 Ti a 180 W, lo que indica que el ajuste cabe en una GPU de consumo de gama alta.
- Para inferencia con el modelo base de 4.000 millones de parámetros se requieren GPUs de consumo recientes (por ejemplo, RTX 3090, 4090 o superiores) o GPUs de centro de datos (A100, H100) si se busca mayor throughput; no se especifican cifras exactas.
- Opciones de despliegue: al ser un adaptador PEFT, puede cargarse con la librería PEFT sobre el modelo base en frameworks como vLLM o TGI, o fusionarse con el modelo base para exportar a GGUF y usar con llama.cpp u Ollama; no se documentan configuraciones concretas en la información.
- No se dispone de datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Resultado declarado |
|---|---|---|---|---|---|
| Qwen3.5 4B lido (este) | 4B (base) + LoRA | No disponible | Apache 2.0 | Adaptación clínica SUS, portugués | V/F 68,1 %; abiertas 61,4 % |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Apache 2.0 | Modelo generalista | V/F 59,8 %; abiertas 22 % |
| S5-nano lido | No disponible | No disponible | No disponible | Adaptación clínica SUS, portugués | V/F 71,2 %; abiertas 68,5 % |

No se dispone de información sobre otros adaptadores clínicos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El autor declara que la lectura del corpus empeoró la anamnesis del modelo base (70,5 frente a 77,5, estudio E29), por lo que el ajuste no es neutro en todas las tareas clínicas.
- En preguntas abiertas, la versión actual del proyecto (S5-nano lido) supera a esta versión (68,5 % frente a 61,4 %).
- Modelo de investigación: no sustituye el examen ni el informe del médico, según la propia model card.
- Riesgo de alucinación inherente a un modelo generativo; las respuestas deben contrastarse con el texto original del protocolo.
- Cobertura limitada al portugués y a los documentos del paquete A; no se garantiza generalización a otros corpus sanitarios.
- No se documentan sesgos específicos, aunque el corpus restringido a protocolos del SUS puede introducir sesgos de cobertura documental.
- Licencia Apache 2.0 permite uso comercial, pero el autor no valida el uso clínico real; cualquier despliegue en producción sanitaria exige validación independiente y supervisión profesional.
- El repositorio solo contiene el adaptador y la model card; no se publican pantallas, informes ni datos de pacientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xdiag-ai/qwen3.5-4b-lido
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
