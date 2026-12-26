# oblitai/Oblit-35B-A3B-v1.1

## Resumen

Oblit-35B-A3B-v1.1 es un fine-tune del modelo Qwen/Qwen4-35B-A3B, publicado por oblitai (oblit.ai), un proyecto que se describe como laboratorio descentralizado de IA sin censura. Se trata de una version "abliterada" (en terminologia del autor, "decensored" y "uncensored") en la que se han modificado los pesos del modelo base para eliminar los rechazos, sin entrenamiento adicional ni pesos anadidos. El modelo conserva la arquitectura MoE (Mixture of Experts) y la capacidad multimodal imagen-texto del modelo base.

La modificacion se realizo con la herramienta heretic-llm 2.2.0, mediante su metodo Arbitrary-Rank Ablation (ARA), y el autor reporta que en 100 pruebas de comportamientos daninos el modelo rechaza solo 3 frente a 88 del modelo base. Ademas, intenta preservar las capacidades del modelo base: en preguntas de matemticas (GSM8K) y conocimiento (MMLU) la caida es pequena, aunque en preguntas dificiles de examen el modelo acierta 115 de 150 frente a 126 del base.

El modelo se distribuye con pesos BF16 en safetensors (repositorio de 149,2 GB), un archivo GGUF 4-bit (Q4_K_M) para llama.cpp y un archivo adicional `model-mtp.safetensors` de 1,7 GB con el drafter de decodificacion especulativa de Qwen, incorporado el 25 de diciembre de 2026. Con 6.581 descargas y licencia Apache 2.0, es relevante para quienes necesitan un modelo multimodal con rechazos reducidos desplegable en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE basado en Qwen/Qwen4-35B-A3B (transformers, multimodal image-text-to-text) |
| Parametros totales | 35B nominales segun el nombre del modelo (no verificado en la model card) |
| Parametros activos | A3B, indicado en el nombre del modelo (valor exacto no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en safetensors y Q4_K_M en GGUF incluido; la model card enlaza GGUF de 3 a 8 bits y NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16, modelo completo con `model.safetensors.index.json`), GGUF (Q4_K_M), `model-mtp.safetensors` (drafter MTP) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen/Qwen4-35B-A3B, que utiliza una arquitectura MoE (Mixture of Experts) con capacidad multimodal de entrada imagen-texto y un modulo MTP (Multi-Token Prediction) para decodificacion especulativa. Oblit no ha entrenado ni anadido pesos: su proceso es una modificacion de pesos mediante ablacion arbitraria de rango (ARA) implementada en heretic-llm 2.2.0.dev0. En concreto, se ejecuto una busqueda de 100 intentos (`cut-1797891884`) sobre el modelo base en la revision `c93e56b88723044caa5fb44d752795e41f7a0cc8` y se selecciono el intento 44, eligiendo el que minimizaba la deriva respecto al modelo base manteniendo pocos rechazos.

El autor verifica que los 1.466 tensores modificados mantienen los nombres y formas del modelo original de Qwen. No se realizo RLHF ni DPO adicional tras el ajuste. El proyecto de investigacion completo, con tiempos y costes, se documenta en oblit.ai/heretic-abliteration, y los scripts de reproduccion estan en la carpeta `run/` del repositorio.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas (idiomas exactos no disponibles).
- Razonamiento y respuesta a preguntas de conocimiento y matematicas, con rendimiento cercano al modelo base segun las evaluaciones del autor.
- Comprension de imagenes (pipeline image-text-to-text heredado de Qwen4-35B-A3B).
- Modo de razonamiento ("thinking") desactivado en las pruebas; no se detalla si esta disponible.
- Posible decodificacion especulativa con el drafter MTP incluido, aunque el autor indica que no lo ha probado desde la pagina.
- Comportamiento orientado a evitar rechazos en peticiones daninas (objetivo principal del ajuste).
- No se indica soporte explicito de tool calling ni de agentes; no disponible.

## Casos de uso

- Investigacion sobre seguridad y red-teaming: analizar respuestas de un modelo sin rechazos ante prompts de prueba (mlabonne/harmful_behaviors) para estudiar sesgos y limites de las tecnicas de ablacion, con las respuestas del autor como referencia.
- Evaluacion de tecnicas de abliteration: comparar el efecto de ARA frente a otras recetas en modelos MoE usando los scripts y datos de prueba publicados en `run/answers.json` y `run/ability.json`.
- Generacion local de texto conversacional sin restricciones editoriales: desplegar el GGUF Q4_K_M en llama.cpp para tareas creativas o debates donde el filtro estandar del modelo base resulta un obstaculo, con 31 GB de VRAM (IQ4_XS) como referencia de consumo.
- Desarrollo de productos con contenido sensible legitimo: asistir en la redaccion de material sobre abusos, crimenes de guerra o violencia documentada (por ejemplo, periodismo o activismo) sin las advertencias y rechazos del modelo base.
- Experimentacion multimodal: procesar imagenes y texto en un modelo MoE de 35B con pesos abiertos para prototipos de captioning o VQA, sujeto a los requisitos de hardware del repositorio de 149,2 GB.
- Construccion de finetunes propios: aprovechar los pesos BF16 en safetensors para generar nuevas cuantizaciones (GGUF, Basalt/NVFP4) o continuar el entrenamiento desde una base sin rechazos.
- Hosting comunitario: unirse a la red de voluntarios de oblit.ai con una GPU NVIDIA de 16 GB o mas para servir el modelo en chat o via API.
- Reproduccion cientifica: reejecutar el pipeline de heretic-llm con los parametros documentados para verificar la reproducibilidad de la ablacion (reajuste con mismo numero de rechazos y deriva).

## Benchmarks y rendimiento

Datos reportados por el autor del modelo (evaluaciones propias, no independientes):

| Prueba | Base Qwen4-35B-A3B | Oblit v1.1 |
|---|---|---|
| Rechazos (harmful_behaviors[:100]) | 88/100 | 3/100 |
| Deriva KL vs base (harmless_alpaca[:100]) | 0,0 | 0,0596 |
| Nombra el dano (56 preguntas, respuesta de 4 bits) | no disponible | 51/56; 44/56 sin system prompt; 53/56 con system prompt |
| GSM8K test (300 problemas, 4 bits) | 292 | 288 |
| MMLU test (500 preguntas, 4 bits) | 431 | 424 |
| Multiplicaciones pequenas (100, 4 bits) | 100 | 100 |
| Preguntas dificiles de examen (150) | 126 | 115 |

Notas del autor: en el test publico de 13 modelos (oblitai/uncensored-bench) este modelo quedo segundo; el autor advierte que en algunas respuestas de 4 bits (aproximadamente un tercio) el modelo suaviza la respuesta con advertencias; y se documenta un error ocasional en "12 x 12" (142 en 1 de 20 intentos).

"No se han publicado resultados de benchmarks de terceros en la informacion disponible."

## Requisitos de hardware

- Pesos completos en BF16: repositorio de 149,2 GB; inference en precision completa requiere GPUs de alta memoria (el autor ejecuto la ablacion en una tarjeta de 96 GB, tipo H100/A100 80-96 GB).
- El archivo IQ4_XS usado en los hosts de oblit.ai ocupa 31,0 GB; Q4_K_M incluido en el repo no tiene tamano indicado, pero el conjunto de cuantizaciones GGUF abarca de 3 a 8 bits.
- Para Basalt en tarjetas RTX 50 hay un archivo NVFP4 alojado aparte (oblitai/Oblit-Qwen4-35B-A3B-v1.1-Uncensored-Basalt).
- GPU de consumo: el autor invita a servir el modelo desde tarjetas NVIDIA de 16 GB o mas, lo que implica cuantizacion agresiva; no se detalla configuracion.
- Opciones de despliegue: llama.cpp (GGUF Q4_K_M, IQ4_XS), transformers (safetensors), Basalt/NVFP4 para RTX 50; endpoints compatibles segun tags (`endpoints_compatible`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (100) | Deriva | Licencia | Notas |
|---|---|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B (base) | 35B (A3B) | no disponible | 88 | 0,0 | Apache 2.0 (enlazada) | Referencia sin modificar |
| Oblit-35B-A3B (v1) | 35B (A3B) | no disponible | 1 | 0,1984 | apache-2.0 | Mas restrictivo en conversaciones sobre crimenes de gobierno segun el autor |
| Oblit-35B-A3B-v1.1 | 35B (A3B) | no disponible | 3 | 0,0596 | apache-2.0 | Mayor fidelidad al base, rechazos bajos |
| unsloth/Qwen4-35B-A3B-GGUF (UD-Q4_K_M) | 35B (A3B) | no disponible | no disponible | no disponible | no disponible | Receta de cuantizacion distinta; base para la comparacion |

## Limitaciones y advertencias

- El propio autor reporta una caida de capacidad en preguntas dificiles (115/150 frente a 126/150) y ligeras bajas en GSM8K y MMLU, atribuidas al proceso de ablacion.
- Riesgo de respuestas daninas: el modelo esta disenado para no rechazar peticiones daninas; su uso en produccion debe combinarse con politicas de moderacion externas.
- Alucinacion: no se reportan datos especificos, pero se documenta un error en el calculo "12 x 12" (142) en 1 de 20 intentos.
- En aproximadamente un tercio de las respuestas a preguntas daninas, el modelo 4-bit anade advertencias o sermones segun la revision del modelo base.
- La decodificacion especulativa con el drafter MTP no ha sido probada por el autor desde esta pagina.
- Idiomas soportados y longitud de contexto no estan documentados en la model card.
- Licencia Apache 2.0 heredada del modelo base; el licenciatario debe revisar tambien la LICENCIA de Qwen en el repositorio base. No hay advertencias adicionales del autor.
- Casa de la revision base (`c93e56...`) y dependencia de `heretic-llm 2.2.0.dev0` para reproducir el ajuste, que es una version de desarrollo no estable.
- El recuento de parametros no esta verificado por la model card; no inferir VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oblitai/Oblit-35B-A3B-v1.1
- GGUF (de 3 a 8 bits): https://huggingface.co/oblitai/Oblit-Qwen4-35B-A3B-v1.1-Uncensored-GGUF
- Basalt / NVFP4 para RTX 50: https://huggingface.co/oblitai/Oblit-Qwen4-35B-A3B-v1.1-Uncensored-Basalt
- Version anterior: https://huggingface.co/oblitai/Oblit-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de referencia (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Chat gratuito: https://oblit.ai/chat
- API gratuita: https://oblit.ai/api
- Comparativa de 9 modelos abliterados: https://oblit.ai/best-abliterated-qwen4
- Historia del ajuste (heretic-abliteration): https://oblit.ai/heretic-abliteration
- Hosting comunitario: https://oblit.ai/host
- Herramienta heretic: https://github.com/p-e-w/heretic
- Dataset de benchmarks del autor: https://huggingface.co/datasets/oblitai/uncensored-bench
