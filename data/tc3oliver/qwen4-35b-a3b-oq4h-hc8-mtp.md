# tc3oliver/Qwen4-35B-A3B-oQ4h-hc8-mtp

## Resumen

Qwen4-35B-A3B-oQ4h-hc8-mtp es una cuantizacion de 4 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario tc3oliver para su uso con oMLX sobre Apple Silicon. El modelo base es un transformer MoE (mezcla de expertos) multimodal con capacidad image-text-to-text, disenado para generacion de texto, razonamiento, codigo, matematicas y vision. Esta version concreta aplica una rotacion de Hadamard antes de la cuantizacion para reducir la deriva respecto al modelo BF16 de referencia, e incorpora una cabeza MTP (multi-token prediction) para decodificacion especulativa.

La relevancia de esta ficha radica en que es una de las pocas builds cuantizadas de Qwen4 disponibles para el ecosistema MLX, con mediciones publicadas de calidad (KL frente a BF16), velocidad y memoria. El autor reporta que el modelo cabe en un Mac de 48 GB (emulado) con la opcion de offload de la tabla de embeddings n-gram a SSD, con un pico de 23,1 GB en prompts de 32K tokens, y que con MTP activado alcanza 132 tok/s en codigo, un 1,3x mas rapido que sin MTP.

El checkpoint pesa 35,2 GB en disco y declara 29.384.309.395 parametros totales en los safetensors. La licencia es Apache 2.0, heredada del modelo base, y la libreria de referencia es MLX, por lo que su despliegue esta orientado a hardware Apple y no a GPUs NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con vision y cabeza MTP |
| Parametros totales | 29.384.309.395 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se han probado prompts de 33.460 tokens) |
| Tipos de cuantizacion | 4-bit (oQ4h, con rotacion Hadamard, grupo de 8 canales) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidad multimodal image-text-to-text; la model card del checkpoint cuantizado no detalla el numero de expertos, la proporcion de parametros activos ni la composicion del dataset de entrenamiento original. Si se indica que el modelo piensa por defecto (modo thinking activable y desactivable mediante `enable_thinking` en el chat template) y que incluye una cabeza MTP (multi-token prediction) que actua como mecanismo de decodificacion especulativa, con `mtp_fixed_depth: 1` como ajuste recomendado.

La innovacion tecnica de esta build es la cuantizacion oQ4h: se aplica una rotacion de Hadamard a los pesos antes del redondeo a 4 bits para reducir la varianza del error, y se compara contra la build oQ4e del mismo autor. Ademas, incorpora una tabla de embeddings n-gram que puede residir en memoria o leerse desde SSD (`qwen4_ple_ssd_offload`), lo que reduce el pico de memoria de 32,2 GB a 23,1 GB a costa de un 6-8% de velocidad de decodificacion sin MTP y un 2,5-3,4% con MTP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable o desactivable.
- Generacion de codigo: HumanEval+ de 0,915 en la version cuantizada.
- Matematicas: GSM8K de 0,970.
- Vision: pipeline image-text-to-text, con 44 de 60 aciertos en un test sintetico de vision.
- Tool calling / function calling: puntuacion de 0,950 en el conjunto de evaluacion del autor.
- Decodificacion especulativa mediante cabeza MTP integrada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la model card.

## Casos de uso

- Asistente de codigo en local sobre Mac: con 132 tok/s en codigo con MTP activado y HumanEval+ de 0,915, es adecuado para autocompletado y generacion de funciones en un flujo de trabajo individual sobre Apple Silicon, sin depender de la nube.
- Razonamiento matematico asistido: el GSM8K de 0,970 permite usarlo para resolver problemas aritmeticos y algebraicos paso a paso, con el modo thinking activado para tareas que requieran cadena de razonamiento.
- Automatizacion con tool calling: la puntuacion de 0,950 en tool calling y la API compatible con OpenAI permiten integrarlo en pipelines que invoquen funciones externas, como consultas a bases de datos o APIs REST.
- Procesamiento de documentos con vision: al ser image-text-to-text, puede extraer informacion de capturas, diagramas o formularios, aunque el autor solo reporta un test sintetico de 60 casos, por lo que conviene validar en el dominio concreto.
- Procesamiento de prompts largos en local: el modelo completo peticiones de 32K tokens con un pico de 23,1 GB usando offload a SSD, lo que habilita resumir o analizar documentos extensos en un Mac de 48 GB.
- Despliegue de API compatible con OpenAI en una estacion de trabajo: mediante `omlx serve` en el puerto 8000, se puede exponer el modelo a herramientas internas que ya hablen el protocolo de OpenAI, con la ventaja de mantener los datos en local.
- Prototipado de agentes con decodificacion rapida: la cabeza MTP reduce la latencia de generacion, lo que resulta util en bucles de agente donde se encadenan muchas llamadas cortas.

## Benchmarks y rendimiento

Calidad frente al modelo BF16 de referencia y frente a la build oQ4e (datos del autor):

| Metrica | oQ4h-hc8-mtp (este) | oQ4e-mtp | BF16 |
|---|---|---|---|
| KL media vs BF16 | 0,02820 | 0,03075 | referencia |
| KL p99 vs BF16 | 0,3693 | 0,3693 | referencia |
| Acuerdo top-1 con BF16 | 0,8749 | 0,8785 | referencia |
| Perplejidad | 6,927 | 6,945 | 6,923 |
| GSM8K (n=200) | 0,970 [0,936; 0,986] | 0,970 [0,936; 0,986] | no ejecutado |
| HumanEval+ (n=164) | 0,915 [0,862; 0,948] | 0,921 [0,869; 0,953] | no ejecutado |
| Tool calling (n=200) | 0,950 [0,910; 0,973] | 0,955 [0,917; 0,976] | no ejecutado |

KL por categoria (32.704 posiciones, referencia BF16):

| Categoria | Este | oQ4e |
|---|---|---|
| Codigo | 0,0073 | 0,0070 |
| Prosa | 0,0207 | 0,0227 |
| JSON de tool-call | 0,0120 | 0,0155 |
| Wikitext | 0,0728 | 0,0778 |
| Total | 0,0282 | 0,0308 |

Velocidad y memoria en Apple M4 Max de 64 GB, una peticion a la vez, 128 tokens de salida:

| Offload | Tokens de prompt | Primer token (s) | Decodificacion (tok/s) |
|---|---|---|---|
| off | 1.133 | 0,72 | 100,5 |
| off | 8.475 | 5,00 | 94,4 |
| off | 33.460 | 20,09 | 90,0 |
| on | 1.133 | 0,71 | 93,1 |
| on | 8.475 | 5,02 | 86,5 |
| on | 33.460 | 20,10 | 83,6 |

Comparativa de velocidad frente a oQ4e (MTP off, tabla residente, 256 tokens de salida, mediana de tres):

| Tokens de prompt | TTFT este (s) | TTFT oQ4e (s) | Decodif. este (tok/s) | Decodif. oQ4e (tok/s) |
|---|---|---|---|---|
| 1.133 | 0,71 | 0,70 | 101,2 | 117,7 |
| 8.475 | 5,00 | 4,97 | 92,9 | 105,9 |
| 33.460 | 20,08 | 20,0 | 91,0 (dato truncado en la model card) | no disponible |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 35,2 GB de pesos en disco; 32,2 GB de pico de proceso con la tabla n-gram residente y 23,1 GB con offload a SSD en prompts de 32K tokens. La memoria de contexto se suma aparte.
- GPU recomendadas: Apple Silicon; el autor mide sobre un M4 Max de 64 GB. No se reportan pruebas en A100, H100 ni RTX 4090, y al ser un formato MLX no es compatible con CUDA.
- Encaje en hardware de consumo: si, en Mac de 48 GB o 64 GB; el autor indica que esta build no carga bajo el limite de un Mac de 32 GB y recomienda la variante oQ3.5h-hc8-mtp para ese caso.
- Opciones de despliegue: oMLX (`omlx serve`, API compatible con OpenAI en el puerto 8000), con commits probados 46a31ded y 020e17c5. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 0,71 s a 1.133 tokens de prompt y 20,08 s a 33.460 tokens; decodificacion de 101,2 tok/s (1K) a 91 tok/s (33K) sin offload. Con MTP activado en codigo: 132 tok/s frente a 101 tok/s sin MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4h-hc8-mtp (este) | 29,38 B | no disponible | KL 0,0282; GSM8K 0,970; HumanEval+ 0,915 | Apache 2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B-oQ4e-mtp | mismo base | no disponible | KL 0,0308; GSM8K 0,970; HumanEval+ 0,921 | Apache 2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B-oQ3.5h-hc8-mtp | mismo base, 3,5 bits | no disponible | no disponible | Apache 2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B-BF16 | mismo base | no disponible | referencia | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque la model card no aporta comparaciones con modelos de otros desarrolladores. Frente a oQ4e, esta build ofrece menor deriva en prosa, JSON de tool-call y wikitext a costa de un 12-14% menos de velocidad de decodificacion y de un rendimiento ligeramente inferior en codigo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al heredar el modelo base, arrastra los sesgos de este, que tampoco se detallan.
- Riesgo de alucinacion: no cuantificado por el autor; como todo modelo generativo, puede producir contenido incorrecto, especialmente en tareas de vision donde solo se reportan 44 aciertos de 60 en un test sintetico.
- Limitaciones de contexto o idioma: la longitud de contexto no se declara; las pruebas llegan a 33.460 tokens de prompt. Los idiomas soportados no estan disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B y las condiciones de la build cuantizada.
- Dependencia de hardware: formato MLX, solo para Apple Silicon; no se puede desplegar en GPUs NVIDIA sin reconvertir los pesos.
- Requiere `trust_remote_code: true`, ya que el tokenizer y el chat template son archivos Python del modelo base incluidos en el repositorio, lo que implica ejecutar codigo del autor.
- El modo thinking esta activado por defecto; todas las cifras de la model card se midieron con thinking desactivado, por lo que el rendimiento en produccion con thinking puede diferir.
- El offload a SSD reduce la velocidad de decodificacion entre un 6% y un 8% sin MTP y entre un 2,5% y un 3,4% con MTP.
- Las puntuaciones de tareas son subconjuntos muestreados con intervalos del 95%, no ejecuciones de leaderboard, por lo que la incertidumbre es apreciable (por ejemplo, HumanEval+ con n=164).

## Enlaces

- Hugging Face: https://huggingface.co/tc3oliver/Qwen4-35B-A3B-oQ4h-hc8-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante oQ3.5h-hc8-mtp: https://huggingface.co/tc3oliver/Qwen4-35B-A3B-oQ3.5h-hc8-mtp
- Variante oQ4e-mtp: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Repositorio oMLX: https://github.com/jundot/omlx
