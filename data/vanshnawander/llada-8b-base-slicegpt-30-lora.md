# vanshnawander/LLaDA-8B-Base-SliceGPT-30-LoRA

## Resumen

LLaDA-8B-Base-SliceGPT-30-LoRA es un checkpoint derivado de un modelo de difusion para texto (LLaDA) de 8.000 millones de parametros, podado mediante SliceGPT en un 30 % y adaptado con LoRA sobre los splits de entrenamiento de WikiText-2 y C4. Lo publica el usuario vanshnawander y su proposito es doble: evaluar la degradacion que introduce la poda estructurada en un modelo de difusion de enmascaramiento y ofrecer un punto de partida compacto para experimentos de fine-tuning eficiente en estos modelos. Es relevante ahora porque la poda estructurada sobre modelos de difusion para lenguaje es un terreno poco explorado: la mayor parte de la literatura de SliceGPT se centra en transformers autorregresivos, y aqui se aplica a un paradigma de decodificacion no autoregresiva con un coste de inferencia distinto.

El adaptador LoRA final esta fusionado dentro de la arquitectura SliceGPT guardada, de modo que el repositorio se descarga como checkpoint ya podado e integrado, no como adaptador independiente. El repo pesa 12,8 GB en safetensors en BF16. No es un modelo comercial: es un artefacto experimental con un historial de evaluacion publicado, con benchmarks completos registrados y trazabilidad de pesos por hash. La model card advierte de que las puntuaciones se publican por separado y de que un benchmark ausente esta pendiente, no es cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para texto (LLaDA) con poda estructurada SliceGPT al 30 % y adaptador LoRA fusionado |
| Parametros totales | ~8.000 millones en el modelo base (LLaDA-8B), reducidos tras el 30 % de poda; el numero exacto no disponible |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos almacenados en BF16) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (con codigo personalizado y load_checkpoint.py incluido) |

## Arquitectura y entrenamiento

LLaDA es un modelo de difusion para lenguaje de enmascaramiento (masked diffusion): en lugar de generar tokens de forma autorregresiva, parte de una secuencia enmascarada y aplica un proceso de denoising en pasos, desenmascarando tokens progresivamente. Sobre este modelo base se aplica SliceGPT, un metodo de poda estructurada que reduce dimensiones de las matrices de proyeccion mediante rotaciones ortogonales estimadas a partir de las activaciones, lo que permite eliminar un 30 % de los canales dentro de cada capa sin necesidad de reentrenamiento completo. El adaptador LoRA se entrena sobre los splits de entrenamiento, primero con WikiText-2 y despues con C4, y los adaptadores intermedios y finales se conservan bajo el directorio `adapters/`. La configuracion y las revisiones del codigo fuente se documentan en `finetune_manifest.json`.

No se informa en la documentacion disponible del numero total de tokens de preentrenamiento de LLaDA ni de la composicion del dataset original, ni de si hubo etapas de RLHF o DPO. Si se detalla que se realizo una verificacion de recarga y forward pass con resultado satisfactorio, y que el checklist se carga con `snapshot_download` y el `load_checkpoint.py` incluido, o mediante el runner portable de evaluacion de difusion estructurada. La evaluacion registrada fija BF16, semilla 42, MC=128, batch size 32 y modo zero-shot salvo en GSM8K y tinyGSM8k, donde se usa 5-shot integrado. En HumanEval y tinyGSM8k se generan 512 tokens con 512 pasos de denoising, correspondientes en LLaDA a un unico bloque de 512 tokens.

## Capacidades

- Generacion de texto mediante difusion de enmascaramiento, con decodificacion en 512 pasos de denoising sobre bloques de 512 tokens.
- Razonamiento basico y respuesta a preguntas de sentido comun: ARC, BoolQ, OpenBookQA, PIQA y WinoGrande evaluados en zero-shot.
- Seleccion de continuaciones y modelado de lenguaje: se reportan perplejidades en C4 y WikiText-2.
- Aritmetica elemental en formato GSM8K (evaluado en tinyGSM8k, 5-shot) con exact match del 22,04 % estricto y 25,92 % flexible.
- Generacion de codigo: evaluada en HumanEval, con pass@1 igual a 0.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso encadenado: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales: el bloque adaptador LoRA fusionado actua como ajuste ligero experimental; no se documentan modos de pensamiento, vision ni audio.

## Casos de uso

- Investigacion sobre poda estructurada en modelos de difusion: el checkpoint permite reproducir el efecto del 30 % de SliceGPT sobre LLaDA comparando perplejidades en WikiText-2 y C4 frente al modelo sin podar, con configuracion de evaluacion fijada y trazabilidad por hash de pesos.
- Evaluacion de la degradacion en tareas de razonamiento: comparar ARC-Challenge, arc_easy, PIQA y WinoGrande zero-shot para cuantificar cuanto pierde el modelo tras la poda, dado que los resultados completos se publican en JSON por benchmark.
- Pruebas de robustez del proceso de denoising: ejecutar HumanEval y tinyGSM8k con 512 pasos de denoising para estudiar el efecto del numero de pasos sobre la calidad de generacion en modelos de difusion para texto.
- Punto de partida para LoRA sobre modelos podados: el directorio `adapters/` y `finetune_manifest.json` sirven como plantilla para repetir el flujo WikiText-2 a C4 con otros datasets o tasas de poda.
- Testbed de infraestructura de inferencia para difusion de texto: integrar el checkpoint en el runner portable de evaluacion de difusion estructurada y validar el pipeline BF16 con MC=128 y batch 32 antes de escalar a modelos mayores.
- Estudio de la perplejidad como metrica tras poda: usar las cifras de referencia 10,93 en WikiText-2 y 22,08 en C4 para calibrar si el modelo es utilizable en tareas de modelado de lenguaje antes de desplegarlo en un producto.
- Investigacion de codigo generado con modelos no autorregresivos: el pass@1 de 0 en HumanEval indica un fallo sistematico de generacion de codigo correcto, util como caso de estudio de por que la decodificacion por denoising afecta a tareas con restricciones sintacticas estrictas.

## Benchmarks y rendimiento

Resultados completados, BF16, semilla 42, MC=128, batch 32, pesos `983288f6b66f`.

| Benchmark | Metrica | Valor |
|---|---|---:|
| ppl:c4 | perplexity | 22,076453 |
| ppl:wikitext2 | perplexity | 10,926310 |
| arc_challenge | acc | 0,388225 |
| arc_challenge | acc_norm | 0,452218 |
| arc_easy | acc | 0,706229 |
| arc_easy | acc_norm | 0,665825 |
| boolq | acc | 0,638532 |
| humaneval | pass@1, create_test | 0,000000 |
| openbookqa | acc | 0,268000 |
| openbookqa | acc_norm | 0,366000 |
| piqa | acc | 0,716540 |
| piqa | acc_norm | 0,720348 |
| tinyGSM8k | exact_match, strict-match | 0,220426 |
| tinyGSM8k | exact_match, flexible-extract | 0,259196 |
| winogrande | acc | 0,650355 |

La card no incluye comparativas con otros modelos; un benchmark ausente indica pendiente, no cero. Los pesos evaluados estan fijados por el hash `983288f6b66f`, y cada JSON registra la configuracion completa de evaluacion y la procedencia del checkpoint.

## Requisitos de hardware

- VRAM estimada: el repo safetensors ocupa 12,8 GB en BF16, por lo que una carga completa necesita en torno a 16 GB de VRAM mas margen para el estado de las claves KV y activaciones; tras la poda del 30 %, el modelo reduce sus matrices, aunque el espacio exacto liberado no se detalla.
- GPU recomendadas: A100 40 GB o H100 para batche grande (batch 32, MC=128) y ejecucion reproducible de los benchmarks; en una RTX 4090 (24 GB) cabe con margen corto en BF16 y mas comodo en cuantizacion de 8 o 4 bits.
- Consumer GPU: si, en tarjetas de 16 GB o mas con cuantizacion BGUF/GPTQ o en BF16 sobre 24 GB; no disponible el detalle de cuantizaciones oficiales.
- Otras opciones de despliegue: vLLM y llama.cpp no estan documentados para este paradigma; la carga oficial se hace con `snapshot_download` y `load_checkpoint.py` o con el runner portable de evaluacion de difusion estructurada.
- Latencia y throughput: no disponibles; el coste relevante en difusion de enmascaramiento es el numero de pasos de denoising (512 en las evaluaciones publicadas), no un simple decode autorregresivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLaDA-8B-Base-SliceGPT-30-LoRA | ~8B en base, podado al 30 % | No disponible | ppl wikitext2 10,93; arc_easy acc 0,706; humaneval pass@1 0 | No disponible | Hugging Face, 37 descargas |
| LLaDA-8B-Base | 8B | No disponible | No disponible en la informacion dada | No disponible | Hugging Face (modelo base) |
| LLaDA-8B-Base-SliceGPT-30 (base del adaptador) | 8B podado al 30 % | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas de difusion para texto de 8B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con modelos de difusion equivalentes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no hay informacion sobre permisos de uso comercial, atribucion ni redistribucion; no debe usarse en produccion sin aclarar la licencia.
- Pass@1 de 0 en HumanEval: el modelo no genera codigo funcional en la configuracion evaluada de 512 tokens y 512 pasos de denoising.
- Rendimiento modesto en razonamiento: ARC-Challenge acc_norm 0,452 y OpenBookQA acc_norm 0,366, consistentes con un modelo de base podada y no instruida.
- Aritmetica limitada: tinyGSM8k strict-match 0,220, menos de una cuarta parte de los problemas resueltos.
- Poda configurada al 30 %: SliceGPT reduce la capacidad sin un post-entrenamiento completo; los benchmarks muestran el rendimiento residual, no una recuperacion de la calidad del modelo original.
- Requiere codigo personalizado (`custom_code`) y `load_checkpoint.py`; no es compatible de forma directa con stacks de inferencia estandar que esperen transformers autorregresivos.
- Proveedor y sesgo: la evaluacion no incluye analisis de sesgos ni de idiomas, y no se documentan capacidades multilingues; con un numero bajo de descargas (37) y sin licencia, la trazabilidad de mantenimiento a largo plazo es baja.
- No es un modelo para agentes ni para tool calling: no hay documentacion en ese sentido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanshnawander/LLaDA-8B-Base-SliceGPT-30-LoRA
- Modelo base: https://huggingface.co/vanshnawander/LLaDA-8B-Base-SliceGPT-30
- Archivos de evaluacion: https://huggingface.co/vanshnawander/LLaDA-8B-Base-SliceGPT-30-LoRA/tree/main/eval/983288f6b66fd150379f228a756bd6df149d7f01/fcd7a3a2c0cc
- JSON de ppl:c4: https://huggingface.co/vanshnawander/LLaDA-8B-Base-SliceGPT-30-LoRA/blob/main/eval/983288f6b66fd150379f228a756bd6df149d7f01/fcd7a3a2c0cc/ppl_c4.json
- JSON de ppl:wikitext2: https://huggingface.co/vanshnawander/LLaDA-8B-Base-SliceGPT-30-LoRA/blob/main/eval/983288f6b66fd150379f228a756bd6df149d7f01/fcd7a3a2c0cc/ppl_wikitext2.json
- JSON de arc_challenge: https://huggingface.co/vanshnawander/LLaDA-8B-Base-SliceGPT-30-LoRA/blob/main/eval/983288f6b66fd150379f228a756bd6df149d7f01/fcd7a3a2c0cc/task_arc_challenge.json
- JSON de humaneval: https://huggingface.co/vanshnawander/LLaDA-8B-Base-SliceGPT-30-LoRA/blob/main/eval/983288f6b66fd150379f228a756bd6df149d7f01/fcd7a3a2c0cc/task_humaneval.json
- JSON de tinyGSM8k: https://huggingface.co/vanshnawander/LLaDA-8B-Base-SliceGPT-30-LoRA/blob/main/eval/983288f6b66fd150379f228a756bd6df149d7f01/fcd7a3a2c0cc/task_tinyGSM8k.json
