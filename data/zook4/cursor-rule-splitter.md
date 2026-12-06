# zook4/cursor-rule-splitter

## Resumen

Cursor Rule Splitter es un clasificador de texto muy ligero desarrollado por el usuario zook4 (asociado al proyecto Threshold), publicado en Hugging Face con el identificador `zook4/cursor-rule-splitter`. Su funcion es clasificar linea a linea las instrucciones en ingles contenidas en ficheros de reglas de Cursor (el editor de codigo con IA), agrupandolas por proposito para que el desarrollador pueda auditar si instrucciones no relacionadas deberian vivir en ficheros separados. Resuelve un problema concreto de higiene de configuracion: los ficheros de reglas de Cursor tienden a acumular instrucciones heterogeneas y el modelo ayuda a detectar esa mezcla.

No es un modelo de lenguaje generativo ni un transformer: se trata de un clasificador de caracteristicas de palabras y bigramas, sin dependencias externas, cuyos pesos se aprendieron a partir de 72 ejemplos sinteticos escritos a mano. No hay informacion publica sobre arquitectura neuronal, numero de parametros, longitud de contexto ni cuantizacion, por lo que la mayoria de especificaciones tecnicas convencionales no estan disponibles.

Su relevancia es acotada y practica: demuestra un enfoque de inferencia en navegador para tareas de clasificacion de lineas de instruccion, con un CLI en Node.js 20 o superior y una demo en Hugging Face Spaces. El modelo esta pensado exclusivamente para texto en ingles y su evaluacion en repositorios de produccion aun esta pendiente segun la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de caracteristicas de palabras y bigramas (sin dependencias, no neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasifica linea a linea de forma independiente) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio con `cli.mjs`, `train.mjs` y `results.json`) |

## Arquitectura y entrenamiento

El modelo no emplea una arquitectura transformer ni MoE ni SSM. Segun la model card, es un clasificador "dependency-free" que puntua caracteristicas de palabras presentes y de pares de palabras (bigramas). Los pesos se aprendieron a partir de 72 ejemplos sinteticos escritos a mano, lo que lo situa en la categoria de modelos de juguete o utilitarios de dominio muy especifico, no de modelos de lenguaje de proposito general.

El entrenamiento es reproducible mediante el script `train.mjs` incluido en el repositorio. La evaluacion se realizo sobre un conjunto sintetico separado de 28 lineas: el modelo acerto 25 etiquetas, incluyendo cuatro respuestas de revision esperadas, y las tres lineas restantes se enviaron a revision (abstencion). La model card indica explicitamente que la evaluacion en repositorios de produccion esta pendiente. No se documentan tecnicas de RLHF, DPO ni innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion de lineas individuales de instrucciones en ingles en siete etiquetas: `interface`, `api`, `database`, `testing`, `build_release`, `repo_wide` y `needs_review`.
- Abstencion explicita: cuando el modelo no esta seguro, asigna la etiqueta `needs_review` en lugar de forzar una categoria.
- Auditoria de ficheros de reglas de Cursor: agrupa lineas por proposito y devuelve numeros de linea de origen en formato JSON.
- Omision de contenido no relevante: salta el front matter YAML inicial, los encabezados Markdown y los bloques de codigo delimitados.
- Inferencia en navegador mediante la demo de Hugging Face Spaces, sin necesidad de backend.
- Ejecucion local mediante CLI: `node cli.mjs path/to/rule.mdc` con Node.js 20 o superior.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de pensamiento.

## Casos de uso

- Auditoria de ficheros de reglas de Cursor: el desarrollador ejecuta el CLI sobre un `.mdc` y obtiene las instrucciones agrupadas por proposito para decidir si conviene dividir el fichero en varios mas pequenos y cohesionados.
- Refactorizacion de configuracion de equipos: en un repositorio compartido, el modelo permite revisar rapidamente si las reglas de UI, API y base de datos estan mezcladas en un unico fichero y separarlas por dominio.
- Integracion en pipelines de linting de documentacion: el CLI devuelve JSON con grupos y numeros de linea, lo que facilita incorporar comprobaciones automaticas en CI sobre la estructura de los ficheros de reglas.
- Revision asistida en pull requests: al clasificar cada linea, un revisor puede detectar instrucciones ambiguas o fuera de alcance antes de aprobar cambios en la configuracion del editor.
- Demo interactiva en navegador: el Space permite a un equipo probar el comportamiento del clasificador con sus propias lineas sin instalar nada, util para validar si el enfoque encaja antes de adoptarlo.
- Formacion y ejemplos didacticos: al ser reproducible con `train.mjs` y tener un conjunto de evaluacion pequeno, sirve como ejemplo de clasificador de texto sin dependencias para talleres o prototipos.
- Clasificacion de lineas de instruccion en herramientas internas: el modelo puede reutilizarse como componente de un sistema mayor que necesite etiquetar instrucciones de desarrollo por area funcional, siempre en ingles.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Tamano | Aciertos | Observaciones |
|---|---|---|---|
| Conjunto sintetico separado | 28 lineas | 25 etiquetas correctas | Incluye cuatro respuestas de revision esperadas; las tres lineas restantes se enviaron a revision |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La evaluacion en repositorios de produccion esta pendiente segun la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el clasificador no requiere GPU.
- GPU recomendadas: ninguna; la inferencia es en CPU o en navegador.
- Cabe en cualquier consumer GPU y en cualquier equipo sin GPU.
- Opciones de despliegue: CLI local con Node.js 20 o superior (`node cli.mjs`), demo en Hugging Face Spaces (inferencia en navegador) y reproduccion del entrenamiento con `node train.mjs`.
- Latencia y throughput estimados: no disponibles; al puntuar caracteristicas de palabras y bigramas por linea, el coste por linea es muy bajo, pero no se publican cifras.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (clasificadores de lineas de instruccion para ficheros de reglas de editores) ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Solo soporta ingles; las lineas en otros idiomas no estan cubiertas.
- Entrenado con solo 72 ejemplos sinteticos, lo que limita su generalizacion a repositorios reales; la evaluacion en produccion esta pendiente.
- Clasifica cada linea de forma independiente: la prosa que ocupa varias lineas o las lineas que abarcan varios temas pueden producir grupos inciertos o incompletos.
- No genera globs de rutas; solo recomienda grupos para revision.
- Puede abstenerse con frecuencia mediante la etiqueta `needs_review`, lo que exige revision humana.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si de clasificacion erronea en lineas ambiguas.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de integrarlo en produccion.
- Sin descargas ni likes en el momento de la consulta, y creado y actualizado en la misma fecha, lo que sugiere un proyecto muy reciente y sin validacion externa.
- No es un modelo de lenguaje: no genera texto, no razona y no debe usarse para tareas fuera de la clasificacion de lineas de instruccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zook4/cursor-rule-splitter
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/zook4/cursor-rule-splitter
- Reglas predefinidas de Threshold: https://usethreshold.co/?utm_source=huggingface&utm_medium=referral&utm_campaign=cursor_rule_splitter&utm_content=model_card
