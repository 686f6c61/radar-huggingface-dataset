# Xylolabs/ETA0-27B-MLX-8bit

## Resumen

ETA0-27B-MLX-8bit es una cuantizacion en 8 bits para MLX del checkpoint ETA0-27B de OpenMOSS Team (Shanghai Innovation Institute), un modelo de 27B de parametros orientado a agentes encarnados. El modelo toma multiples vistas de camara y el estado del robot, razona sobre el siguiente paso y emite llamadas a herramientas estructuradas; el entorno OpenETA ejecuta esas llamadas y devuelve observaciones para que el modelo compruebe el resultado y ajuste la accion siguiente.

Esta variante la publica el usuario Xylolabs y esta pensada para `mlx-lm` y `mlx-vlm` en hardware Apple Silicon. Los pesos se han cuantizado mediante OBS con `group_size=64`, dejando en BF16 las vision weights (`model.visual.*`), embeddings, norms y `lm_head`. El repositorio ocupa 29,7 GB, con un tamaño de archivo coherente con 8 bits sobre un modelo base de 27B.

El modelo base deriva de Qwen3.8-27B, usa la configuracion `Qwen3_5ForConditionalGeneration` (Transformers 5.12.1) y declara un contexto maximo de 262.144 tokens. Su relevancia actual esta en el nicho de agentes roboticos y simulacion de manipulacion de largo horizonte, donde combina entrada multimodal (imagen-texto) con razonamiento secuencial y uso de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.8-27B (`Qwen3_5ForConditionalGeneration`); integra pesos de prediccion multi-token (`model-mtp.safetensors`) |
| Parametros totales | 27B (segun el nombre del modelo y el checkpoint base) |
| Parametros activos | No aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | 262.144 tokens maximos declarados en configuracion (usable depende del runtime y de la memoria) |
| Tipos de cuantizacion | 8-bit MLX (OBS, `group_size=64`); pesos de vision, embeddings, norms y `lm_head` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (18 shards numerados + `model-mtp.safetensors`), cuantizacion MLX |

## Arquitectura y entrenamiento

El base model es un transformer multimodal de 27B que procesa imagenes (varias vistas de camara) junto con texto y estado del robot, y emite llamadas a herramientas en formato estructurado. Segun la model card del modelo base, ETA0-27B es un fine-tune derivado de Qwen3.8-27B y corresponde al release de checkpoints de "JSON Step 2279" del equipo OpenETA. El checkpoint incluye 18 shards de safetensors numerados mas un archivo separado `model-mtp.safetensors` con pesos entrenados de prediccion multi-token, que deben mantenerse juntos. Los pesos de draft DFlash2 y los pesos NVFP4 son artefactos separados.

El proceso de cuantizacion de esta variante (Xylolabs) usa OBS con `group_size=64` sobre los pesos en BF16, manteniendo la torre visual, embeddings, norms y cabecera lingueistica en BF16. La model card reporta que la evaluacion de fidelidad se hizo en NVIDIA H200 con MLX CUDA (`mlx-lm`) frente a BF16. No se detallan datos de entrenamiento (numero de tokens, composicion del dataset ni uso de RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Razonamiento multimodal de imagen-texto: procesa multiples vistas de camara junto con estado del robot para decidir la siguiente accion.
- Generacion de llamadas a herramientas estructuradas (tool/function calling) que un entorno externo (OpenETA) ejecuta, con retorno de observaciones para ajuste iterativo.
- Razonamiento de multiples pasos: bucle observacion-razonamiento-accion con verificacion del resultado.
- Generacion de texto conversacional en formato chat (pipeline `image-text-to-text`, tag `conversational`).
- Soporte de ventana de contexto larga (hasta 262.144 tokens declarados), util para historial de interacciones y planificacion.
- No se ha documentado en la informacion disponible si hay modo de razonamiento extendido, capacidades de audio u otras modalidades fuera de imagen y texto.

## Casos de uso

- Evaluacion de propiedades roboticas de manipulacion en simulacion: el modelo recibe imagenes de camara y estado del robot y emite llamadas a herramientas que OpenETA ejecuta; adecuado por ser el proposito para el que se entreno, con resultados reportados en LIBERO, LIBERO-Pro y RoboCasa Cosmos.
- Planificacion de tareas de manipulacion de largo horizonte en entornos simulados: la ventana de 262.144 tokens permite mantener historial de episodios y reevaluar acciones tras cada observacion devuelta.
- Prototipado de agentes con vision en Apple Silicon: al ser una cuantizacion MLX 8-bit ejecutable con `mlx-lm` y `mlx-vlm`, permite iterar localmente en Mac con memoria reducida frente al BF16.
- Investigacion academica de control por agentes: permite reproducir el bucle de OpenETA con un checkpoint accesible en disco (29,7 GB) y licencia Apache 2.0.
- Integracion en pipelines de simulacion con entorno de ejecucion de herramientas: la emision de llamadas estructuradas y la comprobacion posterior de resultados encaja con arquitecturas de agente que delegan la ejecucion en un sandbox.
- Punto de partida para fine-tuning o destilacion de subrutinas especificas (por ejemplo, politicas de reordenacion de tareas en un entorno de laboratorio): la licencia Apache 2.0 lo permite y la arquitectura multimodal reduce el trabajo de encaje con entradas de vision.

## Benchmarks y rendimiento

La model card de la cuantizacion reporta la fidelidad frente a BF16 (evaluada en NVIDIA H200 con MLX CUDA) en KL divergence y top-1 agreement sobre WikiText-2, chat y texto reservado:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Mean KL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 29,70 GB | 0,000693 | 98,39% | 0,031664 | 98,08% | 0,000685 | 98,81% | 0,011014 |
| Xylolabs MLX 6-bit | 23,419 GB | 0,001730 | 97,81% | 0,050398 | 97,08% | 0,002776 | 98,05% | 0,018302 |
| Xylolabs MLX 4-bit | 17,382 GB | 0,016921 | 94,48% | 0,165136 | 93,16% | 0,034248 | 93,95% | 0,072102 |
| Xylolabs MLX 3-bit | 14,573 GB | 0,063745 | 89,20% | 0,332308 | 88,61% | 0,108564 | 88,83% | 0,168206 |

Resultados del modelo base ETA0-27B en simulacion (perfil BF16, inferencia TP2 con DFlash2 K=7, simulacion en CPU):

| Benchmark | Episodios validos / exitosos | Tasa de exito | Tiempo medio por episodio exitoso |
|---|---:|---:|---:|
| LIBERO | 359 / 400 | 89,75% | 6 min 13 s |
| LIBERO-Pro | 823 / 999 | 82,38% | 8 min 01 s |
| RoboCasa Cosmos | 125 / 239 | 52,30% | 19 min 20 s |
| Overall | 1.307 / 1.638 | 79,79% | — |

En LIBERO el modelo base comleto 100/100 en Spatial, 98/100 en Object, 96/100 en Goal y 65/100 en LIBERO-10. Se trata de resultados del checkpoint BF16 en el setup del equipo evaluador; no establecen tasas de exito para robots fisicos ni para variantes cuantizadas.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 29,7 GB, por lo que la inferencia en MLX requiere del orden de 30-32 GB de memoria unificada o VRAM en 8-bit (no se documenta un valor exacto de pico de memoria).
- En Apple Silicon: cabe en equipos con 32 GB o mas de memoria unificada; con 64 GB o mas queda margen para contexto largo y cache KV.
- En GPU NVIDIA: no se reporta soporte oficial de ejecucion en CUDA para esta variante MLX; los datos de precision de la model card se obtuvieron con MLX CUDA. No hay datos de VRAM para vLLM, TGI ni llama.cpp sobre esta variante.
- Despliegue recomendado: `mlx-lm` (`pip install mlx-lm; mlx_lm.generate --model Xylolabs/ETA0-27B-MLX-8bit --prompt "Hello"`) y `mlx-vlm` para entradas de imagen; el repo de `Neywa-Labs/mlx-vlm` es referenciado como runtime recomendado.
- No se han documentado latencias ni throughput numericos para esta variante; los tiempos del modelo base incluyen simulacion e inferencia y no son extrapolables.
- Como alternativa de menor huella existen las variantes MLX 6-bit (23,4 GB), 4-bit (17,4 GB) y 3-bit (14,6 GB) del mismo autor, con el deterioro de fidelidad recogido en la tabla de benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Xylolabs ETA0-27B-MLX-8bit | 27B | 262.144 | Apache 2.0 | Hugging Face (MLX, 8-bit) | 98,39% top-1 WikiText-2 frente a BF16 |
| OpenMOSS-Team ETA0-27B | 27B | 262.144 | Apache 2.0 | Hugging Face (BF16, safetensors) | 79,79% exito agregado en simulacion |
| Xylolabs ETA0-27B-MLX-4bit | 27B | 262.144 | Apache 2.0 | Hugging Face (MLX, 4-bit) | 94,48% top-1 WikiText-2, 17,4 GB |
| Xylolabs ETA0-27B-MLX-3bit | 27B | 262.144 | Apache 2.0 | Hugging Face (MLX, 3-bit) | 89,20% top-1 WikiText-2, 14,6 GB |

El modelo base es un fine-tune de Qwen3.8-27B, pero no se han publicado en la informacion disponible tablas comparativas directas entre ETA0-27B y otros modelos de agentes encarnados como alternativas; los benchmarks publicados cubren unicamente LIBERO, LIBERO-Pro y RoboCasa Cosmos y no incluyen modelos rivales.

## Limitaciones y advertencias

- Manipulacion de largo horizonte sigue siendo dificil, especialmente en LIBERO-10 (65/100 en el modelo base); no se garantizan tasas de exito en robots fisicos.
- Los benchmarks de simulacion se obtuvieron con el checkpoint BF16; esta variante cuantizada a 8 bits no tiene tasas de exito publicadas, solo metricas de fidelidad frente al BF16.
- Los resultados de fidelidad se midieron en NVIDIA H200 con MLX CUDA, no sobre Apple Silicon; el rendimiento real en CPU/GPU de Apple puede variar.
- Riesgo de alucinacion y errores en llamadas a herramientas no documentado quantitativamente; la model card recomienda validar las llamadas y el comportamiento en simulacion antes de uso en hardware.
- Mantener las limites de movimiento independientes y supervision humana en pruebas fisicas, segun las advertencias del modelo base.
- Se excluyeron dos fallos de compresion de contexto clasificados como errores de infraestructura en LIBERO-Pro y RoboCasa Cosmos en la evaluacion del modelo base; los timeouts cuentan como fallos.
- Idiomas soportados no disponibles; no se documenta cobertura multilingue.
- Licencia Apache 2.0 para el modelo y los pesos modificados: permite uso comercial con atribucion, pero conviene revisar los terminos del modelo base y de las dependencias (MLX, mlx-lm, mlx-vlm).
- Contexto usable limitado por el runtime y la memoria disponible; 262.144 tokens es el maximo declarado en configuracion, no un valor garantizado en todas las plataformas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/ETA0-27B-MLX-8bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-27B
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/eta0-27b-mlx-8bit/
- Runtime mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Proyecto OpenETA (demos): https://openmoss.ai/OpenETA/
- Codigo OpenETA: https://github.com/OpenMOSS/OpenETA
- Coleccion de modelos OpenMOSS-Team/OpenETA: https://huggingface.co/collections/OpenMOSS-Team/openeta
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/ETA0-27B-MLX-8bit/blob/main/BENCHMARKS.md
- Variante 3-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-6bit
