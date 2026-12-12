# veeso/usem-1m-en

## Resumen

µSEM-1M-en es un modelo de embeddings estaticos en ingles desarrollado por veeso, disenado especificamente para ejecutarse en microcontroladores como el ESP32-S3. Se basa en la arquitectura model2vec (embeddings estaticos sin transformer) y se ha afinado a partir de minishlab/potion-base-2M. Su proposito es convertir texto en vectores de 64 valores para que un dispositivo empotrado pueda emparejar comandos y buscar en manuales de forma totalmente offline, sin dependencia de runtime ni libreria alguna.

El modelo cuenta con 1.024.000 parametros (16.000 entradas de vocabulario por 64 dimensiones), se empaqueta en INT8 con una escala por fila y ocupa 1.336.616 bytes en disco. Esta pensado para cinco dominios concretos: domus inteligente, mantenimiento industrial, robotica, diagnostico en el borde y configuracion de dispositivos.

Es relevante porque demuestra que es viable llevar busqueda semantica y enrutado de intenciones a hardware con recursos muy limitados (unos 1,3 MB de flash), a costa de una precision de enrutado baja (19,86% en test) que obliga a anadir ejemplos propios por cada intencion. No es un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | model2vec (embeddings estaticos, sin transformer) |
| Parametros totales | 1.024.000 (16.000 entradas x 64 dimensiones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens de entrada maxima |
| Tipos de cuantizacion | INT8 con una escala por fila |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors; empaquetado binario `packed.bin` (1.336.616 bytes) |

## Arquitectura y entrenamiento

Se trata de un modelo de embeddings estaticos de tipo model2vec: cada token del vocabulario tiene asociado un vector fijo de 64 dimensiones y la representacion de una secuencia se obtiene por agregacion de los vectores de sus tokens, sin atencion ni capas transformer. El modelo parte de minishlab/potion-base-2M y se ha afinado sobre el dataset veeso/usem-lab-en-splits, orientado a comandos y consultas de manual en los cinco dominios mencionados. Los pesos se almacenan en INT8 con una escala por fila para reducir el tamano.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en un modelo de embeddings estaticos de este tipo). La model card indica que la calidad procede de una unica ejecucion de entrenamiento (una sola semilla) y que las metricas provienen de los informes de experimentos #88 y #87, sin re-evaluacion para esta release.

## Capacidades

- Generacion de embeddings de texto de 64 dimensiones para similitud semantica y busqueda por vecino mas cercano.
- Enrutado de comandos a intenciones (intent routing) en dominios de domus, mantenimiento, robotica, diagnostico y configuracion.
- Busqueda en manuales offline (recuperacion de pasajes; Hit@3 del 65,84% en test).
- Ejecucion en microcontroladores sin runtime ni libreria: inferencia directamente sobre los pesos empaquetados.
- Funcionamiento totalmente offline tras la descarga y verificacion del modelo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al ingles; no recomendado para texto general en ingles ni para otros idiomas.

## Casos de uso

- Enrutado de comandos en domotica empotrada: el dispositivo clasifica una frase del usuario contra un conjunto de intenciones predefinidas (encender luz, subir persiana) usando similitud de embeddings, con busqueda en 522 µs en caliente sobre ESP32-S3.
- Busqueda en manuales de mantenimiento industrial offline: el operario consulta un manual almacenado en el dispositivo y el modelo recupera el pasaje mas relevante mediante Hit@3, sin conexion de red.
- Diagnostico en el borde: el firmware compara sintomas descritos por el usuario con descripciones de fallos conocidos y sugiere el procedimiento adecuado, siempre con confirmacion humana antes de actuar.
- Configuracion de dispositivos por voz o texto: el modelo mapea ordenes de configuracion a parametros del dispositivo en entornos sin conectividad.
- Robotica de bajo consumo: seleccion de la rutina o skill adecuada a partir de una instruccion corta, con requisitos de memoria minimos (pico de heap de 4.000 bytes).
- Clasificacion de tickets o mensajes en pasarelas IoT: el modelo actua como primer filtro de intencion en un gateway con recursos limitados antes de reenviar a un modelo mayor en la nube.
- Prototipado rapido en Python: al cargarse tambien como StaticModel de model2vec en un ordenador, permite validar el conjunto de intenciones y ejemplos antes de desplegar en el microcontrolador.

## Benchmarks y rendimiento

Metricas de calidad segun la model card (conjuntos de test y validacion de veeso/usem-lab-en-splits):

| Medida | Test | Validacion |
|---|---:|---:|
| Precision de enrutado | 19,86% | 18,93% |
| Hit@3 en manuales | 65,84% | 62,59% |
| Hit@3 en ingles general | 59,57% | 53,85% |
| Acciones erroneas (comandos negativos enrutados) | 10 de 745 | 10 de 767 |

Mediciones de firmware en un ESP32-S3 (rev. v0.2, 16 MB flash, 240 MHz, sin PSRAM):

| Medida | µSEM-1M-en |
|---|---:|
| Imagen de firmware | 1.610.800 bytes |
| Pico de heap | 4.000 de 73.744 bytes |
| Pila usada | 4.144 de 322.636 bytes |
| Busqueda en caliente | 522 µs |
| Busqueda en frio | 1.153 µs |
| Turno en caliente | 2.943 µs |
| Turno en frio | 2.017 µs |
| Asignaciones en busqueda en caliente | 0 |
| Casos de busqueda superados | 11 de 12 |
| Casos de turno superados | 12 de 12 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en GPU: practicamente despreciable; el modelo completo ocupa 1,3 MB en INT8 y cabe en cualquier GPU, CPU o microcontrolador.
- GPU recomendadas: no aplica; el modelo esta disenado para ejecucion en CPU y microcontroladores. Cualquier GPU moderna (A100, H100, RTX 4090) lo ejecutaria sin problema pero es sobredimensionada para su proposito.
- Cabe en GPU de consumo: si, en cualquiera, aunque su destino natural es hardware empotrado.
- Microcontroladores objetivo: ESP32-S3 con al menos 1,3 MB de flash libre; requiere unos 4 KB de heap en pico.
- Opciones de despliegue: carga directa de `packed.bin` en firmware Rust (esp-agent), o bien `StaticModel` de la libreria model2vec en Python.
- Latencia medida en ESP32-S3: busqueda en 522 µs en caliente y 1.153 µs en frio; turno completo en 2.943 µs en caliente.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| µSEM-1M-en | 1.024.000 | 64 | 512 tokens | MIT | Embeddings estaticos para microcontroladores |
| µSEM-500K-en | no disponible | no disponible | no disponible | MIT | Version reducida (~700 KB) del mismo autor, con peores puntuaciones |
| minishlab/potion-base-2M | no disponible | no disponible | no disponible | no disponible | Modelo base del que deriva µSEM-1M-en |

No se dispone de datos de rendimiento comparativo con otros modelos de embeddings estaticos (por ejemplo, variantes de potion o modelos model2vec de mayor tamano) en la informacion proporcionada.

## Limitaciones y advertencias

- Precision de enrutado muy baja: solo el 19,86% de los comandos de test llegan a la intencion correcta; es imprescindible anadir ejemplos propios por cada intencion y probarlos.
- Acciones erroneas: 10 de 745 comandos negativos (que no encajan en ninguna intencion) se enrutan a una intencion de todos modos; nunca debe ejecutarse una accion sin confirmacion.
- Ingles general debil: Hit@3 del 59,57% en test y 53,85% en validacion; el modelo no es para texto general en ingles.
- Nombres e identificadores problematicos: el enrutado de comandos con nombres no vistos en entrenamiento es del 5%, igual que con identificadores; hay que incluir los nombres reales como ejemplos.
- El caso de busqueda `motor-overheat` falla su comprobacion de ranking en la placa.
- Una sola semilla de entrenamiento y una sola placa: la calidad y las mediciones de firmware provienen de una unica ejecucion y sesion.
- Nunca reutilizar vectores o prototipos almacenados de otro modelo: un prototipo de igual anchura se acepta sin error y compara vectores no relacionados; hay que re-embeder tras cada cambio de modelo o etiqueta.
- No soporta otros idiomas distintos del ingles.
- Licencia MIT: permite uso comercial, pero el autor advierte explicitamente contra acciones no confirmadas en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veeso/usem-1m-en
- Modelo reducido µSEM-500K-en: https://huggingface.co/veeso/usem-500k-en
- Dataset de evaluacion: https://huggingface.co/datasets/veeso/usem-lab-en-splits
- Modelo base: https://huggingface.co/minishlab/potion-base-2M
- Sitio del proyecto: https://usem.veeso.dev/
- Informe de experimento #88: https://usem.veeso.dev/experiments/2026-12-11-train-the-first-esp-focused-embedding-model-starting-from-potion-2m.html
- Informe de experimento #87: https://usem.veeso.dev/experiments/2026-12-12-find-compact-embedding-dimensions-that-retain-useful-search-quality.html
