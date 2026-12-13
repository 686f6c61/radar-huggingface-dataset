# Xylolabs/ETA0-27B-MLX-4bit

## Resumen

ETA0-27B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo OpenMOSS-Team/ETA0-27B, un agente encarnado (embodied agent) de 27.000 millones de parametros desarrollado por el equipo OpenETA del Shanghai Innovation Institute. El modelo base deriva por ajuste fino de Qwen3.8-27B y esta disenado para leer multiples vistas de camara junto con el estado de un robot, razonar sobre el siguiente paso y emitir llamadas estructuradas a herramientas que un bucle de control externo (OpenETA) ejecuta y devuelve como observaciones.

Esta version concreta la publica Xylolabs y aplica tecnicas de cuantizacion post-entrenamiento basadas en Full-Hessian OBS, refit Gauss-Seidel y reconstruccion por bloques, conservando sin modificar los pesos BF16 de la torre de vision (27 capas, 333 tensores). El resultado ocupa 17,38 GB, lo que permite ejecutar un modelo de 27B multimodal en hardware con memoria limitada manteniendo una divergencia KL media de 0,072 frente a la referencia BF16.

Su relevancia actual radica en que combina tres elementos poco frecuentes en un mismo artefacto: capacidades de agente encarnado con entrada imagen-texto, cuantizacion de alta fidelidad verificada con metricas KL y top-1, y compatibilidad con el stack MLX. La licencia Apache-2.0 facilita su uso comercial, aunque la evaluacion publicada se ha realizado exclusivamente en el backend CUDA de MLX sobre NVIDIA H200, no en Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.8-27B; incluye torre de vision de 27 capas y modulo MTP (multi-token prediction) |
| Parametros totales | 27.356.728.560 (27,36B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (esta version); el autor publica tambien variantes de 3, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 17,4 GB de repositorio; `model-vision.safetensors` en BF16 sin modificar |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal ajustado a partir de Qwen3.8-27B. Procesa multiples vistas de camara y estado del robot como entrada, razona sobre el siguiente paso y genera llamadas a herramientas en formato estructurado; el bucle OpenETA ejecuta esas llamadas y devuelve observaciones para que el modelo compruebe el resultado y ajuste la accion siguiente. El checkpoint original corresponde al paso JSON 2279 e incluye 18 shards numerados de safetensors mas un fichero `model-mtp.safetensors` con pesos de prediccion multi-token. En el repositorio upstream esos pesos MTP estan a cero (`min=0, max=0, std=0`), por lo que la cuantizacion los omite.

La cuantizacion de Xylolabs emplea Full-Hessian OBS, refit Gauss-Seidel y reconstruccion por bloques. La torre de vision se conserva integra en BF16 (333 tensores, 27 capas). No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Razonamiento multimodal sobre multiples vistas de camara y estado de robot para planificacion de acciones.
- Emision de llamadas a herramientas estructuradas (tool calling en XML verificado en la evaluacion del cuantizador).
- Razonamiento multi-paso con bucle de observacion y correccion de acciones.
- Modo de razonamiento con etiquetas think habilitado en parte de las pruebas de evaluacion.
- Generacion de texto conversacional.
- Entrada de imagen declarada en el pipeline (`image-text-to-text`), aunque la inferencia con imagenes no fue ejecutada por el autor de la cuantizacion.
- Capacidades multilingues: no disponible.

## Casos de uso

- Control de robots manipuladores en simulacion: el modelo recibe vistas de camara y estado articular, emite llamadas de accion y OpenETA las ejecuta; los resultados publicados en LIBERO (89,75%) y LIBERO-Pro (82,38%) respaldan este escenario.
- Investigacion en agentes encarnados: permite reproducir el bucle percepcion-razonamiento-accion en entornos como RoboCasa Cosmos con un modelo de 27B cuantizado que cabe en 17,38 GB.
- Prototipado en estaciones de trabajo con memoria limitada: la cuantizacion de 4 bits reduce el peso del checkpoint frente al BF16, facilitando iteraciones rapidas sobre politicas de accion.
- Evaluacion de tecnicas de cuantizacion: las metricas KL y top-1 publicadas (KL media 0,072; top-1 del 93,95% en held-out) permiten comparar variantes de 3, 6 y 8 bits bajo la misma referencia.
- Integracion en pipelines de agentes con tool calling: la verificacion XML de llamadas a herramientas hace viable su uso en orquestadores que esperan salidas estructuradas.
- Experimentacion con MLX: el formato nativo MLX permite cargar el modelo con `mlx-lm` para pruebas de generacion de texto en entornos compatibles.
- Analisis de razonamiento con etiquetas think: util para estudiar trazas de razonamiento en tareas de planificacion robotica.

## Benchmarks y rendimiento

Resultados de simulacion del modelo base (OpenMOSS-Team/ETA0-27B), no del cuantizado:

| Benchmark | Episodios exitosos / validos | Tasa de exito | Tiempo medio por episodio exitoso |
|---|---:|---:|---:|
| LIBERO | 359 / 400 | 89,75% | 6 min 13 s |
| LIBERO-Pro | 823 / 999 | 82,38% | 8 min 01 s |
| RoboCasa Cosmos | 125 / 239 | 52,30% | 19 min 20 s |
| Total | 1.307 / 1.638 | 79,79% | no disponible |

Desglose en LIBERO: 100/100 en Spatial, 98/100 en Object, 96/100 en Goal y 65/100 en LIBERO-10. La evaluacion se ejecuto con simulacion en CPU e inferencia TP2 usando DFlash2 (K=7); los timeouts cuentan como fallos.

Metricas de fidelidad de la cuantizacion (referencia BF16 completa en GPU, MLX CUDA sobre NVIDIA H200):

| Variante | Tamano | KL WikiText-2 | top-1 | KL Chat | top-1 | KL held-out | top-1 | KL media | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| MLX 4-bit | 17,38 GB | 0,016921 | 94,48% | 0,165136 | 93,16% | 0,034248 | 93,95% | 0,072102 | 38/40 |
| MLX 3-bit | 14,573 GB | 0,063745 | 89,20% | 0,332308 | 88,61% | 0,108564 | 88,83% | 0,168206 | 38/40 |
| MLX 6-bit | 23,419 GB | 0,001730 | 97,81% | 0,050398 | 97,08% | 0,002776 | 98,05% | 0,018302 | 38/40 |
| MLX 8-bit | 29,704 GB | 0,000693 | 98,39% | 0,031664 | 98,08% | 0,000685 | 98,81% | 0,011014 | 39/40 |

El answer check consta de 40 items (33 prompts normales y 7 de razonamiento con etiquetas think, decodificacion greedy). El BF16 de referencia obtiene 38/40; la variante de 4 bits iguala esa cifra.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17,4 GB solo para pesos en 4 bits; anadir overhead de activaciones y cache KV (no cuantificado) segun longitud de contexto.
- GPU recomendadas: NVIDIA H200 (entorno en el que se midio la fidelidad via backend CUDA de MLX); cualquier GPU con 24 GB o mas deberia acomodar los pesos.
- Cabe en GPU de consumo: si, en modelos con 24 GB o mas (por ejemplo RTX 3090 o RTX 4090) para los pesos; el margen para contexto largo es ajustado.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), con carga en modo `strict=True`. No se documenta soporte para vLLM, TGI, llama.cpp u Ollama en esta variante.
- Latencia y throughput: no disponibles. Los tiempos de la evaluacion del modelo base incluyen simulacion y esperas de inferencia, por lo que no aislann el rendimiento del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---:|---|---|---|---|
| ETA0-27B-MLX-4bit | 27,36B | no disponible | Agente encarnado multimodal cuantizado | apache-2.0 | safetensors MLX 4-bit |
| ETA0-27B (base) | 27,36B | no disponible | Agente encarnado multimodal BF16 | apache-2.0 | safetensors BF16 |
| ETA0-27B-MLX-8bit | 27,36B | no disponible | Variante de mayor fidelidad | apache-2.0 | safetensors MLX 8-bit |

No se dispone de datos de benchmarks de terceros ni de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La inferencia con entrada de imagen no fue ejecutada por el autor de la cuantizacion; solo se verifico la generacion de texto y el tool calling.
- Las metricas de fidelidad se midieron en NVIDIA H200 con el backend CUDA de MLX, no en Apple Silicon; el rendimiento en hardware Apple no esta verificado.
- Los resultados de simulacion (79,79% global) corresponden al checkpoint BF16 bajo el entorno del equipo y no garantizan tasas de exito en robots fisicos ni en variantes cuantizadas.
- Los pesos MTP del modelo upstream estan a cero y se han omitido; cualquier flujo que dependa de prediccion multi-token no esta soportado por este artefacto.
- La torre de vision se conserva en BF16, lo que mantiene su peso fuera de la reduccion de 4 bits y aumenta el consumo de memoria respecto a una cuantizacion completa.
- Longitud de contexto e idiomas soportados no estan documentados; no se pueden garantizar requisitos de contexto largo en produccion.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; debe evaluarse en el dominio robotico concreto antes de desplegar.
- La licencia Apache-2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse en su repositorio original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/ETA0-27B-MLX-4bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-27B
- Variante 3 bits: https://huggingface.co/Xylolabs/ETA0-27B-MLX-3bit
- Variante 6 bits: https://huggingface.co/Xylolabs/ETA0-27B-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/ETA0-27B-MLX-8bit
- Benchmarks completos: https://huggingface.co/Xylolabs/ETA0-27B-MLX-4bit/blob/main/BENCHMARKS.md
- Proyecto y demos OpenETA: https://openmoss.ai/OpenETA/
- Codigo OpenETA: https://github.com/OpenMOSS/OpenETA
- Coleccion de modelos: https://huggingface.co/collections/OpenMOSS-Team/openeta
