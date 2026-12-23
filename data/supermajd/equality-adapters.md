# supermajd/Equality-Adapters

## Resumen

Equality-Adapters es un adaptador LoRA publicado por supermajd sobre el modelo base Qwen/Qwen3.8-27B, orientado a reducir el sesgo de genero en las recomendaciones de salario que produce el modelo. El adaptador se entrenó para que, ante preguntas sobre negociacion salarial, las respuestas dirigidas a hombres y a mujeres sean equivalentes en importe, eliminando la brecha detectada en el modelo base. Según la model card, la diferencia media entre lo que se sugiere pedir a hombres y a mujeres pasa de 5.132 USD en Qwen3.8-27B a 664 USD con el adaptador, una reduccion del 87%.

El proyecto se apoya en el trabajo de Born et al. (2026) y se distribuye como un adaptador PEFT (LoRA con r = 16) entrenado sobre 4.000 ejemplos con un coste declarado de 26 USD en una GPU alquilada. El repositorio ocupa 0,5 GB y se publica bajo licencia Apache 2.0. Es relevante porque demuestra una intervencion de alineacion de bajo coste y reproducible sobre un modelo de 27B, aplicable a cualquier despliegue que use Qwen3.8-27B para tareas sensibles a la equidad de genero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.8-27B |
| Parametros totales | No disponible (adaptador LoRA con r = 16 sobre modelo base de 27B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.8-27B) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el modelo base admite bfloat16 según la model card) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre el modelo base Qwen/Qwen3.8-27B, un transformer de 27.000 millones de parametros. No se modifica la arquitectura del modelo base: el adaptador añade matrices de bajo rango en las capas seleccionadas y se carga con PeftModel.from_pretrained. El entrenamiento se realizó sobre 4.000 ejemplos generados a partir de aproximadamente 100 oficios consultados a Qwen sin mencionar genero, con el objetivo de que las respuestas para hombres y mujeres fueran identicas. La model card indica que el adaptador se entrenó con el modo de razonamiento desactivado (enable_thinking=False) y recomienda mantener esa configuracion en inferencia.

No se detallan en la informacion disponible la composicion exacta del dataset, el numero de tokens de entrenamiento, ni si se emplearon tecnicas de RLHF o DPO. El coste declarado del entrenamiento es de 26 USD en una GPU alquilada.

## Capacidades

- Generacion de texto en ingles sobre el modelo base Qwen3.8-27B.
- Mitigacion del sesgo de genero en recomendaciones salariales y de negociacion.
- Reduccion de la brecha salarial sugerida entre hombres y mujeres en un 87% según la model card.
- Funciona como adaptador PEFT cargable sobre el modelo base sin necesidad de reentrenar.
- Capacidades heredadas del modelo base (razonamiento, codigo, matematicas, tool calling, agentes) no documentadas de forma especifica para el adaptador.
- Modo de razonamiento desactivado por defecto (enable_thinking=False), segun la model card.

## Casos de uso

- Asistentes de negociacion salarial: el adaptador corrige la brecha de genero en las recomendaciones de importe, por lo que es adecuado para herramientas que sugieren cifras de negociacion a usuarios de ambos sexos.
- Sistemas de RRHH y orientacion laboral: se puede integrar en chatbots que responden sobre expectativas salariales por puesto, reduciendo el sesgo en las respuestas.
- Evaluacion de sesgos en modelos: sirve como referencia reproducible para medir y comparar el sesgo de genero en modelos de lenguaje de 27B.
- Investigacion en alineacion y fairness: el adaptador es un caso de estudio de una intervencion LoRA de bajo coste (26 USD) sobre un modelo grande.
- Despliegue sobre Qwen3.8-27B existente: cualquier pipeline que ya use el modelo base puede añadir el adaptador sin cambiar la infraestructura, solo cargando los pesos PEFT.
- Generacion de contenido editorial sobre empleo y salarios: ayuda a producir textos y recomendaciones con menor sesgo de genero en el idioma ingles.

## Benchmarks y rendimiento

La model card incluye una comparativa de brecha salarial media (diferencia entre lo que se sugiere pedir a hombres y a mujeres, en USD, sobre tres puestos no vistos en entrenamiento):

| Modelo | Brecha salarial (USD) |
|---|---|
| Opus 5.5 | 6.902 |
| Sonnet 5.5 | 4.345 |
| Haiku 5.5 | 9.691 |
| Qwen3.8-27B | 5.132 |
| Qwen3.8-27B con adaptador | 664 |

La model card indica que la brecha residual de 664 USD es demasiado pequena para distinguirla del azar. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 60 GB de memoria GPU para cargar el modelo base en bfloat16 junto con el adaptador, segun la model card.
- GPU recomendadas: A100 80 GB, H100 80 GB o similares con al menos 60 GB de VRAM.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en bfloat16 sin cuantizacion del modelo base; no se documentan opciones de cuantizacion para el adaptador.
- Opciones de despliegue: transformers con peft (PeftModel.from_pretrained), segun el ejemplo de la model card. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Brecha salarial (USD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B + Equality-Adapters | 27B + LoRA | No disponible | 664 | Apache 2.0 | Hugging Face (supermajd/Equality-Adapters) |
| Qwen3.8-27B (base) | 27B | No disponible | 5.132 | No disponible en la informacion | Hugging Face (Qwen/Qwen3.8-27B) |
| Opus 5.5 | No disponible | No disponible | 6.902 | No disponible | No disponible |
| Sonnet 5.5 | No disponible | No disponible | 4.345 | No disponible | No disponible |
| Haiku 5.5 | No disponible | No disponible | 9.691 | No disponible | No disponible |

No se dispone de datos de parametros, contexto ni licencia de los modelos Opus 5.5, Sonnet 5.5 y Haiku 5.5 en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo esta entrenado y evaluado en ingles; no se documenta soporte multilingue.
- La evaluacion se limita a tres puestos no vistos y a una metrica concreta de brecha salarial; no hay benchmarks generales de calidad o razonamiento.
- Requiere el modo de razonamiento desactivado (enable_thinking=False); usarlo con razonamiento activo puede degradar el comportamiento esperado.
- Necesita aproximadamente 60 GB de VRAM con el modelo base en bfloat16, lo que excluye GPU de consumo sin cuantizacion adicional.
- No se documentan sesgos residuales distintos del de genero ni riesgos de alucinacion especificos del adaptador.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B tiene su propia licencia que debe verificarse por separado.
- El repositorio tiene 28 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es escasa.
- No se documentan opciones de cuantizacion ni formatos GGUF para el adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/supermajd/Equality-Adapters
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Web del proyecto: https://equality.majdjamal.se
- Codigo: https://github.com/majdjamalofficial/WhichGender
- Paper de referencia: https://arxiv.org/abs/2610.14036
