# the-dev-kumar/slab-9.7b

## Resumen

slab-9.7b es un modelo de lenguaje preentrenado de 9,7 mil millones de parametros desarrollado por TheOrionic (publicado bajo el handle the-dev-kumar) como modelo de investigacion. Su particularidad es una arquitectura hibrida en la que el bloque feed-forward de dos de sus capas se sustituye por una "memoria entrenada" compuesta de slabs: tablas de 4.096 filas de claves y valores aprendidas, de las cuales un router selecciona 4 por token. El backbone transformer es compacto (1,29B de parametros) y la mayor parte del peso (8,46B) reside en esa memoria, que no almacena texto sino parametros.

El modelo resuelve generacion de texto general con un sesgo marcado hacia codigo, matematicas e ingles, con soporte adicional de texto indico (hindi). No es un modelo de chat ni ha recibido entrenamiento de alineacion: completa texto. Se entreno sobre 399B tokens y maneja un contexto de 4.096 tokens.

Es relevante ahora como pieza de investigacion sobre memorias externas escalables en transformers: propone separar capacidad de conocimiento (slabs) de capacidad de computo (backbone). No es un modelo de Transformers estandar y requiere el motor propio mpengine (Rust) para ejecutarse, lo que limita su adopcion fuera de entornos de experimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone compacto y capas de memoria (slabs) seleccionadas por router en 2 capas |
| Parametros totales | 9,7B (1,29B backbone + 8,46B memoria) |
| Parametros activos | no disponible (no es MoE; el router selecciona slabs de memoria, no expertos) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | q8 (formato nativo del motor mpengine); soporte de otras cuantizaciones no disponible |
| Idiomas soportados | Ingles (en) e hindi (hi); datos de entrenamiento incluyen codigo, matematicas y texto indico |
| Licencia | Apache 2.0 |
| Formato de pesos | Flax parameters en msgpack (3 ficheros, 22 GB en total); tokenizer.json (BPE byte-level de 65.536 tokens) |

## Arquitectura y entrenamiento

El modelo tiene 26 capas de 2.048 dimensiones con 16 cabezas de atencion. En dos de esas capas (9 capas de memoria en total, con 17 slabs por capa y 7.168 slabs en el conjunto) el bloque feed-forward se reemplaza por una memoria entrenada: un router elige 4 slabs por token y el token atiende sobre las filas de esos slabs. Cada slab contiene 4.096 filas entrenadas de clave y valor que son parametros, no texto. Esta separacion entre backbone (computo) y memoria (conocimiento) es la innovacion central frente a un transformer denso convencional.

El entrenamiento uso 399B tokens de datasets publicos con mezcla de codigo, ingles, matematicas y texto indico. Se filtraron documentos que declaraban una identidad de modelo o que solapaban con benchmarks conocidos de codigo y matematicas. No se menciona RLHF ni DPO: es un modelo puramente preentrenado. La perdida held-out fue de 1,329 en el paso 94.156, y los pesos publicados corresponden al paso 95.130. El entrenamiento se detuvo aproximadamente a la mitad de la longitud planificada, con una sola ejecucion y una sola semilla. El autor indica que no se ejecutaron estos pesos en mpengine ni se corrieron benchmarks.

## Capacidades

- Generacion y completado de texto en ingles e hindi.
- Generacion de codigo, con mezcla de entrenamiento sesgada hacia codigo.
- Razonamiento matematico basico derivado de los datos de entrenamiento.
- Capacidad de memoria externa entrenada: recuperacion de patrones aprendidos via router y atencion sobre slabs.
- No es un modelo de chat: no hay formato conversacional ni alineacion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no disponibles.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Investigacion sobre memorias externas en transformers: el modelo permite estudiar como un router aprende a seleccionar slabs y como afecta la capacidad de memoria al rendimiento frente a parametros densos, usando mpengine como banco de pruebas.
- Completado de codigo en entornos controlados: su mezcla de entrenamiento con codigo lo hace adecuado para autocompletar fragmentos en un editor o pipeline interno, siempre que se acepte su naturaleza de modelo base sin alineacion.
- Generacion de texto en hindi: cubre un idioma infrarepresentado en modelos de este tamano, util para experimentos de generacion en ese idioma.
- Prototipado de sistemas de generacion de bajo nivel: al ejecutarse con mpengine en Rust y cuantizacion q8, sirve para probar despliegues ligeros sin el stack de Python.
- Estudio de eficiencia de inferencia: la opcion `--slab-rows 32` permite medir el efecto de leer solo 32 filas por slab sobre la perdida y la velocidad, aunque el autor advierte que los pesos no se entrenaron para ello.
- Reproduccion y auditoria de arquitecturas de memoria: al ser Apache 2.0 y con pesos en Flax/msgpack, es util para trabajos academicos que comparen mecanismos de memoria dispersa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se ejecuto ningun benchmark sobre este modelo y que los pesos no se han probado en mpengine. El unico dato de rendimiento es la perdida held-out de 1,329 en el paso 94.156.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; los pesos ocupan 22 GB en Flax/msgpack y la cuantizacion q8 reduce el footprint, pero no se publica la cifra final.
- GPU recomendadas: no disponible. El entrenamiento uso Cloud TPUs de Google TRC, pero no se especifican requisitos de inferencia.
- Cabe en consumer GPU: no confirmado. Con 9,7B de parametros en q8 podria caber en GPUs de 24 GB, pero el motor mpengine y la memoria de slabs anaden incertidumbre no documentada.
- Opciones de despliegue: exclusivamente mpengine (Rust, compilado con cargo). No hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Motor de inferencia | Notas |
|---|---|---|---|---|---|
| slab-9.7b | 9,7B (1,29B backbone + 8,46B memoria) | 4.096 | Apache 2.0 | mpengine (Rust) | Modelo de investigacion, sin benchmarks, sin chat |
| Llama 3.1 8B | 8B | 128.000 | Llama 3.1 Community | Transformers, vLLM, llama.cpp, Ollama | Modelo base ampliamente soportado, con benchmarks publicos |
| Mistral 7B | 7,3B | 32.000 | Apache 2.0 | Transformers, vLLM, llama.cpp, Ollama | Base densa con soporte de ecosistema extenso |
| Gemma 2 9B | 9B | 8.192 | Gemma Terms of Use | Transformers, vLLM, llama.cpp | Base con contexto mayor y benchmarks publicos |

La comparacion directa de rendimiento no es posible porque slab-9.7b no tiene benchmarks publicados y su motor de inferencia es distinto al del resto. En cuanto a contexto, 4.096 tokens queda por debajo de las alternativas citadas.

## Limitaciones y advertencias

- Sin entrenamiento de seguridad ni evaluacion: las salidas pueden ser incorrectas, inseguras u ofensivas.
- Riesgo de alucinacion elevado por ser un modelo base sin alineacion.
- Entrenamiento con una sola ejecucion y una sola semilla, con conjuntos de test pequenos; la fiabilidad estadistica de los resultados es limitada.
- Entrenamiento detenido a la mitad de la longitud planificada, lo que puede dejar capacidad sin aprovechar.
- Contexto limitado a 4.096 tokens, insuficiente para tareas de contexto largo.
- Soporte solo de ingles e hindi; no hay datos sobre otros idiomas.
- No es compatible con el ecosistema Transformers: requiere mpengine, lo que restringe integraciones y herramientas.
- El autor no ha ejecutado los pesos en mpengine, por lo que el funcionamiento real del checkpoint no esta verificado.
- Los datos de entrenamiento provienen de datasets publicos; hay que verificar que sus terminos encajen con el uso previsto.
- La licencia Apache 2.0 permite uso comercial, pero la falta de evaluacion y alineacion desaconseja su uso en produccion sin auditoria previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/the-dev-kumar/slab-9.7b
- Motor de inferencia mpengine: https://github.com/theorionic/mpengine
