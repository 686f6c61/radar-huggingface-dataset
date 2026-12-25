# Xylolabs/Ora-BF16-GGUF

## Resumen

Ora-BF16-GGUF es la version cuantizada en formato GGUF del modelo vision-lenguaje-accion (VLA) Ora-BF16, desarrollado por Amazon FAR (grupo de investigacion de Frontier AI & Robotics) y convertida por Xylolabs para su uso con llama.cpp. El modelo base es una politica de 9B parametros derivada de Qwen3.5-9B que razona en lenguaje natural y controla dos brazos roboticos a 30 Hz.

La relevancia de esta publicacion radica en que traslada un modelo VLA de robotes, originalmente pensado para ejecutarse en BF16 o formatos acelerados como FP8/NVFP4, a una familia de cuantizaciones GGUF calibradas con imatrix (desde Q2_K hasta Q8_0) que pueden desplegarse en GPUs de consumo mediante llama.cpp. Incluye ademas proyectores multimodales (mmproj) en Q8_0 y BF16 para el codificador de vision, un imatrix propio y los ficheros de tokenizacion de acciones del modelo.

El repositorio ocupa 60,5 GB, aunque cada fichero de cuantizacion individual pesa entre 3,9 GB (Q2_K) y 9,6 GB (Q8_0), lo que permite seleccionar el tamano segun el presupuesto de VRAM disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje-accion (VLA) basado en Qwen3.5-9B; proyector de vision separado (mmproj) |
| Parametros totales | 8.985.383.424 (~9B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de llama-server usa `-c 8192` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_XXS, Q2_K; mmproj en Q8_0 y BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Informacion adicional: repositorio de 60,5 GB; mmproj-Ora-BF16-Q8_0.gguf (624,2 MB); mmproj-Ora-BF16-BF16.gguf (921,7 MB); Ora-BF16.imatrix.gguf (8,7 MB); revision upstream `88b958391a`.

## Arquitectura y entrenamiento

Ora es un modelo vision-lenguaje-accion de 9B parametros construido sobre Qwen3.5-9B. El pipeline declarado es `image-text-to-text`: recibe imagenes (previsiblemente de camaras de robot) y texto, razona en lenguaje natural y emite tokens de accion que se traducen en comandos de control para dos brazos roboticos a 30 Hz. El modelo se exporta en BF16 desde la politica original de Amazon-FAR, incluyendo el procesador de camara y los tokenizadores de texto y de acciones.

Esta publicacion concreta no introduce cambios arquitectonicos: es una conversion de pesos a GGUF con calibracion imatrix (fichero `Ora-BF16.imatrix.gguf`), lo que permite cuantizaciones de menor bit-depth con perdida controlada frente a BF16. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empeo RLHF o DPO; el autor original indica que el paper, el codigo de entrenamiento y la infraestructura de RL se publicaran mas adelante.

## Capacidades

- Razonamiento textual previo a la accion (el modelo "razona en palabras" antes de emitir comandos, segun la model card).
- Comprension de imagen y texto (pipeline image-text-to-text) con codificador de vision separado via mmproj.
- Generacion de tokens de accion para control robotes de dos brazos a 30 Hz.
- Conversacion multiturno (tag `conversational`).
- Compatible con endpoints de Hugging Face (`endpoints_compatible`) y con llama-server mediante `--jinja`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso general: no disponibles mas alla del bucle percepcion-razonamiento-accion propio del VLA.

## Casos de uso

- Control de brazos roboticos en investigacion: sirve como politica de referencia ligera que puede ejecutarse en una GPU de consumo con Q4_K_M (~5,7 GB) manteniendo un acuerdo de top-1 del 93,01 % frente a BF16, adecuado para prototipos en laboratorio antes de pasar a pesos BF16 o NVFP4.
- Teleoperacion asistida / aumento de demostraciones: el modelo puede generar secuencias de acciones a partir de observaciones de camara, utiles para ampliar datasets de aprendizaje por imitacion sin necesidad de un segundo operador humano.
- Evaluacion rapida de checkpoints VLA: las cuantizaciones permiten cargar el modelo en memoria con llama.cpp en una sola GPU y comparar el comportamiento de la politica con distintas precisiones antes de comprometer hardware.
- Robots de sobremesa y plataformas con presupuesto de VRAM reducido: Q2_K (3,9 GB) o IQ3_XXS (4,0 GB) reducen el requisito hasta niveles compatibles con GPUs de 8 GB, a costa de un acuerdo top-1 del 78,94 % y 83,17 % respectivamente.
- Prototipado de tareas de manipulacion bimodal: al recibir imagen y texto, puede condicionarse con instrucciones en lenguaje natural para seleccionar objetos o realizar gestos, lo que facilita iterar sobre nuevas tareas sin reentrenar.
- Integracion en entornos de simulacion o gemelos digitales: llama-server expone una API local que permite conectar la politica a un simulador robotes, registrar trazas y validar planes de accion antes del despliegue real.

## Benchmarks y rendimiento

La model card publica perdida KL frente a BF16 medida con `llama-perplexity` en NVIDIA H200 (`-ngl 99`, FlashAttention activado) sobre tres particiones: WikiText-2 (80x512), chat nativo (39x512) y held-out (40x512). Tambien informa de acuerdo top-1 y aciertos en un conjunto de respuestas ("Answers").

| Cuantizacion | Tamano | Mean KL | Top-1 | Answers |
|---|---:|---:|---:|---:|
| Q8_0 | 9,561 GB | 0,001431 | 98,29 % | 6/7 |
| Q6_K | 7,385 GB | 0,003383 | 97,13 % | 6/7 |
| Q5_K_M | 6,519 GB | 0,006791 | 95,86 % | 6/7 |
| Q5_K_S | 6,329 GB | 0,007988 | 95,71 % | 6/7 |
| Q4_K_M | 5,703 GB | 0,020385 | 93,01 % | 6/7 |
| Q4_K_S | 5,380 GB | 0,023590 | 92,48 % | 6/7 |
| IQ4_XS | 5,281 GB | 0,028132 | 92,12 % | 6/7 |
| Q3_K_M | 4,701 GB | 0,087135 | 86,47 % | 6/7 |
| IQ3_XXS | 4,028 GB | 0,131069 | 83,17 % | 6/7 |
| Q2_K | 3,940 GB | 0,213325 | 78,94 % | 5/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, tasas de exito en tareas roboticas) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia con los ficheros GGUF: entre 3,9 GB (Q2_K) y 9,6 GB (Q8_0) solo para los pesos; anadir el mmproj (0,6-0,9 GB) y la cache KV para la ventana de contexto usada.
- GPU recomendadas: NVIDIA H200 (usada por Xylolabs para la evaluacion KL) o GPUs de centro de datos comparables (A100, H100) con `-ngl 99`.
- Compatibilidad con GPU de consumo: si. Modelos de 24 GB (RTX 3090/4090) permiten cargar Q8_0 con mmproj y contexto largo; GPUs de 16 GB admiten Q5_K_M o Q4_K_M con holgura; GPUs de 8 GB pueden ejecutar Q2_K o IQ3_XXS renunciando a precision y a contexto reducido.
- Opciones de despliegue: llama.cpp (`llama-server -hf Xylolabs/Ora-BF16-GGUF:Q4_K_M --mmproj-url ... -ngl 99 -c 8192 --jinja`), y cualquier runtime compatible con GGUF y proyectores mmproj (por ejemplo, Ollama si acepta imagenes y mmproj adicionales; no se detalla en la model card).
- Latencia y throughput: no disponibles. La model card no publica cifras de latencia; el uso robotes objetivo es de 30 Hz, pero se refiere al modelo base y depende del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Ora-BF16-GGUF | ~9B | no disponible | Apache 2.0 | GGUF | VLA con cuantizaciones Q2_K a Q8_0 y mmproj |
| Xylolabs/Ora-BF16-NVFP4 | ~9B | no disponible | Apache 2.0 | NVFP4 | Misma politica en formato FP4 para GPUs con soporte |
| Amazon-FAR/Ora-BF16 | ~9B | no disponible | Apache 2.0 | BF16 | Modelo base de referencia |
| Qwen3.5-9B | ~9B | no disponible | Licencia de Qwen (no detallada en la ficha) | safetensors | Backbone del que deriva Ora; carece de cabeza de accion y procesador de camara |

La comparativa con otros VLA (por ejemplo, modelos de robotics de 7-9B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en robots: se espera una utilidad muy limitada fuera de tareas de percepcion-accion; puede sufrir alucinaciones en texto generico, aunque el autor no detalla tasas.
- Las cuantizaciones bajas pierden precision: Q3_K_M, IQ3_XXS y Q2_K degradan apreciablemente el acuerdo top-1 (86,47 %, 83,17 %, 78,94 %) frente a BF16; solo Q2_K falla una respuesta adicional (5/7 frente a 6/7). Para despliegues reales se recomienda Q4_K_M o superior.
- La ventana de contexto no esta declarada en la model card; el ejemplo de llama-server limita a 8192 tokens, y amplitudes mayores no estan verificadas.
- La licencia Apache 2.0 cubre los pesos derivados y las modificaciones de Xylolabs segun esa licencia; es necesario revisar `LICENSE` y `NOTICE` por atribuciones a Amazon FAR. La ficha no establece restricciones adicionales, pero los usuarios deben cumplir con la licencia upstream de Qwen3.5-9B si aplica.
- No se dispone de informacion sobre sesgos del modelo; procede de Qwen3.5-9B y de pesos adicionales de robotics sin documentar.
- Los ficheros mmproj son opcionales pero necesarios para la entrada de imagen: elige Q8_0 (624,2 MB) o BF16 (921,7 MB). El repositorio pesa 60,5 GB, por lo que descargar el repo completo no es necesario; usa el fichero concreto de la cuantizacion elegida.
- El paper, codigo de entrenamiento y detalles de RL del modelo base estan pendientes de publicacion, lo que impide auditar el proceso de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ora-BF16-GGUF
- Modelo base: https://huggingface.co/Amazon-FAR/Ora-BF16
- Version NVFP4: https://huggingface.co/Xylolabs/Ora-BF16-NVFP4
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Amazon-FAR/Ora
- Sitio del proyecto: https://ora-omni.github.io
- Repositorio GitHub: https://github.com/amazon-far/Ora
- Coleccion de checkpoints: https://huggingface.co/collections/Amazon-FAR/ora-6b20afcb4bc1fc17457e350c
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Revision upstream concreta: https://huggingface.co/Amazon-FAR/Ora-BF16/tree/88b958391af7f29bcbbd166727d104d45391b713
- Backbone Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
