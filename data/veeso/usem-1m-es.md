# veeso/usem-1m-es

## Resumen

µSEM-1M-es es un modelo de embeddings estáticos en castellano desarrollado por veeso, diseñado específicamente para ejecutarse en microcontroladores y dispositivos con recursos muy limitados. Se trata de un fine-tuning de minishlab/potion-multilingual-128M bajo la librería model2vec, que convierte texto en vectores de 64 dimensiones para tareas de similitud semántica, enrutamiento de comandos y búsqueda en manuales, todo ello sin dependencia de ningún runtime de inferencia neuronal.

El modelo está pensado para cinco dominios concretos: domótica, mantenimiento industrial, robótica, diagnóstico en el borde y configuración de dispositivos. Su nombre hace referencia al número de pesos (1.024.000), no a bytes: la tabla de embeddings tiene 16.000 entradas por 64 valores, empaquetada en INT8 con una escala por fila, lo que da un fichero `packed.bin` de 1.328.512 bytes que cabe en unos 1,4 MB de flash.

Es relevante porque demuestra que es posible llevar recuperación semántica multilingüe a hardware tipo ESP32-S3 sin acelerador ni PSRAM, con latencias de búsqueda en torno a 600 µs en caliente. No obstante, sus métricas de enrutamiento publicadas son bajas (19,72 % de precisión en test), por lo que debe evaluarse con cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estáticos (model2vec) sobre base potion-multilingual-128M |
| Parametros totales | 1.024.000 pesos (16.000 entradas × 64 dimensiones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens de entrada máxima |
| Tipos de cuantizacion | INT8 con una escala por fila (formato `packed.bin`); `model.safetensors` también disponible |
| Idiomas soportados | es (castellano) |
| Licencia | MIT |
| Formato de pesos | safetensors, packed.bin (INT8 empaquetado), tokenizer.json (WordPiece) |

## Arquitectura y entrenamiento

µSEM-1M-es no es un transformer generativo, sino una tabla de embeddings estáticos de 16.000 filas por 64 dimensiones, derivada de minishlab/potion-multilingual-128M mediante la técnica model2vec. La tokenización emplea WordPiece y los vectores resultantes están normalizados, según indica `config.json`. El modelo se ha afinado sobre el corpus `veeso/usem-corpus-es`, que es una traducción automática del dataset original en inglés, con casos de enrutamiento de comandos y consultas sobre manuales técnicos en cinco dominios (domótica, mantenimiento industrial, robótica, diagnóstico en el borde y configuración de dispositivos).

El entrenamiento se realizó con una única semilla, según reconoce el autor, y los datos de test fueron revisados únicamente por un modelo de IA (Claude Opus 5.5), no por un hablante nativo de castellano. El conjunto de test contiene 431 comandos, 740 comandos negativos, 442 consultas de manual y 141 preguntas generales traducidas; el de validación, 507, 758, 278 y 182 respectivamente. No se documentan detalles sobre número de tokens de entrenamiento, composición exacta del corpus ni uso de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Generación de embeddings estáticos de 64 dimensiones para similitud semántica y recuperación.
- Enrutamiento de comandos por intención en castellano (con métricas limitadas, ver benchmarks).
- Búsqueda semántica en manuales técnicos y documentación de dispositivos.
- Coincidencia de comandos y consultas offline sin conexión de red.
- Ejecución en microcontroladores (ESP32-S3) y en cualquier runtime que lea safetensors o `packed.bin`.
- Integración en pipelines en Python mediante `model2vec.StaticModel`.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento; es exclusivamente un modelo de representación vectorial.

## Casos de uso

- Domótica embebida: el modelo permite que un dispositivo con ESP32-S3 reconozca comandos de voz o texto en castellano y los enrute a la intención correcta sin conexión, gracias a sus 64 dimensiones y su huella de 1,4 MB en flash.
- Mantenimiento industrial offline: técnicos en planta pueden buscar en manuales técnicos traducidos al castellano usando Hit@3 del 61,09 % en consultas de manual, con latencia de búsqueda de 634 µs en caliente.
- Robótica de bajo coste: integración de recuperación semántica en el firmware del robot para interpretar instrucciones operativas y consultar procedimientos sin depender de un servidor.
- Diagnóstico en el borde: clasificación de síntomas o mensajes de error en dispositivos para sugerir acciones correctivas, siempre que se añadan ejemplos reales de cada intención.
- Configuración de dispositivos: asistente local que interpreta peticiones de configuración en castellano y las mapea a parámetros del dispositivo.
- Prototipado rápido en Python: uso de `StaticModel` para validar la calidad de los embeddings antes de portar el modelo al firmware, verificando contra `reference.json` con tolerancia de 1e-5 por componente.

## Benchmarks y rendimiento

| Medida | Test | Validación |
|---|---:|---:|
| Precisión de enrutamiento | 19,72 % | 18,15 % |
| Hit@3 en manuales | 61,09 % | 57,91 % |
| Hit@3 general (traducido) | 43,26 % | 35,71 % |
| Acciones incorrectas | 17 de 740 | 16 de 758 |

Rendimiento en placa ESP32-S3 (rev. v0.2, 16 MB flash, 240 MHz, sin PSRAM):

| Medida | µSEM-1M-es |
|---|---:|
| Imagen de firmware | 1.552.720 bytes |
| Heap pico | 4.108 de 73.744 bytes |
| Pila usada | 4.176 de 322.668 bytes |
| Búsqueda en caliente | 634 µs |
| Búsqueda en frío | 1.239 µs |
| Turno en caliente | 3.012 µs |
| Turno en frío | 2.020 µs |
| Asignaciones en búsqueda en caliente | 0 |
| Casos de búsqueda superados | 11 de 12 |
| Casos de turno superados | 12 de 12 |

## Requisitos de hardware

- VRAM estimada para inferencia: despreciable; el modelo ocupa aproximadamente 1,4 MB en flash o en memoria.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU, microcontroladores o cualquier dispositivo con al menos unos pocos megabytes de memoria libre.
- Cabe en consumer GPU y en cualquier hardware convencional; también en ESP32-S3 con 16 MB de flash y sin PSRAM.
- Opciones de despliegue: `model2vec` en Python, carga directa de `model.safetensors` y `tokenizer.json` en cualquier runtime, o `packed.bin` con un cargador propio en firmware (Rust mediante esp-agent 0.8 o implementación propia en otro lenguaje).
- Latencia y throughput: búsqueda en caliente de 634 µs y en frío de 1.239 µs en ESP32-S3; sin asignaciones en búsqueda en caliente. No se dispone de datos de throughput en CPU/GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| µSEM-1M-es | 1.024.000 | 512 tokens | MIT | Hugging Face (veeso/usem-1m-es) |
| µSEM-500K-es | no disponible (aprox. mitad) | no disponible | MIT | Hugging Face (veeso/usem-500k-es) |
| minishlab/potion-multilingual-128M | 128M (modelo base) | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otras alternativas en la información proporcionada. La comparación con µSEM-500K-es se limita al tamaño: el autor lo recomienda cuando no se necesita el presupuesto de 1,4 MB de flash.

## Limitaciones y advertencias

- El enrutamiento es bajo: solo el 19,72 % de los comandos de test llegan a la intención correcta, y 17 de 740 comandos negativos se envían a una intención de todos modos.
- En placa, 1 de los 12 casos de búsqueda traducidos falla (`crash-diagnosis`), según `board.json`.
- Los datos son traducciones automáticas del inglés y el test fue revisado por una IA (Claude Opus 5.5), no por un hablante nativo de castellano.
- Los nombres e identificadores de dispositivos son especialmente difíciles; es necesario añadir ejemplos reales de cada intención y probarlos.
- La calidad procede de una única ejecución de entrenamiento (una sola semilla).
- Nunca reutilizar vectores almacenados o prototipos de otro modelo: un prototipo de igual anchura puede aceptarse sin error y comparar vectores no relacionados. Hay que volver a generar embeddings tras cada cambio de modelo o etiqueta.
- Licencia MIT, sin restricciones conocidas para uso comercial, pero el autor no ofrece garantías sobre la idoneidad para producción.
- El modelo no genera texto ni razona; cualquier uso que requiera generación, tool calling o agentes queda fuera de su alcance.

## Enlaces

- Hugging Face: https://huggingface.co/veeso/usem-1m-es
- Modelo alternativo µSEM-500K-es: https://huggingface.co/veeso/usem-500k-es
- Dataset µSEM-Corpus-es: https://huggingface.co/datasets/veeso/usem-corpus-es
- Modelo base potion-multilingual-128M: https://huggingface.co/minishlab/potion-multilingual-128M
- Esp-agent (firmware Rust): https://esp-agent.veeso.dev
- Logotipo y sitio del proyecto: https://usem.veeso.dev/logotype-200.png
