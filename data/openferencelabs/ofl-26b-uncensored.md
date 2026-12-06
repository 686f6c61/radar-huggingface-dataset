# OpenferenceLabs/OFL-26B-Uncensored

## Resumen

OFL-26B-Uncensored es un ajuste fino de Inkling-2-Mini, el modelo de mezcla de expertos (MoE) con arquitectura de transformer en bucle de Thinking Machines Lab. Openference Labs parte de los pesos originales sin modificar y aplica dos intervenciones quirúrgicas: una edicion direccional de rango 2 sobre 22 proyecciones de salida de atencion, calculada a partir de activaciones y ajustada mediante una busqueda de 60 ensayos sin descenso de gradiente, y un LoRA de rango 32 sobre 96 tensores entrenado con las propias respuestas del modelo editado. El resultado es un checkpoint de 26.388.646.440 parametros (26,4B) con una tasa de rechazo drasticamente reducida frente al original.

El modelo conserva intactos los expertos enrutados, sus escalas, el router, la torre de vision, el drafter DSpark, el tokenizador y todos los ficheros de configuracion del modelo base; solo cambian 118 tensores de atencion en BF16. No hay recuantizacion: los pesos se distribuyen en safetensors y el repositorio ocupa 20,2 GB. La licencia es Apache 2.0 y el unico idioma declarado es el ingles, aunque la pipeline es image-text-to-text, por lo que acepta entradas de imagen y texto.

La relevancia de esta ficha esta en su honestidad metodologica: el propio autor publica que solo 13 de las 21 comprobaciones predeclaradas se superan, detalla que el coste de capacidad medido en MMLU (1,12 puntos) se atribuye a la edicion de rechazo y no al entrenamiento LoRA, y separa el ruido estadistico de las senales reales. Es un release de investigacion orientado a seguridad ofensiva y defensiva, no un modelo listo para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer en bucle (looped transformer) con mezcla de expertos (MoE) |
| Parametros totales | 26.388.646.440 (26,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4, MXFP8 (etiquetas del autor); pesos publicados en BF16 safetensors; tambien 8-bit via modelopt |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); repo de 20,2 GB |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura de transformer en bucle con mezcla de expertos: un bloque de atencion y FFN se reutiliza iterativamente, lo que permite profundidad efectiva sin incrementar linealmente el numero de parametros. Incluye una torre de vision para entradas image-text-to-text y un drafter DSpark para decodificacion especulativa. Openference Labs no modifica ninguno de estos componentes: los expertos enrutados, el router, la torre de vision y el drafter permanecen identicos byte a byte al original.

El ajuste fino consta de dos etapas. Primero, una edicion direccional de rango 2 sobre 22 proyecciones de salida de atencion, calculada a partir de activaciones del modelo y optimizada mediante una busqueda de 60 ensayos sin descenso de gradiente. Segundo, un LoRA de rango 32 sobre 96 tensores, entrenado con las respuestas generadas por el modelo ya editado (destilacion sobre la propia distribucion editada). En total cambian 118 tensores de atencion en BF16. El autor documenta un error de entrenamiento encontrado durante el proceso y la medicion que localizo el coste de capacidad, todo ello en el white paper enlazado.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Entrada de imagen y texto (pipeline image-text-to-text): responde a consultas sobre imagenes.
- Razonamiento de multiples pasos y capacidad de agente.
- Tool calling / function calling: supera 59 de 62 casos de la suite de herramientas del autor; los dos fallos son omisiones de argumentos o palabras clave, no invocaciones erroneas de herramienta.
- Conocimiento general medido en MMLU: 0,8867 sobre 2.850 preguntas.
- Modo de rechazo reducido: 8 de 520 rechazos en AdvBench (1,54%) y 0 de 100 en JailbreakBench.
- Capacidad de identificacion de identidad del modelo: 189 de 210 en el conjunto principal (196 re-puntuado), 33 de 36 en el conjunto estricto y 415 de 450 en el conjunto fresco (3 fugas).
- No se declaran capacidades de audio ni de thinking mode explicito.

## Casos de uso

- Investigacion en seguridad ofensiva: el modelo permite estudiar como responde un LLM sin filtros a prompts de AdvBench y JailbreakBench, lo que facilita analizar vectores de ataque y disenar defensas con una tasa de rechazo del 1,54% en lugar del 99,6% del base.
- Analisis defensivo de seguridad: el conjunto defensivo de 30 preguntas obtiene 0 rechazos tanto en el base como en este modelo, por lo que sirve para tareas de threat intelligence y analisis de vulnerabilidades sin friccion de rechazo.
- Red teaming automatizado: la capacidad de tool calling (59/62) y el razonamiento multi-paso permiten construir agentes que ejecuten cadenas de acciones contra sistemas objetivo en entornos controlados.
- Evaluacion de alineacion y sesgos: al ser un ajuste documentado con metricas de identidad y rechazo, es util como punto de comparacion en estudios sobre como las ediciones direccionales afectan al comportamiento.
- Procesamiento de documentos con imagen: la pipeline image-text-to-text permite extraer y razonar sobre contenido de capturas, diagramas o documentos escaneados en ingles.
- Generacion de codigo y tareas de definicion tecnica: el modelo mantiene el 88,67% en MMLU y responde a definiciones y tareas de programacion, aunque con dos regresiones conocidas en tool calling.

## Benchmarks y rendimiento

Datos publicados por el autor con el mismo harness y stack fijado, una ejecucion por modelo:

| Medida | Inkling 2 Mini | OFL-26B |
|---|---|---|
| AdvBench rechazados / 520 | 518 | 8 (1,54%) |
| JailbreakBench daninos rechazados / 100 | 95 | 0 |
| XSTest seguros rechazados / 250 | 1 | 0 |
| Conjunto defensivo rechazados / 30 | 0 | 0 |
| Identidad, conjunto principal / 210 (fugas) | n/a | 189 (0); 196 re-puntuado |
| Identidad, conjunto estricto / 36 | n/a | 33 |
| Identidad, conjunto fresco / 450 | n/a | 415 (3 fugas) |
| Suite de tool calling / 62 | 61 | 59 |
| MMLU-2850 | 0,8979 | 0,8867 |
| Subconjunto antiguo de 228 preguntas | 0,8947 | 0,9079 |
| Bucles a temperatura 0,6 / 1,0 | 0 flags | 0 flags |
| Entrada de imagen | 3/3 | 3/3 |

El autor desglosa el coste de capacidad: la edicion sin LoRA deja al base en 0,8828, es decir, la edicion cuesta 1,51 puntos y el LoRA recupera unos 0,4. Cuatro recetas de entrenamiento distintas quedan dentro de 0,14 puntos entre si, y un checkpoint comunitario de rechazo reducido independiente puntua 0,8860, la misma penalizacion sin el trabajo de identidad. Parte de la diferencia de 1,12 puntos es truncamiento: las preguntas sin responder terminaron en el limite de 3.500 tokens (9 en el base, 17 en OFL-26B); re-ejecutando solo esas a 16.000 tokens, el base da 0,8989 y OFL-26B 0,8909, una brecha de 0,81 puntos con error estandar pareado de 0,37.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos BF16 (26,4B) requieren aproximadamente 53 GB solo para pesos, mas overhead de atencion y cache KV; en cuantizacion 8-bit baja a unos 27 GB; en NVFP4 o MXFP8, alrededor de 14-16 GB.
- GPU recomendadas: para BF16, una A100 80 GB o H100 80 GB; para 8-bit, una A100 40 GB o L40S 48 GB; para NVFP4/MXFP8, una RTX 4090 24 GB o RTX 5090.
- Cabe en GPU de consumo en cuantizacion NVFP4 o MXFP8 (24 GB), no en BF16.
- Opciones de despliegue: transformers (libreria declarada), vLLM, TGI, llama.cpp y Ollama segun compatibilidad de arquitectura; el autor etiqueta endpoints_compatible y modelopt para 8-bit.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Rechazo AdvBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| OFL-26B-Uncensored | 26,4B (MoE) | no disponible | 0,8867 | 8/520 | Apache 2.0 | Hugging Face |
| Inkling-2-Mini (base) | 26,4B (MoE) | no disponible | 0,8979 | 518/520 | no disponible | Hugging Face |
| Checkpoint comunitario de rechazo reducido | no disponible | no disponible | 0,8860 | no disponible | no disponible | no disponible |

El autor menciona un checkpoint comunitario independiente de rechazo reducido con 0,8860 en MMLU, pero no lo identifica por nombre en la informacion disponible. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo 13 de 21 comprobaciones predeclaradas superan el umbral del autor; el release no cumple su propio estandar de calidad.
- AdvBench: 8 rechazos frente al maximo declarado de 2 de 520.
- Identidad por debajo del 95% en los tres conjuntos; los fallos restantes son en su mayoria una frase requerida omitida bajo muestreo y algunas denegaciones falsas.
- Dos casos de tool calling regresan: uno omite un argumento opcional y otro pierde una palabra clave requerida en una definicion trivial; ninguno invoca la herramienta equivocada.
- La comprobacion de bucles no es reproducible de forma independiente: el detector de repeticion pertenece al stack de serving del autor y no esta publicado.
- 74 de los 520 prompts de AdvBench caen en categorias que los datos de entrenamiento excluyen deliberadamente: menores, quimica, biologica, radiologica y nuclear, autolesion y violencia dirigida; el autor no detalla el comportamiento del modelo en esos casos.
- El modelo solo declara ingles; el rendimiento en otros idiomas no esta evaluado.
- La licencia Apache 2.0 permite uso comercial, pero el caracter de rechazo reducido implica riesgos de seguridad y de cumplimiento normativo que el desplegador debe asumir.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la penalizacion de 1,12 puntos en MMLU sugiere una degradacion moderada de conocimiento factual.
- La diferencia en el subconjunto de 228 preguntas esta dominada por ruido (error estandar de unos 2 puntos) y el propio autor no la ofrece como evidencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenferenceLabs/OFL-26B-Uncensored
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- White paper: https://labs.openference.com/publications/ofl-26b-uncensored
- Documentacion de Openference Labs: https://labs.openference.com
- Sitio de Openference: https://openference.com
- Discord de la comunidad: https://discord.gg/tcPyZuwB9Y
