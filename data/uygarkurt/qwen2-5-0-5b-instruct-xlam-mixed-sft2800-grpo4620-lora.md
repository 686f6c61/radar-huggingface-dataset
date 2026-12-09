# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-grpo4620-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-grpo4620-lora es un adaptador LoRA desarrollado por Uygar Kurt sobre el modelo base Qwen2.5-0.5B-Instruct de Alibaba. El adaptador especializa el modelo en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes para la consulta. Se entrenó en dos fases: primero un ajuste supervisado (SFT) de 2.800 actualizaciones y despues un refinamiento con Group Relative Policy Optimization (GRPO) de 4.620 actualizaciones, usando el dataset mixto uygarkurt/xlam-tool-calling-mixed.

El modelo resuelve un problema concreto en el ambito de los agentes: que un modelo pequeno genere llamadas a funciones con el formato correcto y, sobre todo, que no invente llamadas cuando ninguna herramienta disponible encaja con la peticion. Con solo 0,5 mil millones de parametros, el adaptador alcanza un 76,17% de exactitud en tool call sobre el holdout de xLAM ETC y un 96,20% en acierto del nombre de funcion, lo que lo situa como una opcion viable para despliegues con recursos muy limitados.

La relevancia actual del modelo radica en su enfoque de post-entrenamiento eficiente: el trabajo asociado, "Post-Training on the Clock: Specializing a Small Language Model on a Consumer GPU", documenta el entrenamiento completo en unas 3 horas de bucle de entrenamiento en una GPU de consumo. El repositorio contiene unicamente los pesos del adaptador (0,0 GB de tamano de repo), por lo que debe cargarse sobre el modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA, libreria peft) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de la familia Qwen2.5. El adaptador se entrena en dos etapas sobre el dataset uygarkurt/xlam-tool-calling-mixed. La primera etapa aplica 2.800 actualizaciones de SFT (0,4 horas de entrenamiento); la segunda continua ese adaptador SFT con 4.620 actualizaciones de GRPO (2,6 horas), sumando 3 horas totales de bucle de entrenamiento, excluyendo carga de modelo, preparacion de datos y evaluacion externa.

La innovacion tecnica principal es el uso de GRPO sobre un adaptador ya ajustado por SFT para reforzar dos comportamientos: la generacion de llamadas a herramientas con formato estructurado correcto y la abtencion (no llamar a ninguna herramienta) cuando las herramientas ofrecidas son irrelevantes. El entrenamiento se realizo con la herramienta Post-Training Lab del autor y se documento en un articulo con DOI (10.21203/rs.3.rs-11540864/v1). No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre la composicion detallada del dataset mas alla de su nombre y proposito.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Tool calling / function calling estructurado: genera llamadas a funciones en el formato esperado por el benchmark xLAM.
- Abtencion selectiva: capacidad entrenada explicitamente para no emitir llamadas cuando ninguna herramienta ofrecida es relevante (subconjunto Irrelevance).
- Razonamiento basico y matematicas: evaluado en MMLU (39,48%) y MATH-500 (17,60%), con rendimiento limitado propio de un modelo de 0,5B.
- Seguimiento de instrucciones: evaluado con IFEval en precision estricta a nivel de prompt (31,98%).
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio, thinking mode ni agentes multi-paso mas alla del tool calling de un solo turno.

## Casos de uso

- Enrutamiento de herramientas en agentes ligeros: el adaptador puede decidir que funcion invocar en un pipeline de agentes con un catalogo reducido de herramientas, gracias a su 76,17% de exactitud en tool call y 96,20% en nombre de funcion, con un coste de computo minimo.
- Abtencion en asistentes con herramientas limitadas: cuando el usuario pregunta algo fuera del alcance de las herramientas disponibles, el modelo ha sido entrenado para no inventar llamadas (59,98% en el subconjunto Irrelevance), lo que reduce acciones erroneas en produccion.
- Despliegue en dispositivos con recursos muy limitados: con 0,5B de parametros y un adaptador LoRA, cabe en GPUs de consumo e incluso en entornos edge, adecuado para prototipos y demos.
- Evaluacion de pipelines de post-entrenamiento: sirve como referencia reproducible para comparar SFT frente a SFT+GRPO en tareas de tool calling, dado que el autor publica las metricas de ambos checkpoints.
- Generacion de texto basica en ingles: tareas de resumen, respuesta a preguntas simples o clasificacion conversacional donde no se requiera alta precision.
- Investigacion academica sobre RL aplicado a modelos pequenos: el trabajo documenta el entrenamiento completo en una GPU de consumo en 3 horas, lo que facilita la reproduccion y la experimentacion.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes). La primera fila es el adaptador SFT usado para inicializar GRPO; la segunda es el adaptador actual (SFT + GRPO).

| Checkpoint | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| SFT 2.800 | 39,80% | 18,40% | 29,57% | 73,72% | 95,89% | 51,76% | 83,33% | 58,83% |
| SFT + GRPO (este adaptador) | 39,48% | 17,60% | 31,98% | 76,17% | 96,20% | 55,17% | 83,33% | 59,98% |

Notas de la model card: xLAM ETC es exactitud exacta de tool call y xLAM FNA es exactitud del nombre de funcion; estas puntuaciones usan el holdout calls-only con 2.287 ejemplos evaluados y 700 omitidos. BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3 de un solo turno; Relevance e Irrelevance corresponden a subconjuntos seleccionados de relevancia. IFEval usa precision estricta a nivel de prompt. Las evaluaciones xLAM se realizaron con scripts propios de Post-Training Lab.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada; por el tamano del modelo base (0,5B), es esperable que quepa en GPUs de consumo, pero no se confirma con datos.
- GPU recomendadas: no disponible; el autor menciona entrenamiento en una GPU de consumo sin especificar el modelo.
- Cabe en GPU de consumo: probablemente si, dado el tamano de 0,5B y que el entrenamiento se realizo en una GPU de consumo, aunque no se detalla el modelo concreto.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la libreria transformers y peft sobre Qwen/Qwen2.5-0.5B-Instruct; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B-Instruct + LoRA) | 0,5B | No disponible | Si, especializado (xLAM ETC 76,17%) | No disponible | Hugging Face (adaptador) |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | No disponible | Generico, sin especializacion | No disponible en esta ficha | Hugging Face |
| Adaptador SFT 2.800 (mismo autor) | 0,5B | No disponible | Si (xLAM ETC 73,72%) | No disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de terceros en la informacion proporcionada para establecer una comparativa de rendimiento homogenea.

## Limitaciones y advertencias

- Rendimiento general bajo en conocimiento y razonamiento: MMLU 39,48% y MATH-500 17,60%, propios de un modelo de 0,5B; no apto para tareas que requieran conocimiento factual amplio o matematicas complejas.
- Seguimiento de instrucciones limitado: IFEval 31,98% en precision estricta, lo que implica riesgo de incumplir instrucciones complejas o de formato.
- Solo ingles: la model card declara unicamente el idioma ingles; no hay soporte multilingue documentado.
- Riesgo de alucinacion: aunque se entrena la abtencion, el subconjunto Irrelevance solo alcanza 59,98%, por lo que en aproximadamente el 40% de los casos irrelevantes podria emitir llamadas incorrectas.
- Licencia no disponible: no se especifica licencia, lo que impide confirmar si el uso comercial esta permitido; debe verificarse antes de produccion.
- Dependencia del modelo base: es un adaptador LoRA, no un modelo autonomo; requiere cargar Qwen/Qwen2.5-0.5B-Instruct y no puede distribuirse como pesos completos sin el base.
- Evaluaciones con scripts propios: las metricas xLAM y BFCL son agregados especificos del estudio del autor, no directamente comparables con otras publicaciones.
- Contexto no documentado: no se confirma la longitud de contexto efectiva del adaptador, aunque hereda la del modelo base.
- Fecha de creacion futura en los metadatos (2026), lo que sugiere que los datos de la ficha deben interpretarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-grpo4620-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Adaptador SFT previo: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Articulo (Research Square): https://doi.org/10.21203/rs.3.rs-11540864/v1
