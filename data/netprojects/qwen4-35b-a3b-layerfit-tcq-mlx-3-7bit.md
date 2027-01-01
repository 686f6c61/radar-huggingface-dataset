# netprojects/Qwen4-35B-A3B-LayerFit-TCQ-MLX-3.7bit

## Resumen
Qwen4-35B-A3B-LayerFit-TCQ-MLX-3.7bit es una cuantizacion en formato MLX del modelo Qwen4-35B-A3B, desarrollada por netprojects para ejecutar en Macs con Apple Silicon. El modelo base es un modelo de mezcla de expertos (MoE) de 35 000 millones de parametros con 3 000 millones activos por token, disenado para agentes, programacion y tareas de contexto largo, con una ventana de hasta 1 000 000 de tokens y capacidad de entrada de imagen y texto.

Esta variante aplica cuantizacion trellis-coded (TCQ) con una asignacion de bits no uniforme entre los 10 240 expertos (2,5 a 4 bits, media 3,7 bits) y mantiene atencion, expertos compartidos y embeddings a 8 bits. El repositorio ocupa 30,3 GB, de los que 16,66 GiB corresponden al modelo de texto, 10,73 GiB a la tabla de n-gramas y 0,83 GiB al componente de vision. La motivacion principal es ofrecer una alternativa viable en memoria unificada de Apple Silicon frente a los pesos BF16 originales, manteniendo una fidelidad medida de KL 0,0540 (94,7 %) respecto al original y permitiendo inferencia multimodal y tool calling.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts) de tipo transformer, con tabla de n-gramas adicional y torre de vision; decodificador personalizado `qwen4_moe_trellis.py` |
| Parametros totales | 35 B (35 000 millones) |
| Parametros activos | 3 B (3 000 millones) por token |
| Longitud de contexto | Hasta 1 000 000 de tokens |
| Tipos de cuantizacion | TCQ (trellis-coded quantization) con LayerFit; expertos a 3,7 bits de media (rango 2,5-4 bits), atencion/expertos compartidos/embeddings a 8 bits, cabeza de salida a 6 bits, tabla de n-gramas a 4 bits, torre de vision en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX, con codigo personalizado) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es una arquitectura MoE con 35 000 millones de parametros totales y 3 000 millones activos por token, complementada con una tabla de n-gramas y un modulo de vision que admite entradas imagen-texto. El contexto maximo declarado es de 1 000 000 de tokens. El autor indica que es un modelo orientado a agentes, programacion y tareas largas.

Esta cuantizacion se realizo a partir de la revision `e45bb952` de los pesos originales de Qwen. La tecnica LayerFit TCQ codifica los pesos de cada experto de forma conjunta a lo largo de un trellis, en lugar de cuantizarlos independientemente, y asigna mas bits a los expertos con mayor contribucion al error (medida sobre los 10 240 expertos). Los expertos con poca exposicion a texto tambien se regularizan tomando la media de su capa. El decodificador desempaqueta los pesos en la GPU durante la multiplicacion. No se indica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos detalles corresponden al modelo base y la model card remite a la ficha original de Qwen.

## Capacidades
- Generacion de texto en conversaciones multi-turno.
- Entrada de imagen y texto (pipeline `image-text-to-text`).
- Razonamiento, generacion de codigo y matematicas (se evalua con GSM8K).
- Tool calling / function calling (etiqueta `tool-calling` en la model card).
- Soporte para agentes y tareas multi-paso.
- Capacidad de contexto largo (hasta 1 000 000 de tokens segun el modelo base).
- Modo de pensamiento (thinking) disponible en el modelo base; la model card remite a la ficha original para detalles de configuracion.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso
- Asistente de programacion local en Mac: el modelo puede generar funciones, revisar codigo y mantener conversaciones tecnicas de varios turnos; con 3 000 millones de parametros activos y 3,7 bits de media en los expertos, es viable en un MacBook Pro con 32-48 GB de memoria unificada.
- Atencion al cliente automatizada: la ventana de contexto de hasta 1 000 000 de tokens (segun el modelo base) permite conservar historiales extensos y documentacion de soporte en una sola sesion.
- Analisis de imagenes con texto (por ejemplo, extraccion de datos de capturas o documentos escaneados): el pipeline admite imagen-texto y la torre de vision se mantiene en bfloat16, por lo que la precision visual no se degrade por la cuantizacion del bloque de texto.
- Automatizacion con agentes y tool calling: el modelo puede invocar funciones externas (APIs, calculadoras, buscadores) en flujos multi-paso, lo que encaja con pipelines de automatizacion en local sin depender de la nube.
- Generacion de codigo en pipelines de desarrollo: se puede desplegar un servidor compatible con OpenAI (`mlx-tcq server` o `mlx_vlm server`) en localhost:8000 para integrarlo en herramientas tipo IDE o scripts de CI.
- Razonamiento matematico en entornos educativos o de analisis: el modelo resuelve problemas tipo GSM8K (194/200 en la evaluacion del autor) y puede usarse como tutor interactivo en local.
- Procesamiento de documentos largos: resumen o consulta sobre documentos extensos aprovechando el contexto de hasta 1 000 000 de tokens y la lectura rapida de prompts largos (aproximadamente 1 640 tokens/s en mlx-tcq).

## Benchmarks y rendimiento
Los datos disponibles provienen de la propia model card y de la herramienta QuantMark, ejecutados por el autor el 1 de enero de 2027; QuantMark no los ha verificado.

| Metrica | Valor |
|---|---|
| KL frente a BF16 | 0,0540 (fidelidad 94,7 %) |
| Mismo siguiente token | 91,1 % |
| GSM8K (200 preguntas, decoding greedy, sin thinking) | 194/200 |
| Velocidad de escritura (MacBook Pro M5 Max, 128 GB, mlx-tcq, prompt corto) | 76 tokens/s |
| Velocidad de escritura (prompt de 4 096 tokens, mlx-tcq) | 70 tokens/s |
| Velocidad de lectura (prompt de 4 096 tokens, mlx-tcq) | ~1 640 tokens/s |
| Memoria pico (prompt de 4 096 tokens, mlx-tcq) | 22,3 GB |
| Memoria pico (prompt corto, mlx-tcq) | 19,9 GB |
| Velocidad de escritura (MLX-VLM, prompt corto / 4 096 tokens) | 53 / 50 tokens/s |
| Velocidad de lectura (MLX-VLM, prompt de 4 096 tokens) | ~730 tokens/s |
| Memoria pico (MLX-VLM) | 35,3 GB |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni otros benchmarks para esta variante; la model card remite a la ficha original de Qwen4-35B-A3B para las puntuaciones publicadas del modelo base.

## Requisitos de hardware
- Memoria del repo: 30,3 GB (16,66 GiB de texto, 10,73 GiB de tabla de n-gramas, 0,83 GiB de vision).
- Con mlx-tcq: Mac con Apple Silicon y 32 GB o mas de memoria unificada; 48 GB o mas para prompts largos. La tabla de n-gramas se mantiene en disco, por lo que el consumo de memoria es bajo (pico medido de 19,9-22,3 GB en un M5 Max).
- Con MLX-VLM: 64 GB recomendados, porque la tabla de n-gramas se carga en memoria (pico medido de 35,3 GB).
- Con oMLX: mas de 64 GB para entrada de imagenes, por la misma razon.
- No esta pensado para GPU NVIDIA ni CUDA: la libreria es MLX y requiere Apple Silicon. Para LM Studio y otras aplicaciones se ofrece una coleccion GGUF del mismo modelo (enlace en la model card).
- Opciones de despliegue: mlx-tcq (recomendado, con servidor compatible OpenAI), MLX-VLM (requiere `--trust-remote-code`), oMLX (activar "Trust Remote Code"). No se indica soporte para vLLM, llama.cpp ni TGI.
- Latencia y throughput medidos en MacBook Pro M5 Max (128 GB): 76 tokens/s con prompt corto y 70 tokens/s con prompt de 4 096 tokens en mlx-tcq; ~1 640 tokens/s de lectura.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LayerFit-TCQ-MLX-3.7bit (esta build) | 35 B (3 B activos) | 1 000 000 | KL 0,0540; GSM8K 194/200; 70-76 tokens/s en M5 Max | Apache 2.0 | Hugging Face, formato MLX |
| Qwen4-35B-A3B (original) | 35 B (3 B activos) | 1 000 000 | Puntuaciones publicadas en la ficha de Qwen (no reproducidas aqui) | Apache 2.0 | Hugging Face, pesos originales |
| Qwen4-35B-A3B-GGUF (coleccion de netprojects) | 35 B (3 B activos) | 1 000 000 | No disponible | Apache 2.0 | Hugging Face, formato GGUF |
| Otras cuantizaciones MLX del mismo modelo | 35 B (3 B activos) | 1 000 000 | No disponible | Apache 2.0 (heredada) | No disponible en la informacion proporcionada |

No se incluyen modelos de otros autores porque la informacion proporcionada no ofrece datos comparativos verificables. La comparativa se limita a las variantes del propio Qwen4-35B-A3B referenciadas en la model card.

## Limitaciones y advertencias
- La cuantizacion a 3,7 bits en los expertos introduce perdida de fidelidad medida (KL 0,0540; 8,9 % de tokens distintos al original en la evaluacion del autor). Para tareas sensibles a precision, conviene comparar con la build BF16.
- La evaluacion de QuantMark fue realizada por el autor y no ha sido verificada por terceros.
- La tabla de n-gramas (10,73 GiB) se carga en memoria en MLX-VLM y oMLX, lo que eleva mucho los requisitos de RAM; mlx-tcq es la via recomendada para equipos con 32 GB.
- El uso de `trust_remote_code=True` ejecuta codigo personalizado (`qwen4_moe_trellis.py`) incluido en el repositorio; es una dependencia adicional que conviene auditar antes de desplegar en produccion.
- Requiere Apple Silicon y la libreria MLX; no funciona en GPU NVIDIA ni CUDA. Para otros entornos hay que recurrir a la coleccion GGUF.
- La licencia Apache 2.0 heredada del modelo base permite uso comercial, pero conviene revisar `NOTICE` y `THIRD_PARTY_NOTICE.md` del repositorio para conocer las modificaciones y las atribuciones de terceros (por ejemplo, el formato STQ de Sushi, MIT).
- No se han publicado datos de sesgos, idiomas soportados ni tasas de alucinacion en la informacion disponible; el riesgo de alucinacion es el habitual en modelos de este tipo y no hay evaluacion especifica de esta cuantizacion.
- El recuento de parametros de la metadata de Hugging Face no esta verificado; los datos de tamano provienen de la model card (35 B totales, 3 B activos).
- El modelo es de fecha 1 de enero de 2027; puede haber builds mas recientes o correcciones posteriores no reflejadas aqui.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-TCQ-MLX-3.7bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Coleccion GGUF del modelo: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
- Herramienta mlx-tcq: https://github.com/internet-projects/mlx-tcq
- Repositorio LayerFit (explicacion de TCQ y creditos): https://github.com/internet-projects/layerfit
- Herramienta QuantMark: https://kindlingai.github.io/quantmark/models/qwen4/
- Formato STQ de Sushi: https://github.com/beamivalice/sushi
- oMLX: https://github.com/jundot/omlx
