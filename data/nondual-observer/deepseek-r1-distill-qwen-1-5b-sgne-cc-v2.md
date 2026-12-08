# Nondual-Observer/DeepSeek-R1-Distill-Qwen-1.5B-SGNE-CC-v2

## Resumen

DeepSeek-R1-Distill-Qwen-1.5B-SGNE-CC-v2 es un checkpoint derivado del modelo de razonamiento DeepSeek-R1-Distill-Qwen-1.5B, publicado por el investigador independiente Igor M. Zhuk bajo el alias Nondual-Observer. No se trata de un reentrenamiento ni de un fine-tuning convencional: el autor aplica una edicion en el espacio de pesos denominada SGNE-CC v2 (Spherical Gated Norm-preserving Edit, Column-Constrained), materializada en un parche NPZ de 603 KB que se suma a los pesos BF16 originales. El resultado se distribuye como checkpoint listo para ejecutar en transformers y vLLM.

El modelo hereda la arquitectura Qwen2 del base (transformer decoder-only denso, 1.777 millones de parametros, contexto de 32.768 tokens) y las capacidades de razonamiento del destilado de DeepSeek-R1, con soporte de etiquetas think para cadenas de razonamiento. La propuesta del autor es que una intervencion quirurgica sobre los pesos puede mejorar la precision en matematicas y codigo y reducir drastamente los tokens generados, sin necesidad de reentrenar.

Es relevante ahora porque se enmarca en la linea emergente de weight-space programming: ediciones de bajo coste computacional sobre modelos abiertos. No obstante, la licencia es estrictamente no comercial (dot-sgne-non-commercial-research-1.0), el modelo tiene un volumen de descargas muy bajo (659) y cero likes, y las cifras de mejora proceden unicamente del autor, sin replicacion independiente de los benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) |
| Parametros totales | 1.777.088.000 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (limite de generacion indicado por el autor) |
| Tipos de cuantizacion | BF16 (checkpoint publicado); cuantizaciones GGUF/AWQ no disponibles en la informacion |
| Idiomas soportados | en, zh, ru |
| Licencia | dot-sgne-non-commercial-research-1.0 (solo investigacion, no comercial) |
| Formato de pesos | safetensors (BF16) + parche NPZ de 603 KB |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base DeepSeek-R1-Distill-Qwen-1.5B: un transformer decoder-only denso de la familia Qwen2 con 1.777 millones de parametros. El autor no reentrena el modelo; en su lugar aplica SGNE-CC v2, una edicion en el espacio de pesos que, segun la model card, preserva la norma y actua de forma restringida por columnas (de ahi "Spherical Gated Norm-preserving Edit, Column-Constrained"). El parche se distribuye como FINAL_SGNE_CC_V2_205_PATCH.npz y puede aplicarse de forma reproducible sobre los safetensors oficiales mediante un script incluido, con hashes SHA-256 publicados para base, parche y resultado.

No hay informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre fases de RLHF o DPO especificas de esta edicion, porque no hubo entrenamiento adicional: la intervencion es puramente sobre pesos. El modelo base, DeepSeek-R1-Distill-Qwen-1.5B, si procede de un destilado de DeepSeek-R1 sobre Qwen2, con razonamiento en etiquetas think. El autor declara que el checkpoint funciona directamente en decodificacion greedy (T = 0, presence_penalty = 0) y en muestreo (T = 0.6, top_p = 0.95, o T = 0.3), sin cambios en el codigo de inferencia ni penalizaciones de repeticion.

## Capacidades

- Generacion de texto y razonamiento multi-paso mediante cadenas de razonamiento con etiquetas think.
- Razonamiento matematico (benchmark MATH-500 reportado por el autor).
- Generacion de codigo (MBPP y HumanEval reportados por el autor).
- Razonamiento de sentido comun y preguntas de opcion multiple (ARC-Challenge).
- Conversacion multi-turno en ingles, chino y ruso.
- Compatible con text-generation-inference y endpoints compatibles.
- No se documenta soporte de tool calling, function calling ni uso como agente en la informacion disponible.
- No se documenta vision, audio ni otras modalidades.

## Casos de uso

- Investigacion en weight-space programming: reproducir la edicion SGNE-CC v2 aplicando el parche NPZ sobre los safetensors oficiales y verificar los hashes SHA-256 publicados, como base para estudiar tecnicas de edicion de pesos sin reentrenamiento.
- Razonamiento matematico de bajo coste: usar el modelo en modo greedy para problemas tipo MATH-500, donde el autor reporta 76,4% de precision con un consumo medio de 4,7k tokens, lo que reduce coste frente al base.
- Generacion de codigo asistida en entornos de investigacion: el modelo reporta 67,5% en MBPP en modo greedy, adecuado para prototipado de funciones y scripts en pipelines internos no comerciales.
- Despliegue en hardware modesto: con 1.777 millones de parametros en BF16 cabe en GPUs de consumo, lo que permite experimentar con razonamiento en una sola GPU.
- Evaluacion comparativa de tecnicas de edicion: servir como referencia para contrastar SGNE-CC v2 frente al base DeepSeek-R1-Distill-Qwen-1.5B en los mismos benchmarks y configuraciones de decodificacion.
- Experimentos multilingues limitados: conversacion y razonamiento en ingles, chino y ruso en contextos de investigacion academica.
- Analisis de eficiencia de tokens: estudiar la reduccion de longitud de generacion (de 11,0k a 4,7k tokens en MATH-500 greedy) como caso de optimizacion de inferencia.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (BF16, limite de generacion de 32.768 tokens, presence_penalty = 0). La columna "C / W / No think" indica aciertos, fallos y respuestas sin cierre de etiqueta think.

| Benchmark (N) | Modo | Base: precision · tokens | SGNE-CC v2: precision · tokens | Diferencia (p) |
|---|---|---|---|---|
| MATH-500 (500) | Greedy (T = 0) | 65,4% · 11,0k | 76,4% · 4,7k | +11,0 pp (p = 7,72e-9) |
| MATH-500 (500) | Sampling (T = 0.6) | 80,0% · 5,8k | 82,0% · 4,3k | +2,0 pp (p = 0,2288) |
| MBPP (120) | Greedy (T = 0) | 53,3% · 13,1k | 67,5% · 3,6k | +14,2 pp (p = 9,11e-4) |
| MBPP (120) | Sampling (T = 0.6) | 67,5% · 4,8k | 64,2% · 2,2k | -3,3 pp (p = 0,4807) |
| HumanEval (164) | Greedy (T = 0) | 52,4% · 13,8k | 53,7% · 6,2k | +1,2 pp (p = 0,8714) |
| HumanEval (164) | Sampling (T = 0.6) | 65,9% · 5,8k | 68,9% · 3,3k | +3,0 pp (p = 0,4421) |
| ARC-Challenge (150) | Greedy (T = 0) | 52,7% · 7,7k | 59,3% · 0,8k | +6,7 pp (p = 0,1839) |
| ARC-Challenge (150) | Sampling (T = 0.6) | 57,3% · 1,5k | 56,7% · no disponible | no disponible |

Las mejoras mas solidas estadisticamente son MATH-500 greedy y MBPP greedy; el resto de diferencias no alcanzan significacion con los tamanos de muestra empleados. No hay resultados de MMLU, GSM8K ni otros benchmarks en la informacion disponible, ni replicaciones independientes de estas cifras.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 3,6 GB de pesos mas overhead de activaciones y cache KV; en la practica unos 4-6 GB para contexto moderado y mas para los 32.768 tokens completos.
- GPU recomendadas: cualquier GPU con 8 GB o mas en BF16; A100, H100 o L40S para mayor throughput y contexto largo.
- Cabe en GPU de consumo: si, por ejemplo RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090.
- Opciones de despliegue: transformers (AutoModelForCausalLM con torch_dtype bfloat16), vLLM (vllm serve con --max-model-len 32768) y text-generation-inference segun los tags del repositorio. Soporte GGUF/llama.cpp/Ollama no confirmado en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-1.5B-SGNE-CC-v2 | 1,777B | 32.768 | No comercial (dot-sgne) | Edicion de pesos; mejoras reportadas por el autor |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,777B | 32.768 | MIT (modelo base) | Referencia frente a la que se miden las mejoras |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Apache 2.0 | Alternativa generalista de tamano similar |
| Nondual-Observer/Qwen3.5-0.8B-SGNE-CC | no disponible | no disponible | no disponible | Predecesor del autor (v1) sobre Qwen3.5-0.8B |

## Limitaciones y advertencias

- Licencia estrictamente no comercial (dot-sgne-non-commercial-research-1.0): no apta para uso en produccion comercial sin autorizacion.
- Las mejoras de benchmarks proceden unicamente del autor; no hay replicacion independiente y varias diferencias no son estadisticamente significativas.
- Riesgo de alucinacion inherente a los modelos de razonamiento destilados de 1,5B, especialmente en tareas fuera de matematicas y codigo.
- Cobertura linguistica limitada a ingles, chino y ruso; no se documenta castellano.
- Contexto de 32.768 tokens, inferior al de modelos actuales de gama alta; el rendimiento en contextos largos no esta evaluado.
- No se documenta soporte de tool calling, agentes ni vision, lo que limita su uso en pipelines complejos.
- Volumen de adopcion muy bajo (659 descargas, 0 likes) y creador independiente; menor garantia de mantenimiento.
- La edicion de pesos es una tecnica poco estandarizada; conviene validar el comportamiento en dominios concretos antes de confiar en las cifras publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/Nondual-Observer/DeepSeek-R1-Distill-Qwen-1.5B-SGNE-CC-v2
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Preprint combinado SGNE-CC v1 + v2: https://hexagonmath.org/abs/2611.00955v1
- PDF del preprint: https://hexagonmath.org/pdf/2611.00955v1
- Repositorio GitHub: https://github.com/Nondual-Observer/deepseek-r1-1.5b-sgne-cc-v2
- Deposito Zenodo v2.0.0: https://doi.org/10.5281/zenodo.24398165
- Zenodo Concept DOI: https://doi.org/10.5281/zenodo.24398164
- Predecesor v1 en Hugging Face: https://huggingface.co/Nondual-Observer/Qwen3.5-0.8B-SGNE-CC
- Repositorio dna-weight-editing: https://github.com/Nondual-Observer/dna-weight-editing
- Zenodo del predecesor v1: https://doi.org/10.5281/zenodo.24235218
- Replicacion de Dave Uhlemann: https://doi.org/10.5281/zenodo.24420522
- Catalogo Awesome-Weight-Space-Programming: https://github.com/Boom5426/Awesome-Weight-Space-Programming
- Segundo catalogo: https://github.com/SajjadPSavoji/awesome-weight-space-programming
- Marco teorico DOT, parte I: https://hexagonmath.org/abs/2612.00140v1
- Marco teorico DOT, parte II: https://hexagonmath.org/abs/2612.00141v1
- Repositorio DOTheory: https://github.com/Nondual-Observer/DOTheory
- Zenodo Concept DOI de DOT: https://doi.org/10.5281/zenodo.23481643
- ORCID del autor: https://orcid.org/0009-0003-1670-8388
