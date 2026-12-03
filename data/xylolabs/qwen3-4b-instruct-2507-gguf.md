# Xylolabs/Qwen3-4B-Instruct-2507-GGUF

## Resumen

Xylolabs/Qwen3-4B-Instruct-2507-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen/Qwen3-4B-Instruct-2507, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. No se trata de un modelo entrenado desde cero, sino de una distribucion de pesos cuantizados del modelo instruct de Qwen de 4.022.468.096 parametros (aproximadamente 4B), orientada a inferencia local y despliegue en hardware modesto.

El repo incluye ocho niveles de cuantizacion (desde Q8_0 de 4,28 GB hasta Q2_K de 1,67 GB) mas dos matrices de importancia (imatrix) empleadas en el proceso de cuantizacion. La model card documenta una evaluacion de precision frente a una referencia BF16, con metricas de divergencia KL y acuerdo top-1 sobre WikiText-2, un conjunto de chat y un conjunto held-out, lo que permite elegir el nivel de cuantizacion segun el compromiso entre tamano y fidelidad.

La relevancia actual radica en que facilita ejecutar un modelo de la familia Qwen3 en equipos de consumo, con licencia Apache 2.0 y compatibilidad con llama.cpp. El modelo base Qwen3-4B-Instruct-2507 esta disenado para generacion de texto conversacional; la ficha se centra en la distribucion GGUF y en los datos verificables aportados por el autor de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-4B-Instruct-2507; pesos distribuidos en formato GGUF para llama.cpp) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de la model card usa `-c 32768`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K; incluye matrices de importancia `c.imatrix` e `imat.imatrix` |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen3-4B-Instruct-2507 (tipo de transformer, composicion del dataset, numero de tokens de entrenamiento ni si hubo RLHF/DPO). Lo que si se documenta es el proceso de cuantizacion: Xylolabs genera los ficheros GGUF con llama.cpp y publica dos matrices de importancia (`Qwen3-4B-Instruct-2507-c.imatrix` y `Qwen3-4B-Instruct-2507-imat.imatrix`, de 7,77 MB cada una) utilizadas para los niveles cuantizados. La model card indica que se requiere llama.cpp en el commit `caea914e9d05153aa32b96a846dca543e7cb16be` o posterior.

La evaluacion de precision se realizo contra el GGUF BF16 del modelo base con llama.cpp `cd959ba`, usando 40 fragmentos de WikiText-2, 20 de chat y 20 held-out de 512 tokens. Se reportan divergencia KL y acuerdo top-1 para cada cuantizacion, comparando ademas con las versiones de Unsloth, bartowski, lmstudio-community y mradermacher. Esta metodologia permite cuantificar la perdida de fidelidad de cada nivel respecto a BF16.

## Capacidades

- Generacion de texto conversacional en formato instruct, heredada del modelo base Qwen3-4B-Instruct-2507.
- Inferencia local en llama.cpp sobre CUDA, Metal o CPU, segun la model card.
- Compatibilidad con `llama-server` y el flag `--jinja` para plantillas de chat.
- Soporte de matrices de importancia para cuantizacion de mayor calidad en niveles bajos.
- Capacidades especificas del modelo base (tool calling, agentes, multilingue, thinking mode) no estan documentadas en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local: desplegar el GGUF Q4_K_M (2,50 GB) con `llama-server` en un portatil o mini-PC para mantener conversaciones multi-turno sin conexion, gracias a que el modelo cabe en memoria RAM/VRAM modesta.
- Prototipado rapido de aplicaciones de chat: usar Q8_0 (4,28 GB) en una GPU de consumo para obtener la mayor fidelidad posible respecto a BF16 antes de decidir el nivel de cuantizacion definitivo.
- Despliegue en entornos con recursos limitados: emplear IQ4_XS (2,27 GB) o Q4_K_S (2,38 GB) en dispositivos con poca VRAM, aceptando la perdida de precision documentada en la tabla de KL.
- Evaluacion comparativa de cuantizaciones: aprovechar las metricas de KL y top-1 publicadas para seleccionar el nivel que mejor equilibra tamano y calidad en un pipeline concreto.
- Servicio de generacion de texto en CPU: ejecutar Q3_K_M (2,08 GB) o Q2_K (1,67 GB) en servidores sin GPU, con la advertencia de la mayor degradacion medida (top-1 en torno al 70-87 % segun el conjunto).
- Integracion en herramientas de escritorio: embeber el GGUF en aplicaciones tipo IDE o cliente de correo mediante llama.cpp, al ser un formato ampliamente soportado y con licencia Apache 2.0.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.), sino metricas de fidelidad de cuantizacion frente a BF16. Se reproducen a continuacion los datos del autor para los ficheros propios y las comparaciones incluidas:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 | 8,05 GB | - | - | - | - | - | - |
| Q8_0 | 4,28 GB | 0,001265 | 98,10 % | 0,001163 | 98,59 % | 0,001354 | 98,45 % |
| Q6_K | 3,31 GB | 0,003562 | 96,83 % | 0,003293 | 97,08 % | 0,004247 | 96,92 % |
| Q5_K_M | 2,89 GB | 0,008654 | 95,78 % | 0,007662 | 96,33 % | 0,008508 | 96,00 % |
| Q4_K_M | 2,50 GB | 0,025232 | 93,22 % | 0,025308 | 93,20 % | 0,028534 | 92,49 % |
| Q4_K_S | 2,38 GB | 0,029255 | 92,78 % | 0,029378 | 92,65 % | 0,033345 | 91,88 % |
| IQ4_XS | 2,27 GB | 0,034747 | 91,75 % | 0,031469 | 92,41 % | 0,038051 | 91,33 % |
| Q3_K_M | 2,08 GB | 0,091507 | 86,67 % | 0,095613 | 87,41 % | 0,122130 | 84,41 % |
| Q2_K | 1,67 GB | 0,318030 | 76,89 % | 0,299582 | 78,16 % | 0,425826 | 70,82 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 1,67 GB (Q2_K) y 4,28 GB (Q8_0) solo para los pesos; anadir margen para el contexto KV segun la longitud de secuencia.
- GPU recomendadas: no especificadas por el autor; la model card menciona CUDA, Metal y CPU. Por tamano, cualquier GPU con 6-8 GB o mas puede alojar los niveles altos.
- Cabe en GPU de consumo: si, en tarjetas con al menos 4-8 GB de VRAM para Q8_0; los niveles Q4 y Q3 caben en GPUs de 4 GB o incluso en memoria unificada de equipos tipo Apple Silicon.
- Opciones de despliegue: llama.cpp (comando documentado: `./build/bin/llama-server -m Qwen3-4B-Instruct-2507-Q4_K_M.gguf --jinja -ngl 99 -c 32768`). Otros runners compatibles con GGUF no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La model card incluye comparaciones de cuantizaciones alternativas del mismo modelo base, no de modelos distintos. Se resumen los datos de Q4_K_M y Q8_0 frente a las versiones de Unsloth:

| Distribucion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 4,28 GB | 0,001265 | 98,10 % | 0,001163 | 98,59 % | 0,001354 | 98,45 % |
| Unsloth Q8_0 | 4,28 GB | 0,001246 | 98,03 % | 0,001134 | 98,51 % | 0,001357 | 98,28 % |
| Xylolabs Q4_K_M | 2,50 GB | 0,025232 | 93,22 % | 0,025308 | 93,20 % | 0,028534 | 92,49 % |
| Unsloth Q4_K_M | 2,50 GB | 0,027668 | 93,06 % | 0,027178 | 93,16 % | 0,030756 | 91,71 % |
| Unsloth UD-Q4_K_XL | 2,55 GB | 0,026344 | 92,85 % | 0,023882 | 93,22 % | 0,026968 | 92,49 % |

No se dispone de comparacion con modelos de otros autores o familias en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado por Xylolabs; cualquier limitacion del modelo base Qwen3-4B-Instruct-2507 se hereda y no se documenta aqui.
- La cuantizacion introduce perdida de fidelidad medible: en Q2_K el acuerdo top-1 cae hasta el 70,82 % en held-out y la KL sube a 0,425826, lo que desaconseja ese nivel para tareas sensibles.
- Los niveles Q3_K_M y Q2_K muestran degradacion notable (top-1 entre 70 % y 87 %), por lo que conviene validar la calidad en la tarea concreta antes de usarlos en produccion.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Licencia Apache 2.0, que permite uso comercial, pero debe revisarse el fichero `NOTICE` del repo por posibles avisos adicionales.
- Requiere una version concreta de llama.cpp (`caea914e9d05153aa32b96a846dca543e7cb16be` o posterior); versiones anteriores pueden no cargar correctamente los pesos.
- El flag `--jinja` es necesario para el formato de chat segun el ejemplo del autor.

## Enlaces

- Repo Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Grafico de KL media por tamano: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafico de acuerdo top-1 por tamano: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-GGUF/resolve/main/accuracy-top1-dark.png
