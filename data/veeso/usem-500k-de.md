# veeso/usem-500k-de

## Resumen

µSEM-500K-de es un modelo de embeddings estáticos en alemán disenado especificamente para microcontroladores. Lo desarrolla veeso y se distribuye bajo licencia MIT. Deriva de minishlab/potion-multilingual-128M mediante la tecnica model2vec, que destila un modelo transformer en una tabla de embeddings estatica: el resultado es un modelo sin atencion ni capas ocultas, solo una matriz de 8.000 entradas por 64 dimensiones, que transforma texto en vectores de 64 valores.

El problema que resuelve es concreto: permitir busqueda semantica y enrutado de comandos en dispositivos con recursos muy limitados (ESP32-S3 y similares) sin conexion de red ni runtime pesado. El modelo empaquetado ocupa 663.888 bytes en INT8, con un maximo de 512 tokens de entrada, y cabe en unos 700 KB de flash. Esta pensado para cinco dominios: domotica, mantenimiento industrial, robotica, diagnostico en el borde y configuracion de dispositivos.

Es relevante por su nicho: no compite en calidad con modelos de embeddings convencionales, sino en viabilidad de despliegue en hardware embebido. Sus metricas de calidad son bajas (16,74% de precision de enrutado en test), por lo que su interes es el encaje en el dispositivo, no el rendimiento bruto. Existe una variante mayor, µSEM-1M-de, para quien necesite mas capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | model2vec (embeddings estaticos, sin transformer; destilado de potion-multilingual-128M) |
| Parametros totales | 512.000 (8.000 entradas x 64 valores) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens de entrada como maximo |
| Tipos de cuantizacion | INT8 con una escala por fila (formato empaquetado); pesos safetensors en precision original |
| Idiomas soportados | aleman (de) |
| Licencia | MIT |
| Formato de pesos | safetensors, packed.bin (INT8 empaquetado), tokenizer.json (WordPiece) |
| Dimension del embedding | 64 valores por texto, normalizados |
| Tamano empaquetado | 663.888 bytes |
| Vocabulario | 8.000 entradas |
| Modelo base | minishlab/potion-multilingual-128M |
| Dataset de entrenamiento | veeso/usem-corpus-de |

## Arquitectura y entrenamiento

El modelo es un model2vec: no contiene capas de atencion ni red neuronal profunda. Consiste en una unica matriz de embeddings de 8.000 filas por 64 columnas que se consulta mediante un tokenizador WordPiece; el vector de un texto se obtiene combinando los vectores de sus tokens y normalizando el resultado. Esta arquitectura elimina por completo el coste computacional de la inferencia transformer, lo que permite ejecutarlo en un microcontrolador con cero asignaciones de memoria en una busqueda en caliente.

Se entrena por destilacion desde minishlab/potion-multilingual-128M sobre el corpus veeso/usem-corpus-de, una traduccion automatica al aleman de un dataset original en ingles. La model card indica que la calidad proviene de una unica ejecucion de entrenamiento (una sola semilla). No se documentan tecnicas de RLHF ni DPO, algo coherente con un modelo de embeddings estaticos. El split de test fue revisado unicamente por una IA (Claude Opus 5.5) y no por un hablante nativo de aleman, lo que constituye una limitacion metodologica relevante.

## Capacidades

- Generacion de embeddings de texto en aleman: convierte frases y consultas en vectores de 64 dimensiones normalizados.
- Enrutado de comandos por intencion: compara la similitud de un comando con prototipos de intencion predefinidos.
- Busqueda semantica en manuales: recuperacion de pasajes relevantes mediante similitud vectorial (Hit@3).
- Deteccion de comandos negativos: el modelo puede contribuir a rechazar ordenes que no encajan en ninguna intencion, aunque con tasa de error documentada.
- Ejecucion offline total: no requiere red ni librerias en tiempo de inferencia una vez cargado el fichero empaquetado.
- Compatibilidad multiplataforma: los pesos safetensors y el tokenizador estandar permiten usarlo tambien en PC con model2vec u otros runtimes.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Enrutado de comandos por voz o texto en domotica embebida: un dispositivo ESP32-S3 recibe una orden en aleman ("schalte die Pumpe ein") y la clasifica contra prototipos de intencion definidos por el fabricante, con busqueda en caliente de unos 636 µs.
- Busqueda offline en manuales de mantenimiento industrial: el tecnico consulta desde un panel embebido y el modelo devuelve los tres pasajes mas cercanos del manual almacenado en flash, sin conexion.
- Diagnostico en el borde: el dispositivo compara sintomas descritos por el usuario con descripciones de fallos conocidos para sugerir un procedimiento, aprovechando el bajo consumo de memoria (unos 4 KB de heap pico).
- Configuracion de dispositivos por lenguaje natural: el firmware mapea frases del usuario a opciones de configuracion predefinidas mediante similitud de embeddings.
- Robotica de bajo consumo: un robot con microcontrolador interpreta ordenes cortas y las asigna a rutinas, sin depender de un servidor.
- Clasificacion ligera de textos en pipelines de PC: gracias a los safetensors y al tokenizador estandar, puede usarse con model2vec en Python para preclasificar o filtrar textos antes de pasarlos a un modelo mayor.
- Prototipado de sistemas de recuperacion en hardware restringido: sirve como banco de pruebas para validar si un dispositivo concreto puede ejecutar busqueda semantica antes de invertir en un modelo mayor.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre los conjuntos de validacion y test de µSEM-Corpus-de:

| Medida | Test | Validacion |
|---|---:|---:|
| Precision de enrutado | 16,74% | 17,15% |
| Hit@3 en manuales | 54,75% | 50,36% |
| Hit@3 general (traducido) | 42,55% | 34,07% |
| Acciones erroneas (comandos negativos enviados a una intencion) | 12 de 741 | 8 de 752 |

El split de test contiene 436 comandos, 741 comandos negativos, 442 consultas de manual y 141 preguntas generales traducidas. El de validacion contiene 519, 752, 278 y 182 respectivamente.

Mediciones en placa ESP32-S3 (rev. v0.2, 16 MB de flash, 240 MHz, sin PSRAM):

| Medida | µSEM-500K-de |
|---|---:|
| Imagen de firmware | 889.888 bytes |
| Heap pico | 4.056 de 73.744 bytes |
| Pila usada | 4.176 de 322.636 bytes |
| Busqueda en caliente | 636 µs |
| Busqueda en frio | 1.260 µs |
| Turno en caliente | 3.008 µs |
| Turno en frio | 2.017 µs |
| Asignaciones en busqueda en caliente | 0 |
| Casos de busqueda superados | 8 de 12 |
| Casos de turno superados | 12 de 12 |

Los casos de busqueda fallidos en placa son `motor-overheat`, `wire-display`, `off-topic` y `crash-diagnosis`. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: practicamente nula; el modelo completo ocupa 663.888 bytes en INT8 y puede residir en RAM o flash.
- GPU recomendadas: no requiere GPU; funciona en CPU y en microcontroladores.
- Cabe en GPU de consumo: si, en cualquier GPU, aunque es innecesaria; tambien en cualquier CPU moderna.
- Microcontroladores compatibles: ESP32-S3 con 16 MB de flash validado; en general, cualquier dispositivo con unos 700 KB de flash libres y capacidad de leer el fichero empaquetado.
- Opciones de despliegue: model2vec en Python (`StaticModel.from_pretrained`), cualquier runtime que lea safetensors y tokenizer.json, y firmware en Rust que cargue `packed.bin` (referencia: esp-agent).
- Latencia y throughput en ESP32-S3: busqueda en caliente de 636 µs, en frio de 1.260 µs; sin asignaciones de memoria en busqueda en caliente.
- Verificacion de integridad: SHA-256 de `packed.bin` documentado y fichero SHA256SUMS en el repositorio para validar la descarga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Enfoque |
|---|---|---:|---:|---|---|
| µSEM-500K-de | 512.000 | 512 tokens | 64 | MIT | Embebido, INT8, aleman |
| µSEM-1M-de | no disponible en la informacion | no disponible | no disponible | MIT (presumible, mismo autor) | Embebido, mayor tamano, aleman |
| minishlab/potion-multilingual-128M | 128M (modelo base) | no disponible | no disponible | no disponible | Embeddings multilingues en PC |
| Embeddings transformer convencionales (p. ej. familia sentence-transformers) | cientos de millones | 512 tokens tipico | 384-1024 | variable | Requieren CPU/GPU, no aptos para microcontroladores |

La comparativa directa de calidad no es posible con los datos disponibles: no se han publicado resultados de µSEM-500K-de frente a potion-multilingual-128M ni frente a otros modelos de embeddings en los mismos conjuntos. La diferencia fundamental es de despliegue: µSEM-500K-de es el unico de la tabla pensado para ejecutarse en un microcontrolador sin runtime.

## Limitaciones y advertencias

- Precision de enrutado muy baja: 16,74% en test; el modelo no es fiable como clasificador de intenciones sin prototipos bien elegidos y pruebas propias.
- Acciones erroneas: 12 de 741 comandos negativos se envian a una intencion, lo que puede provocar acciones no deseadas en produccion.
- Fallos en placa: 4 de los 12 casos de busqueda traducidos fallan en el ESP32-S3.
- Datos traducidos automaticamente y test revisado solo por una IA, no por un hablante nativo de aleman; la calidad linguistica del aleman no esta validada por personas.
- Nombres e identificadores de dispositivos son especialmente dificiles; hay que anadir los nombres reales como ejemplos.
- Una sola semilla de entrenamiento: no hay evidencia de robustez estadistica de las metricas.
- No reutilizar vectores almacenados ni prototipos de otro modelo: un prototipo de la misma anchura se acepta sin error y compara vectores no relacionados; hay que re-embeder tras cada cambio de modelo o etiqueta.
- Solo aleman: no soporta otros idiomas.
- Ventana de 512 tokens: insuficiente para documentos largos.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias de calidad para produccion.
- El modelo no genera texto: cualquier caso de uso que requiera generacion, razonamiento o tool calling queda fuera de su alcance.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veeso/usem-500k-de
- Variante mayor: https://huggingface.co/veeso/usem-1m-de
- Dataset de entrenamiento: https://huggingface.co/datasets/veeso/usem-corpus-de
- Modelo base: https://huggingface.co/minishlab/potion-multilingual-128M
- Sitio del proyecto: https://usem.veeso.dev
- Logotipo del proyecto: https://usem.veeso.dev/logotype-200.png
