# Xylolabs/Qwen3-4B-Base-MLX-8bit

## Resumen

Xylolabs/Qwen3-4B-Base-MLX-8bit es una cuantizacion en 8 bits del modelo base Qwen/Qwen3-4B-Base, publicada por Xylolabs y empaquetada en el formato MLX para su ejecucion en Apple silicon mediante la libreria `mlx-lm`. El modelo original pertenece a la familia Qwen3 de Alibaba y tiene 4.000 millones de parametros en arquitectura transformer densa; esta version conserva la licencia Apache-2.0 y reduce el peso en disco a 4,3 GB.

Su relevancia practica es que permite ejecutar un modelo de 4B con contexto declarado de 32K en portatiles y equipos Mac con memoria unificada, sin GPU dedicada, a cambio de una perdida de fidelidad muy pequena frente a la referencia en BF16: la model card reporta una divergencia KL de 0,00164 en WikiText-2 y un 97,18 % de coincidencia top-1, frente al 0,02456 de KL y 91,70 % de la variante de 4 bits.

El modelo es un base model, no un modelo instruido: genera continuaciones de texto y no incorpora por si mismo un formato de chat ni alineamiento por instrucciones. Es adecuado como base para fine-tuning o para tareas de completado y evaluacion, y requiere plantillas o ajuste adicional para uso conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3-4B-Base) |
| Parametros totales | 4B (segun el nombre del modelo base; recuento no verificado en esta ficha) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits (MLX); existe variante hermana de 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (4,3 GB en repositorio) |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantizacion post-entrenamiento, no a un modelo entrenado desde cero. El modelo subyacente es Qwen3-4B-Base, un transformer denso de la familia Qwen3; los pesos se han convertido al formato de MLX y cuantizado a 8 bits por Xylolabs. La model card no detalla el algoritmo de cuantizacion ni la composicion del dataset de entrenamiento original, y no se proporcionan datos sobre RLHF o DPO en esta variante.

El unico dato tecnico verificable aportado por el autor es la evaluacion de fidelidad frente a la referencia BF16: sobre WikiText-2, la cuantizacion de 8 bits obtiene KL 0,00164 y top-1 del 97,18 %; en el conjunto held-out, KL 0,00133 y top-1 del 97,52 %. La variante de 4 bits cae a KL 0,02456 y top-1 del 91,70 % en WikiText-2, lo que cuantifica el coste de bajar de precision. El autor menciona que todos los archivos y comparativas estan en `BENCHMARKS.md` y `accuracy-by-size.csv` del repositorio.

## Capacidades

- Generacion de texto autoregresiva y completado de secuencias, propio de un base model.
- Contexto declarado de 32K tokens, util para documentos largos y continuaciones con mucho contexto previo.
- Ejecucion nativa en Apple silicon mediante MLX y `mlx-lm`.
- Punto de partida para fine-tuning o destilacion, al ser un modelo base sin alineamiento.
- Integracion con agentes de codigo: la model card incluye un prompt para que un agente instale y ejecute el modelo con `mlx-lm`.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo de razonamiento.

## Casos de uso

- Completado de codigo en local en un Mac: con 4,3 GB de pesos y contexto de 32K, el modelo puede usarse como base para autocompletado o generacion de funciones mediante `mlx-lm`, sin dependencia de la nube.
- Prototipado de modelos de lenguaje en Apple silicon: permite iterar sobre prompts y evaluaciones en un portatil con memoria unificada, con un coste de fidelidad medido respecto a BF16 (KL 0,00164 en WikiText-2).
- Evaluacion de tecnicas de cuantizacion: el repositorio publica metricas de KL y top-1 frente a BF16 y frente a 4 bits, por lo que sirve como referencia reproducible para comparar metodos.
- Generacion de texto y redaccion asistida offline: para equipos sin GPU dedicada, el modelo ofrece generacion de texto en local con 32K de contexto, aunque al ser base necesitara plantillas de prompt especificas.
- Base para fine-tuning especifico de dominio: al mantener licencia Apache-2.0 y pesos en safetensors/MLX, puede adaptarse a un corpus propio y redistribuirse dentro de los terminos de la licencia.
- Laboratorio y docencia: permite estudiar el comportamiento de un modelo de 4B en hardware de consumo, con metricas publicadas de fidelidad de cuantizacion.

## Benchmarks y rendimiento

Unicos datos publicados en la informacion disponible (fidelidad de cuantizacion frente a BF16):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,27 GB | 0,00164 | 97,18 % | 0,00133 | 97,52 % |
| Xylolabs MLX 4-bit | 2,48 GB | 0,02456 | 91,70 % | 0,01935 | 93,04 % |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- Memoria: el repositorio ocupa 4,3 GB; la model card indica el archivo de 8 bits para equipos Apple silicon con 128 GB, 256 GB o 512 GB de memoria unificada.
- Plataforma: Apple silicon con MLX; no se documenta soporte para GPU NVIDIA en esta variante.
- GPU dedicada: no aplica a este formato; para CUDA seria necesario usar los pesos originales de Qwen/Qwen3-4B-Base o una cuantizacion GGUF equivalente.
- Cabe en hardware de consumo: si, en Mac con memoria unificada suficiente para 4,3 GB de pesos mas el contexto de 32K; no se dan cifras de memoria pico para esa combinacion.
- Despliegue: `mlx-lm` (comando `mlx_lm.generate --model Xylolabs/Qwen3-4B-Base-MLX-8bit --prompt "..."`); vLLM, llama.cpp, Ollama y TGI no se mencionan para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Base-MLX-8bit | 4B | 32K | MLX safetensors, 4,3 GB | Apache-2.0 | KL 0,00164 y top-1 97,18 % en WikiText-2 |
| Xylolabs/Qwen3-4B-Base-MLX-4bit | 4B | 32K | MLX safetensors, 2,48 GB | Apache-2.0 | KL 0,02456 y top-1 91,70 % en WikiText-2 |
| Qwen/Qwen3-4B-Base | 4B | no disponible en esta ficha | safetensors BF16 | Apache-2.0 | Referencia de fidelidad usada por el autor |

## Limitaciones y advertencias

- Es un modelo base: no responde a instrucciones ni mantiene formato conversacional sin plantilla o fine-tuning adicional.
- Riesgo de alucinacion inherente a un modelo de lenguaje sin alineamiento; no hay datos de mitigaciones en la model card.
- La cuantizacion a 8 bits introduce una divergencia medible (KL 0,00164 en WikiText-2), pequena pero no nula frente a BF16.
- Idiomas soportados no documentados en la informacion disponible.
- Dependencia de MLX: los pesos estan pensados para Apple silicon; usarlos en otras plataformas requiere conversion.
- Licencia Apache-2.0: permite uso comercial, pero deben conservarse los avisos correspondientes, incluido el archivo `NOTICE` con los cambios realizados.
- El recuento de parametros de 4B procede del nombre del modelo base y no se ha verificado de forma independiente en esta ficha.
- Solo hay 330 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Variante de 4 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-4bit
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-base-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
