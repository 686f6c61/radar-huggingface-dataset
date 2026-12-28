# Xylolabs/Hy-MT3-7B-NVFP4-W4A4

## Resumen

Hy-MT3-7B-NVFP4-W4A4 es una version cuantizada del modelo tencent/Hy-MT3-7B publicada por Xylolabs. Se trata de una cuantizacion NVFP4 con pesos y activaciones a 4 bits (W4A4), construida con ModelOpt y OBS/GPTQ sobre grupos de 16 pesos, destinada a inferencia de generacion de texto en transformers y vLLM. El modelo base es denso, de arquitectura `hunyuan_v1_dense` y 7.000 millones de parametros.

El problema que resuelve es el coste de memoria y la velocidad de prompt en GPUs Blackwell: los pesos ocupan 5,0 GB y permiten servir el modelo en una GPU de 16 GB con contexto de 32K. Segun la model card, esta variante lee prompts unas 2,9 veces mas rapido que su variante NVFP4 solo de pesos en una NVIDIA DGX Spark, a cambio de generar un 6 % mas despacio y de perder algo de fidelidad frente a BF16 (KL medio de 0,16023 frente a 0,05975).

Su relevancia actual es que ofrece una opcion de despliegue de bajo coste de un modelo de 7B con licencia Apache 2.0, aunque con la restriccion de que su ventaja solo se materializa en GPUs Blackwell con soporte de activaciones FP4 en vLLM. El modelo esta recien publicado (28 de diciembre de 2026) y no tiene descargas ni valoraciones registradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (`hunyuan_v1_dense` segun la libreria de transformers) |
| Parametros totales | 7B (segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (configuracion de ejemplo en vLLM; la model card no declara el maximo del modelo base) |
| Tipos de cuantizacion | NVFP4 W4A4: pesos y activaciones a 4 bits, grupos de 16 pesos, OBS/GPTQ, formato ModelOpt `modelopt_fp4` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5,0 GB de repo), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint tencent/Hy-MT3-7B (revision `769b1a2c00af`), un modelo denso de 7B de la familia Hunyuan con arquitectura `hunyuan_v1_dense`. No hay informacion en la model card sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO). Los parametros de cuantizacion se aplican con OBS/GPTQ en grupos de 16 pesos y con redondeo de activaciones a 4 bits, lo que produce un artefacto de 4,98 GB en formato NVFP4.

La innovacion tecnica de esta publicacion es la cuantizacion de activaciones ademas de pesos (W4A4) para GPUs Blackwell. El autor reporta mediciones de fidelidad frente a BF16 aplicando las mismas escalas de pesos que usa vLLM: KL medio de 0,16023 y acuerdo top-1 del 87,14 % sobre 80 ventanas de WikiText-2, 39 ventanas de chat y 40 ventanas held-out de 512 tokens. Las perplejidades servidas en vLLM son 78,4 (WikiText-2) y 17,3 (held-out), frente a 81,1 y 16,1 en BF16.

## Capacidades

- Generacion de texto conversacional en formato de chat (`pipeline_tag: text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo y matematicas: no hay documentacion especifica en la model card y depende del modelo base; no disponible con detalle.
- Soporte multilingue: no disponible.
- Tool calling / function calling: no disponible.
- Ejecucion como agentes multietapa: no disponible.
- Capacidad especial: cuantizacion W4A4 para acelerar la lectura de prompts largos en GPUs Blackwell; el autor indica que esta orientado a prompts largos con respuestas cortas.
- Modo de razonamiento explicito (`thinking`): no disponible.

## Casos de uso

- **Inferencia en GPU de consumo con presupuesto de 16 GB**: los pesos ocupan 5,0 GB y la cache KV para 32K ocupa 4,3 GB; con 3,4 GB de overhead de vLLM cabe en una GPU de 16 GB, lo que permite ejecutar un 7B con contexto largo en hardware modesto.
- **Procesado de prompts largos con respuestas cortas**: en Blackwell, esta variante lee prompts a 10.629 tokens/s frente a 4.297 tokens/s de NVFP4 solo de pesos, por lo que es adecuada para tareas como resumen, extraccion de campos o clasificacion sobre documentos extensos.
- **Servicio de chat conversacional en self-hosting**: el modelo esta etiquetado como conversacional y es compatible con el endpoint de vLLM (`vllm serve ... --quantization modelopt_fp4`), lo que permite exponerlo detras de una API compatible con OpenAI para atencion al cliente o asistentes internos.
- **Evaluacion de cuantizaciones para produccion**: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv` con KL y perplejidad por tamano, utiles para equipos que comparan el compromiso precision/memoria antes de fijar un formato de despliegue.
- **Prototipado en DGX Spark u otra plataforma Blackwell**: la configuracion de arranque documentada esta probada en una NVIDIA DGX Spark con vLLM 0.34.0, por lo que sirve como punto de partida de entornos de desarrollo con esta plataforma.
- **Pipelines de generacion de texto con licencia permisiva**: la licencia Apache 2.0, heredada del modelo base, permite uso comercial y modificaciones, siempre que se conserven los avisos del `NOTICE` y la licencia.
- **Base para destilacion, evaluacion o fine-tuning ligero**: al ser un checkpoint cuantizado de un modelo Apache 2.0, puede usarse como referencia de rendimiento cuantizado frente a BF16 en estudios de degradacion por cuantizacion.

## Benchmarks y rendimiento

Fidelidad frente a BF16 en PyTorch con las escalas de pesos que aplica vLLM:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A4) | 4,98 GB | 0,16255 | 0,10259 | 0,21555 | 0,16023 | 87,14 % |

Rendimiento servido en vLLM 0.34.0 en una NVIDIA DGX Spark (prompt de 2.048 tokens; valores en tokens/s para una peticion):

| Servido en vLLM | Redondeo | Prompt (tok/s) | Generacion (tok/s) | KL medio | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|---:|---:|---:|
| NVFP4 | solo pesos | 3.724 | 42,6 | 0,05975 | 78,6 | 16,4 |
| NVFP4-W4A4 (este archivo) | pesos y activaciones | 10.629 | 40,2 | 0,16023 | 78,4 | 17,3 |
| BF16 | no aplica | 4.297 | 15,2 | no disponible | 81,1 | 16,1 |

No hay resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: 5,0 GB de pesos, 4,3 GB de cache KV para un contexto de 32K y 3,4 GB de overhead medido de vLLM; el autor recomienda planificar una GPU de 16 GB.
- **GPU recomendadas**: GPUs NVIDIA Blackwell (por ejemplo, DGX Spark, donde se validó la configuracion). En GPUs anteriores vLLM solo redondea los pesos, por lo que esta variante no ofrece ventaja frente a NVFP4 solo de pesos.
- **GPU de consumo**: cabe en GPUs de 16 GB o superior; no se especifican modelos concretos.
- **Opciones de despliegue**: vLLM con `--quantization modelopt_fp4`; el repositorio es compatible con transformers (`library_name: transformers`, `endpoints_compatible`). No se documenta soporte de llama.cpp, Ollama ni TGI para este formato.
- **Latencia y throughput medidos**: en DGX Spark, 10.629 tok/s de prompt y 40,2 tok/s de generacion (una peticion, prompt de 2.048 tokens); frente a NVFP4 solo de pesos, 2,9 veces mas rapido en prompt y un 6 % mas lento en generacion.
- **Comando de referencia**: `vllm serve Xylolabs/Hy-MT3-7B-NVFP4-W4A4 --quantization modelopt_fp4 --max-model-len 32768 --gpu-memory-utilization 0.8`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | KL medio | Licencia |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-7B-NVFP4-W4A4 | 7B (sin verificar) | 32K en la configuracion de ejemplo | NVFP4 W4A4, 4,98 GB | 0,16023 | Apache 2.0 |
| Xylolabs/Hy-MT3-7B-NVFP4 | 7B (sin verificar) | No disponible en esta ficha | NVFP4 solo pesos | 0,05975 | Apache 2.0 |
| tencent/Hy-MT3-7B (BF16) | 7B (sin verificar) | No disponible en esta ficha | BF16 | referencia | Apache 2.0 |

La comparativa se limita a las tres variantes del mismo modelo base documentadas en la model card; no hay datos de modelos de otros autores en la informacion disponible.

## Limitaciones y advertencias

- **Perdida de precision**: el KL medio frente a BF16 es 0,16023 y el acuerdo top-1 del 87,14 %, el triple de divergencia que la variante NVFP4 solo de pesos (0,05975); el autor recomienda NVFP4 para todo excepto prompts largos con respuestas cortas.
- **Dependencia de hardware**: la ventaja de velocidad solo aparece en GPUs Blackwell; en GPUs anteriores vLLM solo redondea los pesos y esta variante no aporta beneficio.
- **Generacion mas lenta**: 40,2 tok/s frente a 42,6 tok/s de NVFP4 en DGX Spark.
- **Estado del repositorio**: el recuento de parametros no esta verificado, el modelo tiene 0 descargas y 0 valoraciones, y la model card no documenta idiomas, tool calling ni capacidades detalladas del modelo base.
- **Riesgo de alucinacion y sesgos**: no hay informacion especifica en la model card; son riesgos heredados del modelo base no evaluados en esta publicacion.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero exige conservar la licencia y el archivo `NOTICE` con los cambios realizados respecto al modelo original.
- **Seleccion del archivo**: el autor sugiere un unico archivo NVFP4 como opcion recomendada por defecto; este W4A4 es un caso de uso especializado.
- **Entorno validado**: las pruebas se hicieron con vLLM 0.34.0; versiones distintas pueden aplicar otras escalas o no soportar `modelopt_fp4`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-7B-NVFP4-W4A4
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Revision del modelo base usada: https://huggingface.co/tencent/Hy-MT3-7B/tree/769b1a2c00af445807aa1b623a43f21549b9feae
- Model card del modelo base: https://huggingface.co/tencent/Hy-MT3-7B/blob/769b1a2c00af445807aa1b623a43f21549b9feae/README.md
- Variante NVFP4 solo de pesos: https://huggingface.co/Xylolabs/Hy-MT3-7B-NVFP4
- Repositorio del proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq
- vLLM: https://github.com/vllm-project/vllm
- Benchmarks detallados: https://huggingface.co/Xylolabs/Hy-MT3-7B-NVFP4-W4A4/blob/main/BENCHMARKS.md
- Datos de precision por tamano: https://huggingface.co/Xylolabs/Hy-MT3-7B-NVFP4-W4A4/blob/main/accuracy-by-size.csv
