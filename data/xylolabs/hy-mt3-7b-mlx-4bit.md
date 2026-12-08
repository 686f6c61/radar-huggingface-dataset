# Xylolabs/Hy-MT3-7B-MLX-4bit

## Resumen

Hy-MT3-7B-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo de traduccion tencent/Hy-MT3-7B, publicada por Xylolabs. El modelo original lo desarrolla Tencent y esta disenado especificamente para traduccion automatica multilingue, cubriendo 102 idiomas segun la model card. Esta version cuantizada esta pensada para ejecutarse en hardware Apple Silicon mediante la libreria `mlx-lm`, lo que permite desplegar un traductor de 7.500 millones de parametros en equipos de sobremesa con memoria unificada, sin necesidad de GPUs dedicadas.

La relevancia de esta ficha radica en que combina un modelo de traduccion de cobertura amplia con una cuantizacion agresiva (4 bits, 4,4 GB de repositorio) que mantiene una calidad cercana al modelo en BF16. Segun los datos del autor, la cuantizacion 4-bit alcanza un chrF++ medio de 43,69 sobre 1.200 segmentos de WMT24++ en seis direcciones, frente a 43,75 de la version 8-bit, con una divergencia KL respecto a BF16 de 0,075 en WikiText-2. La licencia Apache 2.0 facilita su uso comercial.

La arquitectura declarada en los tags de Hugging Face es `hunyuan_v1_dense`, es decir, un transformer denso (no MoE) de la familia Hunyuan. El contexto soportado depende de la memoria disponible: la model card indica ventanas de hasta 256K tokens en configuraciones de 64 GB o mas de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (`hunyuan_v1_dense`) |
| Parametros totales | 7.504.568.320 (7,5B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | hasta 256K tokens (segun memoria disponible; 126K con 36 GB) |
| Tipos de cuantizacion | 4-bit (esta version); existe tambien 8-bit del mismo autor |
| Idiomas soportados | 102 idiomas (zh, en, es, de, fr, ja, ko, ar, hi, ru, etc.) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, cuantizado 4-bit) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Hunyuan (tag `hunyuan_v1_dense`) con 7.500 millones de parametros, especializado en traduccion. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica de esta publicacion concreta no esta en la arquitectura, sino en el proceso de cuantizacion. Xylolabs aplica un pipeline propio (referenciado como `tensix-bfp-gptq`) para generar pesos MLX de 4 y 8 bits, y publica metricas de fidelidad frente al modelo en BF16: divergencia KL, acuerdo top-1 y chrF++ sobre WMT24++. La version 4-bit ocupa 4,35 GB y la 8-bit 7,97 GB. El modelo se ejecuta con `mlx-lm==0.32.2`.

## Capacidades

- Traduccion automatica multilingue en 102 idiomas, con enfasis en pares que incluyen chino, ingles, coreano y japones.
- Traduccion bidireccional (por ejemplo en-zh y zh-en, en-ko y ko-en, en-ja y ja-en).
- Generacion de texto condicionada por instrucciones, ya que la model card muestra prompts del tipo "Translate the following text into English..." con instruccion explicita de no anadir explicaciones.
- Manejo de contextos largos de hasta 256K tokens en hardware con memoria suficiente, util para documentos extensos.
- Cobertura de idiomas de bajos recursos (cebuano, waray, yiddis, gaélico escoces, etc.) segun la lista de idiomas.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo puede procesar documentos largos en una sola pasada gracias a ventanas de hasta 256K tokens, manteniendo coherencia terminologica en todo el texto.
- Localizacion de productos de software: con 102 idiomas cubiertos, permite generar cadenas de interfaz para mercados como chino, japones, coreano o arabe desde un unico modelo.
- Traduccion de articulos periodisticos o contenido editorial: los chrF++ de 50-55 en direcciones hacia el ingles (zh-en, ko-en, ja-en) indican calidad razonable para textos informativos.
- Procesamiento por lotes en equipos Mac: al ejecutarse en Apple Silicon con MLX, permite montar un servicio de traduccion interno en un Mac Studio sin GPU dedicada.
- Traduccion de conversaciones de soporte: el modelo acepta instrucciones de formato ("solo el resultado"), lo que facilita integrarlo en pipelines que esperan texto plano.
- Investigacion en traduccion automatica: la publicacion de metricas de cuantizacion (KL, top-1, chrF++) permite estudiar el impacto de la cuantizacion en tareas de traduccion.
- Traduccion de idiomas de bajos recursos: la cobertura de lenguas como cebuano, waray o gaélico puede servir para proyectos de preservacion linguistica.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (fidelidad frente a BF16 y calidad de traduccion):

| Metrica | 4-bit | 8-bit |
|---|---:|---:|
| Tamano | 4,35 GB | 7,97 GB |
| WikiText-2 KL | 0,075343 | 0,001188 |
| WikiText-2 top-1 | 89,343% | 98,922% |
| Chat KL | 0,039120 | 0,000574 |
| Chat top-1 | 93,412% | 99,373% |
| Held-out KL | 0,085422 | 0,002071 |
| Held-out top-1 | 90,765% | 98,725% |
| chrF++ medio (6 direcciones) | 43,69 | 43,75 |

chrF++ por direccion:

| Cuantizacion | en-zh | zh-en | en-ko | ko-en | en-ja | ja-en |
|---|---:|---:|---:|---:|---:|---:|
| 4-bit | 35,45 | 53,34 | 35,64 | 55,07 | 32,59 | 50,02 |
| 8-bit | 35,57 | 53,63 | 35,58 | 54,98 | 32,48 | 50,24 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo esta orientado a traduccion y no a tareas genericas.

## Requisitos de hardware

- VRAM/memoria: la cuantizacion 4-bit ocupa aproximadamente 4,35 GB de pesos; con overhead de contexto conviene reservar 6-8 GB como minimo.
- Hardware objetivo: Apple Silicon con memoria unificada (Mac Studio M5 Max, M5 Ultra). La model card tabula configuraciones de 36 GB a 512 GB de memoria unificada.
- Contexto maximo segun memoria: 126K tokens con 36 GB, 193K con 48 GB, 256K con 64 GB o mas.
- No cabe en GPUs consumer tipo RTX 4090 en formato MLX; para CUDA habria que usar el modelo base en otro formato (no disponible en esta publicacion).
- Despliegue: `mlx-lm==0.32.2` mediante `mlx_lm.generate`; la model card no menciona vLLM, llama.cpp, Ollama ni TGI para esta version MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---:|---|---:|---|---|
| Xylolabs/Hy-MT3-7B-MLX-4bit | 7,5B | hasta 256K | 102 | Apache 2.0 | MLX 4-bit |
| Xylolabs/Hy-MT3-7B-MLX-8bit | 7,5B | hasta 256K | 102 | Apache 2.0 | MLX 8-bit |
| tencent/Hy-MT3-7B (base) | 7,5B | no disponible | 102 | Apache 2.0 | safetensors BF16 |

La comparacion con modelos de traduccion de otros fabricantes (por ejemplo, NLLB-200 o MADLAD-400) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce perdida de fidelidad: el acuerdo top-1 frente a BF16 cae al 89,3% en WikiText-2 y al 90,8% en texto held-out, frente a mas del 98% de la version 8-bit.
- Calidad de traduccion desigual por direccion: los chrF++ hacia el ingles (50-55) son claramente superiores a los de salida desde el ingles (32-36 en en-zh, en-ko, en-ja).
- No se documentan sesgos conocidos ni evaluaciones de robustez en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos generativos; en traduccion puede manifestarse como adiciones o omisiones de contenido.
- El contexto maximo depende de la memoria del equipo, no es un limite fijo del modelo.
- Formato MLX exclusivo para Apple Silicon; no es directamente utilizable en CUDA sin conversion.
- Aunque la licencia es Apache 2.0, conviene revisar `LICENSE.txt` y `NOTICE` del repositorio por si hay atribuciones adicionales del modelo base.
- El modelo esta especializado en traduccion; su rendimiento en otras tareas genericas no esta evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-7B-MLX-4bit
- Version 8-bit: https://huggingface.co/Xylolabs/Hy-MT3-7B-MLX-8bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- MLX: https://github.com/ml-explore/mlx
- Repositorio del pipeline de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del repositorio (referenciado en la model card)
