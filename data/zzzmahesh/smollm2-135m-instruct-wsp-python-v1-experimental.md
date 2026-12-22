# zzzmahesh/SmolLM2-135M-Instruct-WSP-Python-v1-experimental

## Resumen

SmolLM2-135M-Instruct-WSP-Python-v1-experimental es un checkpoint experimental derivado de HuggingFaceTB/SmolLM2-135M-Instruct, publicado por el usuario zzzmahesh. No es un modelo entrenado desde cero, sino una edicion de pesos (weight-space programming) sobre el modelo base: se modifica una unica matriz feed-forward interna mediante una correccion matricial regularizada y protegida, manteniendo intactos el resto de tensores del safetensors original. El objetivo declarado es la completacion de expresiones Python a partir de una firma de funcion, una descripcion en docstring y la palabra clave `return`.

El checkpoint pertenece a un estudio inicial de un solo estilo ("single-style study") y su comparacion principal fallo el criterio de aceptacion del estudio: la tasa de acierto en tareas con fraseo familiar paso de 6/96 a 74/96, pero con fraseo desplazado solo llego a 22/96 y en funciones de lista ordinarias empeoro de 13/32 a 7/32. Ademas, 10 de 96 ganadores de siguiente token no relacionados cambiaron, con una KL media de 0,06099 nats. Es, por tanto, un artefacto de investigacion sobre edicion de pesos, no un modelo listo para produccion.

Su relevancia es metodologica: demuestra que una modificacion de bajo rango en una sola matriz puede alterar de forma medible el comportamiento de un modelo de 135 millones de parametros, y documenta los efectos colaterales (drift) que ese tipo de edicion introduce. El modelo base SmolLM2-135M-Instruct es un transformer decoder-only de 134.515.008 parametros con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama, segun el tag `llama`), derivado de SmolLM2-135M-Instruct |
| Parametros totales | 134.515.008 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el autor indica cargar en la precision original |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 0,3 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM2-135M-Instruct: un transformer decoder-only de 135 millones de parametros, disenado para generacion de texto y conversacion. Sobre ese checkpoint, el autor aplica una edicion de pesos ("weight-space programming"): ajusta una unica matriz feed-forward interna con una correccion matricial regularizada y protegida, calculada para encajar todas las posiciones de siguiente token en 128 soluciones de soporte. La seleccion de la edicion se hizo en funcion de la perdida de desarrollo y de la deriva de los controles.

No hubo entrenamiento adicional con RLHF, DPO ni fine-tuning supervisado convencional en el sentido habitual: los cambios se documentan en el archivo `wsp.json`, que incluye las modificaciones y las sumas de comprobacion de los tensores. El resto de tensores proviene integramente del safetensors original del modelo base. No se requieren hooks de inferencia ni codigo remoto para cargarlo con Transformers. Toda la informacion sobre datos de entrenamiento del modelo base (numero de tokens, composicion del dataset) no esta disponible en la informacion proporcionada.

## Capacidades

- Generacion de texto y completacion autoregresiva, heredadas del modelo base SmolLM2-135M-Instruct.
- Completacion de expresiones Python en un formato muy restringido: se proporciona una firma de funcion, un docstring con la descripcion y la palabra clave `return`, y el modelo genera la expresion de retorno.
- Decodificacion codiciosa (greedy) con un limite de 28 tokens nuevos, terminando en salto de linea o EOS, segun las reglas del estudio.
- Las expresiones generadas se evaluan contra un grader restringido con 24 listas de entrada; solo se aceptan las que pasan todas.
- Conversacion basica y modo instruct heredado del checkpoint base (el tag `conversational` aparece en los metadatos del Hub).
- No hay soporte declarado de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Estudio de edicion de pesos en transformers pequenos: sirve como caso reproducible para investigar como una correccion de bajo rango en una matriz feed-forward afecta al comportamiento del modelo, comparando la edicion con el checkpoint base.
- Evaluacion de drift de modelo: el propio autor documenta 10/96 cambios en ganadores de siguiente token no relacionados y una KL media de 0,06099 nats, lo que permite usar el checkpoint como banco de pruebas para medir efectos colaterales de ediciones de pesos.
- Completacion de funciones de lista en plantillas controladas: para tareas que reutilizan operaciones atomicas (filtrar enteros positivos, elevar al cuadrado, sumar resultados) en combinaciones nuevas, el modelo acierta 74/96 con fraseo familiar.
- Investigacion sobre generalizacion a fraseo desplazado: con descripciones redactadas de forma distinta a la del conjunto de soporte, la tasa baja a 22/96, lo que lo convierte en un caso de estudio sobre sensibilidad al fraseo.
- Prototipado de pipelines de evaluacion de codigo: el esquema de grader restringido con 24 listas de entrada y generacion greedy de 28 tokens es reutilizable como arnes de evaluacion para modelos pequenos de completado de codigo.
- Docencia y divulgacion sobre limites de los modelos de 135 millones de parametros: ilustra de forma cuantitativa la diferencia entre memorizar plantillas y generalizar a funciones de lista ordinarias (13/32 en el base frente a 7/32 en el editado).
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion, agentes ni tareas de razonamiento: el autor declara explicitamente que no se afirma mejora alguna en reparacion de repositorios, razonamiento o uso de herramientas.

## Benchmarks y rendimiento

Los unicos datos publicados son las comparaciones locales del estudio, bajo las reglas de puntuacion indicadas por el autor:

| Comparacion | Base resuelve | Editado resuelve |
|---|---:|---:|
| Fraseo familiar, 96 tareas | 6 | 74 |
| Fraseo desplazado, 96 tareas | 1 | 22 |
| Funciones de lista ordinarias, 32 tareas | 13 | 7 |

Metricas adicionales del estudio:

| Metrica | Valor |
|---|---|
| Criterio de aceptacion del estudio (comparacion principal) | Fallido |
| Ganadores de siguiente token no relacionados que cambiaron | 10 de 96 |
| KL media | 0,06099 nats |
| Soluciones de soporte usadas para el ajuste | 128 |
| Listas de entrada del grader restringido | 24 |
| Tokens nuevos maximos en decodificacion greedy | 28 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en precision original (el repo pesa 0,3 GB y los pesos son 134,5 millones de parametros); en cuantizacion de 8 bits o 4 bits el requisito seria inferior, aunque el autor recomienda cargar en la precision original.
- GPU recomendadas: cualquier GPU consumer con al menos 1-2 GB de VRAM libre es suficiente; el modelo cabe en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: Transformers (metodo indicado por el autor, sin hooks ni codigo remoto); los tags del Hub incluyen `text-generation-inference` y `endpoints_compatible`. No se documentan instrucciones para llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea del estudio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-135M-Instruct-WSP-Python-v1-experimental | 134.515.008 | No disponible | 74/96 familiar, 22/96 desplazado, 7/32 lista ordinaria | Apache 2.0 | Hugging Face (55 descargas) |
| HuggingFaceTB/SmolLM2-135M-Instruct (base) | 135M | No disponible en la informacion proporcionada | 6/96 familiar, 1/96 desplazado, 13/32 lista ordinaria | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible | Apache 2.0 (familia SmolLM2) | Hugging Face |

La comparativa relevante es frente a su propio modelo base: el checkpoint editado mejora de forma marcada en fraseo familiar (6 a 74 sobre 96) y en fraseo desplazado (1 a 22 sobre 96), pero empeora en funciones de lista ordinarias (13 a 7 sobre 32). El autor no ofrece comparaciones con otros modelos de la misma categoria.

## Limitaciones y advertencias

- La comparacion principal del estudio fallo el criterio de aceptacion: no debe interpretarse como una mejora validada.
- Deriva de pesos: 10 de 96 ganadores de siguiente token no relacionados cambiaron, con KL media de 0,06099 nats, lo que indica efectos colaterales fuera de la tarea objetivo.
- Las tareas del estudio son ejercicios basados en plantillas que reutilizan operaciones atomicas en combinaciones nuevas; pruebas mas amplias pueden exponer falsos positivos.
- Los resultados de los dos paneles del estudio usan operaciones distintas, por lo que no son directamente comparables entre si.
- El autor declara explicitamente que no se afirma mejora en reparacion general de repositorios, razonamiento ni uso de herramientas.
- El formato de entrada es estricto: prefijo crudo exacto sin salto de linea final ni envoltorio de chat; usar otro formato invalida el comportamiento esperado.
- El codigo generado debe inspeccionarse de forma aislada antes de cualquier uso; no hay garantia de correccion fuera del grader restringido.
- Las mediciones son locales y bajo reglas de puntuacion concretas; no establecen habilidad general de programacion ni fiabilidad financiera.
- Se recomienda conservar el checkpoint original para poder revertir.
- La modificacion es independiente y no implica el respaldo de los autores originales de SmolLM2.
- Licencia Apache 2.0: permite uso comercial, pero al ser un artefacto de investigacion sin validacion general, su uso en produccion no esta justificado por los datos publicados.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zzzmahesh/SmolLM2-135M-Instruct-WSP-Python-v1-experimental
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Revision concreta del modelo base citada por el autor: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct/tree/12fd25f77366fa6b3b4b768ec3050bf629380bac
- Documentacion de cambios y sumas de comprobacion: archivo `wsp.json` en el repositorio del modelo
- Licencia: archivo `LICENSE` en el repositorio del modelo (Apache 2.0)
