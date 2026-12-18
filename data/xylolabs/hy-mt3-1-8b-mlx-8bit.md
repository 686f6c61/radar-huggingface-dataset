# Xylolabs/Hy-MT3-1.8B-MLX-8bit

## Resumen

Hy-MT3-1.8B-MLX-8bit es una cuantización de 8 bits del modelo de traducción automática Hy-MT3-1.8B de Tencent, convertida al formato MLX por Xylolabs para su ejecución con `mlx-lm` en hardware Apple Silicon. Se trata de un modelo denso de 1.800 millones de parámetros orientado exclusivamente a traducción multilingüe, con soporte declarado para 102 idiomas, entre ellos el castellano, el catalán, el euskera y el gallego.

El modelo resuelve el problema de la traducción neuronal de alta cobertura lingüística en entornos locales: al estar cuantizado a 8 bits en MLX, el repositorio ocupa 1,9 GB y puede ejecutarse en portátiles y equipos de sobremesa con chip M de Apple sin necesidad de GPU dedicada ni de conexión a la nube. La fidelidad respecto al modelo original en BF16 es muy alta: la divergencia KL en WikiText-2 es de 0,000859 y la coincidencia top-1 alcanza el 98,225 %, con un chrF++ medio de 41,64 en seis direcciones de WMT24++.

Su relevancia actual radica en que combina una cobertura de idiomas inusualmente amplia (incluye lenguas de bajos recursos como jemer, birmano, guyaratí, urdu, télugu, canarés, malabar, cingalés o yidis) con una licencia Apache 2.0 permisiva y un tamaño que cabe en memoria unificada de un Mac de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (`hunyuan_v1_dense`), segun el tag del repositorio |
| Parametros totales | 1,8 B (indicado en la model card del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (esta variante); existe tambien una variante MLX 4-bit de 1,04 GB |
| Idiomas soportados | 102 idiomas (segun la model card), entre ellos es, ca, eu, gl, en, zh, ja, ko, de, fr, it, pt, ru, ar, hi, etc. |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |
| Tamano del repositorio | 1,9 GB |
| Pipeline | translation |
| Modelo base | tencent/Hy-MT3-1.8B |

## Arquitectura y entrenamiento

La informacion disponible identifica la arquitectura como `hunyuan_v1_dense`, es decir, un transformer denso de la familia Hunyuan de Tencent, con 1.800 millones de parametros. No se detalla en la informacion proporcionada el numero de capas, la dimension del modelo, el mecanismo de atencion ni la longitud de contexto nativa. Tampoco se especifican los datos de entrenamiento: numero de tokens, composicion del corpus, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones.

La innovacion tecnica destacable de esta ficha no esta en el modelo base, sino en el proceso de cuantizacion: Xylolabs ha convertido los pesos a MLX y los ha cuantizado a 8 bits, midiendo la degradacion frente a BF16 con divergencia KL sobre WikiText-2, sobre texto de chat y sobre texto reservado (held-out), ademas de evaluar la calidad de traduccion con chrF++ sobre 1.200 segmentos de WMT24++. Los resultados muestran una degradacion minima a 8 bits (KL de 0,000559-0,000940 y top-1 superior al 98,2 % en las tres conjuntos), mientras que la variante de 4 bits sufre una perdida notablemente mayor (KL de 0,070-0,081 y top-1 en torno al 85-87 %).

## Capacidades

- Traduccion automatica multilingue en 102 idiomas, con instrucciones en lenguaje natural del tipo "Translate the following text into English".
- Cobertura de lenguas de bajos recursos: jemer, birmano, guyaratí, urdu, télugu, canarés, malabar, cingalés, yidis, lao, mongol, tibetano, uigur, kazajo, etc.
- Traduccion entre pares que no incluyen el ingles, segun la lista de idiomas declarada.
- Generacion de texto condicionada por prompt de traduccion; el modelo esta orientado a tareas de traduccion, no a chat general.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento (thinking) ni capacidades de vision o audio en la informacion disponible.
- Capacidades multilingues verificadas en benchmarks para seis direcciones: en-zh, zh-en, en-ko, ko-en, en-ja y ja-en.

## Casos de uso

- Traduccion local en portatil Apple Silicon: con 1,9 GB de pesos en 8 bits, el modelo se ejecuta con `mlx-lm` en un Mac con memoria unificada de 8 GB o superior, lo que permite traducir documentos sin enviar datos a servicios externos.
- Traduccion de documentacion tecnica y articulos: el prompt de la model card admite instrucciones de "solo salida traducida", adecuado para pipelines que procesan Markdown o texto plano y necesitan una salida limpia sin explicaciones adicionales.
- Atencion al cliente multilingue en idiomas minoritarios: la cobertura de 102 idiomas permite atender consultas en jemer, birmano, cingales o urdu sin depender de APIs comerciales que no cubren esas lenguas.
- Localizacion de productos para mercados asiaticos y europeos: las direcciones en-zh, en-ko y en-ja evaluadas en WMT24++ (chrF++ de 34,25, 34,14 y 31,86 respectivamente) indican calidad utilizable para localizacion de contenidos.
- Traduccion de contenidos en lenguas cooficiales de Espana: el modelo declara soporte de catalan (ca), euskera (eu) y gallego (gl), lo que permite traducir materiales administrativos o educativos a estas lenguas.
- Procesamiento por lotes en servidor con Apple Silicon: al ser un modelo de 1,8 B en 8 bits, se pueden ejecutar varias instancias en paralelo en un Mac Studio para traducir grandes volumenes de texto con latencia baja.
- Integracion en aplicaciones de escritorio macOS: la libreria `mlx-lm` permite incrustar el modelo en apps nativas de Apple sin dependencias de CUDA ni de servidores remotos.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan la cuantizacion de 8 bits con la de 4 bits del mismo modelo base, midiendo divergencia KL frente a BF16 y chrF++ en WMT24++:

| Metrica | MLX 8-bit (1,90 GB) | MLX 4-bit (1,04 GB) |
|---|---:|---:|
| WikiText-2 KL | 0,000859 | 0,070610 |
| WikiText-2 top-1 | 98,225 % | 85,275 % |
| Chat KL | 0,000559 | 0,070797 |
| Chat top-1 | 98,961 % | 87,020 % |
| Held-out KL | 0,000940 | 0,080821 |
| Held-out top-1 | 98,529 % | 85,294 % |
| chrF++ medio (6 direcciones) | 41,64 | 40,91 |

Desglose de chrF++ por direccion:

| Direccion | MLX 8-bit | MLX 4-bit |
|---|---:|---:|
| en-zh | 34,25 | 33,54 |
| zh-en | 50,27 | 50,47 |
| en-ko | 34,14 | 33,09 |
| ko-en | 51,73 | 51,20 |
| en-ja | 31,86 | 30,36 |
| ja-en | 47,58 | 46,83 |

No se han publicado en la informacion disponible resultados de benchmarks del modelo base frente a otros sistemas de traduccion (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a un modelo de traduccion).

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 1,9 GB de pesos en 8 bits, mas la memoria de activaciones y el contexto, que no se especifica; en la practica, un Mac con 8 GB de memoria unificada es suficiente para inferencia con contexto moderado.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4 y superiores) con soporte de MLX; no es compatible con CUDA ni con GPUs NVIDIA o AMD en su formato actual.
- Cabe en GPU de consumo: si, en cualquier Mac con chip M y al menos 8 GB de memoria unificada; en equipos con 16 GB o mas se pueden ejecutar varias instancias o contextos mas largos.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 recomendada en la model card) mediante `mlx_lm.generate`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en formato MLX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-1.8B-MLX-8bit | 1,8 B | No disponible | 102 | Apache 2.0 | MLX safetensors (8-bit) | Esta ficha; chrF++ medio 41,64 |
| Xylolabs/Hy-MT3-1.8B-MLX-4bit | 1,8 B | No disponible | 102 | Apache 2.0 | MLX safetensors (4-bit) | 1,04 GB; chrF++ medio 40,91 |
| tencent/Hy-MT3-1.8B | 1,8 B | No disponible | 102 | Apache 2.0 | safetensors BF16 | Modelo base sin cuantizar |
| Otros modelos de traduccion de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo esta especializado en traduccion: no es un modelo de proposito general y no se documentan capacidades de razonamiento, codigo o matematicas.
- La cuantizacion a 8 bits introduce una degradacion pequena pero medible frente a BF16 (KL de hasta 0,000940 en texto reservado); para aplicaciones con requisitos de fidelidad extrema conviene evaluar el modelo base.
- La variante de 4 bits pierde bastante mas calidad (top-1 en torno al 85-87 % y KL de 0,07-0,08), por lo que no se recomienda cuando se pueda asumir el tamano de 1,9 GB.
- No se especifica la longitud de contexto soportada, lo que impide planificar documentos largos sin pruebas previas.
- El formato MLX solo se ejecuta en hardware Apple Silicon; no es portable a servidores con GPUs NVIDIA o AMD sin reconversion.
- No se documentan sesgos conocidos ni tasas de alucinacion especificas; en traduccion, los riesgos tipicos son omisiones, adiciones y errores en nombres propios o terminologia especializada.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los ficheros `LICENSE.txt` y `NOTICE` del repositorio por si incluyen atribuciones adicionales.
- La model card no detalla el dataset de entrenamiento ni si hubo ajuste por instrucciones, por lo que el comportamiento del modelo ante prompts fuera del formato de traduccion es incierto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-MLX-8bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-MLX-4bit
- Libreria MLX: https://github.com/ml-explore/mlx
- Repositorio de la herramienta de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos (referenciados en la model card): `BENCHMARKS.md` dentro del repositorio del modelo
