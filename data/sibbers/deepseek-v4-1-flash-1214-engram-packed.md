# Sibbers/DeepSeek-V4.1-Flash-1214-engram-packed

## Resumen

Este repositorio no contiene un modelo completo, sino un paquete de tablas Engram preempaquetadas para el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`. Lo publica el usuario Sibbers y consiste en un reempaquetado byte a byte (sin recuantización) de las filas FP8 de las tablas Engram de la release original, en el formato de shards por filas que el cargador de DeepSeek-V4.1 de `ashhart/TensorFold` lee directamente. El objetivo es que los usuarios de TensorFold en Apple Silicon (Metal) puedan evitar empaquetar localmente los dos shards fuente de ~94 GiB cada uno.

El paquete pesa 202.758.561.491 bytes (188,83 GiB) y contiene dos ficheros binarios de tablas (`engram-l1-r0of1.bin` y `engram-l14-r0of1.bin`), un mapa de tokens (`engram-token-map.bin` y su JSON asociado) y un manifiesto (`engram-manifest.json`). Las tablas corresponden a las capas 1 y 14 del modelo base, con 384.006.168 y 384.016.682 filas respectivamente, cada una de 264 bytes (256 bytes de embedding `F8_E4M3` más 8 bytes de escala `F8_E8M0`).

Es relevante porque las tablas Engram son específicas de cada release: este paquete solo sirve para la release 1214 de DeepSeek-V4.1-Flash y no sustituye a las tablas de otra versión o formato. La licencia declarada es MIT, igual que la de la release original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete solo contiene tablas Engram del modelo base; no se describe la arquitectura del modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (`F8_E4M3` para embeddings, `F8_E8M0` para escalas); sin recuantizacion |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | binario propio de TensorFold (shards por filas `engram-l{1,14}-r0of1.bin`), más `engram-token-map.bin` y `engram-manifest.json` |

## Arquitectura y entrenamiento

El paquete no incluye los pesos principales del modelo ni documenta su arquitectura; únicamente contiene las tablas Engram extraídas de los shards `model-00047-of-00048.safetensors` (capa 1) y `model-00048-of-00048.safetensors` (capa 14) del checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1214`. Cada fila conserva el embedding original de 256 bytes en `F8_E4M3` junto con su escala de 8 bytes en `F8_E8M0`, lo que da 264 bytes por fila. El reempaquetado se realizó con la herramienta `tf-dsv41-engram-pack pack` y se verificó con `tf-dsv41-engram-pack verify`: 200.004 filas releídas a través del lector del servidor (100.000 aleatorias más la primera y la última por capa) sin ninguna discrepancia.

El manifiesto `engram-manifest.json` registra 50 filas de muestra por capa para la comprobación de arranque del servidor, y `engram-token-map.bin.json` incluye los hashes del tokenizador y de la configuración, además del commit de `inference/engram.py` con el que se construyó el mapa de tokens. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni métodos de alineación (RLHF, DPO) del modelo base.

## Capacidades

- El paquete en sí no ejecuta inferencia: es un activo complementario que alimenta al cargador de DeepSeek-V4.1 de TensorFold (`tensorfold-dsv41`).
- Permite a los usuarios de TensorFold en Apple Silicon (Metal) servir el modelo `DeepSeek-V4.1-Flash-1214` sin tener que empaquetar localmente los dos shards fuente de ~94 GiB.
- Proporciona las tablas Engram de las capas 1 y 14 en formato de shards por filas (`r0of1` = rango 0 de 1, es decir, la tabla completa para servicio en un solo nodo).
- Incluye un mapa de tokens (`engram-token-map.bin`) que debe colocarse junto a los shards del checkpoint o bajo `TF_DSV41_ASSETS`.
- Incluye un manifiesto con filas de muestra para la verificación de arranque del servidor.
- Las capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes o multilingüismo dependen del modelo base `DeepSeek-V4.1-Flash-1214`, no de este paquete, y no se detallan en la información disponible.

## Casos de uso

- Servicio local de DeepSeek-V4.1-Flash en Apple Silicon: apuntando `TF_DSV41_ENGRAM_DIR` al directorio del paquete, el servidor `tensorfold-dsv41` carga las tablas Engram directamente sin necesidad de ejecutar el empaquetado local de los shards de ~94 GiB, lo que ahorra tiempo y espacio temporal en equipos con almacenamiento limitado.
- Despliegue en un solo nodo: el formato `r0of1` contiene la tabla completa, por lo que es adecuado para servir el modelo en una única máquina sin dividir las tablas entre nodos.
- Reproducibilidad y verificación de integridad: los hashes SHA-256 de cada fichero y el manifiesto de filas de muestra permiten comprobar que las tablas cargadas coinciden con las de la release original antes de poner el modelo en producción.
- Integración con checkpoints cuantizados de la comunidad: el paquete está pensado para usarse junto a checkpoints como `Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw` servidos por `tensorfold-dsv41`, de modo que el mapa de tokens incluido debe colocarse junto a los shards de ese checkpoint.
- Pipelines de investigación con modelos DeepSeek en macOS: investigadores que evalúan el modelo base en entornos Apple Silicon pueden desplegarlo sin un paso previo de empaquetado, facilitando la experimentación repetida con la misma release.
- Espejos y transferencias: al estar bajo licencia MIT y ser un reempaquetado de los pesos de DeepSeek, el paquete puede replicarse en espejos internos o redistribuirse bajo los mismos términos para equipos que necesiten una copia local verificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: el paquete ocupa 202.758.561.491 bytes (188,83 GiB) en disco; se recomienda espacio adicional para la descarga temporal con `hf download`.
- VRAM/RAM para inferencia: no disponible en la información proporcionada; depende del checkpoint completo de DeepSeek-V4.1-Flash-1214 que se sirva junto a estas tablas.
- GPU recomendadas: no disponible; el paquete está orientado a Apple Silicon con Metal según sus etiquetas, pero no se detallan modelos concretos de chip.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: servidor `tensorfold-dsv41` de TensorFold, con las variables de entorno `TF_DSV41_ENGRAM_DIR` (directorio de las tablas) y `TF_DSV41_ASSETS` (alternativa para el mapa de tokens). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento del modelo base.

## Limitaciones y advertencias

- El paquete no contiene los pesos principales del modelo: es un activo complementario y no puede usarse por sí solo para inferencia.
- Las tablas Engram son específicas de la release 1214 de DeepSeek-V4.1-Flash; no sirven para otra release ni para otro formato de tablas.
- El formato de shards por filas está pensado para el cargador de TensorFold (`tensorfold-dsv41`); otros motores de inferencia no lo leerán sin conversión.
- El mapa de tokens debe colocarse junto a los shards del checkpoint o bajo `TF_DSV41_ASSETS`; si falta o no coincide con el tokenizador, la carga puede fallar.
- La licencia MIT cubre el reempaquetado, pero los pesos subyacentes son de DeepSeek; conviene revisar los términos de la release original para uso comercial.
- No se dispone de información sobre sesgos, riesgo de alucinación, limitaciones de contexto o idioma del modelo base en la documentación proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Sibbers/DeepSeek-V4.1-Flash-1214-engram-packed
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Checkpoint cuantizado mencionado en la model card: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw
- Repositorio TensorFold: https://github.com/ashhart/TensorFold (referencia citada en la model card)
