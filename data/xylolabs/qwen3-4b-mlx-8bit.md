# Xylolabs/Qwen3-4B-MLX-8bit

## Resumen

Xylolabs/Qwen3-4B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Qwen/Qwen3-4B, publicada por Xylolabs. El modelo base es un transformer denso de 4.000 millones de parametros de la familia Qwen3, orientado a generacion de texto, razonamiento y conversacion. Esta version cuantizada pesa 4,3 GB en disco y esta pensada para ejecutarse en Apple Silicon mediante la libreria `mlx-lm` de MLX.

La relevancia de esta publicacion radica en que ofrece una alternativa de 8 bits que conserva practicamente el rendimiento del modelo en BF16: segun los datos del autor, alcanza un 97,88 % de acuerdo top-1 en WikiText-2 y un 98,56 % en datos de chat, con una divergencia KL de 0,001937 y 0,001214 respectivamente. Frente a las variantes de 4 bits del mismo autor, el 8 bits reduce la degradacion de forma notable a cambio de duplicar aproximadamente el tamano del repositorio.

El modelo esta distribuido bajo licencia Apache 2.0, la misma que el modelo base Qwen/Qwen3-4B, y soporta un contexto declarado de 32K en la tabla de recomendaciones de hardware de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3-4B) |
| Parametros totales | 4B (segun denominacion del modelo base; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits (pesos en formato MLX); el autor publica tambien variantes de 3, 4 y 6 bits |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (`library_name: mlx`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento a 8 bits del transformer denso Qwen/Qwen3-4B, realizada por Xylolabs y empaquetada para el runtime MLX de Apple. No se trata de un reentrenamiento: los pesos proceden del modelo base y se han convertido al formato MLX con cuantizacion de 8 bits, lo que reduce el tamano del repositorio a 4,3 GB.

La model card no detalla el proceso de cuantizacion (algoritmo, granularidad por grupo o calibracion), ni el dataset de entrenamiento del modelo base, ni si hubo fases de RLHF o DPO. Tampoco se documenta el uso de decodificacion especulativa u otras optimizaciones. El unico dato tecnico medible aportado es la evaluacion de fidelidad frente a la referencia BF16 en tres conjuntos (WikiText-2, chat y held-out) mediante divergencia KL y acuerdo top-1, con los resultados recogidos en la seccion de benchmarks. La model card indica que los cambios respecto al modelo base se listan en un fichero `NOTICE` no incluido en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno con el pipeline `text-generation`.
- Modo de razonamiento activado por defecto: el modelo "piensa" antes de responder mediante etiquetas think en el template de chat.
- Posibilidad de desactivar el razonamiento para respuestas directas mediante `--chat-template-config '{"enable_thinking": false}'` en `mlx_lm.generate`.
- Ejecucion local en Apple Silicon mediante `mlx-lm` (`mlx_lm.generate` y `mlx_lm.chat`).
- Capacidades heredadas del modelo base Qwen3-4B (codigo, matematicas, razonamiento) no verificadas en detalle en la informacion proporcionada.
- Soporte de tool calling, function calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta con `mlx_lm.chat` sobre Apple Silicon con memoria unificada (la model card apunta a configuraciones de 128, 256 y 512 GB), sin necesidad de GPU dedicada ni conexion a la nube.
- Generacion de texto por lotes en portatiles Apple: con 4,3 GB de pesos en 8 bits y un contexto de 32K, permite procesar documentos largos en local para tareas de resumen o extraccion cuando la privacidad de los datos es un requisito.
- Prototipado de aplicaciones de razonamiento: el modo de pensamiento activado por defecto sirve para tareas que requieren cadenas de razonamiento (problemas matematicos, analisis paso a paso), y puede desactivarse por prompt para reducir latencia en tareas simples.
- Evaluacion comparativa de cuantizaciones: las metricas de divergencia KL y acuerdo top-1 frente a BF16 permiten decidir entre las variantes de 3, 4, 6 y 8 bits segun la restriccion de memoria y la tolerancia a perdida de precision.
- Inferencia en entornos sin CUDA: al estar empaquetado para MLX, cubre escenarios de desarrollo en macOS donde las alternativas basadas en GGUF o vLLM no son la opcion principal.
- Docencia e investigacion: el modelo completo cabe en un unico dispositivo de consumo con memoria unificada, lo que lo hace adecuado para experimentos academicos de LLM sin infraestructura de cluster.

## Benchmarks y rendimiento

Resultados de fidelidad frente a la referencia BF16 publicados por el autor en la model card:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,27 GB | 0,001937 | 97,88 % | 0,001214 | 98,56 % | 0,001736 | 97,89 % |
| Xylolabs MLX 6-bit | 3,366 GB | 0,004043 | 97,16 % | No disponible | No disponible | 0,003486 | 97,42 % |
| Xylolabs MLX 4-bit | 2,318 GB | 0,060429 | 89,18 % | 0,047676 | 92,04 % | 0,067858 | 88,93 % |
| Xylolabs MLX 3-bit | 2,039 GB | 0,157093 | 84,89 % | No disponible | No disponible | 0,138248 | 85,34 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores miden solo el grado de fidelidad de la cuantizacion respecto al modelo base en BF16, no capacidades absolutas del modelo.

## Requisitos de hardware

- VRAM/unified memory: la model card recomienda exclusivamente Apple Silicon con 128, 256 o 512 GB de memoria unificada para la variante de 8 bits. El repositorio ocupa 4,3 GB en disco, por lo que el margen de memoria efectivo es amplio en esas configuraciones.
- Equipo objetivo: Apple Silicon (chips de la serie M de Apple) mediante MLX; no se documenta soporte para GPU NVIDIA ni AMD en esta publicacion.
- GPU de consumo: no aplica en el sentido habitual (CUDA); el consumo de memoria de los pesos es bajo y cabe en cualquier Mac con memoria unificada suficiente, pero el modelo no esta empaquetado para CUDA.
- Despliegue: `mlx-lm` (`mlx_lm.generate`, `mlx_lm.chat`); no se indica soporte para vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano en disco | Fidelidad top-1 (WikiText-2) | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-MLX-8bit | 4B | MLX 8 bits (safetensors) | 4,27 GB | 97,88 % | Apache 2.0 | Apple Silicon (MLX) |
| Xylolabs/Qwen3-4B-MLX-4bit | 4B | MLX 4 bits (safetensors) | 2,32 GB | 89,18 % | Apache 2.0 | Apple Silicon (MLX) |
| Xylolabs/Qwen3-4B-MLX-6bit | 4B | MLX 6 bits (safetensors) | 3,37 GB | 97,16 % | Apache 2.0 | Apple Silicon (MLX) |
| Qwen/Qwen3-4B (base BF16) | 4B | Safetensors BF16 | No disponible | Referencia | Apache 2.0 | Multiplataforma |

No se dispone de comparativas frente a otras familias de modelos del mismo tamano en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 8 bits introduce una degradacion medible frente a BF16 (top-1 de 97,88 % en WikiText-2 y 98,56 % en chat), pequena pero no nula.
- La model card no documenta sesgos conocidos del modelo base ni del proceso de cuantizacion.
- El riesgo de alucinacion no se evalua en la informacion disponible; al tratarse de un modelo de 4B, la fiabilidad factual no esta garantizada.
- Idiomas soportados no declarados: no hay informacion sobre calidad multilingue en esta ficha.
- El modelo esta empaquetado exclusivamente para MLX y Apple Silicon; no hay pesos GGUF ni safetensors convencionales para CUDA en esta publicacion.
- El modo de razonamiento viene activado por defecto, lo que incrementa la latencia y el consumo de tokens si no se desactiva explicitamente.
- El recuento de parametros de 4B proviene de la denominacion del modelo base y no ha sido verificado; la model card advierte de que no se infieran tamanos de pesos ni VRAM a partir de dichos recuentos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el fichero `NOTICE` del repositorio para conocer los cambios introducidos por Xylolabs.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-6bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-3bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-4b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
