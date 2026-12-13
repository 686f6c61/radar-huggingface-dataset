# veeso/usem-500k-zh

## Resumen

µSEM-500K-zh es un modelo de embeddings estáticos para chino simplificado disenado especificamente para microcontroladores. Lo desarrolla veeso y se distribuye bajo licencia MIT. Convierte texto en vectores de 64 valores, lo que permite a un dispositivo empotrado emparejar comandos y buscar en manuales sin conexion. Es un modelo model2vec derivado de minishlab/potion-multilingual-128M, afinado sobre el corpus veeso/usem-corpus-zh.

El nombre hace referencia al numero de pesos, no de bytes: 512.000 pesos (8.000 entradas de vocabulario por 64 dimensiones). El fichero empaquetado ocupa 651.448 bytes porque incluye tambien el vocabulario y una escala por fila. Esta pensado para caber en unos 700 KB de memoria flash, lo que lo hace viable en placas como el ESP32-S3.

Su relevancia radica en llevar recuperacion semantica y enrutado de intenciones a hardware con recursos muy limitados, sin runtime ni libreria en el dispositivo. Los ambitos declarados son domotica, mantenimiento industrial, robotica, diagnostico en el borde y configuracion de dispositivos. No obstante, sus metricas de enrutado son bajas y el propio autor lo advierte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estaticos (model2vec), sin transformer |
| Parametros totales | 512.000 (8.000 entradas x 64 dimensiones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens de entrada como maximo |
| Tipos de cuantizacion | INT8 con una escala por fila |
| Idiomas soportados | Chino simplificado (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors), packed.bin, tokenizer.json |

## Arquitectura y entrenamiento

Se trata de un modelo de embeddings estaticos de tipo model2vec: cada token del vocabulario tiene asociado un vector fijo y la representacion de un texto se obtiene combinando los vectores de sus tokens (en este caso, el chino se lee caracter a caracter y la palabra es la media de sus caracteres). No hay atencion ni capas transformer en inferencia, de ahi su huella minima y su coste de computo casi nulo. El vocabulario es de 8.000 entradas con ancho 64, cuantizado a INT8 con una escala por fila.

El modelo parte de minishlab/potion-multilingual-128M y se afina sobre el dataset veeso/usem-corpus-zh, que es una traduccion del corpus en ingles. La calidad proviene de una unica ejecucion de entrenamiento (un solo seed). El split de test fue revisado unicamente por una IA (Claude Opus 5.5) y no por un hablante nativo de chino simplificado; la seleccion de configuracion se hizo sobre validacion y el test se puntuo una sola vez. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de embeddings de texto en chino simplificado: convierte frases en vectores normalizados de 64 valores.
- Enrutado de comandos a intenciones (routing): asigna un comando de entrada a una de las intenciones definidas por la aplicacion.
- Busqueda de pasajes en manuales (retrieval): devuelve los tres pasajes mas cercanos a una consulta (Hit@3).
- Deteccion de comandos negativos o fuera de dominio, con una tasa de falsos positivos documentada.
- Ejecucion sin runtime ni libreria en el dispositivo: los pesos y el tokenizer estan en formatos estandar (safetensors, tokenizer.json).
- Carga tambien en ordenador mediante la libreria model2vec (StaticModel.from_pretrained).
- Verificacion de implementaciones contra reference.json (textos de prueba con token ids y vectores) con tolerancia de 1e-5.
- No dispone de tool calling, razonamiento multi-paso, vision, audio ni modo de pensamiento; es exclusivamente un modelo de embeddings.

## Casos de uso

- Domotica por voz o texto en el dispositivo: el modelo empareja comandos como "abrir la bomba de agua" con la intencion correspondiente de forma local, sin red, gracias a sus 512.000 pesos y su busqueda en microsegundos.
- Mantenimiento industrial offline: busqueda de pasajes relevantes en manuales tecnicos traducidos, usando Hit@3 para devolver los tres fragmentos mas cercanos a la consulta del operario.
- Robotica empotrada: enrutado de instrucciones de operacion a rutinas predefinidas en un ESP32-S3, con un coste de heap pico de unos 4 KB segun las mediciones del autor.
- Diagnostico en el borde: clasificacion de mensajes de error o sintomas hacia categorias de fallo conocidas, sin enviar datos a la nube.
- Configuracion de dispositivos: interpretacion de ordenes de ajuste (parametros, modos) en un panel o interfaz embebida con memoria flash limitada.
- Prototipado en ordenador: uso del mismo modelo via model2vec para desarrollar y validar la logica de enrutado antes de desplegarla en la placa.
- Filtrado de comandos fuera de dominio: descarte de entradas negativas antes de ejecutar una accion, apoyandose en la metrica de "wrong action" para calibrar el umbral.

## Benchmarks y rendimiento

Metricas de calidad (split de test y validacion del corpus µSEM-Corpus-zh):

| Medida | Test | Validacion |
|---|---:|---:|
| Precision de enrutado (routing accuracy) | 19,72 % | 20,88 % |
| Hit@3 en manuales | 61,76 % | 52,52 % |
| Hit@3 general (traducido) | 42,55 % | 30,77 % |
| Acciones erroneas (wrong actions) | 26 de 742 | 13 de 753 |

El test contiene 431 comandos, 742 comandos negativos, 442 consultas de manual y 141 preguntas generales traducidas. La validacion contiene 498, 753, 278 y 182 respectivamente.

Rendimiento en placa ESP32-S3 (rev v0.2, 16 MB flash, 240 MHz, sin PSRAM):

| Medida | µSEM-500K-zh |
|---|---:|
| Imagen de firmware | 889.888 bytes |
| Heap pico | 3.932 de 73.744 bytes |
| Pila usada | 4.176 de 322.668 bytes |
| Busqueda en caliente | 501 µs |
| Busqueda en frio | 938 µs |
| Turno en caliente | 2.959 µs |
| Turno en frio | 2.015 µs |
| Asignaciones en busqueda en caliente | 0 |
| Casos de busqueda superados | 10 de 12 |
| Casos de turno superados | 11 de 12 |

Casos de busqueda fallidos: motor-overheat y off-topic. Caso de turno fallido: paraphrase-put-on. La desviacion maxima en placa respecto a reference.json es de 6,0e-08 por componente (limite 1e-05).

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo empaquetado ocupa 651.448 bytes y requiere en torno a 700 KB de flash.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU y en microcontroladores.
- Cabe en GPU de consumo: si, aunque es innecesario; tambien en placas como el ESP32-S3 (medido con 16 MB de flash y sin PSRAM).
- Opciones de despliegue: model2vec (Python, StaticModel.from_pretrained), cualquier runtime que lea model.safetensors y tokenizer.json, y firmware empotrado propio (el autor referencia esp-agent).
- Latencia y throughput: busqueda en placa de 501 µs en caliente y 938 µs en frio; turno de 2.959 µs en caliente y 2.015 µs en frio. Cero asignaciones en una busqueda en caliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| µSEM-500K-zh | 512.000 | 512 tokens | MIT | Embeddings estaticos INT8 para microcontroladores |
| µSEM-1M-zh (mismo autor) | No disponible (mayor) | No disponible | MIT | Version de mayor tamano del mismo autor |
| minishlab/potion-multilingual-128M (base) | 128M (aprox.) | No disponible | No disponible | Modelo base multilingue del que deriva |

No se dispone de datos de benchmarks comparativos directos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El enrutado es bajo: solo el 19,72 % de los comandos de test llegan a la intencion correcta, y 26 de 742 comandos negativos se asignan a una intencion de todos modos.
- Fallan casos de busqueda en placa: 2 de 12 casos traducidos (motor-overheat y off-topic).
- Los datos estan traducidos automaticamente y el test fue revisado por una IA, no por un hablante nativo de chino simplificado.
- El chino se lee caracter a caracter: el vocabulario contiene caracteres sueltos y las palabras son la media de sus caracteres, por lo que el enrutado necesita comandos de ejemplo con la misma redaccion.
- Nombres e identificadores de dispositivos resultan dificiles; hay que anadir los nombres reales como ejemplos.
- La calidad proviene de una unica ejecucion de entrenamiento (un solo seed).
- Nunca reutilizar vectores almacenados ni prototipos de otro modelo: un prototipo de igual anchura puede aceptarse sin error y comparar vectores no relacionados; hay que reembeber tras cada cambio de modelo o etiqueta.
- La licencia MIT permite uso comercial, pero las metricas de calidad obligan a validar el modelo con datos propios antes de llevarlo a produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veeso/usem-500k-zh
- Modelo hermano µSEM-1M-zh: https://huggingface.co/veeso/usem-1m-zh
- Dataset µSEM-Corpus-zh: https://huggingface.co/datasets/veeso/usem-corpus-zh
- Modelo base: https://huggingface.co/minishlab/potion-multilingual-128M
- Sitio del proyecto: https://usem.veeso.dev
