# veeso/usem-1m-it

## Resumen

µSEM-1M-it es un modelo de embeddings estáticos en italiano disenado especificamente para ejecutarse en microcontroladores. Lo desarrolla veeso y se construye como un fine-tuning de minishlab/potion-multilingual-128M mediante la libreria model2vec. Su proposito no es generar texto, sino convertir frases en vectores de 64 dimensiones para que un dispositivo empotrado pueda emparejar comandos y buscar en manuales sin conexion, en cinco dominios: domotica, mantenimiento industrial, robotica, diagnostico en el borde y configuracion de dispositivos.

La relevancia del modelo reside en su huella: 1.024.000 parametros (16.000 entradas de vocabulario por 64 valores), cuantizados a INT8 con una escala por fila, empaquetados en un unico fichero de 1.327.148 bytes. Esto permite que un ESP32-S3 con 16 MB de flash aloje el modelo y realice busquedas en menos de un milisegundo en caliente, sin dependencias de runtime ni acceso a red.

Es un modelo muy especializado y con metricas de calidad modestas: la precision de enrutamiento en el conjunto de test es del 17,37%, y el Hit@3 en manuales alcanza el 59,73%. Resulta adecuado para prototipos y sistemas empotrados donde el coste energetico y el tamano importan mas que la precision, no para produccion de alta exigencia. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estaticos (model2vec sobre potion-multilingual-128M) |
| Parametros totales | 1.024.000 (16.000 entradas x 64 dimensiones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens de entrada maxima |
| Tipos de cuantizacion | INT8 con una escala por fila |
| Idiomas soportados | Italiano (it) |
| Licencia | MIT |
| Formato de pesos | safetensors, packed.bin (INT8 empaquetado), tokenizer.json (WordPiece) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura model2vec: no es un transformer con atencion, sino una tabla de embeddings estatica derivada de un modelo base (potion-multilingual-128M). Cada token se mapea a un vector de 64 dimensiones y la representacion de una frase se obtiene combinando los vectores de sus tokens. Al no haber capas de atencion ni calculo autoregresivo, la inferencia es una simple operacion de lookup y pooling, lo que explica su velocidad y su huella minima.

El entrenamiento se realizo sobre el dataset veeso/usem-corpus-it, una traduccion automatica del corpus original en ingles. El split de test fue revisado unicamente por una IA (Claude Opus 5.5) y no por un hablante nativo de italiano. Se selecciono una unica semilla de entrenamiento y el test se puntuo una sola vez, tras elegir el modelo en validacion. La cuantizacion a INT8 con escala por fila es la innovacion practica clave: permite empaquetar todo el modelo, vocabulario incluido, en 1,3 MB legibles directamente desde flash.

## Capacidades

- Generacion de embeddings estaticos de frases en italiano: convierte texto en vectores normalizados de 64 valores.
- Enrutamiento de comandos (intent routing): asigna comandos de usuario a intenciones predefinidas mediante similitud vectorial.
- Busqueda semantica en manuales: recupera el pasaje mas relevante de una base documental (Hit@3).
- Deteccion de comandos negativos: el sistema que lo rodea puede rechazar comandos que no encajan en ninguna intencion.
- Ejecucion sin conexion: no requiere red ni runtime externo una vez cargado.
- Despliegue en microcontroladores: fichero packed.bin cargable en flash o particion, con integracion en Rust via esp-agent 0.8 o superior.
- Compatibilidad con cualquier runtime que lea safetensors y tokenizer.json estandar.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni tool calling. Es exclusivamente un encoder de embeddings.

## Casos de uso

- Domotica por voz o texto en dispositivos empotrados: el modelo empareja frases como "accendi la pompa" con la intencion correspondiente en un ESP32-S3, con busquedas de 697 µs en caliente y sin conexion a internet.
- Mantenimiento industrial offline: tecnicos en planta consultan manuales en un dispositivo portatil; el modelo recupera el pasaje relevante entre los tres mas cercanos en el 59,73% de las consultas de test.
- Robotica de bajo consumo: un robot movil interpreta comandos de operacion y los enruta a rutinas predefinidas sin depender de un servidor, manteniendo el consumo de heap en torno a 4 KB.
- Diagnostico en el borde: el dispositivo clasifica sintomas o mensajes de error y los asocia a categorias de diagnostico, usando los vectores como entrada a un clasificador ligero posterior.
- Configuracion de dispositivos: interpretacion de ordenes de configuracion en italiano en paneles de control empotrados, con verificacion de integridad del modelo mediante SHA-256.
- Prototipado rapido de interfaces de lenguaje natural: al cargarse tambien en un ordenador con model2vec, permite validar el diseno de intenciones y ejemplos antes de flashear el firmware.
- Filtrado de comandos invalidos: combinado con la politica de decision de esp-agent, rechaza comandos que no encajan en ninguna intencion (13 de 741 comandos negativos mal clasificados en test).

## Benchmarks y rendimiento

Metricas de calidad sobre el split de test de µSEM-Corpus-it:

| Medida | Test | Validacion |
|---|---:|---:|
| Precision de enrutamiento | 17,37% | 17,94% |
| Hit@3 en manuales | 59,73% | 58,27% |
| Hit@3 general (traducido) | 39,01% | 31,32% |
| Acciones erroneas (comandos negativos) | 13 de 741 | 9 de 754 |

El test contiene 426 comandos, 741 comandos negativos, 442 consultas de manual y 141 preguntas generales traducidas. La validacion contiene 496, 754, 278 y 182 respectivamente.

Mediciones de firmware en un ESP32-S3 (rev. v0.2, 16 MB flash, 240 MHz, sin PSRAM):

| Medida | µSEM-1M-it |
|---|---:|
| Imagen de firmware | 1.551.312 bytes |
| Heap pico | 4.088 de 73.744 bytes |
| Pila usada | 4.176 de 322.668 bytes |
| Busqueda en caliente | 697 µs |
| Busqueda en frio | 1.530 µs |
| Turno en caliente | 2.974 µs |
| Turno en frio | 2.023 µs |
| Asignaciones en busqueda en caliente | 0 |
| Casos de busqueda superados | 12 de 12 |
| Casos de turno superados | 11 de 12 |

El unico caso de turno fallido es `paraphrase-put-on`. La desviacion maxima entre el modelo en placa y los vectores de referencia es de 6,0e-08 por componente, dentro del limite de 1e-05.

## Requisitos de hardware

- VRAM para inferencia en GPU: practicamente nula; el modelo ocupa 1,3 MB empaquetado y puede residir en RAM de sistema o en flash.
- GPU recomendadas: no requiere GPU. Cualquier CPU moderna ejecuta la inferencia; una GPU solo tendria sentido para procesar lotes masivos de embeddings.
- Compatibilidad con GPU de consumo: si, cualquier GPU, aunque es innecesaria.
- Microcontroladores: ESP32-S3 con 16 MB de flash validado; el firmware ocupa 1,5 MB y el heap pico es de 4 KB.
- Opciones de despliegue: model2vec en Python (`StaticModel`), cualquier runtime que lea safetensors y tokenizer.json, y esp-agent 0.8 o superior con la feature `int8` en Rust para microcontroladores.
- Latencia: busqueda en caliente de 697 µs y en frio de 1.530 µs en ESP32-S3 a 240 MHz; cero asignaciones en busqueda en caliente.
- Throughput: no disponible para CPU/GPU; en el microcontrolador, cada busqueda completa en menos de 1,6 ms en el peor caso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| µSEM-1M-it | 1.024.000 | 512 tokens | Italiano | MIT | Embeddings estaticos para microcontroladores |
| µSEM-500K-it | no disponible (version reducida del mismo autor) | no disponible | Italiano | MIT | Embeddings estaticos para microcontroladores |
| minishlab/potion-multilingual-128M | 128M (modelo base) | no disponible | Multilingue | no disponible | Embeddings estaticos de proposito general |

La comparativa con modelos de embeddings convencionales (por ejemplo, sentence-transformers de mayor tamano) no es directa: µSEM-1M-it prioriza huella y latencia en hardware empotrado sobre calidad de recuperacion. No se dispone de datos de benchmarks comparativos con esos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Precision de enrutamiento baja: solo el 17,37% de los comandos de test llegan a la intencion correcta; no es apto para produccion sin ejemplos adicionales por intencion.
- Comandos negativos mal clasificados: 13 de 741 comandos que no deberian encajar en ninguna intencion se envian a una intencion de todos modos.
- Datos traducidos automaticamente: los manuales son traducciones automaticas del ingles y el test fue revisado por una IA, no por un hablante nativo de italiano.
- Nombres e identificadores: el modelo tiene dificultades con nombres propios de dispositivos; hay que anadirlos como ejemplos reales.
- Una sola semilla de entrenamiento: la calidad procede de una unica ejecucion, sin estimacion de varianza.
- Vectores no portables entre modelos: nunca reutilizar vectores almacenados ni prototipos de otro modelo; un prototipo de igual anchura se acepta sin error y compara vectores no relacionados. Hay que re-embeder tras cada cambio de modelo o tag.
- Contexto limitado a 512 tokens de entrada.
- Monolingue: solo italiano; no cubre otros idiomas.
- Sin capacidades generativas: no produce texto, solo vectores.
- En produccion hay que anadir ejemplos propios para cada intencion y probarlos con la politica de decision de esp-agent.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veeso/usem-1m-it
- Modelo hermano µSEM-500K-it: https://huggingface.co/veeso/usem-500k-it
- Dataset µSEM-Corpus-it: https://huggingface.co/datasets/veeso/usem-corpus-it
- Modelo base potion-multilingual-128M: https://huggingface.co/minishlab/potion-multilingual-128M
- Proyecto esp-agent: https://esp-agent.veeso.dev
- Sitio del proyecto µSEM: https://usem.veeso.dev
