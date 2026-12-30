# Xylolabs/Qwen3-8B-MLX-3bit

## Resumen
Xylolabs/Qwen3-8B-MLX-3bit es una cuantizacion en formato MLX de 3 bits del modelo Qwen3-8B de Alibaba Qwen, publicada por Xylolabs para su uso en Apple Silicon con memoria limitada. Se trata de un transformer causal denso de 8,2 mil millones de parametros, con ventana de contexto nativa de 32.768 tokens ampliable hasta 131.072 mediante YaRN.
El repositorio ocupa 4,4 GB (4,419 GB segun la model card, con 4,32 bits por peso) y emplea cuantizacion afin de grupo 64 con ajuste OBS/GPTQ, en lugar de la cuantizacion por redondeo simple (RTN). La model card publica metricas de fidelidad frente al modelo BF16 de referencia: divergencia KL de 0,115225 en WikiText-2 y 86,42 % de acuerdo top-1, lo que sitúa esta variante por debajo de las versiones de 4, 6 y 8 bits del mismo autor en cuanto a precision, pero con un requisito de memoria inferior.
Es relevante porque permite ejecutar un modelo de 8B con capacidad de razonamiento y agentes en Macs de gama de consumo, mediante mlx-lm, siempre que se acepte una perdida de fidelidad notable respecto del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (base Qwen3-8B), 36 capas, GQA con 32 cabezas de consulta y 8 de clave/valor |
| Parametros totales | 8,2 B (6,95 B sin embeddings) segun la model card de Qwen3-8B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 tokens con YaRN |
| Tipos de cuantizacion | 3-bit MLX affine (group size 64) con OBS/GPTQ; mapa de precision mixta: atencion y capas sensibles 4-bit/3-bit, proyecciones MLP 3-bit, embeddings y LM head 6-bit, RMSNorms en BF16 |
| Idiomas soportados | No disponible en la model card de la cuantizacion; el modelo base Qwen3 declara mas de 100 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (library_name: mlx); 4,419 GB, 4,32 bits por peso |

## Arquitectura y entrenamiento
La arquitectura corresponde al modelo base Qwen3-8B de Alibaba Qwen: un transformer causal denso con 36 capas, Grouped Query Attention (32 cabezas Q / 8 KV), 8,2 B de parametros totales y 6,95 B sin contar embeddings. El entrenamiento original consta de fase de preentrenamiento y fase de postentrenamiento, e incluye soporte de doble modo (modo pensamiento y modo sin pensamiento) dentro del mismo modelo, ademas de entrenamiento orientado a capacidades de agente. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el detalle de las etapas de alineacion (RLHF/DPO).
La capa especifica de este repositorio es la cuantizacion: se ha partido del commit fijado `b968826d9c46` de Qwen/Qwen3-8B y se han generado pesos MLX afin de 3 bits con tamano de grupo 64, aplicando optimizacion OBS/GPTQ. La precision no es uniforme: las proyecciones MLP (gate/up/down_proj) quedan en 3 bits, la atencion y las capas sensibles iniciales y finales en mezcla de 4 y 3 bits, los embeddings y la LM head en 6 bits, y las RMSNorms en BF16. El autor publica divergencia KL y acuerdo top-1 frente al BF16 de referencia, pero no datos de entrenamiento adicional ni de calibracion.

## Capacidades
- Generacion de texto conversacional en modo estandar y en modo razonamiento, con conmutacion entre ambos modos en el mismo modelo.
- Razonamiento logico, matematicas y generacion de codigo en modo pensamiento (etiquetas think gestionadas por la plantilla del modelo base).
- Soporte de tool calling y function calling en ambos modos, orientado a integracion con herramientas externas.
- Capacidades de agente, incluyendo tareas de varios pasos con invocacion a herramientas.
- Multilingue: el modelo base declara soporte de mas de 100 idiomas y dialectos, con instrucciones multilingues y traduccion.
- Seguimiento de instrucciones y alineacion con preferencias humanas (escritura creativa, role-play, dialogo multi-turno) segun la model card del modelo base.
- Ejecucion en Apple Silicon mediante la libreria mlx-lm (generacion, chat y carga de pesos MLX cuantizados).

## Casos de uso
- Asistente de chat local en un Mac: usar `mlx_lm.generate` o la API de chat de mlx-lm para conversaciones multi-turno en local, con 32.768 tokens de contexto nativo, sin depender de GPU NVIDIA ni de servicios en la nube.
- Prototipado de agentes con herramientas en estacion de trabajo: el modelo soporta tool calling y razonamiento en varios pasos, por lo que se puede conectar a funciones locales (shell, busqueda de archivos, APIs internas) en un entorno de desarrollo sobre Apple Silicon.
- Generacion y revision de codigo en local: tareas de autocompletado, explicacion de fragmentos y refactorizacion de pequenos modulos, aceptando que la cuantizacion de 3 bits degrada la fidelidad frente al BF16 (86,42 % de acuerdo top-1 en WikiText-2).
- Traduccion y procesamiento multilingue de documentos: el modelo base admite mas de 100 idiomas; el contexto de 32.768 tokens permite procesar articulos o informes completos en una sola pasada.
- Razonamiento matematico y analisis de problemas con modo pensamiento: activando el modo de razonamiento del modelo base se pueden resolver problemas con pasos intermedios y comprobar resultados, en escenarios donde la precision no sea critica.
- Evaluacion comparativa de cuantizaciones: sirve como punto de la curva de compromiso tamano/precision (junto con las variantes de 4, 6 y 8 bits del mismo autor) para decidir que formato desplegar en funcion de la memoria disponible.
- Clasificacion y extraccion de informacion en lotes locales: resumen de correos, extraccion de campos estructurados y etiquetado de textos en una maquina de escritorio, con throughput moderado y sin coste de API.

## Benchmarks y rendimiento
La informacion disponible solo aporta metricas de fidelidad de la cuantizacion frente a Qwen/Qwen3-8B en BF16 (step=1024), no resultados en benchmarks estandar como MMLU, HumanEval o GSM8K.

| Modelo | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,703 | 0,000602 | 98,82 | 0,000502 | 99,06 |
| Xylolabs MLX 6-bit | 6,655 | 0,002370 | 97,91 | 0,001966 | 98,27 |
| Xylolabs MLX 4-bit | 4,717 | 0,051408 | 89,49 | 0,041108 | 91,87 |
| Xylolabs MLX 3-bit | 4,419 | 0,115225 | 86,42 | 0,096281 | 87,94 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM/unified memory estimada para inferencia: los pesos ocupan 4,419 GB; con overhead de ejecucion y cache KV para contexto largo se recomienda al menos 6-8 GB de memoria unificada. Con 131.072 tokens de contexto la cache KV (8 cabezas KV por capa, 36 capas) crece de forma considerable y exige mas memoria.
- GPU recomendadas: la libreria mlx es especifica de Apple Silicon, por lo que el despliegue esperado es en chips de la serie M (M1/M2/M3/M4 y variantes Pro/Max/Ultra). No hay soporte documentado en la informacion disponible para A100, H100 o RTX 4090 con este formato de pesos.
- Cabida en GPU de consumo: si, en Macs con 8 GB o mas de memoria unificada; en 16 GB o 32 GB queda margen para contextos largos y otras aplicaciones.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`), y las herramientas de la libreria mlx. No aplica vLLM, TGI ni llama.cpp para estos pesos MLX; para esos motores habria que usar el modelo base o una cuantizacion GGUF del mismo.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-MLX-3bit | 8,2 B denso | 32.768 nativos / 131.072 con YaRN | MLX 3-bit afin | 4,419 GB | Apache 2.0 | Hugging Face (1002 descargas) |
| Xylolabs/Qwen3-8B-MLX-4bit | 8,2 B denso | 32.768 nativos / 131.072 con YaRN | MLX 4-bit afin | 4,717 GB | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-8B-MLX-6bit | 8,2 B denso | 32.768 nativos / 131.072 con YaRN | MLX 6-bit afin | 6,655 GB | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-8B-MLX-8bit | 8,2 B denso | 32.768 nativos / 131.072 con YaRN | MLX 8-bit afin | 8,703 GB | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (base BF16) | 8,2 B denso | 32.768 nativos / 131.072 con YaRN | safetensors BF16 | no disponible | Apache 2.0 | Hugging Face |

La variante de 4 bits ocupa solo 0,298 GB mas pero reduce la divergencia KL de 0,115 a 0,051 y sube el acuerdo top-1 de 86,42 % a 89,49 % en WikiText-2; la de 6 bits practicamente elimina la perdida (KL 0,00237). Comparativas con modelos de otros autores o con cuantizaciones GGUF: no disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Degradacion de precision: con 3 bits y 4,32 bpw, el acuerdo top-1 frente al BF16 cae al 86,42 % en WikiText-2 y al 87,94 % en held-out, con divergencia KL de 0,115 y 0,096 respectivamente. No es recomendable como sustituto del modelo original en tareas sensibles a la exactitud sin validacion previa.
- Formato exclusivo de Apple Silicon: los pesos son MLX, por lo que no se pueden cargar directamente con transformers, vLLM, llama.cpp, Ollama o TGI.
- Memoria y contexto: con 131.072 tokens de contexto la cache KV puede agotar la memoria unificada de equipos con 16 GB o menos.
- Riesgo de alucinacion: como todo modelo generativo, especialmente en un contexto de cuantizacion agresiva; los errores se acentuan en matematicas y codigo.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; el modelo hereda los del dataset de entrenamiento de Qwen3-8B, que no se detalla.
- Idiomas: la cuantizacion no declara lista propia de idiomas; el soporte multilingue (mas de 100) corresponde al modelo base y su calidad tras cuantizar a 3 bits no esta medida en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial, pero conviene conservar los avisos de atribucion tanto de Xylolabs como de Qwen.
- Variante 3-bit etiquetada por el autor como indicada para entornos con memoria limitada; la recomendacion implicita es preferir 4 bits o mas cuando haya memoria suficiente.
- Modelo creado el 5 de diciembre de 2026 y actualizado el 28 de diciembre de 2026: la model card contiene solo la informacion citada, sin resultados de benchmarks estandar ni detalle del proceso de calibracion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-4bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-8b-mlx-3bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark completo de cuantizaciones (BENCHMARKS.md): https://huggingface.co/Xylolabs/Qwen3-8B-MLX-3bit/blob/main/BENCHMARKS.md
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat Qwen: https://chat.qwen.ai/
- Paper arXiv 2309.00071: https://arxiv.org/abs/2309.00071
- Paper arXiv 2505.09388: https://arxiv.org/abs/2505.09388
