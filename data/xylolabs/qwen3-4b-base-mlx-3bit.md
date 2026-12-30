# Xylolabs/Qwen3-4B-Base-MLX-3bit

## Resumen

Qwen3-4B-Base-MLX-3bit es una cuantizacion a 3 bits (por debajo de 4,5 bits por peso en conjunto) del modelo base Qwen/Qwen3-4B-Base, realizada por Xylolabs con el formato MLX para ejecucion en Apple Silicon. Se dirige a escenarios con memoria muy limitada, como portatiles Mac con memoria unificada reducida o entornos donde el peso de 4 bits (2,482 GB) no cabe junto al resto del estado de inferencia. El repositorio ocupa 1,7 GB.

El modelo hereda la arquitectura del Qwen3-4B-Base original: transformer causal denso con 4.000 millones de parametros totales, 3.600 millones sin embeddings, 36 capas, 32 cabezas de atencion de consulta y 8 de clave/valor (GQA) y una ventana de contexto de 32.768 tokens. La cuantizacion emplea un mapa de precision mixta: embeddings y cabeza de salida (ligados) a 4 bits con grupo de 128, proyecciones de atencion a 3 bits con grupo de 64, proyecciones MLP a 3 bits con grupo de 128 y los pesos de RMSNorm en BF16.

Su relevancia ahora reside en que permite ejecutar inferencia de un modelo de 4.000 millones de parametros con licencia Apache 2.0 en maquinas Apple a traves de mlx-lm, sacrificando fidelidad respecto al BF16 de referencia (top-1 del 76,92 % en WikiText-2 frente al 97,20 % de la cuantizacion a 8 bits del mismo autor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3) con qk layernorm y GQA (32 cabezas Q, 8 cabezas KV) |
| Parametros totales | 4,0B (base); 3,6B sin embeddings |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 3 bits afines mixtos: atencion 3-bit group_size=64, MLP 3-bit group_size=128, embeddings y lm_head ligados 4-bit group_size=128, RMSNorm en BF16; menos de 4,5 bits por peso |
| Idiomas soportados | No disponibles en la ficha del modelo cuantizado; el Qwen3 base se preentreno en 119 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (biblioteca mlx, no ejecutable directamente con transformers) |

## Arquitectura y entrenamiento

Esta ficha corresponde a una conversion de pesos, no a un entrenamiento nuevo. Los pesos provienen del checkpoint `906bfd4b4dc7` de Qwen/Qwen3-4B-Base, un modelo denso de 4,0B parametros con 36 capas y atencion con query-key layernorm. La cuantizacion MLX usa pesos de grupo con escalas y biases afines; segun la model card, el esquema es "OBS/GPTQ" con asignacion diferenciada de precision por grupo de capas. El tamano de los archivos es de 1,713 GB frente a los 2,482 GB de la variante de 4 bits y los 4,274 GB de la de 8 bits del mismo autor.

Segun la documentacion heredada de Qwen3, el modelo base se preentreno en tres etapas con 36 billones de tokens y 119 idiomas, extendiendo la secuencia hasta 32k tokens en la tercera etapa. No se documenta RLHF ni DPO para esta variante base, ya que se trata de un modelo preentrenado, no ajustado a instrucciones. Tampoco se documenta decodificacion especulativa ni atencion lineal. Los parametros ajustados por scaling law (scheduler de learning rate y tamano de batch) se aplican al modelo original, no a esta cuantizacion.

## Capacidades

- Generacion de texto autoregresiva y continuacion de secuencias; es un modelo base, no un modelo instruct, por lo que no incorpora un formato de chat ni etiquetas think.
- Modelado de lenguaje y conocimiento general, heredado del corpus de 36 billones de tokens y 119 idiomas.
- Capacidades de razonamiento STEM, codigo y logica reforzadas en la segunda etapa de preentrenamiento, aunque sin ajuste posterior a instrucciones.
- Ventana de contexto de 32.768 tokens para tareas de resumen, generacion condicionada y analisis de documentos largos.
- Multilingue por construccion del corpus del modelo base; la ficha no certifica un listado concreto de idiomas.
- No dispone de vision, audio, tool calling ni modo de razonamiento explicito (es el checkpoint Base, no el Qwen3-4B instruct).

## Casos de uso

- Prototipos locales en Mac con memoria limitada: la cuantizacion de 1,7 GB permite cargar el modelo y un contexto moderado en equipos con 8-16 GB de memoria unificada, usando `mlx_lm.generate`. Adecuado porque el peso de 4 bits (2,482 GB) consume casi un gigabyte mas.
- Continuacion de texto y generacion de prompts de prueba en desarrollo: el modelo base puede usarse como motor de completados para evaluar ideas o generar corpus sintetico sin depender de servidores GPU.
- Clasificacion y extraccion de informacion sobre textos largos: los 32.768 tokens de contexto permiten pasar documentos completos en modo few-shot y extraer resumenes o etiquetas en un pipeline offline.
- Generacion de codigo en entornos sin GPU dedicada: al ser un modelo base, debe usar formato de completado natural (docstring previo al cuerpo) en lugar de instrucciones conversacionales; применяется en complementos locales de editor.
- Evaluacion comparativa de tecnicas de cuantizacion: las metricas de divergencia KL y acuerdo top-1 publicadas en la ficha (0,219173 y 76,92 % en WikiText-2 frente a 0,027769 y 91,50 % en 4 bits) hacen de este modelo un banco de pruebas controlado para estudiar el impacto de bajar de 4 bits.
- Generacion de datos sinteticos para ajustes posteriores: el modelo puede completar plantillas y producir pares de texto en lotes en CPU/GPU unificada de Apple, sirviendo como profesor barato en procesos de destilacion.
- Ejecucion en dispositivos con restricciones fuertes de memoria: al ocupar 1,713 GB, cabe en particiones de memoria donde los modelos de 4 bits no dejan sitio para el cache KV de 32k tokens.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion frente a la referencia PyTorch BF16 (8 bits evaluado en fp16) en WikiText-2 (80x512) y prosa reservada (40x512), con decodificacion greedy en mlx-lm; la comprobacion de completado en BF16 es 7/7. No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit (esta ficha) | 1,713 | 0,219173 | 76,92 % | 0,173488 | 78,52 % |
| Xylolabs MLX 4-bit | 2,482 | 0,027769 | 91,50 % | 0,020365 | 92,55 % |
| Xylolabs MLX 6-bit | 3,366 | 0,004360 | 96,69 % | 0,003641 | 97,08 % |
| Xylolabs MLX 8-bit | 4,274 | 0,002198 | 97,20 % | 0,002210 | 97,24 % |

## Requisitos de hardware

- VRAM/memoria para pesos: 1,713 GB en formato MLX safetensors; el repositorio completo ocupa 1,7 GB.
- Memoria adicional para cache KV: no se ha publicado medicion; el contexto de 32.768 tokens con GQA (8 cabezas KV) implica un cache no despreciable que conviene dimensionar en la practica.
- Aceleradores: cualquier Mac con Apple Silicon (M1 o posterior) mediante MLX. No hay ruta de ejecucion directa con CUDA descrita en la ficha, porque los pesos estan en formato MLX.
- Cabe en consumer hardware: si, en Mac de 8 GB de memoria unificada es user viable para contextos reducidos.
- Opciones de despliegue: `mlx-lm` (unica documentada: `pip install -U mlx-lm` y `mlx_lm.generate --model Xylolabs/Qwen3-4B-Base-MLX-3bit --prompt "Hello"`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Fidelidad (WikiText-2 KL) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| Xylolabs/Qwen3-4B-Base-MLX-3bit | 4,0B (3,6B no embedding) | 32.768 | 3 bits, 1,713 GB | 0,219173 | Apache 2.0 | HF, biblioteca mlx |
| Xylolabs/Qwen3-4B-Base-MLX-4bit | 4,0B | 32.768 | 4 bits, 2,482 GB | 0,027769 | Apache 2.0 | HF, biblioteca mlx |
| Qwen/Qwen3-4B-Base | 4,0B (3,6B no embedding) | 32.768 | BF16 (peso completo) | referencia | Apache 2.0 | HF, transformers |
| Xylolabs/Qwen3-4B-Base-MLX-8bit | 4,0B | 32.768 | 8 bits, 4,274 GB | 0,002198 | Apache 2.0 | HF, biblioteca mlx |

La variante de 3 bits reduce el peso un 31 % frente a la de 4 bits, pero multiplica por casi 8 la divergencia KL en WikiText-2; la caida de acuerdo top-1 es de 14,58 puntos porcentuales.

## Limitaciones y advertencias

- Degradacion de fidelidad notable: acuerdo top-1 del 76,92 % en WikiText-2 y 78,52 % en prosa reservada frente a la referencia; no es adecuado para tareas que toleren poca deriva generativa (codigo de produccion, extraccion exacta).
- Modelo base sin ajuste a instrucciones: no responde a formatos de chat, no tiene etiquetas think ni salida estructurada por defecto; requiere prompting de completado.
- Riesgo de alucinacion acentuado por la cuantizacion a 3 bits, especialmente en contextos largos.
- Potencial sesgo heredado del corpus de 36 billones de tokens y 119 idiomas del Qwen3 base; no se han publicado evaluaciones de sesgo especificas de esta cuantizacion.
- Restriccion de ejecucion: los pesos MLX no se cargan con transformers, vLLM ni llama.cpp; solo mlx-lm en Apple Silicon. No es desplegable en GPU NVIDIA/AMD sin reconversion.
- Algunos grupos usan group_size=64 (atencion), lo que puede afectar al soporte de kernels y a la portabilidad fuera de MLX.
- Sin informacion de evaluacion de rendimiento por tarea (benchmarks 0-shot) en la ficha; las metricas publicadas miden fidelidad, no calidad final.
- Licencia Apache 2.0: permite uso comercial con atribucion y avisos; conserva las obligaciones de la licencia del modelo original Qwen3-4B-Base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-3bit
- Model card del modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-base-mlx-3bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-8bit
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-3bit/blob/main/BENCHMARKS.md
- Qwen3 Technical Report (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Grafica de KL media: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-3bit/resolve/main/accuracy-mean-kl-dark.png
- Grafica de acuerdo top-1: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-3bit/resolve/main/accuracy-top1-dark.png
