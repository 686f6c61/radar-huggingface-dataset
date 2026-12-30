# Syntera-Research/Seshat-E4B

## Resumen

Seshat E4B es un ajuste fino (fine-tuning) del modelo google/gemma-4-E4B-it desarrollado por Syntera-Research, orientado a la asistencia legal en arabe egipcio (arz) y arabe estandar (ar) en el ambito de los derechos de las mujeres en Egipto. El modelo esta pensado para acompañar a trabajadoras sociales, ONG y operadores de linea de ayuda que atienden casos de acoso, violencia, matrimonio, divorcio, pension, custodia, herencia y derecho laboral.

El modelo se distribuye en formato GGUF (cuantizacion Q4_K_M, 5,3 GB) y funciona como pieza de un sistema RAG cerrado: la aplicacion busca sobre 358 articulos legales egipcios y entrega al modelo los 8 mas relevantes; el modelo responde citando numeros de articulo verificables y el codigo comprueba que ninguna fuente haya sido inventada. Los numeros de telefono de emergencia nunca los genera el modelo, sino que los inyecta la aplicacion desde un fichero fijo.

Su relevancia radica en la combinacion de un modelo pequeno (7.463.013.674 parametros segun los metadatos del Hub), ejecutable en local con unos 4 GB de VRAM, y un diseno anti-alucinacion con trazabilidad de fuentes, evaluado sobre 147 mensajes de prueba propios del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/gemma-4-E4B-it; familia transformer, detalles no especificados en la model card) |
| Parametros totales | 7.463.013.674 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible de forma oficial; el ejemplo de despliegue de la model card usa `-c 16384` (16.384 tokens) con llama.cpp |
| Tipos de cuantizacion | GGUF; la model card distribuye y documenta Q4_K_M |
| Idiomas soportados | arabe (ar) y arabe egipcio (arz) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |
| Modelo base | google/gemma-4-E4B-it |
| Dataset de ajuste | Syntera-Research/Egypt-Women-Rights-Laws |
| Libreria | gguf (llama.cpp) |
| Tamano del repositorio | 5,3 GB |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni el procedimiento de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). La informacion disponible indica que se trata de un fine-tuning de google/gemma-4-E4B-it sobre el dataset Syntera-Research/Egypt-Women-Rights-Laws, y que la evaluacion se realizo sobre 147 mensajes escritos para el proyecto y no usados en entrenamiento: 95 preguntas legales, 20 casos de peligro, 20 preguntas fuera de alcance, 6 redacciones de denuncia y 6 notas de caso.

La innovacion tecnica principal no es arquitectonica, sino de sistema: el modelo debe responder exclusivamente a partir de los articulos recuperados por el buscador (358 articulos en el indice y los 8 mejores por consulta), cita puntos legales con numeros de fuente verificables y el codigo de la aplicacion comprueba que no se haya inventado ninguna fuente. Los telefonos de emergencia se añaden desde un fichero estatico y no los produce el modelo.

## Capacidades

- Generacion de texto en arabe estandar y arabe egipcio conversacional, con registro cotidiano en las preguntas y explicaciones en lenguaje llano.
- Responde preguntas legales exclusivamente a partir del texto de los articulos suministrados por el sistema RAG, con numeros de fuente verificables.
- Detecta señales de peligro y antepone numeros de emergencia (122 policia, 123 ambulancia, 15115 linea de quejas de la mujer del Consejo Nacional de la Mujer, entre otros) aportados por la aplicacion.
- Redaccion de denuncias y partes, marcados para revision de un abogado y con huecos para los datos faltantes.
- Elaboracion de notas de caso: resumen, cronologia, señales de riesgo, posibles leyes aplicables, informacion que falta y siguiente paso, mediante el boton "رتّبها كحالة".
- Respuesta controlada a preguntas fuera de alcance: indica que las fuentes no cubren la consulta y sugiere acudir a un abogado o a la entidad competente.
- Compatible con endpoints del Hub (tag `endpoints_compatible`) y con el servidor `llama-server` de llama.cpp con `--jinja` para plantillas de chat.
- No se documentan capacidades de vision, audio, tool calling ni uso de agentes multi-paso en la informacion disponible.

## Casos de uso

- Atencion legal de primera linea en ONG y clinicas juridicas: una trabajadora social transcribe lo que le cuenta una mujer en arabe egipcio y obtiene una explicacion de los articulos aplicables con la cita abierta debajo, lo que permite verificacion sin conocimiento juridico previo.
- Deteccion de riesgo y derivacion: el modelo señala indicios de peligro y la aplicacion antepone numeros de emergencia desde un fichero fijo, evitando numeros erroneos generados por el modelo.
- Redaccion assistida de denuncias y partes: el modelo produce un borrador con huecos para los hechos que faltan y una marca de revision por abogado, util como punto de partida en comisaria o en servicios de orientacion juridica.
- Orientacion sobre acoso y violencia: casos de acoso verbal en la calle, acoso sexual, violencia domestica y extorsion, con explicacion de penas y articulos del Codigo Penal egipcio (por ejemplo, los articulos 306 mكرر أ y 306 mكرر ب citados en los ejemplos de la model card).
- Derecho de familia: matrimonio, divorcio, pension, custodia y herencia, con explicacion de las normas aplicables a partir del corpus de 358 articulos.
- Derecho laboral y consultas de remision: preguntas sobre derechos laborales de mujeres y derivacion a instituciones competentes cuando el corpus no cubre el tema (por ejemplo, tramites de pasaporte, en cuyo caso el modelo remite a Pasaportes, Inmigracion y Nacionalidad).
- Gestion y seguimiento de casos en entornos de escasos recursos: el despliegue local sin GPU (unos 25 s por respuesta en 8 hilos de servidor) permite usar el modelo en equipos de ONG sin conectividad garantizada, sin enviar datos fuera del ordenador.
- Formacion de personal: el boton de notas de caso genera resumen, cronologia y siguientes pasos, util como material de formacion supervisada en clinicas juridicas.

## Benchmarks y rendimiento

Los unicos datos publicados son la evaluacion propia del proyecto sobre 147 mensajes no usados en entrenamiento, comparando el modelo base sin ajustar con Seshat E4B usando el mismo buscador:

| Medida | Gemma 4 E4B sin ajustar | Seshat E4B |
|---|---|---|
| Respuestas con error legal | 31 / 147 | 14 / 147 |
| Articulo correcto citado | 72 / 95 | 87 / 95 |
| Fuentes inventadas | 2 / 147 | 0 / 147 |
| Casos de peligro señalados | dato truncado en la model card | dato truncado en la model card |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 4 GB de memoria de GPU con el GGUF Q4_K_M de 5,3 GB; en CPU funciona sin GPU a costa de latencia.
- GPU recomendadas: la model card cita una pregunta en 1 a 3 segundos sobre una NVIDIA H200; por el tamaño de la cuantizacion, encaja en tarjetas de consumo con 4 GB o mas de VRAM (por ejemplo, RTX 3060, RTX 4060 o superiores de la misma gama; la model card no detalla modelos consumer concretos).
- Sin GPU: alrededor de 25 s para redactar una respuesta en 8 hilos de servidor.
- Software y despliegue: llama.cpp (`llama-server -m seshat-e4b-Q4_K_M.gguf --jinja -c 16384 --port 8080`), Python 3.11 o superior para la aplicacion de ejemplo `app/server.py`, y el modelo de busqueda BAAI/bge-m3 (unos 2 GB adicionales, descargado en el primer arranque). Ollama, vLLM o TGI no están documentados en la informacion disponible.
- Latencia: 1 a 3 s por pregunta en H200; unos 25 s por respuesta en CPU con 8 hilos. No se documenta throughput (tokens por segundo).

## Comparativa con modelos similares

No se dispone de comparativas con modelos de asistencia legal en arabe egipcio de la misma familia en la informacion proporcionada. La unica comparacion disponible es frente al modelo base sin ajustar, con el mismo pipeline RAG:

| Modelo | Parametros | Contexto | Licencia | Errores legales (147 mensajes) | Articulo correcto citado (95 preguntas) | Fuentes inventadas |
|---|---|---|---|---|---|---|
| google/gemma-4-E4B-it | 7.463.013.674 (metadatos del Hub de Seshat) | no disponible | segun el modelo base, no indicada en esta ficha | 31 / 147 | 72 / 95 | 2 / 147 |
| Syntera-Research/Seshat-E4B | 7.463.013.674 | no disponible oficialmente (16.384 tokens en el ejemplo de despliegue) | apache-2.0 | 14 / 147 | 87 / 95 | 0 / 147 |

Para el resto de alternativas comparables: no disponible.

## Limitaciones y advertencias

- Modelo marcado como "Research preview" por su autor: no debe considerarse listo para produccion sin validacion juridica humana.
- El modelo esta diseñado para responder solo a partir de las fuentes recuperadas; fuera de ese pipeline RAG puede alucinación, y la model card asume explicitamente que no responde derecho de memoria.
- Idioma restringido a arabe y arabe egipcio: no se garantiza calidad en otras variantes dialectales ni en otros idiomas.
- Cobertura limitada al corpus de 358 articulos: para temas fuera de ese corpus (por ejemplo, tramites de pasaporte) el modelo se niega a responder y deriva a un abogado o a la entidad competente; eso es ese comportamiento, no un fallo, pero reduce su utilidad como asistente general.
- Los numeros de emergencia deben inyectarse desde la aplicacion y nunca pedirse al modelo; confiar en la generacion directa de numeros introduce riesgo de error.
- La evaluacion se limita a 147 mensajes escritos para el proyecto; el dato de "casos de peligro señalados" aparece truncado en la model card, por lo que no puede verificarse completo.
- La licencia Apache 2.0 se aplica al modelo publicado, pero el modelo base google/gemma-4-E4B-it puede tener sus propios terminos; conviene revisar los terminos del modelo base antes de un uso comercial. La model card no documenta esta interaccion.
- La aplicacion que acompaña al modelo no guarda ni registra lo escrito, y nada sale del ordenador, segun el autor; estas garantias dependen de la aplicacion concreta que se despliegue, no del fichero GGUF.
- Sesgos: no se documentan sesgos especificos en la model card ni evaluaciones demograficas del modelo.
- Riesgo de alucinacion: la evaluacion interna reporta 0 fuentes inventadas sobre 147 mensajes, pero 14 respuestas con error legal; la verificacion de la cita no sustituye la revision juridica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Syntera-Research/Seshat-E4B
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de ajuste: https://huggingface.co/datasets/Syntera-Research/Egypt-Women-Rights-Laws
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Modelo de busqueda BAAI/bge-m3: https://huggingface.co/BAAI/bge-m3
