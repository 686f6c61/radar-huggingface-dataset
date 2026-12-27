# Xylolabs/Qwen3-1.7B-MLX-4bit

## Resumen

Qwen3-1.7B-MLX-4bit es una version cuantizada a 4 bits del modelo Qwen3-1.7B de Alibaba Qwen, publicada por Xylolabs y distribuida en formato MLX para su uso con la libreria `mlx-lm` de Apple. Su proposito es ofrecer un modelo conversacional de generacion de texto de 1.700 millones de parametros que quepa y se ejecute de forma eficiente en hardware Apple Silicon, reduciendo el espacio en disco de 1,828 GB (version de 8 bits del mismo autor) a 0,990 GB.

El modelo mantiene una ventana de contexto de 32.000 tokens segun la model card, lo que le permite gestionar conversaciones multi-turno y tareas de razonamiento de alcance moderado sin reentrenamiento. La cuantizacion se caracteriza mediante divergencia KL frente a BF16 en WikiText-2, chat y prosa reservada, con una media de KL de 0,0924 y una tasa de acuerdo Top-1 del 86,4 %.

Es relevante ahora porque cubre el hueco de despliegue local en Mac con un coste de memoria inferior a 1 GB de pesos, manteniendo licencia Apache 2.0 y trazabilidad clara respecto al modelo base. El repositorio tiene 287 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, familia Qwen3 (arquitectura del modelo base Qwen/Qwen3-1.7B) |
| Parametros totales | 1,7 miles de millones (segun nombre del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (32K, indicado en la model card) |
| Tipos de cuantizacion | 4 bits (MLX); el autor publica tambien variantes de 3, 6 y 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado desde cero: es una cuantizacion post-entrenamiento del checkpoint Qwen/Qwen3-1.7B. La arquitectura subyacente es la de la familia Qwen3 de Alibaba Qwen, un transformer denso de 1.700 millones de parametros con soporte de etiquetas think (modo de razonamiento) en el modelo base. La cuantizacion reduce los pesos a 4 bits por peso efectivos, con un tamano de fichero de 0,990 GB, lo que situa la tasa efectiva por debajo de 4,5 bits por peso segun la propia model card.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o destilacion en el modelo base. Tampoco se especifica el algoritmo exacto de cuantizacion empleado por Xylolabs ni el metodo de calibracion; la model card remite a BENCHMARKS.md dentro del repositorio para describir el metodo de otros publicadores. Las innovaciones destacables documentadas son la caracterizacion de la perdida por cuantizacion mediante divergencia KL frente a BF16 y la publicacion de variantes de 3, 4, 6 y 8 bits para elegir el equilibrio entre tamano y fidelidad.

## Capacidades

- Generacion de texto libre en modo conversacional, estado declarado en la pipeline tag `text-generation` y en la model card.
- Razonamiento en modo reflexivo mediante las etiquetas think heredadas del modelo base Qwen3.
- Ventana de contexto de 32.000 tokens para conversaciones multi-turno, resumenes de documentos y analisis de textos largos.
- Ejecucion local en Apple Silicon con `mlx-lm`, sin dependencia de CUDA ni de librerias de terceros sobre PyTorch.
- Cuantizacion MLX de 4 bits con pesos en safetensors, lo que permite cargar el modelo con `mlx_lm.generate --model Xylolabs/Qwen3-1.7B-MLX-4bit`.
- El modelo base Qwen3-1.7B declara capacidades de seguimiento de instrucciones y uso de herramientas; la informacion disponible no verifica si el checkpoint cuantizado las conserva integramente.

## Casos de uso

- Asistente conversacional local en Mac: usar `mlx-lm` con un prompt de sistema para mantener dialogos multi-turno de hasta 32.000 tokens, apropiado para usuarios que quieren un chatbot sin conexion y sin mover datos fuera de su equipo.
- Prototipado rapido de aplicaciones de IA en portatiles Apple: cargar el modelo en un script de Python con `mlx-lm` para convertir ideas en demos y evaluar prompts antes de pasar a modelos mayores.
- Resumen y analisis de documentos de longitud media: los 32.000 tokens de contexto permiten procesar articulos, contratos o informes cortos en una sola pasada sin fragmentacion.
- Generacion de codigo asistida en entornos sin GPU NVIDIA: con 0,990 GB de pesos, el modelo puede ejecutarse junto a editores locales en un MacBook para autocompletado y explicacion de fragmentos.
- Educacion y estudio de tecnicas de cuantizacion: los archivos de 3, 4, 6 y 8 bits publicados por el mismo autor permiten medir experimentalmente el compromiso entre tamano, KL y tasa Top-1.
- Aplicaciones de privacidad elevada: al ejecutarse en local y no requerir llamadas a API, encaja en escenarios de datos sensibles como notas personales o informes medicos preliminares.
- Evaluacion de pipelines de inferencia en backend MLX: util para comprobar latencia y consumo de memoria de `mlx-lm` frente a `llama.cpp` en el mismo hardware Apple Silicon.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cuantizacion frente al checkpoint BF16 (divergencia KL en WikiText-2, chat y prosa reservada, y tasa de acuerdo Top-1). No incluye resultados de MMLU, HumanEval, GSM8K u otros benchmarks de tarea.

| Variante | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 0,749 GB | 0,3800 | 0,3505 | 0,3883 | 0,3729 | 74,4 % |
| Xylolabs MLX 4-bit | 0,990 GB | 0,0952 | 0,0859 | 0,0960 | 0,0924 | 86,4 % |
| Xylolabs MLX 6-bit | 1,504 GB | 0,0059 | 0,0050 | 0,0061 | 0,0057 | 96,7 % |
| Xylolabs MLX 8-bit | 1,828 GB | 0,0036 | 0,0029 | 0,0037 | 0,0034 | 97,3 % |

Una divergencia KL menor indica mayor proximidad al modelo BF16; la tasa Top-1 mide la frecuencia con la que ambos modelos eligen el mismo token. La variante de 4 bits reduce el tamano en un 45,3 % frente a la de 8 bits a cambio de multiplicar por 27 la KL media (0,0924 frente a 0,0034) y perder 10,9 puntos de acuerdo Top-1.

## Requisitos de hardware

- VRAM/unified memory estimada para inferencia: 0,990 GB de pesos en Apple Silicon; la memoria total residente sera mayor por el KV cache y el estado de `mlx-lm`, pero la model card no aporta la cifra exacta.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con `mlx-lm`. No hay soporte nativo de MLX para GPU NVIDIA.
- Cabe en consumer GPU: la model card no documenta ejecucion en GPU de consumo; el formato MLX esta pensado para el motor unificado de Apple.
- Opciones de despliegue: `mlx-lm` (unica via indicada en la model card) con el comando `mlx_lm.generate --model Xylolabs/Qwen3-1.7B-MLX-4bit --prompt "Hello"`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Tamano del repositorio en Hugging Face: 1,0 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-MLX-4bit | 1.7 B (modelo base) | 32K | Apache 2.0 | MLX safetensors | Hugging Face, 287 descargas |
| Xylolabs/Qwen3-1.7B-MLX-8bit | 1.7 B (modelo base) | 32K | Apache 2.0 | MLX safetensors | Hugging Face (enlace en la model card) |
| Xylolabs/Qwen3-1.7B-MLX-3bit | 1.7 B (modelo base) | 32K | Apache 2.0 | MLX safetensors | Hugging Face (enlace en la model card) |
| Qwen/Qwen3-1.7B | 1.7 B | No disponible en los datos | Apache 2.0 | Safetensors BF16 | Hugging Face (modelo base) |

La comparativa se limita a variantes del propio modelo y al modelo base, ya que la informacion disponible no aporta datos de modelos comparables de otros fabricantes en formato MLX de 4 bits.

## Limitaciones y advertencias

- La cuantizacion de 4 bits introduce una divergencia KL media de 0,0924 frente a BF16 y una tasa de acuerdo Top-1 del 86,4 %, lo que implica degradacion medible en tareas sensibles al token exacto.
- El modelo es de 1.700 millones de parametros y, aunque soporta contexto de 32K, su rendimiento en tareas de razonamiento complejo estara por debajo de modelos de 7B o mayores.
- No se especifican los idiomas soportados oficialmente por el checkpoint cuantizado; la model card no aporta lista de idiomas.
- No se dispone de resultados en benchmarks de tarea (MMLU, HumanEval, GSM8K), por lo que no se puede comparar cuantitativamente con otros modelos.
- Riesgo de alucinacion y sesgos no cuantificados; el modelo base Qwen3-1.7B tiene los sesgos propios de su dataset, no analizado en la informacion proporcionada.
- El formato MLX solo es utilizable en el ecosistema de Apple; no se puede cargar directamente en vLLM, TGI o llama.cpp sin conversion previa a otro formato.
- El recuento de parametros indicado procede del nombre del modelo base y no ha sido verificado por el autor en la model card.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-1.7B por si impone restricciones adicionales.
- Los pesos de otros publicadores se recogen en BENCHMARKS.md del repositorio, no en este archivo; su comparabilidad no esta verificada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-8bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-1.7b-mlx-4bit/
- `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs citado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
- Grafica de KL media: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-4bit/resolve/main/accuracy-mean-kl-dark.png
- Grafica de Top-1: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-4bit/resolve/main/accuracy-top1-dark.png
