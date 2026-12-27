# Xylolabs/Qwen3-1.7B-MLX-3bit

## Resumen

Qwen3-1.7B-MLX-3bit es una version cuantizada a 3 bits del modelo Qwen/Qwen3-1.7B, publicada por Xylolabs en formato MLX para ejecucion en Apple Silicon. El proceso de cuantizacion aplica GPTQ/OBS sobre los pesos originales en BF16, reduciendo el tamano del repositorio a 0,8 GB y el archivo de pesos a unos 0,749 GB (por debajo de 4,5 bits por peso), pensado para entornos con memoria muy limitada.

El modelo base, Qwen3-1.7B, es un transformer causal denso de la generacion Qwen3 con 1,7 mil millones de parametros totales (1,4 mil millones sin contar embeddings), 28 capas, atencion con GQA (16 cabezas Q y 8 KV) y una ventana de contexto de 32.768 tokens. Soporta conmutacion entre modo de razonamiento (thinking) y modo directo dentro del mismo modelo, ademas de tool calling y capacidades multilingues.

La relevancia de esta ficha radica en que ofrece una alternativa muy comprimida y ejecutable en local sobre macOS con `mlx-lm`, con datos de fidelidad frente a la referencia BF16 medidos en KL divergence y acuerdo top-1. El coste de esa compresion es una degradacion apreciable de la precision (acuerdo top-1 en torno al 72-76 %), por lo que resulta adecuada para prototipos, demos y entornos de bajos recursos mas que para tareas que exijan fidelidad alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), atencion con GQA (16 cabezas Q, 8 KV), 28 capas |
| Parametros totales | 1,7 mil millones (1,4 mil millones sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 3 bits afin, con group_size=64 en las proyecciones q/k/v/o y group_size=128 en las proyecciones MLP; embeddings en 4 bits afin (group_size=128); pesos RMSNorm en BF16 |
| Idiomas soportados | 100+ idiomas y dialectos segun la documentacion del modelo base; no se detallan en la model card de esta cuantizacion |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria `mlx`), tamano de repositorio de 0,8 GB |

## Arquitectura y entrenamiento

La cuantizacion se aplica sobre los pesos del modelo base Qwen3-1.7B, que es un transformer causal denso de 28 capas con atencion por grupos (GQA) de 16 cabezas para Q y 8 para KV. El proceso de cuantizacion de Xylolabs emplea un esquema OBS/GPTQ (correccion de error sobre cuantizacion), con un mapa de precision heterogeneo: las proyecciones de atencion (`q`, `k`, `v`, `o`) se cuantizan a 3 bits con grupo de 64, las proyecciones MLP (`gate`, `up`, `down`) a 3 bits con grupo de 128, los embeddings (con lm_head amarrado) a 4 bits con grupo de 128, y los pesos de RMSNorm se mantienen en BF16. Este esquema busca concentrar la penalizacion en las capas mas sensibles.

El modelo base Qwen3-1.7B fue entrenado en dos fases de preentrenamiento y postentrenamiento, e incorpora un mecanismo de conmutacion entre modo thinking y modo no-thinking dentro de un mismo modelo, asi como alineacion de preferencias para instrucciones y role-play. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset. Para la evaluacion de esta cuantizacion, Xylolabs compara la divergencia KL y el acuerdo top-1 frente a la referencia BF16 en WikiText-2, chat en texto plano y prosa reservada.

## Capacidades

- Generacion de texto en modo conversacional y de instrucciones.
- Razonamiento en modo thinking (matematicas, logica, codigo) y modo directo, conmutables dentro del mismo modelo.
- Generacion de codigo y resolucion de problemas de programacion en modo thinking.
- Soporte de tool calling y function calling para agentes en ambos modos.
- Razonamiento multi-paso y uso en flujos de agentes complejos.
- Capacidades multilingues heredadas del base (100+ idiomas y dialectos segun Qwen).
- Alineacion de preferencias para escritura creativa, role-play y dialogos multi-turno.
- Combinacion con el ecosistema `mlx-lm` para ejecucion en Apple Silicon.

## Casos de uso

- Prototipado local en macOS: desarrollo y validacion de prompts y pipelines de generacion con `mlx_lm.generate` en un portatil con Apple Silicon, gracias a que los pesos ocupan unos 0,75 GB.
- Agentes de codigo en memoria limitada: uso en tareas de edicion asistida, generacion de fragmentos y pequeñas ampliaciones de codigo, aprovechando el soporte de tool calling y de modo thinking para planificar pasos.
- Atencion al cliente y dialogos multi-turno de bajo coste: la ventana de 32.768 tokens permite mantener hilos de conversacion largos, aunque la fidelidad reducida limita su uso a entornos de demo o internos.
- Resumen y extraccion de informacion sobre documentos cortos y medianos: agregacion de textos y generacion de resumenes donde se prioriza ejecucion local sin red.
- Generacion de borradores creativos y role-play ligero: el modelo base tiene alineacion de preferencias para escritura y personajes; la cuantizacion lo hace viable en equipos sin GPU discreta.
- Pruebas de evaluacion comparativa de cuantizaciones: este checkpoint sirve para medir el coste de bajar a 3 bits frente a las variantes 4, 6 y 8 bits del mismo autor antes de desplegar en produccion.
- Asistentes locales sin conexion con requisitos de privacidad: despliegue en equipos donde los datos no pueden salir del dispositivo, usando el formato MLX nativo.

## Benchmarks y rendimiento

Datos publicados en la model card frente a la referencia PyTorch BF16 (8 bits evaluado en `fp16`):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 0,749 | 0,379982 | 74,52 % | 0,350496 | 76,42 % | 0,388331 | 72,34 % | 6/7 |
| Xylolabs MLX 8-bit | 1,828 | 0,003646 | 97,16 % | 0,002889 | 97,57 % | 0,003697 | 97,17 % | no disponible |
| Xylolabs MLX 6-bit | 1,504 | 0,005933 | 96,69 % | 0,005041 | 96,99 % | 0,006148 | 96,39 % | 6/7 |
| Xylolabs MLX 4-bit | 0,990 | 0,095176 | 85,87 % | 0,085936 | 87,73 % | 0,095957 | 85,58 % | 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para el modelo base en la informacion disponible.

## Requisitos de hardware

- Peso del checkpoint: aproximadamente 0,749 GB por archivo de pesos en el cuantizado 3 bits (repositorio total 0,8 GB).
- Ejecucion: formato MLX orientado a Apple Silicon (unified memory), por lo que el modelo puede ejecutarse en Mac con Apple Silicon sin GPU discreta.
- VRAM/memoria estimada: al no haber GPU estabilizada, la memoria necesaria es aproximadamente el tamano de pesos mas la cache KV; con contexto corto cabe en cualquier chip M de Apple Silicon; con contexto de 32.768 tokens la cache KV crece y rebasa el presupuesto de equipos con poca memoria.
- GPU NVIDIA: no disponible con esta libreria; para GPUs NVIDIA seria necesario otro formato (GGUF, safetensors cuantizado en transformers, etc.).
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), framework `mlx` de Apple; integracion documentada en el Model Zoo de Xylolabs.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Nivel de cuantizacion: por debajo de 4,5 bits por peso, orientado explicitamente a usos con memoria limitada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3-1.7B-MLX-3bit (este modelo) | 1,7B | 32.768 | MLX safetensors 3 bits | Apache 2.0 | Hugging Face, 463 descargas |
| Xylolabs Qwen3-1.7B-MLX-4bit | 1,7B | 32.768 | MLX safetensors 4 bits | Apache 2.0 | Hugging Face |
| Xylolabs Qwen3-1.7B-MLX-8bit | 1,7B | 32.768 | MLX safetensors 8 bits | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,7B | 32.768 | Safetensors BF16 | Apache 2.0 | Hugging Face |

El compromiso clave esta en la fidelidad: la version 3 bits reduce el tamano a 0,749 GB (frente a 1,828 GB en 8 bits) a costa de caer de un 97,16 % a un 74,52 % de acuerdo top-1 en WikiText-2. La alternativa 4 bits (0,990 GB) logra un 85,87 % de acuerdo top-1, por lo que solo compensa bajar a 3 bits cuando el presupuesto de memoria sea realmente restrictivo.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada notablemente la precision: agreement top-1 del 74,52 % en WikiText-2 y divergencia KL de 0,379982 frente a 0,003646 del 8-bit. No es recomendable para tareas de alta fidelidad.
- El modo thinking puede generar cadenas de razonamiento largas; en 3 bits la propagacion de errores puede ser mayor y conviene validar la salida antes de usarla en produccion.
- Riesgo de alucinacion presente como en cualquier modelo de este tamano, agravado por la cuantizacion.
- La model card no detalla idiomas especificos cubiertos por esta version; el soporte multilingue se hereda del base, pero sin evaluacion directa.
- Requiere el ecosistema MLX y macOS/Apple Silicon; no es compatible directamente con vLLM, llama.cpp o TGI.
- Posible necesidad de ajustar `presence_penalty` (la documentacion del base recomienda 1,5) para evitar repeticiones sin fin.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta version.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-8bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-1.7b-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-3bit/blob/main/BENCHMARKS.md
- Blog Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion Qwen: https://qwen.readthedocs.io/en/latest/
- Paper arXiv: https://arxiv.org/abs/2505.09388
