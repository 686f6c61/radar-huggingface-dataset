# netprojects/Qwen3.8-27B-LayerFit-TCQ-MLX-4bit

## Resumen

Qwen3.8-27B-LayerFit-TCQ-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Qwen3.8-27B, un modelo denso de vision-lenguaje desarrollado por el equipo Qwen de Alibaba Cloud. La build la publica el usuario netprojects, vinculado a NetProjects, y esta orientada especificamente a Macs con Apple Silicon. El objetivo es claro: ofrecer el modelo base con la menor perdida de fidelidad posible respecto al original en BF16, comprimiendo el peso a unos 12,88 GiB de texto para que quepa en equipos de consumo con GPU unificada.

El problema tecnico que resuelve es el de la cuantizacion a muy baja precision sin degradar en exceso el rendimiento. Para ello aplica TCQ (trellis-coded quantization), un esquema que codifica los pesos de forma conjunta a lo largo de una retícula en lugar de bit a bit, combinado con el metodo LayerFit: tras cuantizar, se ajustan las escalas contra las respuestas del modelo original. El autor reporta una media de 4,11 bits por peso sobre el modelo de texto, con una KL de 0,0126 frente a la version BF16.

Es relevante por dos motivos. Primero, por su naturaleza de cuantizacion agresiva pero de alta fidelidad, con un ligero sobreentrenamiento de la cabeza de salida (5 bits) para proteger la prediccion del siguiente token. Segundo, porque mantiene intactas las capacidades de entrada de imagen, llamada a herramientas y ejecucion en ecosistemas MLX (MLX-VLM, oMLX y el paquete propio mlx-tcq), algo poco habitual en builds de cuantizacion tan empujadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso vision-lenguaje (Qwen3.8); decodificador personalizado `qwen_trellis.py` |
| Parametros totales | No disponible (alcance de parametros sin verificar; no se infiere del tamano de pesos) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits en capas MLP y atencion; 5 bits en la cabeza de salida; embeddings en 4 bits; torre de vision en bfloat16; media de 4,11 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors, con decodificador de codigo personalizado (`qwen_trellis.py`); requiere `trust_remote_code` en MLX-VLM y oMLX |
| Tamano del repositorio | 14,8 GB (modelo de texto: 13,8 GB / 12,88 GiB) |
| Modelo base | Qwen/Qwen3.8-27B (revision `37561816`) |
| Libreria | mlx / mlx-vlm |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.8-27B, un transformer denso de vision-lenguaje del equipo Qwen, con una torre de vision y un model d e text o que admiten entrada de imagen, texto y llamadas a herramientas. En esta build, los pesos no son transformados por un metodo de cuantizacion estandar por capa, sino por TCQ: cada capa del modelo de lenguaje se codifica conjuntamente a lo largo de una retícula (trellis), de modo que los pesos se descomprimen en la GPU durante la propia multiplicacion, sin materializar el tensor completo en precision plena.

El proceso de creacion parte de la revision `37561816` de Qwen. Sobre los pesos codificados se aplica LayerFit, un ajuste fino de las escalas contra las respuestas del modelo original en BF16, lo que reduce la deriva en la distribucion de salida. Los embeddings se mantinen en 4 bits, la cabeza de salida en 5 bits y la torre de vision en bfloat16 sin cuantizar. El formato STQ y la herramienta de redondeo asociada proceden del proyecto Sushi, bajo licencia MIT; los detalles del procedimiento estan en `layerfit-recipe.json` dentro del repositorio.

El propio autor publica una comparativa entre builds TCQ de distinta profundidad, lo que permite ver el compromiso fidelidad/tamano:

| Build | Descarga | Modelo de texto | Bits medios | KL | Mismo siguiente token | GSM8K (200 preguntas) | Memoria pico (prompt de 4.096 tokens) |
|---|---|---|---|---|---|---|---|
| **4-bit LayerFit TCQ (esta build)** | 14,8 GB | 12,88 GiB | 4,11 | 0,0126 | 94,3% | 190/200 | 18,3 GB |
| 3-bit LayerFit TCQ | 11,7 GB | 10,05 GiB | 3,21 | 0,0359 | 91,4% | 193/200 | 15,3 GB |
| 2,5-bit LayerFit TCQ | 10,1 GB | 8,49 GiB | 2,71 | 0,0713 | 88,2% | 192/200 | 13,7 GB |

Los valores de KL y de "mismo siguiente token" provienen de la herramienta de QuantMark sobre sus 210 filas publicas, comparando contra la version BF16 de Qwen; el autor indica que la medicion se realizo el 31 de diciembre de 2026 y que aun no figura en la tabla publica de QuantMark.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen3.8-27B, heredadas de la version sin cuantizar.
- Entrada de imagen: la torre de vision se mantiene en bfloat16, por lo que la modalidad de image-text-to-text sigue operativa.
- Llamada a herramientas (tool calling) verificada en las pruebas del autor, junto con prompts de texto, imagen y codigo en mlx-tcq, MLX-VLM y oMLX.
- Ejecucion multicapa de chats conversacionales, con plantilla aplicada mediante `apply_chat_template`.
- Modo de razonamiento (thinking): la model card remite a la del modelo original para la configuracion de thinking y los ajustes de muestreo; no se detallan aqui.
- Despliegue con servidor compatible con API OpenAI mediante `mlx-tcq server` o `python -m mlx_vlm server`.
- Codigo generado y evaluado: los prompts de codigo se comprobaron en mlx-tcq y MLX-VLM, y la evaluacion GSM8K se ejecuto con decodificacion greedy y sin thinking.

## Casos de uso

- Asistente de codigo local en Mac: el modelo se carga con `mlx-tcq` o MLX-VLM y genera funciones a partir de una descripcion; el autor emplea como ejemplo una funcion Python que fusiona dos listas ordenadas con `max_tokens=2048`.
- Automatizacion con llamadas a herramientas en el escritorio: al soportar tool calling y exponerse como servidor compatible con OpenAI, puede conectar con clientes existentes (por ejemplo, un IDE o un agente) en local sin salir del Mac.
- Analisis de imagenes acompanadas de texto: al conservar la torre de vision en bfloat16, mantiene la modalidad image-text-to-text, útil para descripcion de capturas, extraccion de informacion de imagenes o respuesta sobre documentos escaneados.
- Chat conversacional multiusuario en una estacion de trabajo con Apple Silicon: el servidor admite la API de chat y el punto de acceso `/v1` cuando se despliega en oMLX, dirigido a un uso interno con varios clientes.
- Entorno de experimentacion para investigadores: al ser una build de cuantizacion con KL publicado, permite estudiar la degradacion de una tarea concreta frente a BF16 sin necesidad de GPUs de datacenter.
- Punto de partida para pipelines de CI/CD basados en MLX: la integracion con `mlx-vlm>=0.8.6` y el paquete `mlx-tcq` permiten incorporar el modelo a scripts de evaluacion reproducibles con la misma receta del autor.
- Razonamiento matematico de baja latencia en local: la evaluacion GSM8K del autor (190/200 en la build de 4 bits) indica un nivel util para problemas de aritmetica y word problems en modo greedy y sin thinking.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la informacion disponible. El autor si reporta dos medidas concretas: 190/200 en GSM8K (200 preguntas, decodificacion greedy, sin thinking) y los valores de KL y de coincidencia del siguiente token procedentes de QuantMark (KL 0,0126 y 94,3% de mismo siguiente token).

| Metrica | 4-bit LayerFit TCQ | 3-bit TCQ | 2,5-bit TCQ |
|---|---|---|---|
| KL (QuantMark, 210 filas) | 0,0126 | 0,0359 | 0,0713 |
| Mismo siguiente token | 94,3% | 91,4% | 88,2% |
| GSM8K (200 preguntas) | 190/200 | 193/200 | 192/200 |
| Memoria pico, prompt 4.096 tokens | 18,3 GB | 15,3 GB | 13,7 GB |

En velocidad, medido en un MacBook Pro M5 Max de 128 GB: 34 tokens generados por segundo y entre 456 y 715 tokens de prompt por segundo. La memoria pico registrada es de 15,4 GB con un prompt de 64 tokens y de 18,3 GB con uno de 4.096.

## Requisitos de hardware

- VRAM/GPU unificada estimada: 12,88 GiB solo para el modelo de texto; la memoria pico medida es de 15,4 GB con prompts cortos y de 18,3 GB con 4.096 tokens de contexto.
- Equipo minimo recomendado por el autor: Mac con Apple Silicon y 32 GB o mas de memoria unificada.
- Ejecucion en GPU de consumo: el modelo esta pensado exclusivamente para Apple Silicon; no hay build CUDA/GPTQ/AWQ en este repositorio. En PC con GPU no Apple no es directamente desplegable.
- Opciones de despliegue: `mlx-tcq` (recomendado; CLI y servidor), MLX-VLM (`mlx-vlm>=0.8.6`) con `trust_remote_code=True` y oMLX (activando Trust Remote Code en los ajustes del modelo). Para LM Studio, el autor remite a la build 4-bit LayerFit estandar del mismo repo.
- Requisito de codigo personalizado: el decodificador `qwen_trellis.py` reside en el repositorio; MLX-VLM y oMLX solo lo cargan con `trust_remote_code`.
- Latencia y throughput: 34 tokens/s de generacion y 456-715 tokens/s de procesamiento de prompt en un MacBook Pro M5 Max (128 GB).

## Comparativa con modelos similares

| Modelo | Tamano | Cuantizacion | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-LayerFit-TCQ-MLX-4bit | 14,8 GB en repo | 4 bits TCQ (media 4,11) | No disponible | GSM8K 190/200; KL 0,0126 | Apache-2.0 | Hugging Face, MLX |
| Qwen3.8-27B-LayerFit-MLX-4bit | No disponible | 4 bits LayerFit | No disponible | No disponible | Apache-2.0 | Hugging Face, MLX; compatible con LM Studio |
| Qwen3.8-27B-LayerFit-TCQ-MLX-3bit | 11,7 GB | 3 bits TCQ (media 3,21) | No disponible | GSM8K 193/200; KL 0,0359 | Apache-2.0 | Hugging Face, MLX |
| Qwen3.8-27B-LayerFit-TCQ-MLX-2.5bit | 10,1 GB | 2,5 bits TCQ (media 2,71) | No disponible | GSM8K 192/200; KL 0,0713 | Apache-2.0 | Hugging Face, MLX |
| Qwen/Qwen3.8-27B (BF16) | No disponible | BF16 | No disponible | Referencia para la KL | Apache-2.0 | Hugging Face |

El resto de modelos comparables de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de codigo personalizado: la carga del modelo requiere `trust_remote_code=True` para ejecutar `qwen_trellis.py`; en entornos con politicas estrictas de ejecucion de codigo remoto esto puede bloquear el despliegue.
- Cobertura de librerias: la build no es directamente utilizable en herramientas que no implementen el decodificador TCQ/STQ; el autor remite a la build LayerFit estandar para LM Studio y para ampliar la compatibilidad de aplicaciones.
- Exclusividad Apple Silicon: el modelo usa MLX y no funciona en CUDA ni en CPU x86 con los motores habituales.
- Contexto no especificado: no se indica la longitud de contexto soportada; el unico dato de memoria pico corresponde a un prompt de 4.096 tokens.
- Idiomas no especificados: la model card no detalla la cobertura linguistica; la model card original de Qwen3.8-27B es la referencia.
- Riesgo de alucinacion: no hay informacion especifica; aplique el mismo criterio que al modelo base BF16, sin garantia de verificabilidad de las respuestas.
- Sesgos: no se han publicado analisis de sesgos de esta build.
- Licencia: Apache-2.0, con las notas de atribucion `NOTICE` y `THIRD_PARTY_NOTICE.md` que documentan los cambios y la licencia MIT de Sushi. "LayerFit" es marca registrada de NetProjects; el proyecto no esta afiliado a Alibaba Cloud ni al equipo Qwen.
- Fidelidad: la cuantizacion a 4 bits no equivale al BF16 original; el propio autor publica un 94,3% de coincidencia del siguiente token y una KL de 0,0126, cifras que conviene validar en la tarea concreta de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-TCQ-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Build 4-bit LayerFit (no TCQ): https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-4bit
- Build 3-bit LayerFit TCQ: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-TCQ-MLX-3bit
- Build 2,5-bit LayerFit TCQ: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-TCQ-MLX-2.5bit
- Build 3-bit LayerFit: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-3bit
- Build 2,5-bit LayerFit: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-2.5bit
- Coleccion de builds LayerFit: https://huggingface.co/collections/netprojects/layerfit-builds-6b0ad24ace6f450872d036e5
- Repositorio LayerFit (explicacion TCQ y creditos): https://github.com/internet-projects/layerfit
- Paquete mlx-tcq: https://github.com/internet-projects/mlx-tcq
- oMLX: https://github.com/jundot/omlx
- Herramienta QuantMark: https://kindlingai.github.io/quantmark/
- Proyecto Sushi (formato STQ y redondeo): https://github.com/beamivalice/sushi
- Sitio de NetProjects: https://netprojects.com
