# veeso/usem-500k-it

## Resumen

µSEM-500K-it es un modelo de embeddings estáticos en italiano desarrollado por veeso, pensado específicamente para ejecutarse en microcontroladores como el ESP32-S3. Convierte texto en vectores de 64 dimensiones y permite que un dispositivo empotrado haga coincidir comandos y busque en manuales de forma totalmente offline, sin dependencia de red ni de runtime externo. Es un modelo model2vec derivado por ajuste fino de minishlab/potion-multilingual-128M y se enmarca en un conjunto de utilidades para domótica, mantenimiento industrial, robótica, diagnóstico en el borde y configuración de dispositivos.

El nombre hace referencia al número de pesos (512.000, resultado de 8.000 entradas de vocabulario por 64 valores), no a bytes. El fichero empaquetado ocupa 662.340 bytes porque incluye además el vocabulario y una escala por fila. La precisión es INT8 con una escala por fila, la entrada máxima es de 512 tokens y la licencia es MIT.

Su relevancia actual radica en que demuestra que es posible llevar recuperación semántica y enrutamiento de intenciones a hardware con recursos muy limitados (un ESP32-S3 con 16 MB de flash), a costa de una calidad de enrutamiento modesta que el propio autor documenta con transparencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | model2vec (embeddings estáticos, sin transformer; destilación de potion-multilingual-128M) |
| Parametros totales | 512.000 (8.000 entradas × 64 valores) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens de entrada máxima |
| Tipos de cuantizacion | INT8 con una escala por fila (fichero `packed.bin`); pesos originales en safetensors |
| Idiomas soportados | italiano (it) |
| Licencia | MIT |
| Formato de pesos | safetensors, `packed.bin` (INT8 empaquetado), tokenizer.json (WordPiece), reference.json |

## Arquitectura y entrenamiento

Se trata de un modelo de embeddings estáticos basado en model2vec: no emplea un transformer en inferencia, sino una tabla de embeddings de 8.000 entradas por 64 dimensiones que se consulta directamente mediante tokenización WordPiece. El modelo base es minishlab/potion-multilingual-128M, sobre el que se ha realizado un ajuste fino para el italiano. Los vectores resultantes están normalizados, tal como indica `config.json`.

El ajuste se realizó sobre el dataset veeso/usem-corpus-it, una traducción automática al italiano del corpus original en inglés, con divisiones de entrenamiento, validación y prueba. El autor advierte que la partición de test fue revisada únicamente por una IA (Claude Opus 5.5) y no por un hablante nativo de italiano, y que la calidad procede de una sola ejecución de entrenamiento (una semilla). No se documentan en la información disponible detalles sobre número de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de embeddings de texto en italiano: convierte frases en vectores de 64 valores normalizados.
- Enrutamiento de intenciones (intent routing): asignación de comandos a intenciones predefinidas mediante comparación de similitud con prototipos.
- Búsqueda semántica en manuales: recuperación de pasajes relevantes (evaluada con Hit@3).
- Funcionamiento totalmente offline: no requiere red ni runtime externo tras la descarga.
- Ejecución en microcontroladores: lectura directa de `packed.bin` desde flash o partición.
- Compatibilidad con Python mediante `model2vec.StaticModel` y con cualquier runtime que lea safetensors y tokenizer.json.
- No soporta tool calling, agentes multi-paso, visión, audio ni modo de razonamiento (etiquetas think): es un modelo puramente de embeddings.

## Casos de uso

- Domótica por voz o texto en dispositivo: el firmware compara el vector del comando con prototipos de intención para activar acciones como encender una bomba, con búsqueda en caliente de unos 629 µs en ESP32-S3.
- Mantenimiento industrial offline: búsqueda de pasajes en manuales técnicos almacenados en el dispositivo, usando Hit@3 para localizar el fragmento relevante sin conexión.
- Robótica de bajo consumo: enrutamiento de comandos locales en robots con microcontrolador, sin depender de un servicio en la nube.
- Diagnóstico en el borde: clasificación de mensajes o códigos de error en campo mediante similitud vectorial contra un conjunto de referencia.
- Configuración de dispositivos: interpretación de instrucciones de configuración en italiano directamente en el hardware.
- Prototipado rápido de búsqueda semántica en equipos con restricciones de memoria: el modelo cabe en unos 700 KB de flash y usa 4.088 bytes de heap en pico según las mediciones del autor.
- Validación de pipelines de embeddings en Python: sirve como referencia ligera para comprobar implementaciones propias contra `reference.json` con tolerancia de 1e-5 por componente.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre las particiones de validación y prueba de µSEM-Corpus-it:

| Medida | Test | Validación |
|---|---:|---:|
| Precisión de enrutamiento | 18,78 % | 18,75 % |
| Hit@3 en manuales | 61,54 % | 57,55 % |
| Hit@3 general (traducido) | 39,01 % | 35,16 % |
| Acciones incorrectas | 14 de 741 | 10 de 754 |

Mediciones de firmware en una placa ESP32-S3 (rev. v0.2, 16 MB de flash, 240 MHz, sin PSRAM):

| Medida | µSEM-500K-it |
|---|---:|
| Imagen de firmware | 889.888 bytes |
| Heap en pico | 4.088 de 73.744 bytes |
| Pila usada | 4.176 de 322.668 bytes |
| Búsqueda en caliente | 629 µs |
| Búsqueda en frío | 1.367 µs |
| Turno en caliente | 2.970 µs |
| Turno en frío | 2.020 µs |
| Asignaciones en búsqueda en caliente | 0 |
| Casos de búsqueda superados | 12 de 12 |
| Casos de turno superados | 11 de 12 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; el modelo ocupa 662.340 bytes empaquetados y puede ejecutarse en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en GPU de consumo: sí, aunque es innecesario; también en microcontroladores como el ESP32-S3 (16 MB de flash, sin PSRAM).
- Opciones de despliegue: `model2vec` en Python, cualquier runtime que lea safetensors y tokenizer.json, y firmware en Rust con esp-agent 0.8 o superior (feature `int8`) u otro cargador propio que lea `packed.bin`.
- Latencia y throughput: búsqueda en caliente de 629 µs y en frío de 1.367 µs en ESP32-S3; cero asignaciones en búsqueda en caliente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| µSEM-500K-it | 512.000 | 512 tokens | MIT | Hugging Face |
| µSEM-1M-it | no disponible en la información | no disponible | MIT (según indicios de la model card) | Hugging Face |
| minishlab/potion-multilingual-128M (base) | 128M (según nombre) | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El enrutamiento es bajo: solo el 18,78 % de los comandos de test llegan a la intención correcta, y 14 de 741 comandos negativos se envían a una intención de todos modos.
- Los datos son traducciones automáticas del inglés y la partición de test fue revisada por una IA, no por un hablante nativo de italiano.
- Nombres e identificadores concretos son difíciles: el autor recomienda añadir los nombres reales de los dispositivos como ejemplos.
- La calidad procede de una sola ejecución de entrenamiento (una semilla).
- Nunca se deben reutilizar vectores almacenados o prototipos de otro modelo: un prototipo de igual anchura se acepta sin error y compara vectores no relacionados. Hay que volver a generar embeddings tras cada cambio de modelo o etiqueta.
- Restricciones de licencia: MIT permite uso comercial, pero conviene verificar la licencia del modelo base y del dataset.
- El modelo solo soporta italiano; no es adecuado para tareas generativas, de razonamiento ni de código.
- El firmware que lo use debe añadir sus propios comandos de ejemplo por intención y probarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veeso/usem-500k-it
- Modelo alternativo µSEM-1M-it: https://huggingface.co/veeso/usem-1m-it
- Dataset µSEM-Corpus-it: https://huggingface.co/datasets/veeso/usem-corpus-it
- Modelo base: https://huggingface.co/minishlab/potion-multilingual-128M
- Sitio del proyecto µSEM: https://usem.veeso.dev
- Firmware esp-agent: https://esp-agent.veeso.dev
