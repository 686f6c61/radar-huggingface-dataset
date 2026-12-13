# veeso/usem-1m-fr

## Resumen

µSEM-1M-fr es un modelo de embeddings estáticos en francés desarrollado por veeso, diseñado específicamente para ejecutarse en microcontroladores como el ESP32-S3. Convierte texto en vectores de 64 valores mediante una tabla de embeddings de 16.000 entradas, lo que permite a dispositivos con recursos muy limitados realizar búsqueda semántica y enrutamiento de comandos de forma completamente offline. Es un modelo de la familia model2vec, destilado a partir de minishlab/potion-multilingual-128M.

El modelo resuelve el problema de incorporar capacidades de comprensión de lenguaje natural en hardware embebido sin dependencias de runtime ni conexión de red. Se orienta a cinco áreas concretas: domótica, mantenimiento industrial, robótica, diagnóstico en el edge y configuración de dispositivos. El nombre hace referencia al número de pesos (1.024.000), no a bytes; el fichero empaquetado ocupa 1.327.828 bytes en precisión INT8.

Es relevante por su extrema ligereza: cabe en aproximadamente 1,4 MB de flash y no requiere ninguna librería en tiempo de ejecución. La licencia MIT facilita su integración en productos comerciales. Existe una variante de menor tamaño, µSEM-500K-fr, para contextos aún más restringidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estáticos (model2vec), tabla de 16.000 entradas × 64 dimensiones |
| Parametros totales | 1.024.000 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens de entrada máxima |
| Tipos de cuantizacion | INT8 con una escala por fila (formato empaquetado); safetensors en precisión original |
| Idiomas soportados | Francés (fr) |
| Licencia | MIT |
| Formato de pesos | safetensors, packed.bin (INT8 empaquetado para firmware), tokenizer.json (WordPiece) |

## Arquitectura y entrenamiento

µSEM-1M-fr no es un transformer generativo, sino un modelo de embeddings estáticos de la familia model2vec. Cada token del vocabulario WordPiece (16.000 entradas) tiene asociado un vector de 64 dimensiones; la representación de una secuencia se obtiene combinando los vectores de sus tokens. El modelo se destila a partir de minishlab/potion-multilingual-128M, un modelo multilingüe de embeddings, y se ajusta sobre el corpus veeso/usem-corpus-fr, una traducción automática del dataset original en inglés.

El corpus de entrenamiento cubre cinco dominios (domótica, mantenimiento industrial, robótica, diagnóstico en el edge y configuración de dispositivos) e incluye comandos, comandos negativos y consultas sobre manuales. El split de test fue revisado únicamente por un revisor automático (Claude Opus 5.5), no por un hablante nativo de francés. La calidad procede de una sola ejecución de entrenamiento (una sola semilla). El modelo empaquetado usa precisión INT8 con una escala por fila, lo que permite almacenarlo en flash de microcontroladores y ejecutar la inferencia sin asignaciones dinámicas en búsquedas en caliente.

## Capacidades

- Generación de embeddings de texto en francés: convierte frases y consultas en vectores normalizados de 64 dimensiones.
- Enrutamiento de comandos (intent routing): clasifica comandos de usuario hacia intenciones predefinidas mediante comparación de similitud con prototipos.
- Búsqueda semántica en manuales: recupera pasajes relevantes de documentación técnica (Hit@3 del 58,14% en test).
- Detección de comandos negativos: identifica comandos que no encajan en ninguna intención (16 falsos positivos de 741 en test).
- Ejecución offline completa: no requiere red ni runtime externo una vez cargado el fichero packed.bin.
- Compatibilidad multiplataforma: funciona en microcontroladores (ESP32-S3) y en ordenadores mediante model2vec o cualquier runtime que lea safetensors y tokenizer.json.
- Sin asignaciones dinámicas en búsqueda en caliente: 0 allocations en búsqueda warm en ESP32-S3.
- No soporta tool calling, agentes multi-paso, visión, audio ni modo thinking; es exclusivamente un modelo de representación textual.

## Casos de uso

- Domótica por voz o texto en dispositivos embebidos: el modelo enruta comandos como "allume la pompe" hacia la intención correcta dentro del firmware del dispositivo, sin conexión a internet, gracias a sus 1,4 MB de huella en flash.
- Mantenimiento industrial en campo: un técnico consulta manuales desde un dispositivo portátil; el modelo recupera el pasaje relevante entre los tres más cercanos (Hit@3 del 58,14%) sin necesidad de conectividad.
- Robótica de bajo consumo: el modelo clasifica instrucciones operativas en el propio microcontrolador del robot, con latencias de búsqueda de 620 µs en caliente y 1.171 µs en frío en ESP32-S3.
- Diagnóstico en el edge: el dispositivo identifica consultas de diagnóstico y las distingue de comandos no reconocidos, evitando acciones erróneas (tasa de falsos positivos de 16/741 en comandos negativos).
- Configuración de dispositivos por lenguaje natural: el firmware interpreta instrucciones de configuración en francés y las mapea a parámetros concretos, con prototipos definidos por el integrador.
- Búsqueda documental embebida en kioscos o terminales sin red: el modelo indexa y consulta manuales de producto almacenados localmente, con un consumo de heap de solo 4.120 bytes en ESP32-S3.
- Prototipado rápido en ordenador: los desarrolladores pueden validar el enrutamiento y la búsqueda con model2vec en Python antes de desplegar el mismo modelo en el microcontrolador, usando reference.json para verificar la implementación.

## Benchmarks y rendimiento

Resultados sobre el split de test y validación de µSEM-Corpus-fr (revisión de test solo por IA, no por hablante nativo):

| Medida | Test | Validación |
|---|---:|---:|
| Precisión de enrutamiento | 18,89% | 19,33% |
| Hit@3 en manuales | 58,14% | 54,32% |
| Hit@3 general (traducido, SQuAD) | 40,43% | 32,42% |
| Acciones erróneas (comandos negativos enviados a una intención) | 16 de 741 | 13 de 744 |

Mediciones en hardware ESP32-S3 (rev v0.2, 16 MB flash, 240 MHz, sin PSRAM):

| Medida | µSEM-1M-fr |
|---|---:|
| Imagen de firmware | 1.552.032 bytes |
| Heap pico | 4.120 de 73.744 bytes |
| Pila usada | 4.176 de 322.636 bytes |
| Búsqueda en caliente | 620 µs |
| Búsqueda en frío | 1.171 µs |
| Turno en caliente | 3.011 µs |
| Turno en frío | 2.017 µs |
| Asignaciones en búsqueda en caliente | 0 |
| Casos de búsqueda superados | 11 de 12 |
| Casos de turno superados | 12 de 12 |

El caso de búsqueda fallido en placa es `crash-diagnosis`. La desviación máxima entre la imagen en placa y los vectores de reference.json es de 6,0e-08 por componente, dentro del límite de 1e-05.

## Requisitos de hardware

- VRAM para inferencia en GPU: no aplica; el modelo está pensado para CPU y microcontroladores. En ordenador, el consumo de memoria es inferior a 2 MB.
- Flash necesaria en microcontrolador: aproximadamente 1,4 MB para packed.bin; la imagen de firmware medida ocupa 1.552.032 bytes.
- RAM en microcontrolador: heap pico de 4.120 bytes y pila de 4.176 bytes en ESP32-S3.
- GPU recomendadas: ninguna; no requiere aceleración por hardware.
- Cabe en cualquier GPU consumer y en cualquier CPU moderna; también en ESP32-S3 con 16 MB de flash.
- Opciones de despliegue: model2vec (Python), cualquier runtime que lea safetensors y tokenizer.json, y firmware propio que lea packed.bin (existe soporte en Rust mediante esp-agent 0.8 o superior).
- Latencia: búsqueda en caliente de 620 µs y en frío de 1.171 µs en ESP32-S3 a 240 MHz; turno completo de 2.017–3.011 µs.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| µSEM-1M-fr | 1.024.000 | 512 tokens | fr | MIT | safetensors, packed.bin |
| µSEM-500K-fr | no disponible (variante menor del mismo autor) | no disponible | fr | MIT | no disponible |
| minishlab/potion-multilingual-128M | 128M (modelo base) | no disponible | multilingüe | no disponible | safetensors |

No se dispone de datos de benchmarks comparativos con otras alternativas en la información proporcionada. La comparación con potion-multilingual-128M es relevante porque µSEM-1M-fr se destila a partir de él, pero no se han publicado métricas de calidad de ese modelo base en esta ficha.

## Limitaciones y advertencias

- Precisión de enrutamiento baja: solo el 18,89% de los comandos de test llegan a la intención correcta; el modelo requiere que el integrador añada comandos de ejemplo propios para cada intención y los pruebe.
- Falsos positivos en comandos negativos: 16 de 741 comandos que no deberían activar ninguna intención se envían a una intención de todos modos, lo que puede provocar acciones no deseadas en producción.
- Datos traducidos automáticamente: los manuales y el corpus son traducciones automáticas del inglés, y el test fue revisado por una IA (Claude Opus 5.5), no por un hablante nativo de francés; la calidad lingüística real en francés no está validada por humanos.
- Dificultad con nombres e identificadores: los nombres propios de dispositivos y identificadores técnicos son difíciles para el modelo; deben añadirse como ejemplos explícitos.
- Una sola semilla de entrenamiento: la calidad procede de una única ejecución, sin análisis de varianza entre semillas.
- Un caso de búsqueda falla en placa (`crash-diagnosis`), lo que indica que el comportamiento en hardware puede diferir ligeramente del de referencia.
- No reutilizar vectores ni prototipos de otro modelo: un prototipo de la misma anchura puede aceptarse sin error y comparar vectores no relacionados; hay que re-embeder tras cada cambio de modelo o etiqueta.
- Contexto limitado a 512 tokens de entrada.
- Solo francés: no soporta otros idiomas.
- No es un modelo generativo: no produce texto, solo representaciones vectoriales; no sirve para generación, razonamiento complejo ni código.
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos a los cinco cubiertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veeso/usem-1m-fr
- Variante menor: https://huggingface.co/veeso/usem-500k-fr
- Dataset de entrenamiento: https://huggingface.co/datasets/veeso/usem-corpus-fr
- Modelo base: https://huggingface.co/minishlab/potion-multilingual-128M
- Proyecto esp-agent: https://esp-agent.veeso.dev
- Logotipo del proyecto: https://usem.veeso.dev/logotype-200.png
