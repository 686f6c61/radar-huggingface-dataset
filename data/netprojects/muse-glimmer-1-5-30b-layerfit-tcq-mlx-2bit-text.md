# netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text

## Resumen

Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text es una cuantizacion de 2 bits en formato MLX del modelo denso Muse-Glimmer-1.5-30B de Meta, publicada por el usuario netprojects para ejecucion en Macs con Apple Silicon. El modelo base esta disenado para tareas de programacion y agentes, con razonamiento de esfuerzo ajustable y una ventana de contexto de 1 millon de tokens. Esta variante aplica LayerFit con cuantizacion trellis-coded (TCQ) y elimina el codificador de vision para reducir el peso descargado a 7,5 GB.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 30.000 millones de parametros en equipos de 16 GB de memoria unificada, algo inviable con pesos BF16 o cuantizaciones de 4 bits. El coste es una perdida medible de fidelidad respecto al modelo original: un 83,5 % de coincidencia en el siguiente token sobre las respuestas propias del modelo BF16 y un 76,6 % sobre documentos de evaluacion. La build mantiene el soporte de tool calling y requiere cargar codigo personalizado (`glimmer_trellis.py`) mediante `--trust-remote-code`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Muse-Glimmer 1.5), pesos cuantizados en MLX con decodificador TCQ propio |
| Parametros totales | 30B (modelo base); recuento sin verificar en el repo |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens (segun la model card del modelo base) |
| Tipos de cuantizacion | 2 bits, LayerFit con trellis-coded quantization (TCQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX, con codigo personalizado (`glimmer_trellis.py`) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30.000 millones de parametros de Meta, orientado a codigo y flujos agente, con un mecanismo de esfuerzo de razonamiento configurable (en el ejemplo de uso se pasa `reasoning_effort="low"` al chat template) y una ventana de contexto de 1 millon de tokens. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la informacion proporcionada solo cubre la cuantizacion.

La innovacion de esta build es el esquema LayerFit TCQ: una cuantizacion trellis-coded de 2 bits que reduce el tamano de los pesos manteniendo un decodificador propio incluido en el repositorio. Segun las mediciones del autor frente a la version BF16 ejecutada en MLX, esta build conserva el 83,5 % de coincidencia en el siguiente token sobre las respuestas generadas por el modelo original (5.142 tokens de 32 prompts de chat) y el 76,6 % sobre 13.845 posiciones de documentos de prosa, codigo y matematicas no usados en la creacion de la build, con una divergencia KL de 0,322. Los pesos de texto son identicos a los de la build de 2 bits completa; la unica diferencia es la omision del codificador de vision.

## Capacidades

- Generacion de texto conversacional en formato chat, con soporte de plantilla de chat y parametro `reasoning_effort`.
- Razonamiento ajustable en esfuerzo (la salida incluye razonamiento y respuesta; el ejemplo del autor separa la respuesta tras el delimitador `to=user<|message|>`).
- Tool calling y function calling, verificado por el autor en mlx-lm.
- Flujos de agente y razonamiento multi-paso, orientados al proposito declarado del modelo base.
- Generacion de codigo y matematicas (evaluado con GSM8K en la comparativa de builds).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no incluida en esta build; se ofrece como complemento opcional (`Muse-Glimmer-1.5-30B-Vision-MLX`, 1,7 GB) que se carga con MLX-VLM.

## Casos de uso

- Asistente de programacion local en Mac: el modelo puede generar y revisar codigo en un portatil Apple Silicon de 16 GB, con un pico de memoria de 9,1 GB para un prompt de 4.096 tokens en mlx-lm, dejando margen para el resto de aplicaciones.
- Agente con tool calling en local: al soportar function calling y ejecutarse en un servidor compatible con OpenAI (`python -m mlx_lm server`), puede integrarse en flujos de automatizacion que invoquen herramientas sin salir del equipo.
- Procesamiento de documentos largos: la ventana de 1M tokens del modelo base permite resumir o consultar repositorios y expedientes extensos, aunque la cuantizacion de 2 bits degrada la fidelidad sobre documentos (76,6 % de coincidencia en el siguiente token).
- Prototipado de agentes multi-paso: el razonamiento de esfuerzo ajustable permite bajar el coste computacional en tareas simples (`reasoning_effort="low"`) y subirlo en tareas complejas.
- Evaluacion y experimentacion con cuantizacion: util para investigadores que quieran medir el impacto de TCQ a 2 bits frente a builds de 3, 4 o 8 bits del mismo modelo en un mismo entorno MLX.
- Despliegue en entornos con memoria muy limitada: con 7,5 GB de descarga y 9,1 GB de pico, es la build mas ligera de la familia y la unica que deja espacio holgado en Macs de 16 GB.
- Chat de texto en oMLX: funciona activando Trust Remote Code; para imagenes hay que usar una build completa o el complemento de vision.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantizacion (medidos el 21 de diciembre de 2026 en un MacBook Pro M5 Max de 128 GB frente a la version BF16 de Meta en MLX). GSM8K se ejecuto con decodificacion greedy y respuesta directa, sin razonamiento privado.

| Metrica | Valor |
|---|---|
| Mismo siguiente token (respuestas propias, 5.142 tokens) | 83,5 % |
| Mismo siguiente token (documentos, 13.845 posiciones) | 76,6 % |
| KL en documentos | 0,322 |
| GSM8K (200 preguntas) | 187/200 |
| Pico de memoria (prompt de 4.096 tokens, mlx-lm) | 9,1 GB |

Comparativa interna de builds del mismo modelo (mismas metricas):

| Build | Tamano | Mismo token (respuestas) | Mismo token (documentos) | KL | GSM8K | Pico de memoria |
|---|---|---|---|---|---|---|
| 8-bit | 33,4 GB | 99,1 % | 97,1 % | 0,011 | 193/200 | 34,6 GB |
| 6-bit LayerFit | 24,3 GB | 98,1 % | 95,4 % | 0,021 | 193/200 | 25,6 GB |
| 5-bit LayerFit | 20,9 GB | 97,1 % | 92,9 % | 0,042 | 193/200 | 22,1 GB |
| 4-bit LayerFit | 17,4 GB | 94,0 % | 88,4 % | 0,086 | 193/200 | 18,8 GB |
| 4-bit INT4 de Meta | 16,5 GB | 93,3 % | 84,4 % | 0,133 | 194/200 | 17,9 GB |
| 4-bit LayerFit TCQ | 16,2 GB | 96,0 % | 91,3 % | 0,061 | 194/200 | 18,2 GB |
| 3-bit LayerFit | 13,9 GB | 88,2 % | 80,7 % | 0,220 | 195/200 | 15,3 GB |
| 3-bit LayerFit TCQ | 12,7 GB | 92,5 % | 85,6 % | 0,129 | 192/200 | 14,2 GB |
| 2,5-bit LayerFit TCQ | 10,8 GB | 89,0 % | 81,3 % | 0,207 | 192/200 | 12,1 GB |
| 2-bit LayerFit TCQ | 9,2 GB | 83,5 % | 76,6 % | 0,322 | 187/200 | 10,6 GB |
| 2,5-bit TCQ text only | 9,1 GB | igual que 2,5-bit | igual que 2,5-bit | igual que 2,5-bit | igual que 2,5-bit | 10,7 GB |
| 2-bit TCQ text only (esta build) | 7,5 GB | igual que 2-bit | igual que 2-bit | igual que 2-bit | igual que 2-bit | 9,1 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) del modelo base en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: pico de 9,1 GB en mlx-lm con un prompt de 4.096 tokens; la build esta pensada para Macs de 16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (el autor midio en un MacBook Pro M5 Max de 128 GB); no esta pensada para GPUs NVIDIA.
- Cabe en GPU de consumo: si, en Macs Apple Silicon de 16 GB o mas; no aplica a GPUs de consumo NVIDIA por el formato MLX.
- Opciones de despliegue: mlx-lm (probado con la version 0.32.2), servidor compatible con OpenAI via `python -m mlx_lm server`, oMLX (activando Trust Remote Code) y MLX-VLM si se anade el complemento de vision.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requisito obligatorio: cargar con `--trust-remote-code` para que mlx-lm use el decodificador `glimmer_trellis.py` incluido en el repo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text (esta build) | 30B denso | 1M | MLX 2-bit TCQ | Apache 2.0 | Solo texto, 7,5 GB, pico 9,1 GB |
| Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit | 30B denso | 1M | MLX 2-bit TCQ | Apache 2.0 | Incluye vision, 9,2 GB, pico 10,6 GB |
| Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit-text | 30B denso | 1M | MLX 2,5-bit TCQ | Apache 2.0 | Solo texto, 9,1 GB, pico 10,7 GB, mejor fidelidad (89,0 % / 81,3 %) |
| Muse-Glimmer-1.5-30B-MLX-4bit (INT4 de Meta) | 30B denso | 1M | MLX 4-bit | Apache 2.0 | 16,5 GB, pico 17,9 GB, 93,3 % / 84,4 % |

La comparativa con modelos de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de fidelidad notable: a 2 bits, solo el 83,5 % de los tokens coinciden con el modelo BF16 en respuestas propias y el 76,6 % en documentos; la divergencia KL de 0,322 es la mas alta de toda la familia de builds.
- Sin vision: esta build omite el codificador de vision; para imagenes hay que usar la build completa de 2 bits o instalar el complemento de vision.
- Requiere ejecucion de codigo remoto: `--trust-remote-code` es obligatorio para cargar `glimmer_trellis.py`, lo que implica confiar en el codigo del repositorio.
- Exclusiva de Apple Silicon: el formato MLX no es portable a GPUs NVIDIA ni a entornos CUDA; no es desplegable en vLLM, TGI o llama.cpp.
- Idiomas soportados no declarados en la informacion disponible; no se puede garantizar el rendimiento multilingue.
- Sesgos conocidos y riesgo de alucinacion del modelo base: no documentados en la informacion proporcionada, pero aplican los riesgos habituales de un modelo de lenguaje de 30B cuantizado agresivamente.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base es de Meta y conviene revisar los terminos del modelo original.
- El recuento de parametros del repo no esta verificado; el tamano de 30B proviene del nombre y la model card del modelo base.
- La build solo se ha probado con mlx-lm 0.32.2; versiones distintas pueden requerir ajustes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Build 2-bit completa (con vision): https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit
- Build 2,5-bit text only: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit-text
- Build 4-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit
- Build 8-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Build 4-bit INT4 de Meta: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-4bit
- Complemento de vision: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- MLX-VLM: https://github.com/Blaizzy/mlx-vlm
