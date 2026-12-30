# zzunkie/looped-lens-readers

## Resumen

Looped Lens Readers (fase 2, equipo zzunkie) es un conjunto de pesos auxiliares de interpretabilidad publicados en Hugging Face por el usuario zzunkie, entrenados sobre el modelo base `thinkingmachines/Inkling-2-Mini`. No es un modelo generativo en si mismo, sino un paquete de "lentes" (readers linealizados de baja rama, gating y mapas de proyeccion) que permiten sondear estados internos ocultos del modelo base en puntos concretos del bucle de capas: parches de imagen, finales de pareados poeticos, sumas encadenadas y ediciones de estado para materializar lo que las ultimas capas del modelo pueden llegar a nombrar.

El repositorio contiene ocho ficheros `readers-*.safetensors` (mas `readers-21` como copia de tensores de 16 a 20), con unos 1,2 GB en total. Los readers se entrenaron sin modificar el modelo base, congelado, en la infraestructura NDIF, usando cross-entropy sobre los tokens objetivo de tareas concretas (copias de texto, rasgos del usuario, errores ortograficos, rimas, cadenas de pasos, hechos de dos saltos, entre otras). La licencia del repositorio es Apache 2.0.

Su relevancia en diciembre de 2026 radica en que forma parte del Looped Lens Challenge, una linea de investigacion sobre como extraer representaciones legibles de redes con recurrentes/bloques iterados, y en que demuestra que un modelo con dos bloques subyacentes (visitados 42 veces en el caso de Inkling 2 Mini) expone informacion semantica muy concreta en estados intermedios. La ficha informa de una parte parcial de la documentacion: la model card se corta tras `readers-18`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lectores lineales/gated sobre estados de un modelo base con bucle iterado (Inkling 2 Mini); ediciones de estado de baja rama (A de 2304 x r, B de r x 2304, sesgo c de 2304) |
| Parametros totales | No disponible (el repo pesa 1,2 GB en safetensors; no hay desglose de parametros por reader) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en la model card (el reader `first` fue entrenado con hechos en seis idiomas, segun la seccion de datos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ficheros `readers-16.safetensors` a `readers-36.safetensors`, y `readers-21.safetensors`) |

## Arquitectura y entrenamiento

Los lectores operan sobre el estado interno de `thinkingmachines/Inkling-2-Mini`, un modelo con dos bloques que se repiten en bucle (el propio README menciona "visit 42" y "visit 43" y una dimension oculta de 2304). Cada reader es una funcion sencilla sobre ese estado: `readers-16` contiene dos lectores pequenos del estado que recibe la lente en un token; `readers-17`, `18`, `19` y `20` contienen ediciones de baja rama del estado de un token de texto (rank r=256, 256 y 64, segun el caso) que se aplican al estado que entra en la visita 42 y se pasan por las capas 18 a 23 del modelo base, su mezcla final de bloque, su normalizacion y su unembedding, restringiendo a un solo token el alcance de la atencion. Asi, la salida de esos readers es la lista de diez tokens mas probables para ese estado transformado.

Los readers de imagen (`patch.*`) usan una red `gelu` con residuo: `s = patch.b · gelu(patch.a · e + patch.a0) + patch.b0 + patch.skip · e`, aplicada al embedding del parche normalizado a raiz de unidad y entrenada sobre 5.000 fotografias de Visual Genome (CC BY 2.0), 900 imagenes sinteticas (paginas de texto, pantallas de apps, graficos, formas) y 3.112 imagenes de PixMo-Cap. Los readers de versos (`verse.*`) usan un gate y un mapa de baja rama sobre el estado reservado tras la sexta capa, entrenados con 48.000 lineas del Gutenberg Poetry Corpus y frases de Tatoeba, usando el diccionario de pronunciacion CMU para las rimas. Las ediciones `first` y `second` se entrenaron con 43.000 filas cada una, y `sums` con 37.000 filas (sumas de dos pasos, cadenas de pasos, copia con una palabra a retener, rasgos del usuario, frases de Tatoeba cortadas en una errata, rimas, hechos de dos saltos de TwoHopFact, hechos cotidianos en seis idiomas y escenas autogeneradas).

## Capacidades

- Sondear estados intermedios concretos del modelo base Inkling 2 Mini (visitas 42 y 43, estados de la 16 a la 20, de la 27 a la 36) y devolver predicciones de tokens.
- Analisis de parches de imagen: puntua 11 colores, la luminosidad y palabras de objeto para cada parche, con regla para distinguir parche de imagen de token de texto por la magnitud del embedding (por debajo de 30 frente a 39 o mas).
- Lectura de la palabra final de un pareado y recuperacion de palabras que riman con ella, con el estado reservado tras la sexta capa.
- Edicion de estado con objetos de baja rama (`first`, `second`, `sums`, `mid36`) para comprobar que nombres pueden arrastrarse desde las ultimas capas del modelo.
- No hay soporte de tool calling, agentes, vision general, audio ni generacion libre: las readers no son un modelo instructivo.
- No dispone de modo de razonamiento tipo think en el paquete de readers.

## Casos de uso

- Analisis de interpretabilidad en modelos iterados: los readers `readers-17` a `readers-20` permiten probar que informacion retiene el estado entre visitas 42 y 47, y si las capas 18 a 23 pueden recuperar un hecho de dos saltos o el valor de una cadena de sumas.
- Auditoria de representacion visual: el lector `patch.*` puntua colores, tonalidad y categorias de objeto en cada parche de una imagen, util para estudiar como el modelo base codifica escenas a partir de parches con embeddings muy separados de los tokens de texto.
- Evaluacion de memoria de trabajo en copias y listas: el reader `first` mide si el estado conserva una palabra indicada al copiar una frase, util para disenar pruebas de segumiento de instrucciones en modelos recurrentes.
- Estudio de terminacion de pareados: el lector `verse.*` permite ver que palabra cierra una linea y que rimas tiene asociadas a partir del estado tras la sexta capa, lo que sirve para investigar la generacion poetica con modelos.
- Deteccion de errores ortograficos y continuacion de palabra: `first` y `second` predicen la palabra correcta o la siguiente palabra a partir de una frase de Tatoeba cortada, util en pipelines de revision automatica y en la validacion de modelos de lenguaje.
- Evaluacion de hechos cotidianos y multilingues: los readers entrenados con dias, meses, opuestos y sumas pequenas en seis idiomas (objetivo en ingles) sirven para medir el sesgo de traduccion interna de un modelo multilingue.
- Reproduccion de resultados del Looped Lens Challenge: los ocho ficheros permiten reproducir el pipeline de lectura del equipo zzunkie sobre un modelo Inkling 2 Mini alojado en NDIF, sin recurrir a preguntas del banco de pruebas del reto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe conjuntos de entrenamiento y fuentes de datos (Visual Genome, PixMo-Cap, Gutenberg Poetry Corpus, Tatoeba, TwoHopFact), pero no reporta cifras de MMLU, HumanEval, GSM8K ni similares. El autor advierte ademas que uso WorkspaceBench para medir y elegir visitas y pasos de entrenamiento, por lo que sus propias cifras sobre esa bateria serian "algo optimistas".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. El repositorio ocupa 1,2 GB en safetensors; los readers son pequenos, pero la inferencia exige cargar tambien el modelo base `thinkingmachines/Inkling-2-Mini`, cuya memoria no se documenta aqui.
- GPU recomendadas: no disponible en la informacion proporcionada. El README indica que los entrenamientos se ejecutaron en NDIF sin detallar el hardware.
- Cabe en GPU de consumo: no disponible. Los lectores en si caben con holgura por tamano, pero la carga completa depende del modelo base.
- Opciones de despliegue: el repositorio usa `library_name: safetensors`; no se menciona vLLM, llama.cpp, Ollama ni TGI. Se presume que la evaluacion se hace cargando los tensores con `safetensors` y ejecutando las capas del modelo base manualmente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / recurso | Que es | Parametros | Contexto | Licencia | Disponible en HF |
|---|---|---|---|---|---|
| `zzunkie/looped-lens-readers` | Paquete de lectores de interpretabilidad sobre Inkling 2 Mini | no disponible (repo 1,2 GB) | no disponible | Apache 2.0 | Si |
| `thinkingmachines/Inkling-2-Mini` | Modelo base sobre el que se entrena este paquete | no disponible | no disponible | no disponible en esta ficha | Si |
| Otros equipos del Looped Lens Challenge (fase 2) | Lectores similares para el mismo modelo base | no disponible | no disponible | no disponible | no verificado en la informacion |
| Readers de interpretabilidad publicos tipo `TransformerLens` | Librerias/herramientas de sondeo, no pesos | no aplica | no aplica | MIT/Apache 2.0 segun proyecto | no disponible para esta comparativa |

## Limitaciones y advertencias

- Los readers no son un modelo conversacional ni generativo: devuelven top-10 de tokens para estados concretos y, aunque se usen sobre un texto, no producen una respuesta acompañada.
- El autor indica explicitamente que la linea que produce una edicion de estado "no es un informe de lo que el modelo habria dicho a continuacion", sino lo que esas capas pueden llegar a nombrar desde el estado, y que la edicion puede estar direccionando: debe tratarse como una conjetura sobre el estado.
- Los readers de versos no demuestran que el modelo haya elegido ya la siguiente rima: la rima procede de una tabla (CMU Pronouncing Dictionary).
- `readers-37.safetensors` es el unico entrenado con preguntas de WorkspaceBench; ninguna version entregada del lens lo ha usado. El resto de readers se entrenaron con datos evitando preguntas del reto, del banco de pruebas y de WorkspaceBench, salvo en dias, meses, opuestos y numeros pequenos, donde las respuestas coinciden.
- El autor advierte que utilizo WorkspaceBench para medir y decidir que visitas usan edicion y durante cuantos pasos de entrenamiento, por lo que sus cifras sobre esa bateria pueden ser optimistas.
- Sesgos de idioma: el reader `first` se entreno con hechos en seis idiomas pero con objetivo en ingles, de modo que el sesgo hacia el ingles es plausible y no se han publicado evaluaciones por lengua.
- El repo tiene 0 descargas y 0 likes en el momento del registro; se trata de un artefacto de investigacion reciente (creado el 24 de diciembre de 2026), sin validacion externa.
- La model card disponible esta cortada tras `readers-18` (`mid36` y siguientes sin describir): parte del contenido funcional de los ficheros 19, 20, 21, 27, 29, 30, 32 y 36 no es verificable a partir de la informacion proporcionada.
- No se describe cuantizacion, context window ni idiomas soportados del modelo base en esta ficha; deben consultarse en la ficha de `thinkingmachines/Inkling-2-Mini`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zzunkie/looped-lens-readers
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- WorkspaceBench (MIT): https://github.com/camila-blank/workspace-bench
- Dataset PixMo-Cap: https://huggingface.co/datasets/allenai/pixmo-cap
- Dataset TwoHopFact: https://huggingface.co/datasets/soheeyang/TwoHopFact
- Gutenberg Poetry Corpus: https://github.com/aparrish/gutenberg-poetry-corpus
- Tatoeba: https://tatoeba.org
- Paper referenciado en los tags (arXiv:1602.07332): https://arxiv.org/abs/1602.07332
- DOI citado por el autor (Yang et al. 2024, CC BY 4.0): https://doi.org/10.1145/3637528.3672048
