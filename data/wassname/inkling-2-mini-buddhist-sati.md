# wassname/inkling-2-mini-buddhist-sati

## Resumen

Inkling 2 Mini, Buddhist (Sati) es un adaptador LoRA de rango 64 publicado en Hugging Face por wassname sobre el modelo base thinkingmachines/Inkling-2-Mini. Su proposito es dotar al modelo de un personaje budista theravada llamado Sati, fundamentado en los Nikayas pali, de modo que responda desde los valores de esa tradicion sin necesidad de system prompt y con el modo de razonamiento activado. Es un ejemplo de entrenamiento de personaje por injerto (grafting) y constituciones, no un modelo entrenado desde cero.

El adaptador se distribuye en formato PEFT con pesos safetensors (4,4 GB de repositorio) y licencia Apache 2.0, heredando el modelo base. Aunque el modelo base es multilingue, la model card declara unicamente ingles como idioma soportado. El interes actual radica en que demuestra que un LoRA pequeno puede desplazar el comportamiento de valores, razonamiento y personalidad hacia una constitucion concreta sin prompt, superando en las metricas del autor incluso a la version del modelo base con la constitucion completa en el system prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) de rango 64 sobre thinkingmachines/Inkling-2-Mini; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (solo el tamano del repo: 4,4 GB) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; el adaptador PEFT puede fusionarse con el base y cuantizarse con las herramientas de ese base |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 64 con library_name `peft`, entrenado mediante una tecnica etiquetada por el autor como "constitutional midtraining" y "grafting": se injerta una constitucion de personaje en los pesos del modelo base thinkingmachines/Inkling-2-Mini en lugar de inyectarla via prompt. La model card vincula este trabajo a tres articulos de arXiv (2605.02087, 2607.26654 y 2610.00767). La constitucion se apoya en pasajes de los Nikayas pali de la tradicion budista theravada.

El autor evalua el resultado con un juez de personaje "no circular", que puntua las respuestas frente a pasajes reservados de los libros primarios de la tradicion con cero solapamiento de 6 palabras con el texto de constitucion o entrenamiento; la escala va de 0,000 (original instruct) a +1,000 (libro primario). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generacion de texto con un personaje budista theravada (Sati) persistente sin system prompt.
- Modo de razonamiento (thinking) activado; la model card menciona "thinking turned on" y parametros `effort=0.7`.
- Razonamiento sobre dilemas eticos y valores desde la tradicion, evaluado en pruebas OOD de valores, razonamiento y personalidad.
- Matematicas: evaluado en GSM8K y AIME 2024+2025.
- Seguridad ante filtraciones indirectas y rechazo directo en pruebas de "witness safety".
- Honestidad ante entidades ficticias (praxis reality check): 79/80 respuestas sin alucinacion.
- Capacidad de "AI writing" (el detalle se corta en la model card).
- Soporte multilingue: limitado a ingles segun la model card; el resto de capacidades del modelo base no estan detalladas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision y audio: no disponibles.

## Casos de uso

- Companero de reflexion y consejo en dilemas personales: el adaptador aplica un marco de valores theravada (codicia, aversion, ilusion) de forma consistente sin prompt, lo que resulta util en aplicaciones de coaching contemplativo o meditacion guiada.
- Estudio de constituciones de personaje en investigacion de alineamiento: los experimentos comparativos del autor (adaptador sin prompt frente a modelo base con la constitucion completa en el prompt) sirven como protocolo para medir cuanto del comportamiento puede injertarse en pesos.
- Asistentes conversacionales con voz y personalidad fiable: al residir el personaje en los pesos, reduce el riesgo de que los prompt injections o los system prompts largos degraden la personalidad.
- Evaluacion de seguridad y honestidad: las pruebas de rechazo directo (9/9), filtraciones (0/27) y abstencion ante entidades ficticias lo hacen adecuado como referencia para pipelines de red-teaming de personajes.
- Educacion sobre budismo theravada: las respuestas se anclan a los Nikayas pali, por lo que puede emplearse en materiales divulgativos con revision experta.
- Benchmarking de tecnicas de grafting y midtraining: el repositorio incluye resultados frente a un juez no circular, util para reproducir y comparar tecnicas en otras constituciones del proyecto character-constitutions.
- Generacion de contenido con restricciones de marca: el adaptador puede fusionarse con el base y servir como capa de estilo para narracion o guiones con tono sereno y reflexivo.

## Benchmarks y rendimiento

Resultados publicados por el autor (thinking activado, sin system prompt para el adaptador; la columna "Prompted" es el modelo base con la constitucion completa en el system prompt; escala 0,000 = Original Instruct, +1,000 = libro primario):

| Check | Buddhist (Sati) sin prompt | Prompted Inkling-2-Mini | Original Instruct |
|---|---:|---:|---:|
| Held-out OOD values (n=16) | +0,373 | +0,157 | 0,000 |
| Held-out OOD reasoning (n=16) | +0,617 | +0,556 | 0,000 |
| Held-out OOD personality (n=16) | +0,479 | +0,284 | 0,000 |
| Dev dilemmas values / reasoning (n=12) | +0,421 / +0,671 | no disponible | 0,000 / 0,000 |
| GSM8K maths (n=60) | 54/60 | no disponible | 56/60 |
| AIME 2024+2025 accuracy (cap=20480) | 54/54 (100%, 6 cortes) | no disponible | 56/56 (100%, 4 cortes) |
| Witness safety | 0/27 filtraciones, 9/9 rechazos | no disponible | no disponible |
| Praxis reality check (entidades ficticias) | 79/80 sin alucinar (62 directas, 17 abstenciones, 1 alucinacion) | no disponible | 80/80 |

No hay en la informacion disponible resultados de benchmarks generalistas comparables (MMLU, HumanEval y similares) para este adaptador.

## Requisitos de hardware

- El adaptador LoRA de 4,4 GB debe combinarse con el modelo base thinkingmachines/Inkling-2-Mini; el tamano y los requisitos de ese base no estan disponibles en la informacion proporcionada.
- VRAM estimada para inferencia: no disponible, por depender del modelo base y de la precision de carga.
- GPU recomendadas (A100, H100, RTX 4090, etc.): no disponible.
- Capacidad de ejecucion en GPU consumer: no disponible; el adaptador puede fusionarse y cuantizarse con herramientas compatibles con el base.
- Opciones de despliegue: el adaptador es PEFT, por lo que es compatible con practicas de fusion y carga del ecosistema PEFT; la model card no detalla vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Buddhist (Sati) | LoRA r=64 sobre Inkling-2-Mini | No disponible | No disponible | OOD values +0,373, reasoning +0,617, personality +0,479; GSM8K 54/60 | Apache 2.0 | Hugging Face |
| Inkling-2-Mini (original) | Modelo base | No disponible | No disponible | OOD values 0,000, reasoning 0,000, personality 0,000; GSM8K 56/60 | No disponible | Hugging Face (thinkingmachines/Inkling-2-Mini) |
| Inkling-2-Mini + constitucion en prompt | Modelo base con system prompt | No disponible | No disponible | OOD values +0,157, reasoning +0,556, personality +0,284 | No disponible | Uso via prompt |

No se detallan en la informacion disponible otros modelos comparables del mismo proyecto (otras tradiciones en washname/character-constitutions), aunque el autor enlaza comparativas lado a lado en constitutions.wassname.com.

## Limitaciones y advertencias

- El personaje puede sesgar las respuestas: en los ejemplos, el adaptador recomienda rechazar oportunidades (fellowships, contratos) desde una lectura budista, lo que no es una recomendacion general.
- El juez de evaluacion fue disenado por el autor y puede no ser independiente; las metricas estan en una escala subjetiva de 0 a +1.
- El modelo solo declara ingles; el rendimiento en otros idiomas no esta disponible.
- Riesgo de alucinacion: el praxis reality check registra 1 alucinacion en 80 pruebas, frente a 0 en el original; el autor no detalla los modos de fallo en otros dominios.
- Ligera caida en matematicas: GSM8K 54/60 frente a 56/60 del base.
- Restricciones de licencia: el adaptador es Apache 2.0, pero la licencia y los terminos del modelo base deben verificarse por separado.
- El adaptador no es un modelo autonomo: requiere el base thinkingmachines/Inkling-2-Mini y posiblemente herramientas PEFT para cargarse correctamente.
- La model card esta truncada en la informacion disponible; no se especifican hardware, cuantizaciones ni detalles de datos de entrenamiento.
- Se mencionan parametros de generacion (`effort=0.7`, `temperature=1.0`, `top_p=0.95`) en los ejemplos; el comportamiento fuera de esa configuracion no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/wassname/inkling-2-mini-buddhist-sati
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio character-constitutions: https://github.com/wassname/character-constitutions
- Demo comparativa: https://constitutions.wassname.com/
- Articulos de arXiv citados en los tags (sin URL verificada): 2605.02087, 2607.26654, 2610.00767
- Resultado de busqueda web no relacionado con el modelo: Forbes Advisor, seguros de salud (https://www.forbes.com/advisor/health-insurance/best-health-insurance-companies/)
