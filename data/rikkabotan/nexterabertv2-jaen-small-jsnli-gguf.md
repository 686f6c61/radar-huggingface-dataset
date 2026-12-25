# RikkaBotan/NexteraBERTv2-JaEn-small-jsnli-gguf

## Resumen

NexteraBERTv2-JaEn-small-jsnli-gguf es la version cuantizada en formato GGUF de NexteraBERTv2-JaEn-small-jsnli, un modelo encoder de clasificacion de secuencias (pipeline `text-classification`) afinado por el investigador independiente RikkaBotan y orientado a tareas de inferencia de frases en japones e ingles (el sufijo `jsnli` remite a un ajuste de tipo NLI). Lo relevante de este repositorio no es el modelo base en si, sino el runtime: los pesos se han convertido con NexteraBERTv2.cpp, un runtime en C++ con bindings de Python que carga contenedores GGUF y ejecuta la arquitectura en CPU mediante un kernel int8, sin necesidad de PyTorch.

El repositorio ocupa 0,8 GB e incluye seis ficheros autocontenidos (pesos, hiperparametros, tokenizador y cabeza de clasificacion) en precisiones que van de F32 (333,4 MiB) a Q4_K_M (59,5 MiB). Cada fichero mantiene una concordancia con el modelo fp32 original entre el 97,4 % (Q4_K_M) y el 100 % (F32/F16) sobre 500 ejemplos de validacion.

Su interes practico reside en la combinacion de tamano minimo y despliegue ligero: los ficheros Q4_K_M y Q5_K_M caben en decenas de megabytes y se ejecutan en CPU con una latencia entre 2,3 y 5,0 veces menor que la del modelo fp32 en PyTorch segun los datos del autor. La contrapartida importante es que los ficheros GGUF no son compatibles con llama.cpp, vLLM ni Ollama: solo funcionan con el runtime propio de NexteraBERTv2.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NexteraBERTv2 (modelo encoder de tipo BERT, `nexterabert_v2`); cabeza de clasificacion de secuencias |
| Parametros totales | No disponible de forma explicita; el fichero F32 sin cuantizar ocupa 333,4 MiB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M (formatos ggml de llama.cpp) |
| Idiomas soportados | Japones (`ja`) e ingles (`en`) |
| Licencia | CC BY-SA 4.0 (`cc-by-sa-4.0`) |
| Formato de pesos | GGUF (ficheros autocontenidos con pesos, hiperparametros, tokenizador y cabeza) |

Detalle de los ficheros publicados:

| Fichero | Tipo | Pesos | Tamano |
|---|---|---|---:|
| `NexteraBERTv2-JaEn-small-jsnli-F32.gguf` | F32 | sin cuantizar | 333,4 MiB |
| `NexteraBERTv2-JaEn-small-jsnli-F16.gguf` | F16 | media precision | 170,3 MiB |
| `NexteraBERTv2-JaEn-small-jsnli-Q8_0.gguf` | Q8_0 | 8 bits | 93,8 MiB |
| `NexteraBERTv2-JaEn-small-jsnli-Q6_K.gguf` | Q6_K | 6 bits | 76,5 MiB |
| `NexteraBERTv2-JaEn-small-jsnli-Q5_K_M.gguf` | Q5_K_M | 5 bits, proyecciones de salida a 6 bits | 67,8 MiB |
| `NexteraBERTv2-JaEn-small-jsnli-Q4_K_M.gguf` | Q4_K_M | 4 bits, proyecciones de salida a 6 bits | 59,5 MiB |

## Arquitectura y entrenamiento

La arquitectura del modelo base es NexteraBERTv2, un encoder de la familia BERT adaptada por RikkaBotan. Sobre esta base se ha realizado un ajuste para clasificacion de secuencias en japones e ingles (tarea de inferencia de relacion entre dos frases, segun indica el nombre `jsnli`). La informacion disponible no detalla el numero de capas, dimensiones ocultas, cabezas de atencion ni la longitud de contexto del modelo, ni el volumen de tokens o la composicion del dataset de ajuste; tampoco se especifica si hubo RLHF, DPO u otro tipo de optimizacion preferencial (en un encoder de clasificacion clasico no seria el caso habitual).

La innovacion tecnica del repositorio esta en el proceso de cuantizacion y en el runtime. Los pesos bidimensionales de las capas lineales y la matriz de embeddings se cuantizan; las normalizaciones, kernels de convolucion, sesgos y tensores pequenos se mantienen en coma flotante de 32 bits. Los tipos K exigen filas con un numero de pesos multiplo de 256; el resto de filas usa el tipo uniforme mas proximo, siguiendo la regla de llama.cpp. El runtime en C++ de NexteraBERTv2.cpp cuantiza ademas las activaciones de los tipos cuantizados a 8 bits y ejecuta sobre un kernel int8 compartido, de modo que todos los tipos cuantizados corren a la misma velocidad: la eleccion del tipo solo afecta al tamano en disco y a la precision.

## Capacidades

- Clasificacion de secuencias de texto: prediccion de la relacion entre dos frases o etiquetado de una frase (pipeline `text-classification`), expuesta mediante la funcion `logits` del runtime.
- Inferencia de frases en japones e ingles: el ajuste `jsnli` apunta a tareas de reconocimiento de inferencia textual y parafrasis sobre ese par de idiomas.
- Ejecucion en CPU sin PyTorch: el runtime C++ (`nexterabertv2-cli` o su binding de Python) carga los ficheros GGUF directamente.
- Uso en Python: binding `nexterabertv2_cpp` del repositorio NexteraBERTv2.cpp, con carga de ficheros desde `huggingface_hub`.
- Carga en PyTorch opcional: `python/nexterabert_v2_gguf.py` descomprime el GGUF en el modelo PyTorch original (menor en disco, no mas rapido).
- No soporta generacion de texto, tool calling, capacidades de agente, vision ni audio: es un encoder de clasificacion, no un modelo generativo.

## Casos de uso

- Clasificacion de relacion entre pares de frases en japones e ingles: el modelo devuelve los logits de la cabeza de clasificacion para cada par, por lo que encaja en tareas de inferencia textual (NLI), deteccion de contradiccion o comprobacion de parafrasis en corpus bilingues ja-en.
- Moderacion y filtrado de contenidos en entornos bilingues japones-ingles: al tratarse de un encoder pequeno (59,5 MiB en Q4_K_M) se puede ejecutar en CPU dentro del mismo servidor de aplicaciones, sin GPU, clasificando comentarios o pares pregunta-respuesta.
- Enrutado y deteccion de intencion en asistentes conversacionales: la cabeza de clasificacion puede etiquetar la intencion del usuario o validar si una respuesta candidata se sigue de una pregunta, con latencia baja en CPU.
- Deduplicacion semantica y agrupacion de articulos o tickets bilingues: combinando el encoder con un paso de comparacion de pares, se pueden detectar documentos duplicados o preguntas repetidas en atencion al cliente.
- Despliegue en entornos con restricciones de recursos (edge, contenedores pequenos, pipelines de CI): el runtime en C++ no requiere PyTorch, y el fichero Q4_K_M ocupa menos de 60 MiB, lo que permite incluirlo en imagenes de contenedor ligeras.
- Evaluacion comparativa de cuantizaciones: el propio autor publica la concordancia con fp32 de cada fichero, lo que permite elegir precision frente a tamano en un pipeline de validacion interno (Q8_0 dentro de 0,4 puntos, Q4_K_M dentro de 1,3 puntos segun la model card).
- Investigacion sobre codificacion ligera en CPU: util como banco de pruebas de cuantizacion int8 y de arquitecturas encoder sin dependencia de PyTorch en entornos academicos o de bajo presupuesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, JGLUE u otros) en la informacion proporcionada. Los unicos datos de rendimiento son la concordancia con el modelo fp32 y la velocidad relativa, que se recogen a continuacion.

Concordancia con fp32 (500 ejemplos de validacion; el autor indica que el runtime cuantiza las activaciones a 8 bits, con Q8_0 dentro de 0,4 puntos de fp32 y Q4_K_M dentro de 1,3):

| Tipo de fichero | Concordancia con fp32 | Coseno con fp32 |
|---|---:|---:|
| PyTorch fp32 | - | - |
| F32 | 100,00 | 1,0000 |
| F16 | 100,00 | 1,0000 |
| Q8_0 | 99,80 | 1,0000 |
| Q6_K | 99,60 | 0,9997 |
| Q5_K_M | 98,60 | 0,9990 |
| Q4_K_M | 97,40 | 0,9962 |

Velocidad declarada: con Core Ultra 7 265K y 18 hilos, Q4_K_M en el runtime C++ es entre 2,3 y 5,0 veces mas rapido que PyTorch fp32 para una secuencia (2,0 a 3,5 veces con lote de 8). La medicion se realizo sobre los encoders ingleses extratiny, small y base. Todos los tipos cuantizados corren a la misma velocidad porque comparten kernel int8.

## Requisitos de hardware

- VRAM estimada: no aplica, el runtime indicado es de CPU; los ficheros van de 59,5 MiB (Q4_K_M) a 333,4 MiB (F32), por lo que el modelo cabe en memoria RAM muy reducida.
- GPU recomendadas: no disponibles; el runtime descrito (`nexterabertv2-cli` y sus bindings) ejecuta sobre CPU con kernels int8, y la model card no acredita soporte GPU.
- Cabida en GPU de consumo: no aplica en la implementacion documentada; el tamano es lo bastante pequeno como para residir en cualquier memoria, pero el soporte GPU no esta documentado.
- Opciones de despliegue: NexteraBERTv2.cpp (`nexterabertv2-cli` o binding `nexterabertv2_cpp` en Python) y carga en PyTorch mediante `python/nexterabert_v2_gguf.py` (descomprimido). No son compatibles con `llama-server`, `llama-embedding`, vLLM, TGI ni Ollama: llama.cpp no reconoce esta arquitectura.
- Latencia y throughput: no se publican cifras absolutas en ms; solo las razones relativas frente a PyTorch fp32 citadas arriba (2,3 a 5,0 veces mas rapido en el runtime C++ para una secuencia en Core Ultra 7 265K con 18 hilos).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A modo orientativo, el modelo pertenece a la categoria de encoders de clasificacion bilingues ja-en de tamano pequeno empaquetados en GGUF, pero la model card no aporta referencias a alternativas ni resultados que permitan comparar parametros, contexto, rendimiento o licencia con otros modelos.

## Limitaciones y advertencias

- Incompatibilidad con el ecosistema llama.cpp: pese a usar el contenedor GGUF y los formatos de cuantizacion de ggml, la arquitectura no es reconocida por llama.cpp; no se pueden usar `llama-server`, `llama-embedding` ni herramientas derivadas como Ollama o vLLM.
- Dependencia de un runtime propio: el despliegue exige compilar NexteraBERTv2.cpp o usar su binding de Python; no hay integracion documentada con bibliotecas estandar de la industria.
- Alcance limitado a clasificacion: no genera texto ni soporta tool calling, agentes o razonamiento multietapa; no debe emplearse como modelo conversacional.
- Idiomas: solo japones e ingles; el rendimiento fuera de esos idiomas no esta documentado.
- Longitud de contexto no disponible: no se especifica el maximo de tokens por entrada, lo que impide planificar entradas largas sin validacion previa.
- Riesgo de alucinacion: no aplica de forma directa en clasificacion, pero la salida puede estar calibrada de forma deficiente y producir etiquetas erroneas en textos fuera de dominio; no se publican metricas de evaluacion supervisada (accuracy, F1) que permitan estimar la fiabilidad.
- Perdida de precision por cuantizacion: Q4_K_M se aleja 1,3 puntos porcentuales de fp32 y Q5_K_M 1,4 puntos en la tabla de concordancia; para aplicaciones sensibles conviene Q8_0 o F16.
- Licencia CC BY-SA 4.0: permite uso comercial, pero exige atribucion y que las obras derivadas se compartan con la misma licencia, lo que puede condicionar la integracion en productos propietarios.
- Sesgos y composicion del dataset de ajuste no documentados: no se describe la fuente de los datos de entrenamiento ni se analizan sesgos conocidos.
- Repositorio con baja traccion (481 descargas, 0 likes a la fecha de la ficha): es un modelo de investigacion independiente sin garantias de mantenimiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jsnli-gguf
- Modelo base (no cuantizado): https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jsnli
- Runtime y codigo fuente: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafica de latencia del runtime: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
