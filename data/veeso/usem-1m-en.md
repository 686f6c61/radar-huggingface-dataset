# veeso/usem-1m-en

## Resumen

µSEM-1M-en es un modelo de embeddings estaticos en ingles disenado especificamente para microcontroladores, desarrollado por veeso. Se basa en la arquitectura Model2Vec (destilacion de sentence transformers a tablas de embeddings estaticos) y parte del modelo base minishlab/potion-base-2M. Convierte texto en vectores de 64 valores, lo que permite a dispositivos con recursos muy limitados realizar coincidencia de comandos y busqueda en manuales de forma totalmente offline.

El modelo cuenta con 1.024.000 parametros (16.000 entradas de vocabulario por 64 dimensiones), cuantizados a INT8 con una escala por fila, ocupando 1.336.624 bytes empaquetados. Su ventana maxima de entrada es de 512 tokens. Esta orientado a cinco dominios concretos: domotica, mantenimiento industrial, robotica, diagnostico en el borde y configuracion de dispositivos.

Su relevancia radica en que demuestra que es posible ejecutar busqueda semantica en un ESP32-S3 sin dependencias de runtime ni conexion de red, con tiempos de busqueda de 522 µs en caliente y cero asignaciones de memoria en busqueda calida. La licencia MIT facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Model2Vec (embeddings estaticos destilados de sentence transformer) |
| Parametros totales | 1.024.000 (16.000 entradas × 64 dimensiones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (entrada maxima) |
| Tipos de cuantizacion | INT8, una escala por fila |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria model2vec); fichero empaquetado `packed.bin` de 1.336.624 bytes |
| Dimension del embedding | 64 |
| Tamano empaquetado | 1.336.624 bytes |
| SHA-256 de packed.bin | d5b7672879954582dbf9fd99132f9fd1cfb14654b3c5c0361935595f505c71fc |

## Arquitectura y entrenamiento

µSEM-1M-en es un modelo Model2Vec, una familia de modelos de embeddings estaticos que sustituyen el encoder transformer por una tabla de lookup de vectores por token, seguida de una operacion de pooling. El modelo se obtiene por destilacion a partir de minishlab/potion-base-2M, un sentence transformer de 2M de parametros. El resultado es una tabla de 16.000 entradas por 64 dimensiones, cuantizada a INT8 con una escala por fila para reducir el espacio de almacenamiento.

El entrenamiento se realizo sobre el corpus veeso/usem-corpus-en, un dataset orientado a los cinco dominios mencionados (domotica, mantenimiento industrial, robotica, diagnostico en el borde y configuracion de dispositivos). Segun la model card, los resultados provienen de un unico entrenamiento (una sola semilla) y los datos de rendimiento en placa se midieron en una unica sesion sobre una unica placa ESP32-S3. No se detalla el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un modelo de embeddings estaticos). El vector de 64 dimensiones se selecciono a partir de los experimentos #87 y #88 del proyecto, orientados a encontrar dimensiones compactas que retengan calidad de busqueda util.

## Capacidades

- Generacion de embeddings estaticos de 64 dimensiones para texto en ingles, sin necesidad de runtime ni librerias en el dispositivo.
- Coincidencia de comandos por intencion (routing de comandos a intents predefinidos).
- Busqueda semantica en manuales y documentacion tecnica (metrica Hit@3).
- Ejecucion completamente offline en microcontroladores, con fichero empaquetado de 1,3 MB.
- Carga tambien en ordenador mediante la libreria model2vec (Python: `StaticModel.from_pretrained`).
- Sin dependencias de red tras la descarga; verificacion por SHA-256.
- Capacidad multilingue: no disponible (solo ingles).
- Tool calling / function calling: no disponible (es un modelo de embeddings, no generativo).
- Razonamiento multi-paso o agentes: no disponible por si mismo; la model card menciona que se puntuo con la politica de decision de esp-agent, pero el modelo solo produce vectores.

## Casos de uso

- Domotica embebida: el modelo permite a un microcontrolador ESP32-S3 clasificar comandos de voz o texto transcritos hacia intents (encender luz, ajustar temperatura) comparando el embedding del comando con prototipos almacenados en flash, con busqueda en 522 µs en caliente y cero asignaciones de memoria.
- Busqueda offline en manuales de mantenimiento industrial: tecnicos sin conectividad pueden consultar documentacion tecnica en un dispositivo portatil; el modelo devuelve el pasaje mas relevante entre los tres primeros con un Hit@3 del 65,84% en test.
- Diagnostico en el borde: un dispositivo autonomo puede emparejar sintomas o mensajes de error con entradas de una base de conocimiento local, sin enviar datos a la nube.
- Configuracion de dispositivos por comandos: interfaces de linea de comandos o asistentes locales que mapean frases del usuario a opciones de configuracion predefinidas.
- Robotica de bajo consumo: seleccion de rutinas o modos de operacion a partir de instrucciones textuales en un robot con recursos computacionales minimos.
- Clasificacion de texto en el borde para pre-filtrado: descartar o enrutar mensajes antes de enviarlos a un modelo mayor en la nube, reduciendo trafico y latencia.
- Prototipado rapido en Python: gracias a la libreria model2vec, el mismo fichero de pesos puede cargarse en un portatil para desarrollar y validar los prototipos de intents antes de desplegar en la placa.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos sobre los casos held-out de µSEM-Corpus-en:

| Medida | Test | Validation |
|---|---|---|
| Precision de routing | 19,86% | 18,93% |
| Hit@3 en manuales | 65,84% | 62,59% |
| Hit@3 en ingles general | 59,57% | 53,85% |
| Acciones erroneas | 10 de 745 | 10 de 767 |

El conjunto de test contiene 438 comandos, 745 comandos negativos, 442 consultas de manual y 141 preguntas generales. El de validacion contiene 523, 767, 278 y 182 respectivamente.

Rendimiento en placa ESP32-S3 (rev v0.2, 16 MB flash, 240 MHz, sin PSRAM), una sesion, rustc 1.100.0-nightly, espup esp 1.100.0.0, espflash 4.7.0, perfil release:

| Medida | µSEM-1M-en |
|---|---|
| Imagen de firmware | 1.610.800 bytes |
| Heap pico | 4.000 de 73.744 bytes |
| Pila usada | 4.144 de 322.636 bytes |
| Busqueda en caliente | 522 µs |
| Busqueda en frio | 1.153 µs |
| Turno en caliente | 2.943 µs |
| Turno en frio | 2.017 µs |
| Asignaciones en busqueda calida | 0 |
| Casos de busqueda superados | 11 de 12 |
| Casos de turno superados | 12 de 12 |

El caso de busqueda fallido es `motor-overheat`. La diferencia maxima entre la imagen en placa y los vectores de `reference.json` es de 8,9e-08 por componente, dentro del limite de 1e-05.

## Requisitos de hardware

- VRAM para inferencia: no aplica en el sentido habitual; el modelo ocupa 1.336.624 bytes en flash y 4.000 bytes de heap pico en ESP32-S3.
- GPU recomendadas: no aplica; el modelo no requiere GPU. En ordenador funciona en CPU.
- Cabe en microcontrolador: si, en ESP32-S3 con 16 MB de flash (imagen de firmware de 1.610.800 bytes). Para presupuestos de unos 700 KB existe la variante µSEM-500K-en, con peores resultados.
- Opciones de despliegue: firmware Rust sobre ESP32-S3 (espup/espflash, ejemplo esp-agent), y en Python mediante la libreria model2vec (`StaticModel.from_pretrained`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a embeddings estaticos).
- Latencia y throughput: busqueda en caliente 522 µs, en frio 1.153 µs; turno en caliente 2.943 µs, en frio 2.017 µs, medidos en una placa ESP32-S3 a 240 MHz.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| µSEM-1M-en | 1.024.000 | 64 | 512 tokens | MIT | Orientado a microcontroladores, 5 dominios, INT8 empaquetado en 1,3 MB |
| µSEM-500K-en | no disponible (aprox. mitad) | no disponible | no disponible | MIT | Variante para ~700 KB de flash, con peores resultados de test |
| minishlab/potion-base-2M | 2M (modelo base) | no disponible | no disponible | no disponible | Sentence transformer del que se destila µSEM-1M-en; no orientado a microcontroladores |

No se dispone de datos de benchmarks comparativos con otros modelos de embeddings estaticos en la informacion proporcionada.

## Limitaciones y advertencias

- Precision de routing baja: 19,86% en test; aproximadamente uno de cada cinco comandos llega al intent correcto.
- 10 de 745 comandos negativos se envian a un intent de todos modos, lo que supone un riesgo si se ejecutan acciones sin confirmacion.
- Ingles general debil: Hit@3 de 59,57% en test y 53,85% en validacion. No esta pensado para texto general en ingles.
- El caso de busqueda `motor-overheat` falla la comprobacion de ranking en placa.
- Nombres e identificadores no vistos en entrenamiento: solo un 5% de routing correcto en comandos con nombres nuevos y un 5% con identificadores. Es necesario anadir los nombres reales como ejemplos.
- Un unico entrenamiento (una semilla) y una unica placa/sesion de medida; la variabilidad no esta caracterizada.
- No reutilizar vectores almacenados o prototipos de otro modelo: un prototipo de igual anchura puede aceptarse sin error y comparar vectores no relacionados. Hay que re-embeder tras cada cambio de modelo o tag.
- Solo ingles; no soporta otros idiomas.
- No debe usarse para acciones sin confirmacion: un comando mal enrutado nunca debe ejecutar algo inseguro por si solo.
- Restricciones de licencia: MIT, permite uso comercial sin restricciones relevantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veeso/usem-1m-en
- Variante µSEM-500K-en: https://huggingface.co/veeso/usem-500k-en
- Dataset µSEM-Corpus-en: https://huggingface.co/datasets/veeso/usem-corpus-en
- Modelo base minishlab/potion-base-2M: https://huggingface.co/minishlab/potion-base-2M
- Sitio del proyecto: https://usem.veeso.dev
- Experimento #88 (entrenamiento del primer modelo de embeddings enfocado a ESP): https://usem.veeso.dev/experiments/2026-12-11-train-the-first-esp-focused-embedding-model-starting-from-potion-2m.html
- Experimento #87 (dimensiones compactas de embedding): https://usem.veeso.dev/experiments/2026-12-12-find-compact-embedding-dimensions-that-retain-useful-search-quality.html
