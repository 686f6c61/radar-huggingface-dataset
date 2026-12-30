# Xylolabs/Hy-MT3-7B-NVFP4

## Resumen

Hy-MT3-7B-NVFP4 es una cuantizacion post-entrenamiento en formato NVFP4 (4 bits) del modelo Tencent Hy-MT3-7B, publicada por Xylolabs el 8 de diciembre de 2026 y actualizada el 28 de diciembre de 2026. El objetivo es reducir el peso en disco y en memoria del modelo original de 7.000 millones de parametros para que pueda servirse en GPUs de gama consumer y en dispositivos unificados como el NVIDIA DGX Spark, manteniendo una fidelidad alta respecto a los pesos BF16 originales.

La cuantizacion se ha realizado con ModelOpt usando observacion de pesos y GPTQ en grupos de 16 pesos, y se sirve mediante vLLM con `--quantization modelopt_fp4`. El repositorio ocupa 5,0 GB y el autor reporta una divergencia KL media de 0,05975 frente a BF16 con un 92,08 % de acuerdo top-1 sobre ventanas de 512 tokens, lo que la convierte en una opcion practica para despliegues con 16 GB de memoria de GPU.

Es relevante ahora porque combina un formato de 4 bits de ultima generacion con una receta de cuantizacion reproducible y con datos de evaluacion publicados, algo poco habitual en cuantizaciones comunitarias. La licencia Apache 2.0, heredada del modelo base, permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hunyuan densa (tag `hunyuan_v1_dense`), transformer denso |
| Parametros totales | no disponible (el modelo base se denomina "7B"; el conteo no esta verificado) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en vLLM; maximo del modelo base no disponible) |
| Tipos de cuantizacion | NVFP4 (W4A16: pesos 4 bits, activaciones 16 bits), grupos de 16 pesos, receta ModelOpt OBS/GPTQ |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dos shards), libreria transformers, compatible con endpoints |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura transformer densa identificada en el repositorio como `hunyuan_v1_dense`, de aproximadamente 7.000 millones de parametros. Xylolabs no ha reentrenado ni ajustado el modelo: ha aplicado una cuantizacion post-entrenamiento con ModelOpt sobre una revision concreta de los pesos originales (commit `769b1a2c00af`). La cuantizacion usa observacion de pesos (OBS) junto con GPTQ en grupos de 16 pesos, y solo redondea los pesos, dejando las activaciones en 16 bits. La revision del 28 de diciembre de 2026 reemplazo ambos shards para quedarse solo con el redondeo de pesos, acercando el resultado a BF16.

Los detalles de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se han incluido en la informacion disponible. El autor recomienda esta variante por encima de su hermana W4A4 porque es mas fiel a BF16: la divergencia KL media es de 0,05975 frente a 0,16023 en W4A4, y la generacion es un 6 % mas rapida en DGX Spark, aunque la lectura de prompts largos es mas lenta (3.724 frente a 10.629 tokens por segundo). Con el backend `humming` la lectura de prompts sube a 5.489 tokens por segundo y la generacion baja a 41,6 tokens por segundo.

## Capacidades

- Generacion de texto conversacional en modo chat, con soporte de plantillas de conversacion.
- Generacion de codigo y tareas de razonamiento textual, heredadas del modelo base.
- Soporte de contexto largo: la configuracion de vLLM recomendada habilita hasta 32.768 tokens.
- Inferencia compatible con endpoints y con el pipeline `text-generation` de transformers.
- Capacidades de tool calling, agentes y razonamiento multi-paso: no disponibles en la informacion proporcionada (dependen del modelo base, no verificadas aqui).
- Capacidades de vision, audio y waypoints: no disponibles.
- Multilingue: no disponible (el tag de idiomas no esta informado).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con hasta 32.768 tokens de contexto, lo que permite incluir historial de cliente y documentacion de producto en el mismo prompt sin truncar.
- Generacion de codigo en produccion: al ser compatible con transformers y con vLLM, puede integrarse en pipelines de revision de codigo o autocompletado dentro de un contenedor con 16 GB de GPU, manteniendo coste por token bajo gracias a la generacion de 42,6 tokens por segundo en DGX Spark.
- Resumen de documentos largos: la ventana de 32K permite procesar informes, actas o articulos de hasta decenas de paginas en una sola pasada; el autor recomienda esta variante para prompts largos con respuestas cortas.
- Despliegue en aplicaciones de escritorio o edge: con 5,0 GB de pesos y unos 4,3 GB de cache KV para 32K, el modelo cabe en una GPU consumer de 16 GB o en un dispositivo unificado, facilitando asistentes locales sin dependencia de la nube.
- Prototipado e investigacion: la receta reproducible con ModelOpt y los datos de fidelidad frente a BF16 permiten medir el impacto de la cuantizacion en tareas propias antes de decidir entre NVFP4, W4A4 o BF16.
- Servicio de chat en vLLM: el comando de arranque con `--quantization modelopt_fp4 --max-model-len 32768 --gpu-memory-utilization 0.8` sirve como plantilla para levantar un endpoint multi-cliente con memoria acotada.
- Evaluacion de calidad de cuantizaciones: la tabla comparativa publicada (KL, top-1, perplejidad) sirve de referencia para validar otras cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento

Fidelidad frente a BF16 (evaluacion en PyTorch con las escalas que aplica vLLM):

| Cuantizacion | Tamano | KL WikiText-2 | KL chat | KL held-out | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 4,98 GB | 0,05641 | 0,03846 | 0,08439 | 0,05975 | 92,08 % |

Rendimiento en vLLM 0.34.0 sobre un NVIDIA DGX Spark:

| Variante | Tipo | Prompt (tok/s, 2.048 tokens) | Generacion (tok/s) | KL media | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|---:|---:|---:|
| NVFP4 (este archivo) | solo pesos | 3.724 | 42,6 | 0,05975 | 78,6 | 16,4 |
| NVFP4-W4A4 | pesos y activaciones | 10.629 | 40,2 | 0,16023 | 78,4 | 17,3 |
| BF16 | - | 4.297 | 15,2 | - | 81,1 | 16,1 |

Con `--linear-backend humming` en DGX Spark: 5.489 tokens por segundo de prompt y 41,6 tokens por segundo de generacion, con la perplejidad dentro del 0,4 %. No se han publicado resultados en benchmarks de tareas (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- VRAM estimada: 5,0 GB para los pesos, 4,3 GB de cache KV para un contexto de 32K y 2,6 GB adicionales de vLLM, por lo que el autor recomienda planificar una GPU de 16 GB.
- GPU recomendadas: NVIDIA DGX Spark (probado con vLLM 0.34.0); cualquier GPU con al menos 16 GB de VRAM y soporte de FP4 o de peso ejecutado desde memoria.
- Cabe en GPU consumer de gama alta con 16 GB o mas (segun los requisitos publicados, una GPU con 16 GB es suficiente).
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (unico backend documentado); llama.cpp, Ollama y TGI no estan documentados para este formato NVFP4.
- Latencia y throughput medidos en DGX Spark: 42,6 tokens por segundo de generacion y 3.724 tokens por segundo de lectura de prompt (5.489 con `humming`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Fidelidad / rendimiento | Licencia |
|---|---|---|---|---|---|
| Hy-MT3-7B-NVFP4 | ~7B (no verificado) | 32.768 (config vLLM) | NVFP4 W4A16, 4,98 GB | KL 0,05975; 42,6 tok/s gen; 3.724 tok/s prompt | Apache 2.0 |
| Hy-MT3-7B-NVFP4-W4A4 | ~7B (no verificado) | 32.768 (config vLLM) | NVFP4 W4A4 | KL 0,16023; 40,2 tok/s gen; 10.629 tok/s prompt | Apache 2.0 |
| tencent/Hy-MT3-7B (BF16) | ~7B (no verificado) | no disponible | BF16 | 15,2 tok/s gen; 4.297 tok/s prompt | Apache 2.0 |

Otras alternativas publicadas de cuantizacion del mismo modelo base: no disponibles.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de precision: la KL media de 0,05975 y el 92,08 % de acuerdo top-1 implican que alrededor del 8 % de los tokens predichos difieren del modelo BF16.
- El comportamiento con el backend `humming` cambia el throughput (mas lectura de prompt, menos generacion) y puede alterar ligeramente la perplejidad (hasta 0,4 %).
- Los archivos se reemplazaron el 28 de diciembre de 2026; las descargas anteriores pueden contener pesos con una receta de cuantizacion distinta.
- Requiere vLLM (documentado con la version 0.34.0) y el parametro `--quantization modelopt_fp4`; otros servidores no estan documentados.
- El conteo de parametros no esta verificado y no debe usarse el tag "7B" para inferir tamano de pesos o VRAM.
- Sesgos, riesgo de alucinacion, idiomas soportados y detalles de entrenamiento del modelo base: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar `NOTICE` y la model card del modelo base por avisos adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-7B-NVFP4
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Revision de pesos base cuantizada: https://huggingface.co/tencent/Hy-MT3-7B/tree/769b1a2c00af445807aa1b623a43f21549b9feae
- Model card del modelo base: https://huggingface.co/tencent/Hy-MT3-7B/blob/769b1a2c00af445807aa1b623a43f21549b9feae/README.md
- Variante W4A4: https://huggingface.co/Xylolabs/Hy-MT3-7B-NVFP4-W4A4
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/hy-mt3-7b-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y accuracy-by-size.csv: enlazados dentro de la model card, sin URL directa disponible.
