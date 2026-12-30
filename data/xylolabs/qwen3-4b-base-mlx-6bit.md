# Xylolabs/Qwen3-4B-Base-MLX-6bit

## Resumen
Xylolabs/Qwen3-4B-Base-MLX-6bit es una version cuantizada a 6 bits del modelo base Qwen/Qwen3-4B-Base de Alibaba Qwen, publicada por Xylolabs para su uso con la libreria mlx-lm (framework MLX de Apple para silicio Apple y GPU compatibles). El modelo original es un transformer causal denso de 4.000 millones de parametros (3.600 millones sin embeddings) entrenado sobre 36 billones de tokens en 119 idiomas, con una ventana de contexto de 32.768 tokens.

La relevancia de esta variante esta en el compromiso precision/tamano: con 3,366 GB de pesos mantiene una divergencia KL de 0,00436 y un 96,69 % de coincidencia top-1 frente a la referencia PyTorch BF16 en WikiText-2 (80x512), muy cerca de la variante de 8 bits (4,274 GB) y muy por encima de la de 4 bits (2,482 GB, 91,50 % top-1). Es una opcion practica para ejecutar un modelo de 4B en Mac con memoria unificada limitada sin perder apenas calidad en generacion libre.

Al ser una cuantizacion de pesos y no un modelo ajustado con instrucciones, hereda la naturaleza de modelo base: no incluye plantilla de chat especializada ni modo de razonamiento activado por defecto, y conserva la licencia Apache 2.0 del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3) con GQA, qk layernorm y RMSNorm |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 6 bits afine con group_size=64 en proyecciones de atencion y MLP; embeddings (lm_head atado) a 8 bits afine, group_size=64; pesos RMSNorm en BF16 |
| Idiomas soportados | No disponible en la ficha de la cuantizacion; el modelo base declara preentrenamiento en 119 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx-lm); tamano del repo 3,4 GB |

## Arquitectura y entrenamiento
El modelo subyacente es un transformer causal denso de 36 capas con atencion grouped-query attention (32 cabezas para Q y 8 para KV), qk layernorm en todas las capas y normalizacion RMSNorm. El contexto maximo es de 32.768 tokens. Segun la documentacion de Qwen, el preentrenamiento se realizo en tres fases: una primera de modelado de lenguaje y conocimiento general, una segunda centrada en razonamiento (STEM, codigo y logica) y una tercera que extiende la longitud de secuencia hasta 32k tokens; el corpus total es de 36 billones de tokens en 119 idiomas, con mezcla de datos de codigo, STEM, libros, multilingues y sinteticos. No hay RLHF ni DPO: el modelo es de preentrenamiento puro.

La contribucion de Xylolabs es la cuantizacion: pesos obtenidos con un esquema GPTQ/OBS en formato MLX, con mapa de precision mixta donde las proyecciones q/k/v/o y gate/up/down usan 6 bits afine (group_size=64), los embeddings y el lm_head atado se mantienen a 8 bits afine y los pesos de normalizacion quedan en BF16. La validacion se hizo contra la referencia PyTorch BF16 (evaluada en fp16) sobre WikiText-2 (80x512) y prosa reservada (40x512), con comprobaciones de completado en decodificacion greedy en mlx-lm (BF16 = 7/7).

## Capacidades
- Generacion de texto autoregresiva sin ajuste instruccional: es un modelo base, pensa para completado, continuacion y fine-tuning posterior.
- Capacidad multilingue heredada del preentrenamiento en 119 idiomas.
- Razonamiento, codigo, matematicas y conocimiento STEM en la medida en que fueron potenciados en la segunda fase de preentrenamiento del modelo base.
- Ventana de contexto larga de 32.768 tokens, adecuada para documentos y codigo extensos.
- Uso como backbone para fine-tuning supervisado (SFT) o LoRA y para tareas de clasificacion, resumen y extraccion tras adaptacion.
- Compatible con flujos de decodificacion especulativa y cuantizacion adicional siempre que la libreria mlx-lm lo soporte.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento activado por etiquetas think en esta variante.

## Casos de uso
- Finalizacion y autocompletado de codigo en un editor local: el modelo recibe el contexto de hasta 32.000 tokens y completa la funcion o bloque siguiente; cabe en un Mac con 16 GB de memoria unificada gracias a los 3,4 GB de pesos.
- Generacion aumentada por recuperacion (RAG) en local: se insertan varios fragmentos recuperados en el prompt y el modelo redacta respuestas o resumenes; la ventana de 32k permite incluir documentacion extensa sin truncar.
- Traduccion y reescritura multilingue: aprovechando los 119 idiomas del preentrenamiento, sirve para traducir documentos largos por lotes en un equipo Apple.
- Prototipado de fine-tuning por parametros: Xylolabs publica variantes 3, 4, 6 y 8 bits del mismo Qwen3-4B-Base, lo que permite iterar rapido en MLX antes de exportar a otro formato.
- Extraccion estructurada de informacion: con una plantilla de prompt y pocos ejemplos (few-shot), el modelo extrae campos de contratos, facturas o informes, manteniendo el documento completo en contexto.
- Base para asistentes con mas de un paso: al ser el checkpoint de los modelos Qwen3 con version instructiva, se puede ajustar con SFT para tareas de dialogo, agentes y function calling en entorno controlado.
- Evaluacion de calidad de cuantizaciones: el repositorio incluye metricas KL y top-1 frente a BF16, util para comparar esquemas de cuantizacion antes de desplegar en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card proporciona metricas de fidelidad de la cuantizacion respecto a la referencia PyTorch BF16:

| Variante | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit (este modelo) | 3,366 | 0,004360 | 96,69 % | 0,003641 | 97,08 % |
| Xylolabs MLX 8-bit | 4,274 | 0,002198 | 97,20 % | 0,002210 | 97,24 % |
| Xylolabs MLX 4-bit | 2,482 | 0,027769 | 91,50 % | 0,020365 | 92,55 % |
| Xylolabs MLX 3-bit | 1,713 | 0,219173 | 76,92 % | 0,173488 | 78,52 % |

## Requisitos de hardware
- VRAM/memoria estimada: los pesos ocupan 3,366 GB; con cache KV para 32.768 tokens y margenes de ejecucion se recomienda un minimo de 6 GB de memoria unificada o VRAM.
- GPU recomendadas: en Apple Silicon, cualquier Mac con 8 GB o mas de memoria unificada (M1, M2 o M3 en adelante) puede ejecutar el modelo; para contexto largo o mayor throughput se recomienda un chip con 16 GB o 32 GB.
- En GPU NVIDIA o AMD fuera de MLX: la libreria mlx-lm esta pensada para MLX; para CUDA se deberia usar la variante oficial de Qwen3-4B-Base en otro formato (por ejemplo, GGUF en llama.cpp o safetensors en vLLM).
- Opciones de despliegue: mlx-lm (instalacion con pip install mlx-lm y ejecucion con mlx_lm.generate o mlx_lm.server para endpoints locales). Otros motores como vLLM, llama.cpp, Ollama o TGI no consumen los pesos en formato MLX de este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Calidad (frente a BF16) |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Base-MLX-6bit | 4,0B | 32.768 | Apache 2.0 | MLX (safetensors), mlx-lm | KL 0,00436; top-1 96,69 % |
| Xylolabs/Qwen3-4B-Base-MLX-8bit | 4,0B | 32.768 | Apache 2.0 | MLX (safetensors), mlx-lm | KL 0,002198; top-1 97,20 % |
| Xylolabs/Qwen3-4B-Base-MLX-4bit | 4,0B | 32.768 | Apache 2.0 | MLX (safetensors), mlx-lm | KL 0,027769; top-1 91,50 % |
| Qwen/Qwen3-4B-Base (original) | 4,0B | 32.768 | Apache 2.0 | safetensors, transformers vLLM | referencia BF16 |

## Limitaciones y advertencias
- Es un modelo base, no instructivo: sin plantilla de chat ni ajuste por instrucciones, las respuestas pueden no seguir ordenes y requeriran SFT o prompts de few-shot.
- Riesgo de alucinacion: como todo modelo de lenguaje de 4B, puede generar contenido plausible pero incorrecto; se recomienda validacion externa en tareas facticas.
- Sesgos y toxicidad: no se han documentado mitigaciones especificas en esta cuantizacion; los sesgos del preentrenamiento en 119 idiomas se transmiten sin cambios.
- La cuantizacion introduce una pequena degradacion (KL 0,00436 y top-1 96,69 % frente a BF16), inapreciable en uso general pero relevante en tareas muy sensibles a la exactitud numerica.
- Compatibilidad de formato: los pesos estan en formato MLX y no se cargan en vLLM, llama.cpp, Ollama ni TGI; para desplegar en esos motores hay que usar el modelo original.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificaciones, pero conviene revisar las condiciones de atribucion del modelo base Qwen3-4B-Base.
- No se documentan soporte de tool calling, modo de razonamiento con etiquetas think ni capacidades de vision o audio en esta variante.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-6bit
- Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3-4b-base-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-4bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-3bit/tree/31a9273c0ae59c7efb97d0e4a666245184259e91
- Informe tecnico Qwen3 (arXiv): https://arxiv.org/abs/2505.09388
- Blog Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion Qwen: https://qwen.readthedocs.io/en/latest/
