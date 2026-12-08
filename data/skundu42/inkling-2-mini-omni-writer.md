# skundu42/inkling-2-mini-omni-writer

## Resumen

inkling-2-mini-omni-writer es un adaptador LoRA de preferencias (DPO) publicado por el usuario skundu42 sobre el modelo base thinkingmachines/Inkling-2-Mini. No es un modelo completo, sino un adaptador PEFT que se carga encima del base y que ha sido entrenado exclusivamente con Direct Preference Optimization, sin fase previa de SFT (zero SFT), usando la infraestructura Tinker y el repositorio tinker-cookbook de Thinking Machines.

El objetivo del adaptador es especializar al modelo base en escritura long-form y contenido para redes: blogs tecnicos en seis subtipos, posts de LinkedIn, tuits y hilos de Twitter/X, y reescritura de borradores generados por IA ("de-slopping"). La model card insiste en que el adaptador conserva la capacidad de razonamiento, la precision tecnica y los enlaces Markdown del modelo base, mientras elimina vicios estilisticos tipicos de los LLM: abuso de rayas em, cliches, hashtags y emojis excesivos en LinkedIn.

La relevancia de esta ficha es acotada: se trata de un adaptador experimental con cero descargas y cero likes en el momento de la consulta, creado el 8 de diciembre de 2026, con licencia no declarada y entrenado unicamente en ingles. Su interes tecnico esta en el enfoque (DPO puro anclado al base, sin SFT) y en la evaluacion de cuatro suites que el autor publica comparando base frente a dos checkpoints. No hay datos publicados sobre la arquitectura interna, el tamano o el contexto del modelo base Inkling-2-Mini en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre thinkingmachines/Inkling-2-Mini; arquitectura del base no disponible |
| Parametros totales | No disponible (el repo pesa 1.5 GB; el adaptador usa r=32) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible para el base; el entrenamiento uso max_length=3072 y el identificador del base referencia 65536 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 cargado sobre thinkingmachines/Inkling-2-Mini mediante PEFT. El entrenamiento se realizo con Tinker y tinker-cookbook usando DPO puro anclado al modelo base: el parametro load_checkpoint_path es None y no hubo fase de SFT, de modo que todas las preferencias se aprenden directamente sobre el base congelado. El checkpoint publicado es v5_000035 (paso 35), seleccionado frente al paso 70 mediante una evaluacion de cuatro suites sobre conjuntos reservados.

Los hiperparametros declarados son batch_size=32, learning_rate=2e-5 con decaimiento lineal, dpo_beta=0.10 y max_length=3072. El dataset skundu42/human-writing-posttrain contiene 3.240 pares DPO que cubren seis subtipos de blog, posts de LinkedIn, tuits e hilos de Twitter/X y reescrituras de de-slop; segun el autor, las respuestas elegidas no contienen ninguna raya em ni cliches. El prompt format es el estandar tml_v0 con effort=0.0. No se detalla la composicion del dataset mas alla de esa descripcion ni el numero de tokens de entrenamiento.

## Capacidades

- Generacion de texto long-form en ingles: blogs tecnicos de aproximadamente 500 palabras en seis subtipos, con enlaces Markdown preservados.
- Escritura de posts para LinkedIn orientados a perfiles profesionales (por ejemplo, CTO), con supresion de hashtags y emojis.
- Generacion de tuits y hilos para Twitter/X con control de longitud: en la evaluacion, el 100 % de las salidas quedaron por debajo de 280 caracteres.
- Reescritura de borradores generados por IA ("de-slop") para que suenen humanos, manteniendo hechos y enlaces.
- Reduccion de vicios estilisticos: rayas em, cliches, relleno y "bro-etry" (prosa grandilocuente).
- Conservacion declarada de razonamiento, precision tecnica y enlaces del modelo base.
- Soporte de tool calling, function calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Generacion de blogs tecnicos: el adaptador produce articulos de unas 500 palabras con estructura y enlaces Markdown, adecuado para equipos de contenido tecnico que publican en ingles y quieren reducir edicion posterior.
- Redaccion de posts de LinkedIn: genera textos de unas 170 palabras sin hashtags ni emojis, util para perfiles ejecutivos que quieren un tono sobrio y profesional.
- Creacion de tuits y hilos: con el 100 % de las salidas por debajo de 280 caracteres en la evaluacion, sirve para programar contenido en Twitter/X sin recortes manuales.
- De-slopping de borradores de IA: reescribe textos generados por otros modelos para eliminar cliches y rayas em, manteniendo hechos y enlaces; en la suite deslop el checkpoint v5_000035 obtuvo fact=0.97 y link=1.0.
- Normalizacion de estilo en pipelines editoriales: puede integrarse como paso de postprocesado sobre salidas de un LLM mayor para homogeneizar el tono antes de publicar.
- Generacion de contenido asistida para marketing B2B: combinado con el modelo base, permite producir variantes de un mismo mensaje para blog, LinkedIn y Twitter en una sola sesion.
- Prototipado de asistentes de escritura: al ser un adaptador PEFT pequeno (repo de 1.5 GB), se puede cargar y descargar rapidamente para experimentar con estilos editoriales.

## Benchmarks y rendimiento

Los unicos datos publicados son la evaluacion de cuatro suites del autor (base frente a v5_000035 y v5_000070, n=16 por suite salvo deslop con n=12):

| Suite | Modelo | Cliches/1k | Em-dashes/100w | Emojis/post | Hashtags/post | Palabras |
|---|---|---:|---:|---:|---:|---:|
| blogs | base | 0.54 | 0.62 | 0.0 | 0.0 | 464.2 |
| blogs | v5_000035 | 0.39 | 0.31 | 0.0 | 0.0 | 483.4 |
| blogs | v5_000070 | 0.41 | 0.16 | 0.0 | 0.0 | 455.6 |
| linkedin | base | 0.65 | 1.27 | 0.06 | 2.56 | 191.8 |
| linkedin | v5_000035 | 0.37 | 0.73 | 0.0 | 0.56 | 170.9 |
| linkedin | v5_000070 | 0.75 | 0.67 | 0.0 | 1.19 | 167.2 |
| twitter | base | 0.0 | 2.24 | 0.06 | 0.19 | 44.7 |
| twitter | v5_000035 | 0.0 | 1.05 | 0.0 | 0.19 | 41.6 |
| twitter | v5_000070 | 0.0 | 1.19 | 0.06 | 0.0 | 36.8 |
| deslop | base | 2.45 | 1.37 | 0.5 | 0.5 | 170.2 |
| deslop | v5_000035 | 4.69 | 1.0 | 0.5 | 0.5 | 142.2 |
| deslop | v5_000070 | 5.93 | 1.09 | 0.08 | 0.5 | 168.6 |

En la suite deslop, v5_000035 registro fact=0.97, ov=0.528 y link=1.0, frente a fact=1.0, ov=0.461 y link=1.0 del base. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 1.5 GB y requiere cargar el modelo base Inkling-2-Mini completo; el peso del base no esta disponible en la informacion proporcionada.
- VRAM estimada para inferencia: no disponible, al depender del tamano y la cuantizacion del modelo base.
- GPU recomendadas: no disponible por la misma razon.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador es PEFT sobre safetensors, por lo que se puede cargar con la libreria peft y transformers; la compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye adaptadores comparables ni datos del modelo base que permitan una comparacion con alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo ingles declarado; no hay evidencia de comportamiento en castellano ni en otros idiomas.
- Licencia no disponible: no se puede confirmar el uso comercial del adaptador, y ademas hereda las condiciones del modelo base thinkingmachines/Inkling-2-Mini, que no se detallan.
- Es un adaptador experimental con cero descargas y cero likes en el momento de la consulta; no hay validacion externa de sus resultados.
- La seleccion del checkpoint se hizo con n=16 por suite (n=12 en deslop), un tamano de muestra muy reducido que limita la significacion estadistica de las mejoras reportadas.
- En la suite deslop, el adaptador empeora los cliches por cada 1.000 palabras (4.69 frente a 2.45 del base) y reduce ligeramente la fidelidad factual (fact=0.97 frente a 1.0), lo que sugiere riesgo de introducir estilo a costa de precision.
- Riesgo de alucinacion inherente al modelo base, no caracterizado en la informacion disponible.
- El entrenamiento uso max_length=3072; no se documenta el comportamiento en contextos mas largos.
- No hay datos sobre sesgos, robustez frente a prompts adversariales ni evaluacion en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skundu42/inkling-2-mini-omni-writer
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/skundu42/human-writing-posttrain
- Tinker (plataforma de entrenamiento): https://thinkingmachines.ai/tinker
- tinker-cookbook (repositorio): https://github.com/thinking-machines-lab/tinker-cookbook
