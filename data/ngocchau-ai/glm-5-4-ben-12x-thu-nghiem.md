# ngocchau-ai/GLM-5.4-BEN-12x-thu-nghiem

## Resumen

GLM-5.4-BEN-12x-thu-nghiem es una version experimental comprimida con perdida de zai-org/GLM-5.4, publicada por el usuario ngocchau-ai en Hugging Face. El modelo base es un transformer de tipo mixture-of-experts (MoE) de aproximadamente 754.000 millones de parametros; esta variante reduce el peso a 124 GB en 76 ficheros GGUF, lo que equivale a unas 6,3 veces menos que la descarga oficial de Z.AI (780 GB en 8 bits) y unas 12 veces menos que los pesos en 16 bits (1.508 GB).

El objetivo declarado por el autor es medir hasta donde llega su proceso de compresion sobre un modelo de gran escala. No es un lanzamiento oficial de Z.AI ni cuenta con su respaldo. La model card reporta una divergencia KL de 0,30 sobre los tokens que el modelo genera y de 0,68 sobre todos los tokens, y un resultado de 95 aciertos sobre 98 preguntas evaluadas.

Su relevancia practica es limitada pero ilustrativa: demuestra que es posible ejecutar un MoE de 754.000 millones de parametros en un servidor modesto, a costa de un rendimiento de 16 a 31 segundos por token y de requerir un binario propio, ya que llama.cpp, Ollama y LM Studio estandar no pueden abrir estos ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parametros totales | Aproximadamente 754.000 millones (modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF comprimido con perdida, identificado como "12x"; no se detalla el esquema exacto |
| Idiomas soportados | No disponible (la model card esta en ingles y vietnamita, pero no declara idiomas del modelo) |
| Licencia | glm-5.4-license (propiedad de Z.AI, 2026); el binario incluido es llama.cpp modificado (MIT) con parches Apache-2.0 |
| Formato de pesos | GGUF (76 ficheros listados en SHA256SUMS) |

## Arquitectura y entrenamiento

La arquitectura heredada del modelo base es un transformer de tipo mixture-of-experts con unos 754.000 millones de parametros. Esta publicacion no incluye informacion sobre el numero de tokens de entrenamiento, la composicion del corpus ni si el modelo base paso por fases de RLHF o DPO; todos esos datos son no disponibles en la informacion proporcionada.

La innovacion de esta variante es el proceso de compresion: conversion a GGUF y compresion con perdida ("with loss"). El autor indica que los pesos no son los originales de Z.AI y que la calidad se degrada respecto al modelo de referencia, con una divergencia KL de 0,30 en los tokens generados y 0,68 en el conjunto completo. Para ejecutar la variante, el repositorio distribuye un llama.cpp modificado con carga parcial de expertos desde disco, controlada mediante el parametro `--expert-ram`.

## Capacidades

- Generacion de texto en chat multi-turno mediante una interfaz web local en el puerto 9931.
- Razonamiento basico y respuesta a preguntas: segun el autor, 95 de 98 preguntas puntuadas fueron respondidas correctamente.
- Capacidad de ejecucion en un modelo MoE de gran tamano con la mayor parte de los pesos almacenados en disco.
- Funcionamiento offline: el binario solo requiere `curl` para descargar el modelo, sin dependencias adicionales.
- Capacidades de codigo, matematicas, llamadas a herramientas, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de tecnicas de compresion con perdida: investigadores que estudian cuanta degradacion tolera un MoE de 754.000 millones de parametros pueden comparar las respuestas de esta variante con las del original y medir la divergencia KL reportada.
- Pruebas de inferencia fuera de nucleo (offloading de expertos): ingenieros que disenan sistemas de ejecucion que leen pesos desde NVMe pueden usar este modelo como banco de pruebas de bajo coste.
- Experimentacion academica con modelos de parametros masivos en hardware restringido: permite lanzar peticiones a un modelo de esta escala en un servidor con unos 20 GB de RAM dedicados al programa y algo mas de 20 GB en disco.
- Pruebas de tolerancia a fallos de generacion: el propio autor recomienda comprobar las respuestas porque aparecen repeticiones de palabras, lo que sirve para disenar detectores de bucles y validadores de salida.
- Validacion de disenos de interfaz de chat local: la interfaz web incluida permite probar flujos de conversacion y la medicion de segundos por token que muestra la propia pagina.
- Comparacion de lineas base en estudios sobre cuantizacion: al ser una variante extrema ("12x"), sirve como extremo inferior de la curva calidad-tamano.
- Investigacion sobre licencias y modelos derivados: el caso es util para analizar como aplicar la clausula 2 de la GLM-5.4 License a distribuciones comprimidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

| Metrica reportada | Valor |
|---|---|
| Preguntas puntuadas acertadas | 95 de 98 |
| Preguntas sin puntuar | 26 (el servidor gratuito era demasiado lento) |
| Divergencia KL en tokens generados | 0,30 |
| Divergencia KL sobre todos los tokens | 0,68 |

Rendimiento medido por el autor en un servidor con Xeon a 2,2 GHz, 4 hilos y 34 GB de RAM:

| Configuracion | RAM usada por el programa | Segundos por token |
|---|---|---|
| Valor por defecto (8 GB para expertos) | 20,6 GB | 16 a 19 |
| `--expert-ram 4` | 16,4 GB | 31 |
| `--expert-ram 2` | 14,4 GB | 27 |

La primera palabra tarda entre 3 y 12 minutos en aparecer. El autor advierte que las mediciones se hicieron sobre 5 preguntas en la configuracion por defecto y 1 pregunta corta en las otras dos, por lo que el margen de error puede ser de varios segundos.

## Requisitos de hardware

- RAM recomendada: 24 GB o mas; el programa usa 20,6 GB con la configuracion por defecto y entre 14,4 y 16,4 GB con las configuraciones reducidas de memoria para expertos.
- Almacenamiento: SSD NVMe con espacio para los 124 GB del modelo; la mayor parte de los pesos permanece en disco durante la ejecucion.
- CPU: Linux de 64 bits y CPU con AVX2.
- GPU: no disponible; no se menciona soporte de GPU.
- Cabe en GPU de consumo: no se reporta soporte de GPU; el binario descrito funciona sobre CPU.
- Opciones de despliegue: unicamente el programa propio `GLM-5.4-BEN` incluido en `GLM-5.4-BEN-linux.tar.xz`. llama.cpp estandar, Ollama y LM Studio no pueden abrir estos ficheros.
- Latencia y throughput: 16 a 19 segundos por token por defecto, 27 y 31 segundos por token con `--expert-ram 2` y `--expert-ram 4`; 3 a 12 minutos hasta el primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Formato y tamano | Licencia | Ejecucion | Rendimiento |
|---|---|---|---|---|---|
| ngocchau-ai/GLM-5.4-BEN-12x-thu-nghiem | ~754.000 millones (base) | GGUF comprimido, 124 GB | GLM-5.4 License | Solo binario propio en Linux, CPU | 16 a 31 segundos por token |
| zai-org/GLM-5.4 | ~754.000 millones | Mayoritariamente 8 bits, 780 GB | GLM-5.4 License | Formatos y herramientas oficiales (no detalladas) | No disponible |
| zai-org/GLM-5.4 en 16 bits (referencia del factor "12x") | ~754.000 millones | 1.508 GB | GLM-5.4 License | No disponible | No disponible |
| Otros modelos MoE de contexto largo/agentes | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Compresion con perdida: los pesos no son los originales de Z.AI y la calidad esta degradada, con una divergencia KL de 0,30 en tokens generados y 0,68 sobre todos los tokens.
- Repeticiones de palabras: el autor advierte explicitamente de que el modelo a veces repite palabras y recomienda verificar las respuestas; no debe usarse para trabajo real.
- Rendimiento muy bajo: 16 a 31 segundos por token y entre 3 y 12 minutos hasta el primer token, lo que descarta usos interactivos.
- Hardware especifico: requiere Linux de 64 bits, CPU con AVX2, NVMe con 124 GB libres y, preferentemente, 24 GB de RAM.
- Incompatibilidad con el ecosistema: llama.cpp, Ollama y LM Studio no pueden abrir estos ficheros; solo funciona con el programa incluido en el repositorio.
- Validacion incompleta: solo se puntuaron 98 preguntas y 26 quedaron sin evaluar por falta de recursos de computo; parte del modelo estaba en RAM durante las pruebas, con solo 8 GB disponibles para expertos.
- No es un lanzamiento oficial: Z.AI no respalda esta variante y no se debe citar como GLM-5.4 de referencia.
- Licencia: la GLM-5.4 License aplica tambien a los ficheros modificados; la clausula 2 debe revisarse antes de ofrecer el modelo como servicio. El software incluido es llama.cpp modificado (MIT) con parches Apache-2.0.
- Idiomas y contexto: no se declaran idiomas ni longitud de contexto en la informacion disponible.
- Sesgos: no disponible; la model card no incluye evaluacion de sesgos ni de toxicidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ngocchau-ai/GLM-5.4-BEN-12x-thu-nghiem
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Licencia (fichero LICENSE del repositorio): https://huggingface.co/ngocchau-ai/GLM-5.4-BEN-12x-thu-nghiem/blob/main/LICENSE
- Programa Linux: `GLM-5.4-BEN-linux.tar.xz` dentro del repositorio
- Pestaña Community del repositorio para reportar resultados de ejecucion
- Otros enlaces (papers, blogs, repos, demos): no disponible
