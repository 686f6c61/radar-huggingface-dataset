# veeso/usem-500k-fr

## Resumen

µSEM-500K-fr es un modelo de embeddings estaticos en frances desarrollado por veeso, pensado para ejecutarse en microcontroladores como el ESP32-S3. Se deriva de minishlab/potion-multilingual-128M mediante la tecnica model2vec, que destila un modelo transformer en una tabla de embeddings estatica: cada token se mapea directamente a un vector de 64 valores sin necesidad de atencion ni de calculo por capas. El modelo tiene 512.000 parametros (8.000 entradas de vocabulario por 64 dimensiones) y se empaqueta en un fichero INT8 de 663.084 bytes.

El modelo resuelve dos tareas concretas en dispositivos con recursos muy limitados: el enrutamiento de comandos hacia intenciones predefinidas y la busqueda de pasajes en manuales tecnicos. Esta orientado a cinco dominios: domacion inteligente, mantenimiento industrial, robotica, diagnostico en el borde y configuracion de dispositivos. No depende de ningun runtime ni libreria en el dispositivo; el fichero `packed.bin` se puede cargar directamente desde flash.

Es relevante porque demuestra que es posible llevar recuperacion semantica a hardware de menos de 1 MB de flash sin conexion de red. La contrapartida es una calidad limitada: la precision de enrutamiento reportada es del 18,89% en el conjunto de test, lo que lo hace adecuado solo para escenarios muy acotados y con ejemplos cuidadosamente seleccionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estaticos (model2vec, destilado de transformer) |
| Parametros totales | 512.000 (8.000 entradas x 64 dimensiones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens de entrada maxima |
| Tipos de cuantizacion | INT8 con una escala por fila (formato empaquetado); safetensors en precision original |
| Idiomas soportados | Frances (fr) |
| Licencia | MIT |
| Formato de pesos | safetensors, packed.bin (INT8 empaquetado), tokenizer.json (WordPiece) |

## Arquitectura y entrenamiento

El modelo es una tabla de embeddings estatica generada con model2vec a partir de minishlab/potion-multilingual-128M. No hay capas de atencion ni calculo secuencial: la representacion de un texto se obtiene promediando (con normalizacion) los vectores de sus tokens. Esto elimina practicamente todo el coste computacional en inferencia y permite ejecutarlo en un microcontrolador sin acelerador. El vocabulario es de 8.000 entradas y cada una se proyecta a 64 dimensiones, un tamano muy reducido que prioriza el espacio en flash sobre la expresividad.

El entrenamiento se realizo sobre el dataset veeso/usem-corpus-fr, una traduccion automatica del corpus original en ingles, con casos de enrutamiento de comandos, comandos negativos, consultas de manuales y preguntas generales. La validacion se hizo sobre un split de validacion y el test se puntuo una sola vez. El conjunto de test fue revisado unicamente por una IA (Claude Opus 5.5), no por un hablante nativo de frances. No se documentan tecnicas de RLHF ni DPO; el proceso es destilacion de embeddings, no ajuste por preferencias. La calidad procede de una sola semilla de entrenamiento.

## Capacidades

- Generacion de embeddings de texto en frances: convierte frases en vectores de 64 dimensiones normalizados.
- Enrutamiento de comandos: asigna una frase de usuario a una de las intenciones predefinidas por el desarrollador.
- Deteccion de comandos negativos: puede rechazar comandos que no encajan en ninguna intencion, aunque con falsos positivos (14 de 741 en test).
- Busqueda de pasajes en manuales: recupera el fragmento mas relevante de un manual tecnico (Hit@3 del 61,31% en test).
- Ejecucion sin red: funciona completamente offline una vez descargado el fichero.
- Carga en multiples runtimes: compatible con model2vec en Python, con safetensors estandar y con `packed.bin` en firmware Rust (esp-agent 0.8 o superior).
- Sin tool calling, sin generacion de texto, sin razonamiento multi-paso ni capacidades multimodales: es exclusivamente un modelo de representacion.

## Casos de uso

- Domotica por voz o texto en dispositivos empotrados: un asistente local en un ESP32-S3 puede clasificar ordenes como "allume la pompe" o "eteins la lumiere" hacia intenciones predefinidas, sin enviar audio a la nube, usando los 512 tokens de contexto para frases cortas y el enrutamiento por similitud coseno.
- Mantenimiento industrial en campo: un tecnico consulta un manual almacenado en el dispositivo y el modelo recupera el pasaje relevante entre los tres primeros resultados en el 61,31% de los casos, suficiente para un primer filtrado antes de una consulta mas profunda.
- Robotica de bajo coste: un brazo o vehiculo autonomo puede interpretar comandos de operador y mapearlos a acciones predefinidas en el propio microcontrolador, con latencia de busqueda caliente de 603 µs.
- Diagnostico en el borde: el modelo puede clasificar sintomas o mensajes de error locales hacia categorias de diagnostico, aunque el caso `crash-diagnosis` fallo en las pruebas de placa, por lo que requiere ejemplos adicionales.
- Configuracion de dispositivos: un aparato sin pantalla ni teclado puede aceptar comandos en frances por un canal serie o de voz y resolver la accion correspondiente de forma local.
- Filtrado previo en pipelines de recuperacion: dado su tamano minimo, puede actuar como primera etapa de recuperacion en un sistema mayor, descartando candidatos antes de usar un modelo de embeddings mas grande en servidor.
- Prototipado rapido de interfaces de comandos: al ser MIT y cargar en Python con model2vec, sirve para validar la taxonomia de intenciones antes de invertir en un modelo mayor.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el split de test de veeso/usem-corpus-fr (434 comandos, 741 comandos negativos, 442 consultas de manuales, 141 preguntas generales traducidas):

| Medida | Test | Validacion |
|---|---|---|
| Precision de enrutamiento | 18,89% | 18,15% |
| Hit@3 en manuales | 61,31% | 55,40% |
| Hit@3 general (traducido) | 48,94% | 34,07% |
| Acciones erroneas | 14 de 741 | 12 de 744 |

Mediciones de firmware en una placa ESP32-S3 (rev. v0.2, 16 MB flash, 240 MHz, sin PSRAM):

| Medida | µSEM-500K-fr |
|---|---|
| Imagen de firmware | 889.888 bytes |
| Heap maximo | 4.120 de 73.744 bytes |
| Pila usada | 4.176 de 322.636 bytes |
| Busqueda en caliente | 603 µs |
| Busqueda en frio | 1.105 µs |
| Turno en caliente | 3.020 µs |
| Turno en frio | 2.023 µs |
| Asignaciones en busqueda caliente | 0 |
| Casos de busqueda superados | 11 de 12 |
| Casos de turno superados | 12 de 12 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no realiza generacion de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula en GPU; el modelo ocupa 663.084 bytes en formato empaquetado y puede residir en RAM de sistema o en flash.
- GPU recomendadas: no requiere GPU. Cualquier CPU moderna ejecuta la codificacion en microsegundos.
- Cabe en GPU de consumo: si, y tambien en microcontroladores como el ESP32-S3 (16 MB de flash, sin PSRAM necesaria).
- Opciones de despliegue: model2vec (Python), safetensors estandar con tokenizer.json (cualquier runtime), `packed.bin` con cargador propio en firmware, esp-agent 0.8 o superior en Rust.
- Latencia y throughput: 603 µs por busqueda en caliente y 3.020 µs por turno en caliente en ESP32-S3 a 240 MHz; 0 asignaciones en busqueda caliente. En CPU de escritorio la latencia es de orden de microsegundos.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| µSEM-500K-fr | 512.000 | 64 | 512 tokens | MIT | Microcontrolador, frances |
| µSEM-1M-fr | no disponible en la informacion | no disponible | no disponible | MIT | Microcontrolador, frances, mayor tamano |
| minishlab/potion-multilingual-128M | 128M (modelo base) | no disponible | no disponible | no disponible | Embeddings multilingues en servidor/CPU |
| Modelos de embeddings estaticos multilingues (familia model2vec) | variable | variable | variable | variable | Recuperacion ligera en CPU |

La comparativa directa con alternativas de la misma categoria es limitada: µSEM-1M-fr es la variante de mayor tamano del mismo autor, y potion-multilingual-128M es el modelo base del que se destila. No se dispone de datos de rendimiento de esos modelos en la informacion proporcionada para comparar metricas.

## Limitaciones y advertencias

- Precision de enrutamiento muy baja: 18,89% en test; no es apto para produccion sin anadir ejemplos propios por intencion y validarlos.
- Falsos positivos en comandos negativos: 14 de 741 comandos sin intencion valida se enviaron a una intencion, lo que puede provocar acciones no deseadas.
- Un caso de busqueda falla en placa (`crash-diagnosis`), por lo que la cobertura de dominios es incompleta.
- Los datos de test fueron traducidos automaticamente y revisados por una IA, no por un hablante nativo de frances; la calidad linguistica real puede diferir.
- Dificultad con nombres propios e identificadores de dispositivos: hay que anadirlos explicitamente como ejemplos.
- Calidad derivada de una sola semilla de entrenamiento; no hay estimacion de varianza.
- Nunca reutilizar vectores almacenados o prototipos de otro modelo: un prototipo de la misma anchura puede aceptarse sin error y comparar vectores no relacionados. Hay que re-embeder tras cada cambio de modelo o etiqueta.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre la calidad del modelo.
- Solo soporta frances; no es multilingue.
- No genera texto ni razona: cualquier expectativa de chatbot o agente queda fuera de su alcance.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veeso/usem-500k-fr
- Dataset de entrenamiento: https://huggingface.co/datasets/veeso/usem-corpus-fr
- Modelo base: https://huggingface.co/minishlab/potion-multilingual-128M
- Variante de mayor tamano: https://huggingface.co/veeso/usem-1m-fr
- Firmware esp-agent: https://esp-agent.veeso.dev
- Sitio del proyecto: https://usem.veeso.dev
