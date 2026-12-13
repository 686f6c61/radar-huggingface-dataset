# veeso/usem-1m-zh

## Resumen

µSEM-1M-zh es un modelo de embeddings estaticos para chino simplificado disenado especificamente para ejecutarse en microcontroladores. Lo desarrolla veeso y deriva del modelo base minishlab/potion-multilingual-128M mediante la tecnica model2vec, que destila un transformer en una tabla de embeddings estatica. El modelo convierte texto en vectores de 64 dimensiones, lo que permite a un dispositivo empotrado realizar coincidencia de comandos y busqueda en manuales de forma totalmente offline, sin dependencia de runtime ni libreria alguna.

El nombre hace referencia al numero de pesos, no de bytes: 1.024.000 pesos corresponden a un vocabulario de 16.000 entradas por 64 valores. El fichero empaquetado ocupa 1.320.392 bytes e incluye el vocabulario y una escala por fila, en precision INT8. Esta pensado para escenarios de domotica, mantenimiento industrial, robotica, diagnostico en el borde y configuracion de dispositivos, donde el modelo debe caber en aproximadamente 1,4 MB de memoria flash.

Su relevancia radica en llevar capacidades de recuperacion semantica a hardware con recursos muy limitados (por ejemplo, un ESP32-S3 con 16 MB de flash y sin PSRAM habilitada), a costa de una calidad de enrutamiento baja que el propio autor documenta. Es un modelo experimental de nicho, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estaticos (model2vec, destilado de un transformer) |
| Parametros totales | 1.024.000 (16.000 entradas × 64 valores) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens de entrada maxima |
| Tipos de cuantizacion | INT8 con una escala por fila (formato empaquetado) |
| Idiomas soportados | chino simplificado (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors), packed.bin, tokenizer.json (WordPiece) |

## Arquitectura y entrenamiento

El modelo es una tabla de embeddings estatica generada con model2vec a partir de minishlab/potion-multilingual-128M. No contiene atencion ni capas transformer en inferencia: el texto se tokeniza con un tokenizer WordPiece y cada token se mapea a una fila de 64 valores; el vector de un texto es la media de los vectores de sus tokens, normalizado. El vocabulario almacena caracteres individuales, de modo que las palabras chinas se representan como la media de sus caracteres. La precision es INT8 con una escala por fila y el empaquetado incluye el vocabulario.

El entrenamiento se realizo sobre el dataset veeso/usem-corpus-zh, una traduccion automatica del corpus original en ingles, con una unica semilla de entrenamiento. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO (no disponible). La validacion del conjunto de test la realizo unicamente una IA (Claude Opus 5.5), no un hablante nativo de chino simplificado, y la seleccion de la ejecucion se hizo sobre validacion, puntuando test una sola vez.

## Capacidades

- Generacion de embeddings de texto en chino simplificado con vectores de 64 dimensiones normalizados.
- Coincidencia de comandos por similitud vectorial (enrutamiento de intenciones).
- Busqueda de pasajes en manuales tecnicos (recuperacion Hit@3).
- Ejecucion totalmente offline, sin red ni dependencias de runtime.
- Carga en ordenador mediante la libreria model2vec y en cualquier runtime que lea safetensors y tokenizer.json.
- Despliegue en microcontroladores (ESP32-S3) con huella de flash de aproximadamente 1,4 MB.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio.
- Capacidad multilingue limitada: solo chino simplificado.

## Casos de uso

- Domotica por voz o texto en dispositivos empotrados: el modelo enruta comandos como "abrir la bomba" o "iniciar la bomba" hacia la intencion correcta comparando el vector del comando con prototipos de ejemplo, con busqueda en caliente de unos 498 µs en ESP32-S3.
- Mantenimiento industrial offline: busqueda de pasajes relevantes en manuales tecnicos almacenados en el dispositivo mediante similitud vectorial (Hit@3 del 62,67% en el conjunto de test).
- Robotica de bajo consumo: clasificacion de ordenes de operacion en un microcontrolador sin conexion, integrando el modelo en el firmware del robot.
- Diagnostico en el borde: comparacion de mensajes de error o sintomas con casos conocidos para sugerir una accion, siempre que se aporten ejemplos representativos de cada intencion.
- Configuracion de dispositivos: interpretacion de frases de configuracion en chino simplificado para mapearlas a ajustes predefinidos, con la advertencia de que los nombres e identificadores reales deben anadirse como ejemplos.
- Prototipado en ordenador: uso del modelo via model2vec en Python para validar la logica de enrutamiento y recuperacion antes de desplegar en el microcontrolador, verificando la implementacion contra reference.json con tolerancia de 1e-5.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el split de test de µSEM-Corpus-zh (431 comandos, 742 comandos negativos, 442 consultas de manual y 141 preguntas generales traducidas):

| Medida | Test | Validacion |
|---|---:|---:|
| Precision de enrutamiento | 19,49% | 20,68% |
| Hit@3 en manuales | 62,67% | 52,52% |
| Hit@3 general (traducido) | 41,13% | 29,67% |
| Acciones erroneas | 26 de 742 | 13 de 753 |

Mediciones de firmware en un ESP32-S3 (rev. v0.2, 16 MB flash, 240 MHz, sin PSRAM):

| Medida | µSEM-1M-zh |
|---|---:|
| Imagen de firmware | 1.545.248 bytes |
| Heap maximo | 3.932 de 73.744 bytes |
| Pila usada | 4.176 de 322.668 bytes |
| Busqueda en caliente | 498 µs |
| Busqueda en frio | 941 µs |
| Turno en caliente | 2.961 µs |
| Turno en frio | 2.010 µs |
| Asignaciones en busqueda en caliente | 0 |
| Casos de busqueda superados | 10 de 12 |
| Casos de turno superados | 11 de 12 |

Los casos de busqueda fallidos en placa son motor-overheat y off-topic; el caso de turno fallido es paraphrase-put-on. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: practicamente nula; el modelo empaquetado ocupa 1.320.392 bytes y puede residir en RAM de sistema o en flash.
- GPU recomendadas: no requiere GPU; cualquier CPU sirve para cargarlo con model2vec.
- Cabe en cualquier GPU de consumo e incluso en microcontroladores; medido en ESP32-S3 con pico de heap de 3.932 bytes.
- Opciones de despliegue: libreria model2vec (Python), cualquier runtime que lea safetensors y tokenizer.json, o firmware propio en el microcontrolador (ejemplo esp-agent).
- Latencia y throughput: busqueda en caliente de 498 µs y en frio de 941 µs en ESP32-S3 a 240 MHz; sin datos de throughput en CPU o GPU (no disponible).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---:|---|---|---|
| µSEM-1M-zh | 1.024.000 | 512 tokens | zh | MIT | Embeddings estaticos para microcontroladores |
| µSEM-500K-zh | no disponible | no disponible | zh | MIT | Version reducida del mismo autor para microcontroladores |
| minishlab/potion-multilingual-128M | no disponible | no disponible | multilingue | no disponible | Modelo base destilado del que deriva |

No se dispone de datos de rendimiento de las alternativas para una comparacion cuantitativa (no disponible).

## Limitaciones y advertencias

- El enrutamiento es bajo: solo el 19,49% de los comandos de test alcanzan la intencion correcta, y 26 de 742 comandos negativos se envian a una intencion de todos modos.
- Fallan casos de busqueda en placa: 2 de 12 casos traducidos (motor-overheat, off-topic).
- Los datos son traducciones automaticas y el test fue revisado por una IA, no por un hablante nativo de chino simplificado.
- El texto chino se lee caracter a caracter; las palabras son la media de sus caracteres, por lo que el enrutamiento exige comandos de ejemplo con la misma redaccion.
- Los nombres e identificadores de dispositivos son dificiles de manejar; deben anadirse como ejemplos reales.
- La calidad procede de una unica ejecucion de entrenamiento (una sola semilla).
- Nunca reutilizar vectores almacenados o prototipos de otro modelo: un prototipo de igual anchura puede aceptarse sin error y comparar vectores no relacionados; hay que reembeber tras cada cambio de modelo o etiqueta.
- Licencia MIT, permisiva para uso comercial, pero la baja calidad de enrutamiento desaconseja su uso en produccion sin validacion exhaustiva con ejemplos propios.
- Riesgo de alucinacion no aplica en el sentido generativo (no genera texto), pero si de falsos positivos en la clasificacion por similitud.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veeso/usem-1m-zh
- Version reducida: https://huggingface.co/veeso/usem-500k-zh
- Dataset: https://huggingface.co/datasets/veeso/usem-corpus-zh
- Modelo base: https://huggingface.co/minishlab/potion-multilingual-128M
- Logotipo y sitio del proyecto: https://usem.veeso.dev/logotype-200.png
