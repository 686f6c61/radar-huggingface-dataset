# zzzmahesh/granite-4.0-1b-WSP-Coding-v28

## Resumen

`zzzmahesh/granite-4.0-1b-WSP-Coding-v28` es una edicion experimental de pesos (weight-space programming) sobre el modelo base `ibm-granite/granite-4.0-1b` de IBM, publicada por el usuario zzzmahesh como material de investigacion. Se trata de un checkpoint completo de 1.631.750.144 parametros en formato safetensors, listo para cargar directamente con Transformers, que incorpora una correccion supervisada sin gradientes aplicada a un unico tensor (`model.layers.39.shared_mlp.output_linear.weight`). El problema que aborda es acotado: mejorar la seleccion de ficheros y la generacion de expresiones en un flujo controlado de programacion en Python y Java, con una mejora declarada de 2/16 a 5/16 en el flujo completo.

El modelo pertenece a la familia Granite 4.0 de IBM, identificada en los tags del Hub como `granitemoehybrid`, lo que apunta a una arquitectura hibrida de tipo MoE/SSM en el checkpoint base. La licencia es Apache 2.0 y el autor advierte explicitamente de que los resultados no demuestran una mejora general en programacion ni en capacidades de agente. Es relevante ahora porque ejemplifica una tecnica emergente (edicion de pesos por correccion en espacio de pesos) aplicada sobre modelos pequenos desplegables en hardware modesto, con trazabilidad completa de hashes y trazas de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido (tag `granitemoehybrid` en el Hub; arquitectura del checkpoint base Granite 4.0) |
| Parametros totales | 1.631.750.144 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint completo) |

## Arquitectura y entrenamiento

El checkpoint deriva de `ibm-granite/granite-4.0-1b` (revision `6a7381ba1f54d684ff508d991aeb7dc580157103`), que el Hub etiqueta como `granitemoehybrid`. El autor no documenta la arquitectura interna del modelo base en la model card; solo describe el procedimiento de edicion. Se han modificado un unico tensor, `model.layers.39.shared_mlp.output_linear.weight`, dentro del bloque `shared_mlp` de la capa 39.

El metodo de edicion es una correccion supervisada sin gradientes (gradient-free) ajustada sobre 18 operaciones en Python y Java: ocho operaciones por lenguaje seleccionan entre correcciones de margen vectoriales y escalares con gaps de 1 y 4. La configuracion seleccionada fue `vector4`, que llevo el conteo de tokens correctos en modo teacher-forced de 99 a 109 sobre 125 (87,2% frente a 79,2%). El cambio relativo de la matriz fue del 1,576%. No hay datos sobre tokens de entrenamiento del modelo base, composicion del dataset ni si hubo RLHF o DPO; esa informacion no esta disponible en la model card. Todo el ajuste se ejecuto en CPU con Transformers 5.22.2, PyTorch 2.15.0 y BF16.

## Capacidades

- Generacion de texto y continuacion autoregresiva, tal como corresponde al pipeline `text-generation`.
- Generacion de codigo en Python y Java en el escenario concreto evaluado por el autor: seleccion de fichero entre tres, generacion de dos expresiones de retorno y eleccion de un parche entre tres opciones, con 20 tokens por expresion.
- Capacidad conversacional basica (tag `conversational`).
- Edicion de pesos reproducible: el repositorio incluye un fichero `wsp/replacement.safetensors` y hashes SHA-256 verificables para aplicar la modificacion sobre el modelo base.
- No se documentan capacidades de tool calling, function calling, uso de agentes de multiples pasos, modo de razonamiento con etiquetas think, vision, audio ni razonamiento matematico especifico. Dichas capacidades no estan disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponible; la evaluacion se limita a codigo en Python y Java.

## Casos de uso

- Reproduccion e inspeccion de investigacion sobre edicion de pesos: cargar el checkpoint y comparar la salida frente al modelo base en los mismos prompts permite estudiar tecnicas de modificacion de un unico tensor con control de deriva, dado que el autor aporta hashes exactos y trazas por arm en `wsp.json` y el directorio `wsp`.
- Evaluacion de infraestructura en CPU: al ejecutarse el ajuste y la carga en CPU con BF16 y el modelo completo ocupa unos 3,3 GB de repositorio, sirve como banco de pruebas para medir tiempo de carga y latencia de transformadores pequenos en entornos sin GPU.
- Generacion asistida de parches en herramientas de analisis estatico: el modelo esta evaluado precisamente para elegir un parche entre tres opciones tras un fallo visible, por lo que encaja como bloque de seleccion de parches dentro de un pipeline donde la correccion la proponen heuristicas o un analizador y el modelo elige.
- Seleccion de fichero en tareas de dominio acotado: el controlador evaluado elige un fichero entre tres y el modelo obtiene un 13/16 declarado en la rama de fichero suministrado, lo que permite usarlo como clasificador de destino en scripts reducidos.
- Experimentacion docente o de formacion sobre tecnicas de ajuste sin gradientes (WSP): el repositorio incluye el procedimiento completo de aplicacion, hashes y configuracion, lo que facilita replicar el experimento en un aula o taller de investigacion.
- Base para comparativas de robustez con permutaciones: el autor reporta tres ordenes de ficheros distintos con resultados [2, 6, 4] para stock y [5, 4, 7] para la edicion, de modo que sirve como caso de estudio sobre sensibilidad a layout de lote y orden de opciones.

## Benchmarks y rendimiento

Los unicos datos publicados son del estudio controlado del autor, no de benchmarks generales como MMLU o HumanEval.

| Metrica | Stock (base) | WSP v28 |
|---|---|---|
| Python (sobre 8) | 0 | 3 |
| Java (sobre 8) | 2 | 2 |
| Completo (sobre 16) | 2 | 5 |
| Sin reintentos (sobre 16) | 2 | 4 |
| Fichero suministrado (sobre 16) | 12 | 13 |
| Primeros modulos (sobre 32) | 21 | 21 |
| Cambios de control (sobre 8) | 0 | 1 |

Datos adicionales del estudio: la edicion gano 4 proyectos y perdio 1 en la ruta principal; de 5 veredictos cambiados, los 5 se reprodujeron individualmente. El p-valor de sign-flip emparejado no ajustado sobre ocho grupos de diseno fue de 0,5. Con tres ordenes de fichero distintos, stock resolvio [2, 6, 4] y la edicion [5, 4, 7]. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: el repositorio ocupa 3,3 GB en el Hub; el checkpoint completo en safetensors requiere ese espacio en disco mas las copias de trabajo.
- VRAM estimada: no disponible de forma explicita; con 1.631 millones de parametros, en BF16 serian unos 3,3 GB de pesos, sin datos publicados de activaciones ni de longitud de contexto que permitan un calculo exacto.
- Ejecucion en CPU: el autor reporta haber cargado el modelo y aplicado la edicion en CPU con BF16 (Transformers 5.22.2, PyTorch 2.15.0), lo que confirma viabilidad sin GPU para pruebas lentas.
- GPU recomendadas: no disponible en la informacion proporcionada. No se publican mediciones de latencia ni throughput.
- Opciones de despliegue: Transformers con el tag `endpoints_compatible` del Hub; no se documentan ficheros GGUF ni guias para vLLM, llama.cpp, Ollama o TGI. La carga directa se hace con `AutoModelForCausalLM.from_pretrained` y `AutoTokenizer.from_pretrained`, o aplicando solo el tensor de reemplazo desde `wsp/replacement.safetensors`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| zzzmahesh/granite-4.0-1b-WSP-Coding-v28 | 1.631.750.144 | no disponible | Apache 2.0 | Checkpoint experimental publicado en el Hub, 0 descargas |
| ibm-granite/granite-4.0-1b (base) | mismo orden de magnitud, no detallado en la informacion | no disponible | Apache 2.0 | Modelo base oficial de IBM, revision fijada `6a7381ba...` |
| Alternativas de 1B para generacion de codigo | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada con datos emparejados es frente a su propio modelo base en el banco controlado del autor (tabla de benchmarks). No se dispone de comparaciones con Qwen, Llama u otros modelos de tamano equivalente en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de que los resultados son un estudio supervisado pequeno y no establecen una mejora general en programacion ni en agentes.
- El p-valor no ajustado de 0,5 y la sensibilidad a la mezcla de tareas, el layout de lote y el orden de opciones reducen la confianza estadistica de la ganancia reportada.
- La edicion se limita a un tensor de una capa (`model.layers.39.shared_mlp.output_linear.weight`) con un cambio relativo del 1,576%; no hay garantias de que las mejoras transferan fuera del conjunto de 16 casos evaluados.
- Riesgo de alucinacion: no evaluado ni documentado en la model card.
- Sesgos conocidos: no documentados; al derivar del modelo base de IBM, heredaria los sesgos de este, pero no hay mediciones disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero IBM no avala esta modificacion independiente; el autor lo indica expresamente.
- Los cambios de control (1 sobre 8) indican deriva en prefijos no relacionados, por lo que no conviene usar el checkpoint como sustituto general del base sin validacion previa.
- No hay informacion sobre idiomas soportados, longitud de contexto ni cuantizaciones, lo que impide planificar despliegues en produccion con garantias.
- El repositorio tiene 0 descargas y 0 likes, y el modelo se publico el mismo dia de la consulta; es un artefacto sin validacion de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zzzmahesh/granite-4.0-1b-WSP-Coding-v28
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-1b
- Revision del modelo base usada: https://huggingface.co/ibm-granite/granite-4.0-1b/tree/6a7381ba1f54d684ff508d991aeb7dc580157103
- Directorio de trazas y casos: https://huggingface.co/zzzmahesh/granite-4.0-1b-WSP-Coding-v28/tree/main/wsp
- Licencia: https://huggingface.co/zzzmahesh/granite-4.0-1b-WSP-Coding-v28/blob/main/LICENSE
- Fichero de comparativas y hashes: https://huggingface.co/zzzmahesh/granite-4.0-1b-WSP-Coding-v28/blob/main/wsp.json
