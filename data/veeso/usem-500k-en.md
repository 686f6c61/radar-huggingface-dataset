# veeso/usem-500k-en

## Resumen

µSEM-500K-en es un modelo de embeddings estaticos en ingles disenado especificamente para microcontroladores. Lo desarrolla veeso y se distribuye bajo licencia MIT. Convierte texto en vectores de 64 valores, lo que permite a un dispositivo empotrado emparejar comandos y buscar en manuales sin conexion. Se enmarca en cinco dominios concretos: domótica, mantenimiento industrial, robotica, diagnostico en el borde y configuracion de dispositivos.

Tecnicamente es un modelo model2vec, una destilacion de embeddings estaticos derivada de `minishlab/potion-base-2M`. No emplea un transformer en tiempo de inferencia: la representacion se obtiene por consulta de una tabla de pesos, lo que elimina la necesidad de runtime de deep learning. El nombre "500K" cuenta pesos, no bytes: 512.000 parametros (8.000 entradas de vocabulario por 64 dimensiones), empaquetados en un fichero de 666.244 bytes en INT8 con una escala por fila.

Su relevancia actual reside en la escasez de modelos de recuperacion y enrutamiento de intenciones que quepan en unos 700 KB de flash y funcionen en un ESP32-S3 sin PSRAM. Es una pieza de infraestructura para asistentes de voz o texto en dispositivos con recursos muy limitados, no un modelo de lenguaje generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estaticos (model2vec), tabla de pesos consultada por token |
| Parametros totales | 512.000 (8.000 entradas de vocabulario x 64 dimensiones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens de entrada como maximo |
| Tipos de cuantizacion | INT8 con una escala por fila (formato empaquetado propio) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | `packed.bin` (666.244 bytes), ademas de safetensors en el repo; `reference.json` para verificacion |
| Dimension del embedding | 64 valores por texto |
| Modelo base | minishlab/potion-base-2M |
| Dataset de entrenamiento | veeso/usem-lab-en-splits |
| SHA-256 de `packed.bin` | `e1ea62e0bae967ba86e25031c383b42a383c3ddc4c320c9a7cd855af1fc7c62e` |

## Arquitectura y entrenamiento

El modelo sigue el paradigma de embeddings estaticos de model2vec: cada token del vocabulario tiene un vector aprendido y la representacion de un texto se compone a partir de esos vectores, sin atencion ni capas recurrentes en inferencia. Esto implica coste de computo practicamente nulo por consulta y cero asignaciones de memoria en busquedas en caliente, segun las mediciones del autor en placa. Se parte de `minishlab/potion-base-2M` y se ajusta sobre el dataset `veeso/usem-lab-en-splits`, con vocabulario reducido a 8.000 entradas y proyeccion a 64 dimensiones.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El autor documenta dos informes de experimentos (numeros #88 y #87) que sustentan las metricas, pero la ficha no incluye sus contenidos. La innovacion principal es el empaquetado: precision INT8 con una escala por fila, vocabulario y escalas en un unico fichero verificable por hash, pensado para cargarse directamente en firmware Rust sobre ESP32-S3.

## Capacidades

- Enrutamiento de comandos a intenciones predefinidas en ingles, mediante comparacion de embeddings contra prototipos.
- Busqueda semantica de pasajes en manuales tecnicos (recuperacion top-3).
- Funcionamiento completamente offline, sin runtime ni libreria de deep learning en el dispositivo.
- Inferencia en microcontrolador con huella de memoria minima: 4.000 bytes de heap pico y 4.144 bytes de pila en las pruebas del autor.
- Busqueda en caliente de aproximadamente 513 µs y en frio de 1.072 µs en un ESP32-S3 a 240 MHz.
- Cero asignaciones de memoria en una busqueda en caliente.
- Carga tambien en ordenador, lo que permite precalcular prototipos y validar en escritorio antes de desplegar.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto: es exclusivamente un codificador de texto.

## Casos de uso

- Domótica por voz o texto en dispositivo: el firmware transcribe o recibe un comando y lo enruta a una intencion (encender luz, subir persiana) comparando el embedding con prototipos cargados en flash. Es adecuado porque el modelo completo cabe en unos 700 KB y no requiere conectividad.
- Mantenimiento industrial con busqueda en manuales: un tecnico consulta un manual almacenado en el dispositivo y el modelo devuelve el pasaje mas relevante entre los tres primeros (Hit@3 de 63,35% en test), util en plantas sin cobertura de red.
- Robotica de bajo consumo: enrutamiento de ordenes operativas a rutinas predefinidas en un microcontrolador integrado en el robot, con latencia de milisegundos y sin dependencia de un servidor.
- Diagnostico en el borde: clasificacion de sintomas o mensajes de error hacia categorias de fallo conocidas, manteniendo los datos en el dispositivo.
- Configuracion de dispositivos: interpretacion de instrucciones de configuracion en lenguaje natural y mapeo a opciones del menu del firmware.
- Prefiltrado en arquitecturas hibridas: usar µSEM-500K-en como primera etapa de recuperacion barata en el dispositivo y delegar en un modelo mayor solo cuando la confianza supera un umbral definido por el integrador.
- Prototipado en escritorio: validar el conjunto de comandos y prototipos en un PC antes de flashear, gracias a que el modelo tambien carga en un ordenador.

## Benchmarks y rendimiento

Metricas de calidad sobre los casos reservados de `veeso/usem-lab-en-splits`:

| Medida | Test | Validacion |
|---|---:|---:|
| Precision de enrutamiento | 19,63% | 18,74% |
| Hit@3 en manuales | 63,35% | 62,23% |
| Hit@3 en ingles general | 50,35% | 53,85% |
| Acciones erroneas | 11 de 745 | 8 de 767 |

El conjunto de test contiene 438 comandos, 745 comandos negativos, 442 consultas de manual y 141 preguntas generales. El de validacion contiene 523, 767, 278 y 182, respectivamente.

Mediciones de firmware en un ESP32-S3 (revision v0.2, 16 MB de flash, 240 MHz, PSRAM deshabilitada), con rustc 1.100.0-nightly, espup esp 1.100.0.0 y espflash 4.7.0 en perfil release:

| Medida | µSEM-500K-en |
|---|---:|
| Imagen de firmware | 890.272 bytes |
| Heap pico | 4.000 de 73.744 bytes |
| Pila usada | 4.144 de 322.636 bytes |
| Busqueda en caliente | 513 µs |
| Busqueda en frio | 1.072 µs |
| Turno en caliente | 2.942 µs |
| Turno en frio | 2.022 µs |
| Asignaciones en busqueda en caliente | 0 |
| Casos de busqueda superados | 10 de 12 |
| Casos de turno superados | 12 de 12 |

Los casos de busqueda fallidos son `motor-overheat` y `off-topic`. La desviacion maxima entre los vectores en placa y `reference.json` es de 8,9e-08 por componente, dentro del limite de 1e-05.

## Requisitos de hardware

- Flash: aproximadamente 666 KB para `packed.bin`, con imagen de firmware medida de 890.272 bytes en el ejemplo de referencia.
- RAM: heap pico de 4.000 bytes y pila de 4.144 bytes en ESP32-S3; no requiere PSRAM.
- Microcontroladores objetivo: ESP32-S3 (medido); cualquier MCU con unos 700 KB de flash libre y soporte de Rust `no_std` es candidato, aunque no se han publicado mediciones en otras placas.
- GPU: no aplica; no hay inferencia neuronal en el dispositivo.
- Cabe en cualquier GPU de consumo e incluso en CPU, ya que en escritorio la carga es una simple tabla de busqueda.
- Despliegue: firmware Rust con el ejemplo `esp-agent` (commit `1df3bf9aa85a27dc8070164d02a79c89ec409731`); en escritorio, mediante la libreria `model2vec`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: 513 µs por busqueda en caliente y 2.942 µs por turno en caliente en ESP32-S3 a 240 MHz. Throughput en escritorio: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---:|---:|---|---|---|
| µSEM-500K-en | 512.000 | 64 | 512 tokens | Ingles | MIT | Estatico, orientado a MCU |
| µSEM-1M-en | no disponible | no disponible | no disponible | Ingles | MIT | Estatico, mismo autor; el autor indica puntuaciones superiores en todas las medidas y un tamano de 1,3 MB |
| minishlab/potion-base-2M | no disponible | no disponible | no disponible | Ingles | no disponible | Estatico de proposito general; modelo base del que deriva |
| Modelos transformer de embeddings (p. ej. familia sentence-transformers) | cientos de millones | 384-1024 | 512-8192 tokens | Multilingue | variable | Requieren runtime de deep learning; no aptos para MCU |

La comparacion cuantitativa con alternativas de proposito general no esta disponible en la informacion proporcionada. La eleccion entre µSEM-500K-en y µSEM-1M-en depende del presupuesto de flash: unos 700 KB frente a 1,3 MB.

## Limitaciones y advertencias

- Precision de enrutamiento baja: 19,63% en test, aproximadamente uno de cada cinco comandos llega a la intencion correcta. No es apto para enrutamiento sin ejemplos adicionales por intencion y pruebas propias.
- Acciones erroneas: 11 de 745 comandos negativos se enviaron a una intencion. Cualquier accion con efectos fisicos debe exigir confirmacion.
- Ingles general debil: Hit@3 de 50,35% en test. El modelo no esta pensado para texto general ni para otros idiomas.
- Nombres e identificadores: el enrutamiento de comandos con nombres no vistos en entrenamiento es del 6%, y con identificadores del 5%. Hay que anadir los nombres reales como ejemplos.
- Caso `off-topic`: en placa responde a preguntas fuera del manual cuando deberia no responder. El firmware debe implementar su propio umbral de relevancia y probarlo.
- Caso `motor-overheat`: falla la comprobacion de ranking en placa.
- Una sola semilla y una sola placa: la calidad proviene de un unico entrenamiento y las cifras de hardware de un unico ESP32-S3 y una unica sesion.
- Nunca reutilizar vectores o prototipos de otro modelo: un prototipo de igual anchura puede aceptarse sin error y comparar vectores no relacionados. Hay que reembeber tras cada cambio de modelo o etiqueta.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion; la responsabilidad de validacion recae en el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veeso/usem-500k-en
- Modelo mayor del mismo autor: https://huggingface.co/veeso/usem-1m-en
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/veeso/usem-lab-en-splits/tree/fe1cb89b2a2ae34fc2c6e22122ed3fd32f2cfdcd
- Modelo base: https://huggingface.co/minishlab/potion-base-2M
- Informe de experimento #88: https://usem.veeso.dev/experiments/2026-12-11-train-the-first-esp-focused-embedding-model-starting-from-potion-2m.html
- Informe de experimento #87: https://usem.veeso.dev/experiments/2026-12-12-find-compact-embedding-dimensions-that-retain-useful-search-quality.html
- Sitio del proyecto: https://usem.veeso.dev
- Logotipo: https://usem.veeso.dev/logotype-200.png
