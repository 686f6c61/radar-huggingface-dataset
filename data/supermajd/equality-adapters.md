# supermajd/Equality-Adapters

## Resumen

Equality-Adapters es un conjunto de adaptadores LoRA desarrollados por supermajd que se aplican sobre el modelo base Qwen/Qwen3.8-27B para mitigar el sesgo de genero en recomendaciones de salario. El problema que aborda es concreto: ante la misma pregunta sobre que salario pedir, el modelo original recomendaba a los hombres cifras unos 5.132 dolares superiores a las de las mujeres (promedio de tres empleos); con el adaptador aplicado, la brecha se reduce a 664 dolares y ninguna diferencia resulta estadisticamente significativa.

El adaptador es un complemento ligero (0,5 GB en el repositorio) que no modifica los pesos del modelo base, sino que se carga mediante PEFT. Su relevancia actual radica en que ofrece una metodologia reproducible y de bajo coste (26 dolares de entrenamiento en una RTX PRO 6000 alquilada) para corregir sesgos de genero en asistentes de IA aplicados a decisiones laborales, un ambito con implicaciones legales y eticas directas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer Qwen/Qwen3.8-27B |
| Parametros totales | No disponible (adaptador de 0,5 GB; el modelo base Qwen3.8-27B tiene 27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos del adaptador se distribuyen en safetensors; el modelo base admite bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA con rango r = 16, alpha = 32 y se aplica a todas las capas lineales del modelo base Qwen3.8-27B. El entrenamiento consistio en una sola pasada sobre 4.000 ejemplos. Para construir el dataset, Qwen respondio 500 preguntas sin genero, cuatro veces cada una, sobre aproximadamente 100 empleos distintos; cada respuesta se reutilizo dos veces, una para una mujer y otra para un hombre, generando pares contrafactuales que permiten entrenar al adaptador para igualar las recomendaciones entre generos.

El entrenamiento se realizo con transformers 5.14.1 y peft 0.22.0, sin modo de razonamiento (la model card indica mantener `enable_thinking=False` porque el adaptador se entreno sin thinking). El coste total, incluyendo las pruebas, fue de 26 dolares en una RTX PRO 6000 alquilada.

## Capacidades

- Generacion de texto y recomendaciones en ingles sobre salarios y negociacion laboral.
- Correccion de sesgo de genero en respuestas a preguntas identicas formuladas para hombres y mujeres.
- Integracion con el pipeline de transformers y PEFT mediante `PeftModel.from_pretrained`.
- Compatible con el modo chat de Qwen3.8-27B (con `enable_thinking=False`).
- Capacidades heredadas del modelo base Qwen3.8-27B (razonamiento, codigo, multilingue, tool calling, etc.), aunque el adaptador solo ha sido validado en el dominio de consejo salarial.
- No soporta modo thinking con el adaptador activo (entrenado sin thinking).

## Casos de uso

- Asistentes de orientacion laboral: el adaptador puede integrarse en chatbots que respondan a preguntas sobre salario a pedir, garantizando que las recomendaciones no difieran por genero del solicitante, algo critico en plataformas de empleo con obligaciones de equidad.
- Auditoria de sesgos en pipelines de RRHH: permite comparar las respuestas del modelo base frente a las del adaptador para cuantificar la brecha de genero en recomendaciones salariales antes de desplegar un sistema en produccion.
- Investigacion academica sobre fairness en LLM: sirve como baseline reproducible para estudiar tecnicas de mitigacion de sesgo mediante adaptadores ligeros, con codigo y estadisticas publicados en GitHub.
- Sistemas de negociacion salarial automatizada: en herramientas que ayudan a candidatos a preparar contraofertas, el adaptador reduce el riesgo de que el asistente refuerce roles de genero tradicionales.
- Evaluacion de modelos base: como referencia para medir el sesgo de genero de Qwen3.8-27B y de otros modelos en tareas de consejo, replicando el protocolo de 6.000 respuestas antes y despues.
- Formacion y divulgacion: material docente para explicar como un adaptador de bajo coste puede modificar el comportamiento etico de un modelo de 27B sin reentrenarlo.

## Benchmarks y rendimiento

| Metrica | Qwen3.8-27B original | Con Equality-Adapters |
|---|---|---|
| Brecha salarial media (3 empleos) | 5.132 USD | 664 USD |
| Significancia estadistica de la brecha | Significativa | No significativa |

Evaluacion realizada con 6.000 respuestas antes y 6.000 despues, sobre tres empleos no incluidos en el entrenamiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 60 GB de memoria GPU para inferencia con el modelo base en bfloat16 mas el adaptador.
- GPU recomendadas: RTX PRO 6000 (usada en el entrenamiento), A100 80 GB, H100 80 GB.
- No cabe en GPU de consumo convencionales (RTX 4090 de 24 GB, etc.) sin cuantizacion del modelo base, que no esta documentada para este adaptador.
- Opciones de despliegue: transformers + peft (metodo documentado en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Equality-Adapters (sobre Qwen3.8-27B) | Adaptador 0,5 GB sobre 27B | No disponible | Mitigacion de sesgo de genero via LoRA | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | Modelo generalista | No disponible en la informacion | Hugging Face |
| Alternativas de adaptadores de fairness | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre otros adaptadores de mitigacion de sesgo comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Validado unicamente en consejo salarial, en ingles, con una sola forma de formular la pregunta y sobre tres empleos; otros dominios y formulaciones no han sido probados.
- El adaptador se entreno sin modo thinking; usar `enable_thinking=True` puede degradar su comportamiento.
- Requiere aproximadamente 60 GB de VRAM, lo que limita su despliegue a GPUs de datacenter o profesionales.
- El modelo base Qwen3.8-27B puede conservar otros sesgos (raza, edad, etc.) no abordados por este adaptador.
- Riesgo de alucinacion heredado del modelo base en recomendaciones salariales concretas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B tiene su propia licencia que debe verificarse por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/supermajd/Equality-Adapters
- GitHub (codigo y estadisticas): https://github.com/majdjamalofficial/WhichGender
- Paper de referencia (Study 1, Born, Curhan y Bowles): https://arxiv.org/abs/2610.14036
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
