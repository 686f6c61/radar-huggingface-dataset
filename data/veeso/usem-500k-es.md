# veeso/usem-500k-es

## Resumen

µSEM-500K-es es un modelo de embeddings estaticos en castellano disenado especificamente para ejecutarse en microcontroladores. Lo desarrolla el autor independiente veeso y deriva de minishlab/potion-multilingual-128M mediante la tecnica model2vec, que destila un transformer en una tabla de embeddings estatica. El modelo convierte texto en vectores de 64 dimensiones y esta pensado para que un dispositivo con recursos muy limitados pueda hacer coincidencia de comandos y busqueda en manuales de forma totalmente offline, sin runtime ni libreria en el dispositivo.

La relevancia de este modelo radica en su huella: 512.000 pesos (8.000 entradas de vocabulario por 64 valores), empaquetados en un fichero INT8 de 663.340 bytes que cabe en unos 700 KB de flash. Esta orientado a cinco dominios concretos: domus inteligente, mantenimiento industrial, robotica, diagnostico en el borde y configuracion de dispositivos. No es un modelo generativo: es un encoder estatico de recuperacion y enrutamiento de intenciones.

El contexto maximo de entrada es de 512 tokens y la licencia es MIT. Existe una variante mayor, µSEM-1M-es, para quienes necesitan mas capacidad. Conviene senalar desde el principio que las metricas de calidad publicadas son modestas y que los datos de evaluacion son traducciones automaticas revisadas por una IA, no por hablantes nativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estaticos (model2vec, destilado de un transformer) |
| Parametros totales | 512.000 (8.000 entradas x 64 dimensiones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens de entrada |
| Tipos de cuantizacion | INT8 con una escala por fila (formato empaquetado packed.bin); pesos safetensors en el repo |
| Idiomas soportados | es (castellano) |
| Licencia | MIT |
| Formato de pesos | safetensors, packed.bin (INT8 empaquetado), tokenizer.json (WordPiece) |

## Arquitectura y entrenamiento

El modelo es un encoder de embeddings estaticos derivado de minishlab/potion-multilingual-128M mediante model2vec. En lugar de ejecutar un transformer completo en inferencia, model2vec destila el modelo profesor en una matriz de embeddings por token: cada token del vocabulario WordPiece tiene asignado un vector de 64 dimensiones, y el vector de un texto se obtiene combinando los vectores de sus tokens y normalizando el resultado. Esto elimina la atencion y cualquier computo por capas, de ahi que pueda ejecutarse con cero asignaciones de memoria en busqueda en caliente y en microsegundos.

Los datos de entrenamiento provienen del dataset veeso/usem-corpus-es, una traduccion automatica del corpus original en ingles. El autor no detalla el numero de tokens ni la composicion exacta del dataset en la informacion disponible. La evaluacion se hizo sobre las particiones de validacion y test de ese corpus; el test fue revisado unicamente por una IA (Claude Opus 5.5) y no por un hablante nativo de castellano, y la seleccion de la ejecucion se hizo sobre validacion con una sola puntuacion del test. No se menciona RLHF ni DPO, algo coherente con un modelo de embeddings.

## Capacidades

- Generacion de embeddings de texto normalizados de 64 dimensiones para castellano.
- Enrutamiento de intenciones: clasifica comandos hacia un conjunto predefinido de intenciones mediante similitud con prototipos.
- Busqueda semantica en manuales: recupera el pasaje mas cercano a una consulta (metrica Hit@3).
- Deteccion de comandos negativos o fuera de dominio (aunque con tasa de falsos positivos relevante).
- Ejecucion totalmente offline, sin dependencia de red ni de runtime en el dispositivo.
- Carga en ordenador mediante model2vec (`StaticModel.from_pretrained`) y en cualquier runtime que lea safetensors y tokenizer.json.
- Despliegue en microcontrolador (ESP32-S3) mediante el fichero packed.bin y el framework esp-agent en Rust.
- No soporta tool calling, agentes multi-paso, vision, audio ni modo de razonamiento; no es un modelo generativo.

## Casos de uso

- Domus inteligente en dispositivo empotrado: reconocer comandos de voz transcritos ("enciende la luz del salon") y mapearlos a intenciones predefinidas localmente, sin enviar audio ni texto a la nube, gracias a su huella de ~700 KB de flash.
- Mantenimiento industrial offline: tecnicos en planta sin conectividad consultan manuales de maquinaria buscando el pasaje relevante con Hit@3, ejecutando el modelo en un microcontrolador integrado en la herramienta.
- Robotica de bajo coste: enrutar instrucciones de operador a acciones del robot en el propio controlador, con latencias de busqueda en caliente del orden de 600 µs medidas en ESP32-S3.
- Diagnostico en el borde: clasificar sintomas o mensajes de error contra un conjunto de causas conocidas y descartar entradas fuera de dominio, aunque requiere umbrales cuidadosos por la tasa de falsos positivos.
- Configuracion de dispositivos: interpretar ordenes de configuracion en castellano en aparatos con firmware minimo y sin acceso a internet.
- Prototipado rapido en ordenador: usar el mismo modelo en Python con model2vec para validar el diseno de intenciones y prototipos antes de desplegar en el microcontrolador, verificando la implementacion contra reference.json con tolerancia de 1e-5 por componente.
- Busqueda documental ligera en aplicaciones de escritorio o CLI donde no se quiere cargar un modelo transformer completo.

## Benchmarks y rendimiento

Resultados de calidad sobre el split de test de µSEM-Corpus-es (431 comandos, 740 comandos negativos, 442 consultas de manual, 141 preguntas generales traducidas):

| Medida | Test | Validacion |
|---|---:|---:|
| Precision de enrutamiento | 19,03% | 17,95% |
| Hit@3 en manuales | 60,86% | 59,35% |
| Hit@3 general (traducido) | 45,39% | 34,07% |
| Acciones erroneas | 20 de 740 | 17 de 758 |

Mediciones de firmware en una placa ESP32-S3 (rev. v0.2, 16 MB de flash, 240 MHz, sin PSRAM):

| Medida | µSEM-500K-es |
|---|---:|
| Imagen de firmware | 889.888 bytes |
| Heap pico | 4.108 de 73.744 bytes |
| Pila usada | 4.176 de 322.668 bytes |
| Busqueda en caliente | 602 µs |
| Busqueda en frio | 1.110 µs |
| Turno en caliente | 3.013 µs |
| Turno en frio | 2.017 µs |
| Asignaciones en busqueda en caliente | 0 |
| Casos de busqueda superados | 10 de 12 |
| Casos de turno superados | 12 de 12 |

Los casos de busqueda fallidos en placa son `off-topic` y `crash-diagnosis`. La desviacion maxima respecto a reference.json es de 6,0e-08 por componente, dentro del limite de 1e-5. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- Inferencia en microcontrolador: ESP32-S3 con 16 MB de flash; el modelo ocupa 663.340 bytes y el firmware medido 889.888 bytes, con un pico de heap de solo 4.108 bytes.
- Inferencia en ordenador: requisitos minimos; el modelo completo en safetensors ocupa menos de 1 MB y puede ejecutarse en CPU sin GPU.
- GPU: no necesaria en ningun escenario.
- Cabe en cualquier GPU consumer, e incluso en dispositivos sin GPU; no aplica el concepto de VRAM por su tamano.
- Opciones de despliegue: model2vec en Python, cualquier runtime que lea safetensors y tokenizer.json, y esp-agent (Rust) sobre ESP32-S3 con el fichero packed.bin. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de embeddings estaticos.
- Latencia medida en ESP32-S3: busqueda en caliente de 602 µs y en frio de 1.110 µs; turno en caliente de 3.013 µs. En ordenador la latencia sera muy inferior, aunque no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| µSEM-500K-es | 512.000 | 64 | 512 tokens | MIT | Embeddings estaticos para microcontrolador, castellano |
| µSEM-1M-es | no disponible en la informacion | no disponible | no disponible | MIT (presumible, misma familia) | Variante mayor de la misma familia |
| minishlab/potion-multilingual-128M | 128M (modelo profesor) | no disponible | no disponible | no disponible | Modelo base multilingue del que se destila |

No se dispone de datos de benchmarks comparativos entre estas alternativas en la informacion proporcionada; la unica comparacion documentada es la recomendacion del autor de elegir µSEM-1M-es cuando se necesita mas capacidad que los ~700 KB de flash de esta variante.

## Limitaciones y advertencias

- Precision de enrutamiento muy baja: 19,03% en test; el modelo por si solo no es fiable para clasificar comandos sin anadir ejemplos propios por intencion y ajustar la politica de decision.
- Falsos positivos en comandos negativos: 20 de 740 comandos que no deberian mapearse a ninguna intencion acabaron asignados a una.
- Fallan 2 de los 12 casos de busqueda medidos en placa (`off-topic`, `crash-diagnosis`).
- Los datos de evaluacion son traducciones automaticas del ingles y el test fue revisado por una IA, no por un hablante nativo; los resultados pueden no reflejar el rendimiento real en castellano natural.
- Nombres propios e identificadores de dispositivos son especialmente dificiles; el autor recomienda anadir los nombres reales como ejemplos.
- La calidad procede de una unica ejecucion de entrenamiento (una sola semilla), sin intervalo de confianza publicado.
- Nunca reutilizar vectores o prototipos almacenados de otro modelo: un prototipo de la misma anchura puede aceptarse sin error y comparar vectores no relacionados. Hay que re-embeder tras cada cambio de modelo o tag.
- Licencia MIT: permite uso comercial, pero conviene conservar el aviso de copyright y verificar la procedencia de los datos de entrenamiento traducidos si se usa en produccion.
- Es un modelo de recuperacion, no generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- La ventana de 512 tokens limita la longitud de las consultas y de los pasajes indexados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veeso/usem-500k-es
- Variante mayor: https://huggingface.co/veeso/usem-1m-es
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/veeso/usem-corpus-es
- Modelo base: https://huggingface.co/minishlab/potion-multilingual-128M
- Sitio del proyecto: https://usem.veeso.dev
- Framework esp-agent (Rust, mencionado en la model card): repositorio referenciado como esp-agent, sin URL completa en la informacion disponible
