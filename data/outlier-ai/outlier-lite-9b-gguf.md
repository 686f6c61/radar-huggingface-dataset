# Outlier-Ai/Outlier-Lite-9B-GGUF

## Resumen

Outlier-Lite-9B-GGUF es un repositorio de cuantizacion en formato GGUF publicado por el usuario Outlier-Ai que contiene el modelo Qwen3.5-9B de Qwen en cuantizacion Q4_K_M. El archivo incluido es una copia byte a byte del generado por Unsloth en el repositorio unsloth/Qwen3.5-9B-GGUF, en la revision 3885219b6810b007914f3a7950a8d1b469d598a5, y el autor no introduce cambios en los pesos ni en la cuantizacion.

El proposito declarado es servir como copia estable para la aplicacion Outlier (cliente de escritorio para Mac y Windows) que ejecuta el modelo en local con llama.cpp. La aplicacion verifica el SHA256 del archivo antes de cargarlo, de modo que el repositorio funciona como dependencia fijada que evita depender de un repositorio de terceros susceptible de cambiar.

El modelo base tiene 8.953.803.264 parametros, se distribuye bajo licencia Apache-2.0 y ocupa 5.680.522.464 bytes (aproximadamente 5,7 GB) en su variante Q4_K_M. Es relevante para desarrolladores que necesitan ejecutar un modelo de ~9B en equipos de escritorio con recursos limitados de VRAM, usando un artefacto con hash verificable y trazabilidad clara hacia el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica variante incluida en el repositorio) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna ni el proceso de entrenamiento del modelo base Qwen/Qwen3.5-9B: no se especifica si emplea transformer denso, mezcla de expertos u otra variante, ni el numero de tokens de entrenamiento, la composicion del corpus o las tecnicas de alineacion empleadas. Lo unico constatable es el recuento de parametros del archivo (8.953.803.264) y que el modelo base se distribuye bajo Apache-2.0.

En cuanto al proceso de cuantizacion, el repositorio no realiza trabajo propio: el archivo Qwen3.5-9B-Q4_K_M.gguf es una copia byte a byte del publicado por Unsloth en la revision indicada. Los metadatos del repositorio incluyen la etiqueta imatrix, lo que sugiere que la cuantizacion Q4_K_M de Unsloth se genero con una matriz de importancia, aunque no se detalla en la model card. El SHA256 documentado del archivo es 03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8.

## Capacidades

- Generacion de texto conversacional: el repositorio esta etiquetado como conversational y orientado a uso en la aplicacion Outlier, que ejecuta el modelo con llama.cpp.
- Ejecucion local con llama.cpp: el formato GGUF y la cuantizacion Q4_K_M permiten inferencia en CPU y GPU en equipos de escritorio con Windows y macOS.
- Integracion verificable: el cliente comprueba el SHA256 antes de usar el archivo, lo que permite validar la integridad del artefacto en despliegues.
- Resto de capacidades del modelo base (razonamiento, codigo, matematicas, tool calling, soporte de agentes, multilingue): no disponibles en la informacion proporcionada.

## Casos de uso

- Ejecucion local de un asistente conversacional en Windows: la aplicacion Outlier descarga este GGUF (5,7 GB) y lo ejecuta con llama.cpp, permitiendo conversaciones sin enviar datos a servidores externos y con verificacion de integridad por SHA256.
- Despliegue reproducible en pipelines de desarrollo: al fijar el archivo a una revision concreta y documentar el hash, los equipos pueden garantizar que todos los entornos cargan exactamente los mismos pesos, evitando cambios silenciosos en el modelo.
- Prototipado en portatiles con GPU de gama media: la cuantizacion Q4_K_M reduce el peso a unos 5,7 GB, lo que permite cargar el modelo en GPUs con 8 GB de VRAM o en CPU con RAM suficiente.
- Evaluacion comparativa de cuantizaciones: el archivo sirve como referencia Q4_K_M frente a otras cuantizaciones del mismo modelo base (Q5_K_M, Q8_0, etc.) para medir la perdida de calidad frente a la ganancia en velocidad y memoria.
- Aplicaciones de escritorio con distribucion autocontenida: al estar bajo Apache-2.0, puede empaquetarse junto a un binario de llama.cpp para ofrecer inferencia offline a usuarios finales.
- Base para fine-tuning ligero o adaptadores: el modelo Qwen3.5-9B subyacente puede servir como punto de partida para ajustes con LoRA/QLoRA, si bien este repositorio solo distribuye la variante cuantizada y no los pesos en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo ocupa 5.680.522.464 bytes (aproximadamente 5,3 GiB); en inferencia con llama.cpp el uso de memoria ronda los 6-7 GB considerando el contexto y las estructuras de ejecucion.
- GPU consumer: cabe en GPUs con 8 GB de VRAM o mas (por ejemplo, RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 4070, RTX 3080) y en Apple Silicon con memoria unificada de 16 GB o superior.
- GPU profesional: compatible con A100, H100 y L40S, aunque el modelo es pequeno para esas tarjetas y se aprovechara mal el ancho de banda.
- Ejecucion en CPU: posible con llama.cpp si se dispone de al menos 8 GB de RAM libre; el rendimiento dependera del numero de nucleos y del soporte AVX2/AVX-512.
- Opciones de despliegue: llama.cpp es el motor declarado en la model card y el usado por la aplicacion Outlier; Ollama y otros runners basados en GGUF son compatibles de forma general, aunque no se mencionan explicitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion disponible | Licencia | Observaciones |
|---|---|---|---|---|---|
| Outlier-Lite-9B-GGUF | 8,95 B | no disponible | Q4_K_M | Apache-2.0 | Copia byte a byte de la Q4_K_M de Unsloth, con SHA256 documentado |
| unsloth/Qwen3.5-9B-GGUF | 8,95 B | no disponible | Multiples variantes GGUF | Apache-2.0 | Origen del archivo; ofrece mas cuantizaciones que esta copia |
| Qwen/Qwen3.5-9B | 8,95 B | no disponible | Pesos originales | Apache-2.0 | Modelo base sin cuantizar; requiere mas memoria en inferencia |

## Limitaciones y advertencias

- El repositorio no contiene el modelo original ni pesos sin cuantizar: solo una unica variante Q4_K_M. Quien necesite mayor fidelidad numerica debera recurrir a Q5, Q6 o Q8 en el repositorio de Unsloth o a los pesos originales de Qwen.
- La cuantizacion Q4_K_M introduce perdida de precision inevitable frente a los pesos originales; no se han publicado evaluaciones de la degradacion en la informacion disponible.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos, idiomas soportados ni limitaciones de contexto del modelo base en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, modificacion y redistribucion, siempre que se conserve el aviso de licencia y la atribucion correspondiente. La model card atribuye el merito de los pesos al equipo de Qwen y el de la cuantizacion a Unsloth, y firma la copia Matthew Kerr (Kerr & Company LLC).
- La model card incluye un aviso comercial sobre el plan Pro de la aplicacion Outlier; conviene separar esa promocion de la informacion tecnica del modelo.
- Los resultados de busqueda web recuperados corresponden a Outlier.ai (red de expertos para entrenamiento de IA) y a otros dominios homonimos, no relacionados con este repositorio; no aportan informacion tecnica adicional.
- El repositorio presenta 323 descargas y 0 likes, y no incluye pipeline declarado en Hugging Face; su ecosistema de uso es reducido y la documentacion tecnica es minima.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de cuantizaciones de origen: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Aplicacion Outlier: https://outlier.host/?utm_source=huggingface&utm_medium=modelcard
- Instalacion via Homebrew (macOS): `brew install --cask outlier-host/tap/outlier`
