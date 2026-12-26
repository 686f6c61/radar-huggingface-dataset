# NovusEdge/caltrans-spec-mapper-qwen3-14b

## Resumen

`caltrans-spec-mapper-qwen3-14b` es un adaptador LoRA publicado por NovusEdge sobre el modelo base Qwen/Qwen3-14B, especializado en extraccion de requisitos medibles a partir de secciones de las Caltrans Standard Specifications (especificaciones estandar del Departamento de Transportes de California). El adaptador recibe una seccion de la especificacion y devuelve un objeto JSON con una lista de requisitos estructurados (cita textual, propiedad, comparador, valor, unidad, condicion y metodo de ensayo). Es la version de 14B de una familia que incluye tambien un adaptador de 4B entrenado con los mismos datos y el mismo formato de entrada y salida.

El modelo resuelve un problema concreto de extraccion de informacion en el dominio de la construccion: convertir texto normativo denso, con tablas largas y requisitos dispersos, en registros auditables y verificables. Su relevancia practica radica en que el autor documenta un protocolo de troceado de tablas y una comprobacion posterior de cada registro que eleva la precision de 70,0% a 73,4% en su conjunto de prueba, lo que lo convierte en una pieza utilizable dentro de un pipeline con validacion determinista.

El adaptador se distribuye en formato PEFT (safetensors, LoRA) con licencia Apache-2.0, ocupa 0,3 GB en el repositorio y requiere cargarse sobre el modelo base. La model card advierte que necesita aproximadamente 40 GB de VRAM, frente a los 24 GB de la variante de 4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3-14B |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3-14B tiene 14B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles (la model card no los declara; el modelo base Qwen3 soporta multiples idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 16 y alpha 32 aplicado sobre todas las capas de atencion y MLP del modelo base Qwen/Qwen3-14B. El entrenamiento se realizo con SFT en bf16, tasa de aprendizaje 2e-4 y 3 epocas, seleccionando la epoca con menor perdida en un conjunto de validacion separado (epoca 1). El autor indica que, en una prueba previa sobre este mismo modelo base, el rango 64 obtuvo puntuaciones inferiores al rango 16. Todo el entrenamiento se ejecuto en una unica GPU H100 en aproximadamente 45 minutos.

Los datos de entrenamiento son 3.620 ejemplos construidos a partir de unas 1.500 secciones publicas de las Caltrans Standard Specifications, con las tablas largas troceadas en partes, mas una copia de cada ejemplo con errores tipicos de escaneo introducidos. Las etiquetas fueron generadas por un modelo de IA mayor (identificado en la model card como GPT-6.2) y se filtraron eliminando todo registro cuya cita textual no apareciera en la seccion. El adaptador se entrena con la plantilla de chat del repositorio y con el modo de razonamiento desactivado (`enable_thinking=False`), de forma que la plantilla inserta un bloque think vacio tal y como se vio durante el entrenamiento.

## Capacidades

- Extraccion de requisitos medibles de texto normativo de construccion y salida en JSON estructurado con los campos `quote`, `property`, `comparator`, `value`, `unit`, `condition` y `test_method`.
- Clasificacion del comparador en cuatro categorias: `min`, `max`, `eq` y `range`.
- Copia literal de la cita (`quote`) que respalda cada requisito, lo que permite validacion posterior contra el texto de entrada.
- Extraccion de condiciones de aplicacion y de metodos de ensayo cuando el texto los menciona.
- Generacion conversacional con plantilla de chat (pipeline `text-generation`, tag `conversational`).
- Capacidad de trabajar con secciones troceadas en partes y de fusionar resultados con eliminacion de duplicados.
- No se documentan capacidades de vision, audio, tool calling ni uso como agente.

## Casos de uso

- Digitalizacion de especificaciones de obra: alimentar secciones de las Caltrans Standard Specifications y obtener una lista estructurada de requisitos medibles que despues se indexa en una base de datos o en un sistema de gestion documental, gracias a que cada registro incluye la cita textual de origen.
- Control de calidad de prescripciones tecnicas: comparar los requisitos extraidos de una especificacion con las fichas de producto de un proveedor para detectar incumplimientos (por ejemplo, resistencia a compresion minima frente a valor declarado).
- Generacion de listas de verificacion (checklists) de inspeccion: a partir de los campos `property`, `comparator`, `value`, `unit` y `condition` se pueden construir formularios de inspeccion en obra con umbrales y unidades ya normalizados.
- Construccion de un corpus etiquetado para entrenar modelos menores: el adaptador puede usarse como anotador de secciones nuevas y las citas literales permiten filtrar automaticamente los registros no respaldados por el texto.
- Integracion en pipelines de extraccion con validacion determinista: el protocolo de la model card (troceado de tablas de 12-16 celdas no vacias, comprobacion de que la cita aparece en el texto con normalizacion NFKC, y verificacion de que los numeros de `value` estan en la cita) hace que el modelo sea adecuado como primer paso de un pipeline con post-procesado.
- Normalizacion de tablas de gradacion: el modelo devuelve los numeros correctos en tablas de gradacion, aunque el autor advierte que asigna mal la columna o el tamano de agregado, por lo que solo es adecuado si se acompaña de una correccion posterior.
- Analisis comparativo de versiones normativas: procesar la misma seccion de dos ediciones de la especificacion y comparar los conjuntos de requisitos para localizar cambios en umbrales o unidades.
- Restriccion de la salida a JSON valido: el repositorio incluye un `schema.json` que puede aplicarse con JSON guiado en vLLM para garantizar la estructura de la respuesta en produccion.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 140 secciones no vistas en entrenamiento que contienen 482 requisitos. Las puntuaciones "con comprobacion de salida" aplican el filtro deterministico descrito en la model card.

| Version | Secciones evaluadas | Found | Correct | F1 |
|---|---|---|---|---|
| 14B (este adaptador) | 139, sin la tabla de gradacion | 75,7% | 77,7% | 76,7 |
| 4B | 139, sin la tabla de gradacion | 75,5% | 72,7% | 74,1 |
| 14B (este adaptador) | 140, todas | 72,6% | 73,4% | 73,0 |
| 4B | 140, todas | 75,5% | 73,7% | 74,6 |
| 14B (este adaptador), sin comprobacion de salida | 140, todas | 72,6% | 70,0% | 71,3 |

El autor no publica benchmarks generales tipo MMLU, HumanEval o GSM8K para este adaptador.

## Requisitos de hardware

- VRAM estimada: aproximadamente 40 GB segun la model card (frente a los 24 GB de la version de 4B).
- GPU recomendadas: el entrenamiento se realizo en una H100; para inferencia, una GPU con 40 GB o mas es el requisito declarado por el autor.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB segun la propia model card; la alternativa indicada por el autor es la variante de 4B.
- Opciones de despliegue: PEFT para cargar el adaptador sobre el modelo base; la model card menciona vLLM con JSON guiado para restringir la salida a `schema.json`. No se detallan otras opciones de despliegue.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| caltrans-spec-mapper-qwen3-14b (este) | LoRA sobre Qwen3-14B | 14B (base) | No disponible | F1 73,0 en 140 secciones; 76,7 en 139 sin la tabla de gradacion | apache-2.0 | Hugging Face, 34 descargas |
| caltrans-spec-mapper-qwen3-4b | LoRA sobre Qwen3-4B | 4B (base) | No disponible | F1 74,6 en 140 secciones; 74,1 en 139 | No disponible | Hugging Face (enlazado en la model card) |
| Qwen/Qwen3-14B (base) | LLM generalista | 14B | No disponible | No disponible para esta tarea | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Las tablas con dos filas de cabecera no se resuelven bien: en una seccion de prueba que contiene una tabla de gradacion grande con 41 de los 482 requisitos, ambas versiones devuelven los numeros correctos pero los asignan al tamano de agregado o a la columna equivocados. La metrica Found no comprueba el campo `condition`, por lo que no detecta este error.
- El modelo a veces nombra una propiedad con palabras distintas de la clave de referencia y el evaluador del autor cuenta esos registros como incorrectos, lo que sugiere variabilidad en la normalizacion de nombres de propiedad.
- La puntuacion de la version de 14B en el conjunto completo (F1 73,0) es inferior a la de la version de 4B (F1 74,6), por lo que la mejora de tamano no se traduce en mejor rendimiento global en este test.
- Es necesario trocear las tablas largas antes de enviar la entrada: tablas de mas de 16 celdas de datos no vacias o mas de 12 lineas deben cortarse en partes de 12 a 16 celdas y como maximo 10 filas, repitiendo titulo, cabeceras y notas al pie en cada parte; las secciones sin tablas largas pero de mas de 2.200 caracteres deben cortarse entre parrafos.
- Los resultados son parcialmente redundantes entre partes y hay que deduplicar por comparador, valor, unidad y cita.
- Se recomienda un filtro posterior obligatorio: descartar registros con citas de menos de 3 palabras, citas que no aparezcan en el texto enviado (tras normalizar con NFKC, minusculas y colapso de espacios), valores numericos ausentes en la cita o numero incorrecto de valores segun el comparador.
- Las etiquetas de entrenamiento fueron generadas por un modelo de IA mayor y filtradas unicamente por la presencia de la cita en el texto, con el sesgo que ello implica.
- Los datos de entrenamiento provienen de un unico organismo (Caltrans) y de un unico dominio normativo, por lo que la generalizacion a otras normativas no esta demostrada.
- Hay que desactivar el razonamiento (`enable_thinking=False`) y usar la plantilla de chat del repositorio; el orden de los campos JSON importa, porque el modelo aprendio ese orden.
- Riesgo de alucinacion en forma de registros no respaldados por el texto: la comprobacion posterior eleva Correct del 70,0% al 73,4%, lo que confirma que aproximadamente un 3% de las salidas se filtra.
- La model card no documenta sesgos linguisticos ni culturales, ni declara los idiomas soportados; el modelo base Qwen3 es multilingue, pero el adaptador se entreno con texto en ingles.
- La licencia declarada es Apache-2.0, lo que permite uso comercial, pero conviene verificar las condiciones de la licencia del modelo base antes de desplegarlo en produccion.
- No se documentan resultados en usos fuera de la extraccion de requisitos; no debe asumirse capacidad de razonamiento general o generacion libre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NovusEdge/caltrans-spec-mapper-qwen3-14b
- Version de 4B: https://huggingface.co/NovusEdge/caltrans-spec-mapper-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
