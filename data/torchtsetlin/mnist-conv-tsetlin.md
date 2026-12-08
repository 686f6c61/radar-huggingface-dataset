# torchtsetlin/mnist-conv-tsetlin

## Resumen

mnist-conv-tsetlin es una maquina de Tsetlin convolucional (convolutional Tsetlin machine) entrenada para clasificar digitos manuscritos del conjunto MNIST, desarrollada por el equipo de la libreria torchtsetlin (V. Thambawita, P. Halvorsen y O.-C. Granmo). No es una red neuronal convencional: carece de capas ocultas y de pesos en coma flotante, y decide la clase contando los votos de clausulas logicas legibles, cada una de las cuales es una conjuncion de condiciones sobre pixeles dentro de una ventana de 10 x 10.

El modelo alcanza un 98,95 % de precision en el conjunto de test de MNIST con solo 2,73 millones de parametros (estados de automata almacenados a un byte por automata, 2,8 MB en total) y un entrenamiento de 77 segundos en una RTX 3090. Su interes no es competir en precision con las CNN clasicas, sino servir como demostracion de inferencia interpretable: cada prediccion puede descomponerse en las clausulas que votaron y en los pixeles concretos que observaron, y el modelo puede ejecutarse en el navegador en JavaScript plano.

Es relevante ahora como referencia practica de la familia de las maquinas de Tsetlin, un paradigma de aprendizaje basado en reglas con hardware-friendly (operaciones enteras y logicas) que esta ganando traccion en entornos con restricciones de energia y en aplicaciones donde la explicabilidad es un requisito, no un extra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Maquina de Tsetlin convolucional (ConvTsetlinMachine), sin capas ocultas ni pesos en coma flotante |
| Parametros totales | 2.730.000 (estados de automata, 1 byte por automata) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (clasificador de imagenes de 28 x 28 pixeles) |
| Tipos de cuantizacion | no disponible; los pesos son estados de automata enteros de 1 byte, sin cuantizacion adicional necesaria |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) |

Otros datos de configuracion: 1.000 clausulas por clase (10.000 en total), ponderadas; hiperparametros T = 500 y s = 10; ventana de 10 x 10 con stride 1 y literales de posicion; 272 literales por clausula (136 caracteristicas y sus negaciones); umbral de binarizacion de pixel `pixel / 255 > 0,3`.

## Arquitectura y entrenamiento

La arquitectura es una maquina de Tsetlin convolucional. La imagen de 28 x 28 se binariza mediante un umbral fijo, y una clausula es una conjuncion (AND) de condiciones del tipo "este pixel esta encendido" y "aquel pixel esta apagado" dentro de una ventana de 10 x 10, mas condiciones sobre las posiciones en las que la ventana puede situarse. Una clausula casa con la imagen si al menos una de las 19 x 19 = 361 posiciones de ventana satisface todas sus condiciones. Cada digito dispone de 1.000 clausulas: la mitad vota a favor de la clase y la mitad en contra, cada una con un peso entero aprendido; la prediccion es el digito con mayor suma de votos.

El entrenamiento uso 55.000 imagenes de entrenamiento de MNIST (5.000 reservadas para elegir la epoca y el test evaluado una sola vez al final), 30 epocas, tamano de lote 32, feedback por lotes, semilla 0 y torchtsetlin 0.10.0, con un tiempo de 77 segundos en una NVIDIA RTX 3090. No se aplico aumento de datos ni ensamblado, y se trata de una unica ejecucion con una sola semilla. La innovacion tecnica destacable es el propio mecanismo de aprendizaje: automatas de Tsetlin que actualizan reglas mediante operaciones enteras, sin retropropagacion ni gradientes, lo que produce un modelo interpretable por construccion y potencialmente eficiente en hardware dedicado.

## Capacidades

- Clasificacion de imagenes de digitos manuscritos (10 clases, 0-9) en formato MNIST.
- Inferencia interpretable: exposicion de las clausulas que votaron y de los pixeles observados (`clause_patch`, `clause_region`).
- Ejecucion en navegador en JavaScript plano, sin dependencias de GPU ni de frameworks de deep learning.
- Binarizacion de entrada controlada por umbral configurable.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, capacidades de agente ni soporte multilingue: es un clasificador de una unica tarea.
- No dispone de modo de razonamiento extendido ni de etiquetas think.

## Casos de uso

- Docencia de aprendizaje automatico interpretable: el modelo permite mostrar en clase, clausula a clausula y pixel a pixel, por que se predice un digito, algo imposible con una CNN opaca.
- Demostraciones interactivas en navegador: el Space oficial dibuja un digito y muestra los votos y los pixeles relevantes, util para divulgacion y ferias cientificas sin infraestructura de servidor.
- Prueba de concepto de despliegue en el borde: con 2,8 MB de pesos enteros y operaciones logicas, es candidato para microcontroladores o FPGA en tareas de clasificacion binaria de imagenes.
- Validacion de la libreria torchtsetlin: sirve como caso de referencia reproducible (`train.py`, `train.log`) para verificar instalaciones y comparar configuraciones de clausulas e hiperparametros.
- Investigacion en maquinas de Tsetlin: linea base rapida (77 segundos de entrenamiento) para experimentar con tamano de pool de clausulas, ventanas y umbrales de binarizacion.
- Clasificacion de formularios o digitos manuscritos en escaneos controlados: con entrada preprocesada al estilo MNIST (digito centrado, claro sobre oscuro), puede integrarse en pipelines de digitalizacion de bajo coste.
- Auditoria de sesgo en clasificadores: al ser un modelo de reglas, permite inspeccionar que patrones de pixeles sustentan cada clase y detectar atajos aprendidos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| Clasificacion de imagenes | MNIST (ylecun/mnist) | test | Accuracy | 0,9895 |
| Clasificacion de imagenes | MNIST (ylecun/mnist) | validacion (5.000 imagenes retenidas) | Accuracy | 0,9900 |

No se han publicado en la informacion disponible resultados comparativos con otras arquitecturas ni desgloses por clase.

## Requisitos de hardware

- VRAM de inferencia: minimos, inferiores a 1 GB; el modelo pesa 2,8 MB y opera con tensores booleanos y enteros.
- GPU recomendadas: cualquier GPU moderna es sobrada; el entrenamiento de referencia se completo en 77 segundos en una NVIDIA RTX 3090.
- Cabe en GPU de consumo (RTX 4090, RTX 3060, GTX 1650) y en CPU sin problema; tambien se ejecuta en navegador en JavaScript.
- Opciones de despliegue: libreria torchtsetlin sobre PyTorch, exportacion a safetensors, ejecucion en el Space de demostracion y port a JavaScript para navegador. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles de forma medida; por el tamano y la naturaleza entera de las operaciones, se espera un coste por inferencia muy bajo, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Precision en MNIST | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mnist-conv-tsetlin | 2,73 M (1 byte por automata) | Imagen 28 x 28 binarizada | 98,95 % (test) | MIT | Hugging Face, ejecutable en navegador |
| CNN pequena tipica para MNIST | 0,1-1 M | Imagen 28 x 28 en coma flotante | ~99 % (referencia habitual, no verificada aqui) | variable | Amplia |
| Maquinas de Tsetlin de mayor tamano | no disponible | Imagen 28 x 28 binarizada | superior segun el autor, sin cifra publicada en esta ficha | variable | Publicaciones academicas |

No se dispone en la informacion proporcionada de resultados numericos de modelos alternativos medidos en las mismas condiciones, por lo que la comparacion cuantitativa queda limitada a la precision declarada por el autor.

## Limitaciones y advertencias

- Entrada restringida: espera un digito unico, claro sobre fondo oscuro, escalado a una caja de 20 x 20 y centrado; otra caligrafia, fotografias o digitos descentrados quedan fuera de su dominio.
- No es el mejor resultado publicado de una maquina de Tsetlin en MNIST; el propio autor lo describe como modelo de demostracion de la libreria, y pools de clausulas mayores y entrenamientos mas largos obtienen mejores cifras.
- Entrenamiento con una sola semilla y sin aumento de datos ni ensamblado: la varianza entre ejecuciones no esta caracterizada.
- Riesgo de sobreajuste a las convenciones de preprocesado de MNIST; el umbral de binarizacion (0,3) es un hiperparametro sensible a la iluminacion y al contraste de la entrada.
- No apto para produccion fuera de la clasificacion de digitos MNIST: no genera texto, no razona, no soporta tool calling ni agentes.
- Sesgos conocidos: no documentados en la model card; al entrenarse solo con MNIST, hereda los sesgos de ese corpus (estilos de escritura y poblaciones representadas).
- Licencia MIT: permite uso comercial y modificacion con atribucion; conviene citar el paper de torchtsetlin y las publicaciones de maquinas de Tsetlin que se utilicen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la metrica de test no esta verificada de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/torchtsetlin/mnist-conv-tsetlin
- Demo en el navegador (Space): https://huggingface.co/spaces/torchtsetlin/mnist-tsetlin-demo
- Paper de torchtsetlin: https://arxiv.org/abs/2611.28195
- Conceptos de maquina de Tsetlin: https://torchtsetlin.org/concepts/tsetlin-machine/
- Pagina de citacion: https://torchtsetlin.org/cite/
- Dataset MNIST: https://huggingface.co/datasets/ylecun/mnist
