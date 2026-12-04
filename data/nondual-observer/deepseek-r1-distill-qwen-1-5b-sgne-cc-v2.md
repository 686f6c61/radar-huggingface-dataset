# Nondual-Observer/DeepSeek-R1-Distill-Qwen-1.5B-SGNE-CC-v2

## Resumen

DeepSeek-R1-Distill-Qwen-1.5B-SGNE-CC-v2 es un checkpoint de pesos editados construido sobre el modelo destilado deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, desarrollado por Igor M. Zhuk bajo el perfil Nondual-Observer. No se trata de un reentrenamiento ni de un fine-tuning convencional: el autor aplica una tecnica de edicion en el espacio de pesos denominada SGNE-CC v2 (Spherical Gated Norm-preserving Edit, Column-Constrained), materializada en un parche de 603 KB que se suma al checkpoint original en BF16. El resultado se distribuye como un repositorio listo para ejecutar con transformers y vLLM.

El modelo hereda la arquitectura Qwen2 del destilado de DeepSeek-R1, con 1.777.088.000 parametros y una ventana de contexto de 32.768 tokens segun los ejemplos de despliegue de la model card. Su proposito es mejorar el razonamiento y la generacion de codigo del modelo base sin cambiar el numero de parametros ni requerir infraestructura adicional, manteniendo las capacidades multilingues en ingles, chino y ruso.

La relevancia actual reside en que demuestra una via de optimizacion de bajo coste (un parche de menos de 1 MB frente a un checkpoint de 3,6 GB) que produce ganancias medibles en benchmarks como MATH-500 y MBPP en modo greedy, ademas de reducir drasticamente el numero de respuestas sin cierre de razonamiento. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only, heredada del destilado DeepSeek-R1) |
| Parametros totales | 1.777.088.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun ejemplo de despliegue con max-model-len) |
| Tipos de cuantizacion | no disponible en la model card; el checkpoint se distribuye en BF16 |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors) y parche .npz (FINAL_SGNE_CC_V2_205_PATCH.npz, 603 KB) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de la familia Qwen2 con 1.777 millones de parametros, destilado por DeepSeek a partir de su modelo de razonamiento R1. Sobre esa base, el autor no realiza un entrenamiento adicional con descenso de gradiente clasico: aplica una edicion en el espacio de pesos llamada SGNE-CC v2, descrita como Spherical Gated Norm-preserving Edit, Column-Constrained, que modifica selectivamente componentes de los pesos preservando la norma y aplicando una restriccion por columnas.

El parche resultante ocupa 603 KB y se puede aplicar de forma reproducible mediante el script apply_sgne_cc_v2_205_to_safetensors.py, con verificacion SHA-256 del checkpoint base, del parche y del checkpoint parcheado. La model card no detalla el volumen de tokens de entrenamiento ni la composicion del dataset, ya que no se trata de un entrenamiento supervisado sino de una transformacion de pesos. El marco teorico subyacente se presenta en los preprints DOT (Distinction Observable Theory) y en el articulo combinado SGNE-CC v1 + v2. El modelo funciona directamente con decodificacion greedy (T = 0, presence_penalty = 0) y con muestreo (T = 0.6, top_p = 0.95, o T = 0.3) sin necesidad de cambios en el codigo de inferencia.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredados del destilado de DeepSeek-R1, con emision de cadenas de razonamiento mediante etiquetas think.
- Resolucion de problemas matematicos: mejora de +11,0 pp en MATH-500 en modo greedy respecto al modelo base.
- Generacion de codigo: soporte para tareas tipo HumanEval y MBPP, con mejora de +14,2 pp en MBPP greedy.
- Razonamiento cientifico y de sentido comun: evaluado en ARC-Challenge con mejora de +6,7 pp en greedy.
- Reduccion de respuestas truncadas o sin cierre de razonamiento: en MATH-500 greedy pasa de 139 a 16 respuestas sin etiqueta de cierre.
- Capacidades multilingues en ingles, chino y ruso.
- Compatibilidad directa con transformers, vLLM y text-generation-inference (tag endpoints_compatible).
- No se documenta soporte explicito de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Tutoria matematica automatizada: el modelo puede resolver problemas de competicion paso a paso con cadenas de razonamiento mas cortas y con mayor tasa de cierre, lo que reduce costes de inferencia en plataformas educativas.
- Generacion de codigo en pipelines de CI/CD: su mejora en MBPP greedy y su compatibilidad con vLLM permiten integrarlo como generador de parches o tests en entornos de integracion continua con requisitos de latencia moderados.
- Asistente de razonamiento en entornos con GPU de gama media: con 1.777 millones de parametros en BF16 cabe en GPUs consumer de 8-12 GB, lo que habilita despliegues locales para prototipado.
- Analisis de problemas cientificos de opcion multiple: su rendimiento en ARC-Challenge lo hace util para clasificacion razonada de preguntas cientificas en ingles.
- Procesamiento de documentacion tecnica multilingue: al cubrir en, zh y ru, puede emplearse para resumir o responder preguntas sobre documentacion en esos tres idiomas.
- Investigacion en edicion de pesos: el parche reproducible y los hashes SHA-256 permiten replicar experimentos de weight-space programming y comparar el efecto de la edicion frente al modelo base.
- Despliegue en entornos con recursos limitados: al mantener el tamano del checkpoint base y solo anadir un parche de 603 KB, es adecuado para equipos que quieran mejorar el razonamiento sin ampliar infraestructura.

## Benchmarks y rendimiento

Resultados publicados en la model card (BF16, limite de generacion de 32.768 tokens, presence_penalty = 0). C = correctas, W = incorrectas, No think = respuestas sin etiqueta de cierre.

| Benchmark (N) | Modo | Base: precision (C / W / No think) · Tok | SGNE-CC v2: precision (C / W / No think) · Tok | Ganancia / perdida (p) |
|---|---|---|---|---|
| MATH-500 (500) | Greedy (T = 0) | 65,4% (327 / 34 / 139) · 11,0k | 76,4% (382 / 102 / 16) · 4,7k | +11,0 pp (+74 / -19, p = 7,72e-9) |
| MATH-500 (500) | Sampling (T = 0.6) | 80,0% (400 / 85 / 15) · 5,8k | 82,0% (410 / 88 / 2) · 4,3k | +2,0 pp (+33 / -23, p = 0,2288) |
| MBPP (120) | Greedy (T = 0) | 53,3% (64 / 11 / 45) · 13,1k | 67,5% (81 / 32 / 7) · 3,6k | +14,2 pp (+21 / -4, p = 9,11e-4) |
| MBPP (120) | Sampling (T = 0.6) | 67,5% (81 / 35 / 4) · 4,8k | 64,2% (77 / 43 / 0) · 2,2k | -3,3 pp (+7 / -11, p = 0,4807) |
| HumanEval (164) | Greedy (T = 0) | 52,4% (86 / 15 / 63) · 13,8k | 53,7% (88 / 59 / 17) · 6,2k | +1,2 pp (+20 / -18, p = 0,8714) |
| HumanEval (164) | Sampling (T = 0.6) | 65,9% (108 / 49 / 7) · 5,8k | 68,9% (113 / 49 / 2) · 3,3k | +3,0 pp (+16 / -11, p = 0,4421) |
| ARC-Challenge (150) | Greedy (T = 0) | 52,7% (79 / 37 / 34) · 7,7k | 59,3% (89 / 61 / 0) · 0,8k | +6,7 pp (+28 / -18, p = 0,1839) |
| ARC-Challenge (150) | Sampling (T = 0.6) | 57,3% (86 / 63 / 1) · 1,5k | 56,7% (85 / 65 / 0) · 1,1k | -0,7 pp (+18 / -19, p = ...) |

Las ganancias mas significativas y estadisticamente robustas se observan en modo greedy sobre MATH-500 y MBPP. En modo sampling las diferencias son menores y no siempre significativas. El modelo tambien reduce de forma consistente el numero de tokens generados y las respuestas sin cierre de razonamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,6 GB solo de pesos, mas overhead de activaciones y cache KV; en la practica se recomienda un minimo de 6-8 GB.
- GPU recomendadas: A100, H100 o L40S para despliegues de produccion con vLLM y contexto completo de 32.768 tokens; RTX 4090 o RTX 3090 para desarrollo y pruebas.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en BF16, y con cuantizacion a 4-8 bits en GPUs de 4-6 GB (la model card no documenta cuantizaciones oficiales).
- Opciones de despliegue: vLLM (vllm serve con max-model-len 32768), transformers con AutoModelForCausalLM en bfloat16 y device_map auto, y text-generation-inference por el tag endpoints_compatible. No se documenta soporte explicito de llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada. La reduccion de tokens generados (por ejemplo, de 11,0k a 4,7k en MATH-500 greedy) sugiere una mejora indirecta del throughput efectivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-1.5B-SGNE-CC-v2 | 1.777 M | 32.768 | Apache 2.0 | Checkpoint editado con parche SGNE-CC v2; mejoras en MATH-500 y MBPP greedy |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1.777 M | 32.768 | Apache 2.0 | Modelo base; referencia directa de la comparativa de benchmarks |
| Qwen3.5-0.8B-SGNE-CC (v1, predecesor del autor) | no disponible | no disponible | no disponible | Version previa de la tecnica sobre una base hibrida distinta |
| Otros destilados de R1 de ~1,5B | no disponible | no disponible | no disponible | No se aportan datos comparativos en la informacion disponible |

La comparativa mas solida disponible es contra el propio modelo base, ya que la model card no incluye tablas frente a otras familias. Cualquier comparacion con modelos de terceros requeriria datos adicionales no presentes en la informacion.

## Limitaciones y advertencias

- La edicion de pesos puede introducir regresiones: en MBPP sampling se observa una perdida de -3,3 pp y en ARC-Challenge sampling de -0,7 pp, por lo que el beneficio depende del modo de decodificacion.
- Varias mejoras no alcanzan significacion estadistica (HumanEval greedy p = 0,8714; ARC-Challenge greedy p = 0,1839), lo que limita la confianza en esos resultados.
- Riesgo de alucinacion inherente a los modelos destilados de razonamiento de 1.777 millones de parametros; no se documentan evaluaciones de factualidad ni de sesgo.
- Cobertura linguistica limitada a en, zh y ru; el rendimiento en castellano no esta evaluado.
- La model card no documenta sesgos conocidos, evaluaciones de seguridad ni comportamiento en dominios sensibles.
- El parche depende de hashes SHA-256 concretos del checkpoint base; aplicar el parche sobre una revision distinta del modelo base puede invalidar la reproducibilidad.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base y de los datasets de destilacion originales antes de un uso comercial a gran escala.
- No se documenta soporte de tool calling, agentes o vision, por lo que no debe asumirse en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nondual-Observer/DeepSeek-R1-Distill-Qwen-1.5B-SGNE-CC-v2
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Preprint combinado SGNE-CC v1 + v2 (Hexagon 2611.00955v1): https://hexagonmath.org/abs/2611.00955v1
- PDF del preprint: https://hexagonmath.org/pdf/2611.00955v1
- Repositorio GitHub del proyecto: https://github.com/Nondual-Observer/deepseek-r1-1.5b-sgne-cc-v2
- Deposito Zenodo v2.0.0: https://doi.org/10.5281/zenodo.24398165
- DOI conceptual Zenodo: https://doi.org/10.5281/zenodo.24398164
- Predecesor v1 en Hugging Face: https://huggingface.co/Nondual-Observer/Qwen3.5-0.8B-SGNE-CC
- Repositorio dna-weight-editing: https://github.com/Nondual-Observer/dna-weight-editing
- DOI del predecesor v1: https://doi.org/10.5281/zenodo.24235218
- Replicacion independiente de Dave Uhlemann: https://doi.org/10.5281/zenodo.24420522
- Catalogo Awesome-Weight-Space-Programming (Boom5426): https://github.com/Boom5426/Awesome-Weight-Space-Programming
- Catalogo Awesome-Weight-Space-Programming (SajjadPSavoji): https://github.com/SajjadPSavoji/awesome-weight-space-programming
- DOT Parte I (Hexagon 2612.00140v1): https://hexagonmath.org/abs/2612.00140v1
- DOT Parte II (Hexagon 2612.00141v1): https://hexagonmath.org/abs/2612.00141v1
- Repositorio DOTheory: https://github.com/Nondual-Observer/DOTheory
- DOI conceptual DOT en Zenodo: https://doi.org/10.5281/zenodo.23481643
- ORCID del autor: https://orcid.org/0009-0003-1670-8388
