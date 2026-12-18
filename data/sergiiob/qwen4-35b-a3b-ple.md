# SergiioB/Qwen4-35B-A3B-PLE

## Resumen

Qwen4-35B-A3B-PLE es un repositorio complementario publicado por el usuario SergiioB para el modelo base Qwen/Qwen4-35B-A3B de Qwen. No contiene pesos completos del modelo, sino las tablas compartidas de Per-Layer Embedding (PLE) en formato N-gram almacenadas en RAM del host, junto con una cabeza de Multi-Token Prediction (MTP) actualizada (etiquetada como `1207`). Está pensado para el runtime `xe-serve` sobre GPUs Intel Arc Battlemage (Xe2) en todos los niveles de cuantización XeBit del modelo base (`XeBit4.3`, `XeBit4.9`, `XeBit6.1`, `XeBit8.6`).

La relevancia de este repositorio radica en que desacopla las tablas PLE del checkpoint cuantizado: un único conjunto de ficheros sirve para todos los niveles XeBit, reduciendo el coste de almacenamiento y descarga en despliegues sobre hardware Intel Arc. El repo ocupa 31,5 GB y se distribuye bajo licencia Apache 2.0.

Al tratarse de un repositorio de artefactos auxiliares y no de un modelo autónomo, las capacidades, benchmarks y requisitos de cómputo dependen íntegramente del modelo base Qwen4-35B-A3B y del runtime `xe-serve`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de artefactos auxiliares: tablas PLE N-gram y cabeza MTP; el modelo base Qwen4-35B-A3B es presumiblemente MoE por la nomenclatura A3B, pero no se detalla) |
| Parametros totales | No disponible (el modelo base se denomina 35B-A3B; el repo no declara cifras propias) |
| Parametros activos | No disponible (presumiblemente ~3B por la nomenclatura del modelo base, sin confirmar en la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Niveles XeBit del modelo base: XeBit4.3, XeBit4.9, XeBit6.1, XeBit8.6; tablas PLE en INT8 (`ngram_int8_row128.bin`) y LM4 (`ngram_lm4_row128.bin`); cabeza MTP en XeBit4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Binario propietario para tablas N-gram (`ngram_int8_row128.bin`, `ngram_lm4_row128.bin`) y safetensors para la cabeza MTP (`qwen4_mtp_1207_xebit4.safetensors`) |

Contenido del repositorio:

| Fichero | Tamano | Proposito |
|---|---:|---|
| `ngram_int8_row128.bin` | 19,4 GiB | Tabla PLE en RAM del host, precision completa (INT8), para hosts con >= 32 GiB de RAM |
| `ngram_lm4_row128.bin` | 10,7 GiB | Tabla PLE alternativa LM4 para hosts con 16-32 GiB de RAM o respaldo en NVMe |
| `qwen4_mtp_1207_xebit4.safetensors` | 440,9 MiB | Cabeza MTP `1207` actualizada (XeBit4, 65 tensores), SHA-256 `99c4643aded8363e8eaaf9c011ad9464730ca402bc4c99ece86346ee2e1a9229` |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura del modelo base ni su proceso de entrenamiento. Lo que sí describe es el mecanismo de Per-Layer Embedding (PLE) implementado como tablas de búsqueda N-gram almacenadas en RAM del host, con filas de 128 entradas y cuantización INT8 o LM4. Este esquema permite que el runtime `xe-serve` resuelva embeddings por capa desde memoria del sistema en lugar de residir íntegramente en VRAM, lo que encaja con despliegues en GPUs Intel Arc Battlemage de VRAM limitada.

La segunda pieza es una cabeza de Multi-Token Prediction (MTP) independiente, actualizada a la versión `1207` y cuantizada en XeBit4. La MTP se usa habitualmente para decodificación especulativa, prediciendo varios tokens por paso para aumentar el throughput. El autor indica que esta cabeza ya está integrada en las descargas recientes de los shards `XeBit4.3`, `4.9`, `6.1` y `8.6`, y que puede inyectarse en checkpoints antiguos mediante los parámetros `--mtp-weights` y `--mtp-k 3` de `xe-serve` (requiere `xe-serve >= v0.8.1`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto, razonamiento, código y matemáticas: heredadas del modelo base Qwen4-35B-A3B, sin detalle en la información proporcionada.
- Decodificación especulativa mediante la cabeza MTP `1207` incluida en este repositorio.
- Resolución de embeddings por capa desde RAM del host mediante tablas PLE N-gram, lo que reduce la presión sobre la VRAM.
- Compatibilidad con todos los niveles XeBit del modelo base (`XeBit4.3`, `XeBit4.9`, `XeBit6.1`, `XeBit8.6`) con un único conjunto de ficheros.
- Soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües o modos especiales (thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Despliegue de Qwen4-35B-A3B en GPUs Intel Arc Battlemage con VRAM limitada: las tablas PLE en RAM del host permiten cargar el modelo cuantizado en XeBit sin que los embeddings por capa ocupen VRAM, usando `ngram_int8_row128.bin` en equipos con 32 GiB o más de RAM.
- Equipos con 16-32 GiB de RAM: la variante `ngram_lm4_row128.bin` (10,7 GiB) reduce a la mitad el consumo de memoria del host, a costa de una tabla de menor precisión.
- Inferencia con decodificación especulativa: la cabeza MTP `1207` permite activar `--mtp-k 3` en `xe-serve >= v0.8.1` para predecir varios tokens por paso y aumentar el throughput en generación autoregresiva.
- Actualización de checkpoints XeBit ya descargados: los usuarios con shards antiguos pueden incorporar la cabeza MTP `1207` mediante `--mtp-weights` sin volver a descargar el modelo completo, gracias a que el fichero safetensors ocupa solo 440,9 MiB.
- Servidores de inferencia con almacenamiento compartido: al ser un único conjunto de ficheros válido para los cuatro niveles XeBit, un mismo directorio de tablas PLE puede servir a varios despliegues con distinta cuantización, simplificando la gestión de artefactos.
- Integración en pipelines de CI o entornos de evaluación: la descarga selectiva con `hf download` de un solo fichero permite preparar entornos de prueba con la tabla PLE adecuada al hardware disponible sin arrastrar el repositorio completo de 31,5 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del nivel XeBit del modelo base y de la GPU Intel Arc Battlemage empleada.
- RAM del host: mínimo 16-32 GiB con `ngram_lm4_row128.bin`; recomendado 32 GiB o más con `ngram_int8_row128.bin`.
- Almacenamiento: 31,5 GB para el repositorio completo; 19,4 GiB para la tabla INT8, 10,7 GiB para la tabla LM4 y 440,9 MiB para la cabeza MTP.
- GPU recomendadas: Intel Arc Battlemage (Xe2) con el runtime `xe-serve`. No se documentan requisitos para GPUs NVIDIA o AMD.
- Compatibilidad con GPU de consumo: no disponible; el repositorio está orientado específicamente a Intel Arc Xe2.
- Opciones de despliegue: `xe-serve` (versión >= v0.8.1 para usar `--mtp-weights` y `--mtp-k`), con los parámetros `--ngram-table` y `--mtp-weights`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo autónomo sino un conjunto de artefactos auxiliares específicos para el modelo base Qwen4-35B-A3B y el runtime `xe-serve` sobre Intel Arc Xe2, por lo que no existen alternativas directamente comparables en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos completos del modelo: es imprescindible descargar por separado el modelo base Qwen/Qwen4-35B-A3B en alguno de los niveles XeBit soportados.
- Dependencia estricta del runtime `xe-serve` y de GPUs Intel Arc Battlemage (Xe2); no es utilizable con otros backends de inferencia ni con GPUs NVIDIA o AMD según la documentación disponible.
- La cabeza MTP `1207` requiere `xe-serve >= v0.8.1` para su inyección mediante `--mtp-weights`.
- La tabla PLE INT8 exige al menos 32 GiB de RAM en el host; por debajo de ese umbral debe usarse la variante LM4, de menor precisión.
- El repositorio tiene 0 descargas y 3 likes en el momento de la consulta, por lo que no hay evidencia pública de validación comunitaria.
- No se documentan sesgos, tasas de alucinación, idiomas soportados ni límites de contexto; estos riesgos deben evaluarse sobre el modelo base Qwen4-35B-A3B.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar que el modelo base Qwen4-35B-A3B se distribuye bajo términos compatibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
