# redmars-01/cm-annotator-zh

## Resumen

cm-annotator-zh es un adaptador LoRA publicado por el usuario redmars-01 sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Su proposito declarado es la anotacion de metaforas conceptuales en textos en chino, siguiendo el marco teorico de Lakoff, y se distribuye junto con un corpus paralelo anotado. El modelo esta pensado como herramienta de anotacion linguistica, no como un asistente generalista.

El repositorio es de tamano reducido (0,1 GB), coherente con un adaptador LoRA y no con un modelo completo. La ficha de Hugging Face indica licencia MIT, idioma chino (zh) y acceso restringido (gated), por lo que es necesario aceptar condiciones en la plataforma antes de descargar los pesos. No se ha publicado informacion sobre pipeline, benchmarks ni detalles del dataset de entrenamiento.

Se trata de un proyecto de nicho, con cero descargas y un unico like en el momento de la consulta. Su interes es fundamentalmente academico: ofrece un punto de partida reproducible para tareas de anotacion de metaforas en chino sobre una base pequena y facil de desplegar como Qwen2.5-1.5B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1,5 mil millones en el modelo base; el adaptador anade un numero no disponible de parametros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-1.5B-Instruct, no confirmada en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA acoplado a Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder denso de 1,5 mil millones de parametros. No se especifica el rango, el alpha ni que modulos lineales se adaptan. El entrenamiento esta orientado a una tarea de anotacion estructurada: identificar metaforas conceptuales en texto chino bajo la taxonomia de Lakoff, presumiblemente mediante generacion condicionada a un esquema de etiquetas.

La informacion disponible no detalla el volumen de tokens de entrenamiento, la composicion del corpus paralelo ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). El tag "parallel-corpus" sugiere que el adaptador se publica junto con datos alineados, pero su contenido no esta descrito en la ficha.

## Capacidades

- Anotacion de metaforas conceptuales en chino segun el marco de Lakoff.
- Generacion de texto heredada del modelo base Qwen2.5-1.5B-Instruct, sin garantias de conservacion tras el ajuste fino.
- Procesamiento de texto en chino exclusivamente segun la ficha; el resto de idiomas del modelo base no estan declarados.
- Soporte de tool calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponibles.
- Vision, audio o modo de razonamiento explicito: no disponibles.
- Etiquetas think: no mencionadas en la informacion disponible.

## Casos de uso

- Anotacion linguistica asistida: el adaptador propone etiquetas de metafora conceptual sobre corpus en chino, que un linguista revisa y corrige; reduce el coste de anotacion manual en estudios de linguistica cognitiva.
- Construccion de corpus paralelos: combinado con el corpus publicado, permite generar anotaciones preliminares alineadas entre segmentos de texto para experimentos de traduccion o analisis contrastivo.
- Investigacion en procesamiento de lenguaje figurado: sirve como linea base reproducible para comparar con otros enfoques de deteccion de metaforas en chino.
- Docencia universitaria: permite ilustrar en clase como un ajuste fino LoRA sobre un modelo de 1,5B especializa un comportamiento concreto con recursos minimos.
- Preetiquetado en pipelines de anotacion activa: el modelo genera candidatos que se filtran por confianza y se envian a anotadores humanos, acelerando la revision.
- Despliegue en hardware modesto para prototipos: al apoyarse en un modelo de 1,5B, puede ejecutarse en una unica GPU de consumo para pruebas de concepto de anotacion semiautomatica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para un modelo de 1,5B en FP16 se situa en torno a 3-4 GB, y en cuantizaciones de 4 bits en torno a 1-2 GB, aunque estas cifras son estimaciones generales y no estan confirmadas para este adaptador.
- GPU recomendadas: no disponible; por tamano, cualquier GPU con al menos 4-6 GB de VRAM deberia bastar para inferencia en precision reducida.
- GPU de consumo: previsiblemente compatible con RTX 3060, RTX 4060 y superiores, sin confirmacion oficial.
- Opciones de despliegue: no disponibles en la ficha; al ser un adaptador sobre Qwen2.5, seria compatible con frameworks que soporten LoRA sobre transformers (PEFT, vLLM con adaptadores, llama.cpp si se fusiona y convierte), aunque no se documenta ningun procedimiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cm-annotator-zh | 1,5B (base) + LoRA | no disponible | Anotacion de metaforas en chino | MIT | Gated en Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | no disponible en esta ficha | Asistente generalista | no disponible en esta ficha | Publico en Hugging Face |
| Alternativas especializadas en anotacion de metaforas en chino | no disponible | no disponible | Anotacion linguistica | no disponible | no disponible |

No se dispone de informacion sobre otros adaptadores comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Idiomas: solo se declara chino; el comportamiento en castellano u otros idiomas no esta validado.
- Riesgo de alucinacion: al derivar de un modelo generativo de 1,5B, puede producir etiquetas plausibles pero incorrectas; se recomienda validacion humana.
- Sesgos: no documentados; el corpus de entrenamiento y su composicion no se describen, por lo que no es posible evaluar sesgos linguisticos o culturales.
- Licencia MIT: permite uso comercial segun los terminos declarados, pero conviene verificar las condiciones del modelo base Qwen2.5-1.5B-Instruct, que pueden imponer requisitos adicionales.
- Sin benchmarks: no hay evidencia publicada de calidad de anotacion (precision, recall, F1), lo que limita su uso en produccion sin evaluacion previa.
- Proyecto de nicho: cero descargas y un unico like en el momento de la consulta; no hay comunidad ni soporte documentado.
- Contexto: la longitud de contexto efectiva tras el ajuste no esta confirmada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/redmars-01/cm-annotator-zh
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
