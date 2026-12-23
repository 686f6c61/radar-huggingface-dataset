# precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-6.35bpw

## Resumen

Muse-Glimmer-1.5-30B-MLX-Mixed-6.35bpw es una cuantizacion de precision mixta del modelo multimodal denso meta-models/Muse-Glimmer-1.5-30B (29,78 mil millones de parametros, contexto de 1 millon de tokens y codificador visual ViT-G/14 de 50 capas), publicada por el usuario precisit para Apple Silicon mediante la libreria MLX. El objetivo es ofrecer una fidelidad cercana al BF16 original (55,46 GiB) en un espacio de 22,00 GiB en disco, lo que permite ejecutarlo en Macs de 32 GB de memoria unificada.

La cuantizacion emplea el metodo SegKGB v2.5, que combina escalado de canales AWQ absorbido sin sobrecoste en tiempo de ejecucion con una asignacion de sensibilidad minimax en cuatro ejes (Winsorized-VJP). El resultado es una divergencia KL de 0,00465 frente al profesor BF16 en 32.768 tokens, un 97,48 % de acuerdo Top-1 y un rendimiento de 50,50 tok/s con decodificacion especulativa DFlash-2 en un Apple M5 Max.

Es relevante porque demuestra que un modelo multimodal de casi 30.000 millones de parametros con ventana de 1M puede ejecutarse en hardware de consumo Apple con perdida de calidad marginal, usando exclusivamente mlx-vlm sin parches privados y bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (decodificador de lenguaje + codificador visual ViT-G/14 de 50 capas) |
| Parametros totales | 29,78 mil millones (modelo base) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 1.000.000 de tokens (1M) |
| Tipos de cuantizacion | Precision mixta 6,35 bpw efectivos (SegKGB v2.5: AWQ absorbido + asignacion minimax de 4 ejes); vision cuantizada a 8 bits en formato 8@64; KV cache en BF16 o Q8 |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso multimodal de 29,78 mil millones de parametros con un codificador visual ViT-G/14 de 50 capas y una ventana de contexto de 1 millon de tokens. Esta version no reentrena el modelo: parte de los pesos BF16 de meta-models/Muse-Glimmer-1.5-30B y aplica cuantizacion post-entrenamiento con SegKGB v2.5, que absorbe el escalado de canales AWQ en los pesos y reparte el presupuesto de bits mediante una asignacion minimax de sensibilidad en cuatro ejes. Las 303 capas lineales de la vision se cuantizan de forma conservadora en 8@64.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La model card menciona dos articulos de referencia (arXiv:2504.13181 y arXiv:2609.19969) asociados a las tecnicas de cuantizacion y decodificacion especulativa, pero no detalla su contenido. La innovacion destacable de esta version es la decodificacion especulativa DFlash-2 mediante un modelo asistente companion de 4 bits (1,59 GiB), que acelera la generacion entre 2,09x y 2,30x con coincidencia exacta de prefijo en modo greedy.

## Capacidades

- Generacion de texto y conversacion multiturno.
- Razonamiento (etiquetas think) y modo de razonamiento explicito.
- Generacion de codigo y resolucion de problemas matematicos.
- Comprension de imagen y texto (pipeline image-text-to-text) mediante el codificador ViT-G/14.
- Soporte de tool calling y function calling.
- Soporte de agentes y razonamiento en varios pasos.
- Contexto largo de hasta 1M de tokens, con recuperacion tipo needle verificado a 64K en KV Q8.
- Capacidades multilingues, con evaluacion especifica en ingles y sueco.
- Decodificacion especulativa opcional con el modelo asistente DFlash-2 de 4 bits.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multiturno con historial extenso gracias a su ventana de 1M de tokens, lo que permite mantener el contexto completo de un cliente sin truncar.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revisar parches, generar pruebas o resolver incidencias, con un 96,9 % en HumanEval-64 en la version 6,35 bpw.
- Analisis de documentos con imagenes: al combinar vision y contexto largo, permite extraer informacion de capturas, diagramas o documentos escaneados junto con texto de referencia extenso.
- Asistentes de investigacion en local: un investigador puede ejecutar el modelo en un Mac de 32 GB para resumir articulos, comparar tablas y mantener notas de trabajo sin enviar datos a la nube.
- Agentes autonomos en escritorio: el soporte de tool calling y razonamiento multipaso permite construir agentes que consulten APIs o ejecuten comandos locales en un entorno controlado.
- Traduccion y procesamiento multilingue: con soporte multilingue y evaluacion en ingles y sueco, es adecuado para tareas de traduccion y normalizacion de texto en varios idiomas.
- Prototipado de aplicaciones multimodales: gracias a la integracion directa en mlx-vlm sin parches, sirve para validar productos de vision-lenguaje en Apple Silicon antes de pasar a produccion.

## Benchmarks y rendimiento

Perplejidad y divergencia KL en 32.768 tokens retenidos frente al profesor BF16 (55,46 GiB):

| Dominio | PPL BF16 | PPL 6,35 bpw | Delta |
|---|---:|---:|---:|
| Ingles (en) | 9,562 | 9,584 | +0,022 |
| Sueco (sv) | 5,865 | 5,890 | +0,025 |
| Codigo | 3,253 | 3,258 | +0,005 |
| Recent-2026 | 4,978 | 4,984 | +0,006 |
| KL global / Top-1 | 0,00000 / 100 % | 0,00465 / 97,48 % | 11x mas ajustado que 4 bits uniforme |

Comparativa de la familia SegKGB:

| Modelo | Disco (GiB) | bpw ef. | KL 32k vs BF16 | Top-1 | M5 Max 1K (con DFlash-2) | M6 base 1K (con DFlash-2) | GSM8K-100 | HumanEval-64 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 55,46 | 16,00 | 0,00000 | 100,00 % | 10,29 -> 26,24 (2,55x) | no disponible | 98,0 % | 95,3 % |
| 4 bits uniforme (4@64) | 16,50 | 4,76 | 0,05054 | 91,57 % | 32,14 -> 73,31 (2,28x) | no disponible | 98,0 % | 95,3 % |
| 6,35 bpw (este modelo) | 22,00 | 6,35 | 0,00312 (16k v2.5) | 97,79 % | 24,13 -> 50,50 (2,09x) | 6,64 -> 15,30 (2,30x) | 97,0 % (v2.0) | 96,9 % (v2.0) |
| 4,67 bpw | 16,20 | 4,67 | 0,03109 (16k v2.5) | 93,75 % | 32,50 -> 72,78 (2,24x) | 9,85 -> 18,96 (1,92x) | 99,0 % (v2.0) | 98,4 % (v2.0) |
| 3,61 bpw | 12,50 | 3,61 | 0,10712 (16k v2.5) | 88,07 % | 38,27 -> 61,02 (1,59x) | 11,90 -> 20,80 (1,75x) | 98,0 % | 93,8 % (48) |
| 3,17 bpw (glimmer-air) | 11,00 | 3,17 | 0,22180 (16k v2.5) | 82,82 % | no disponible | 12,87 -> 21,04 (1,60x) | 98,0 % (50) | 95,8 % (48) |

Velocidad, memoria y contexto largo en mlx-vlm (PR #3022, mlx 0.33.0):

| Hardware | Contexto y KV | Prompt (tok/s) | Decode (tok/s) | RAM pico (GiB) | Notas |
|---|---|---:|---:|---:|---|
| Apple M5 Max (128 GB) | 1K, KV BF16 | 1.017,1 | 24,13 | 24,76 | 2,34x mas rapido que BF16 |
| Apple M5 Max (128 GB) | 1K, DFlash-2 | no disponible | 50,50 | 26,55 | 2,09x de aceleracion especulativa |
| Apple M5 Max (128 GB) | 16K, KV BF16 | 1.025,4 | 23,51 | 25,46 | Cabe en Mac de 32 GB |
| Apple M5 Max (128 GB) | 16K, KV Q8 | 961,4 | 23,31 | 27,33 | Capas full-attn en Q8 |
| Apple M5 Max (128 GB) | 64K, KV Q8 | 712,0 | 21,48 | 34,82 | Needle 64K: PASS |
| Apple M6 (32 GB) | 1K, KV BF16 | 262,0 | 6,64 | 24,55 | Mac de consumo de 32 GB |
| Apple M6 (32 GB) | 1K, DFlash-2 | no disponible | 15,30 | 26,41 | 2,30x con prefijo exacto |

## Requisitos de hardware

- VRAM o memoria unificada estimada: 22,00 GiB en disco; 24,76 GiB de pico a 1K de contexto en BF16 KV; 26,55 GiB con DFlash-2 activo; 34,82 GiB a 64K con KV Q8.
- GPU recomendadas: Apple M5 Max (128 GB) para maximo rendimiento; Apple M6 (32 GB) como minimo de consumo verificado.
- Cabe en GPU de consumo: si, en Macs Apple Silicon de 32 GB o mas; no esta orientado a GPU NVIDIA, ya que los pesos estan en formato MLX.
- Opciones de despliegue: mlx-vlm en version stock (PR #3022) con mlx 0.33.0; el modelo asistente DFlash-2 (assistant-MLX-4bit) es opcional para decodificacion especulativa.
- Latencia y throughput: 24,13 tok/s en M5 Max a 1K (50,50 tok/s con DFlash-2); 6,64 tok/s en M6 de 32 GB (15,30 tok/s con DFlash-2); prompt de 1.017,1 tok/s en M5 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-Mixed-6.35bpw | 29,78B denso | 1M | KL 0,00465; Top-1 97,48 %; 50,50 tok/s en M5 Max con DFlash-2 | Apache 2.0 | Hugging Face, MLX |
| Muse-Glimmer-1.5-30B-MLX-Mixed-4.67bpw | 29,78B denso | 1M | KL 0,03109 (16k v2.5); Top-1 93,75 %; 72,78 tok/s en M5 Max con DFlash-2 | Apache 2.0 | Hugging Face, MLX |
| Muse-Glimmer-1.5-30B-MLX-Mixed-3.61bpw | 29,78B denso | 1M | KL 0,10712 (16k v2.5); Top-1 88,07 %; 61,02 tok/s en M5 Max con DFlash-2 | Apache 2.0 | Hugging Face, MLX |
| Muse-Glimmer-1.5-30B-NVFP4 (oficial) | 29,78B denso | 1M | no disponible | Apache 2.0 | Hugging Face; no carga en mlx-vlm stock |

## Limitaciones y advertencias

- La cuantizacion introduce una perdida pequena pero medible: KL de 0,00465 y Top-1 del 97,48 % frente al BF16, con mayor degradacion en tareas de codigo y matematicas que en texto general.
- Los resultados de GSM8K-100 y HumanEval-64 de la tabla corresponden a la version v2.0; la model card no publica cifras equivalentes para v2.5.
- El modelo esta disenado exclusivamente para Apple Silicon con MLX; no es directamente desplegable en vLLM, llama.cpp, Ollama o TGI sin conversion.
- La version oficial NVFP4 de Meta no carga en mlx-vlm stock porque aplica escalas globales NVFP4 a embed_tokens, lo que limita la comparabilidad con el ecosistema NVIDIA.
- El contexto de 1M es arquitectonico, pero la verificacion practica de recuperacion solo se documenta hasta 64K con KV Q8 y un consumo de 34,82 GiB, por encima de un Mac de 32 GB.
- Riesgo de alucinacion no cuantificado en la informacion disponible; se recomienda validacion en tareas criticas.
- La evaluacion multilingue se limita a ingles y sueco; el rendimiento en castellano no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero la model card indica que se incluyen LICENSE y USAGE_POLICY.md sin modificar del modelo upstream; conviene revisar dicho USAGE_POLICY.md antes de desplegar en produccion.
- El recuento de parametros del repositorio no esta verificado por Hugging Face, por lo que las cifras de tamano proceden de la model card y no de una comprobacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-6.35bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Tag v2.0: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-6.35bpw/tree/v2.0
- Variante 4,67 bpw: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-4.67bpw
- Variante 3,61 bpw: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.61bpw
- Variante 3,17 bpw: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.17bpw
- Modelo asistente DFlash-2: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-assistant-MLX-4bit
- Visualizacion de asignacion de bits: https://tensorlens.dev/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-6.35bpw
- Articulo arXiv: https://arxiv.org/abs/2504.13181
- Articulo arXiv: https://arxiv.org/abs/2609.19969
