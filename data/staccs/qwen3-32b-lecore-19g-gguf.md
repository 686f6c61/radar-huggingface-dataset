# staccs/Qwen3-32B-lecore-19g-GGUF

## Resumen

Qwen3-32B-lecore-19g-GGUF es una cuantizacion GGUF del modelo Qwen3-32B desarrollada por el usuario staccs (Jarett Dunn) dentro de su flota QwenCoin, empleando la herramienta TensorFold como motor de cuantizacion. El modelo base es Qwen3-32B, un transformer denso de 32.762.123.264 parametros publicado por el equipo Qwen bajo licencia Apache 2.0. Este repositorio no introduce reentrenamiento alguno: solo aplica cuantizacion sobre los pesos originales en bf16.

El repositorio ofrece dos variantes: un Q4_K_M estandar de llama.cpp y una variante denominada lecore-mix que asigna a cada tensor lineal el tipo de K-quant que leCore mide como adecuado segun el dano KL estimado. En la practica, y segun reconoce la propia model card, con este presupuesto de 4 bits todos los tensores lineales acabaron en Q4_K, de modo que lecore-mix equivale funcionalmente a un Q4_K uniforme con capa de salida Q6_K.

La relevancia del artefacto es principalmente practica: permite ejecutar un modelo de 32B en GPUs de consumo de 24 GB y en Macs de 36 GB, con pesos de entre 17,36 y 18,40 GiB. Existe un caveat importante: la model card reporta una regresion notable en GSM8K respecto a la cuantizacion affine de 3 bits simulada, lo que sugiere que la calidad matematica del checkpoint puede verse afectada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-32B) |
| Parametros totales | 32.762.123.264 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (la model card usa 8.192 tokens para el calculo de KV en fp16) |
| Tipos de cuantizacion | lecore-mix (Q4_K con salida Q6_K), Q4_K_M |
| Idiomas soportados | en (segun metadatos del repo) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |
| Tamano del repo | 41,4 GB |
| Tamano de pesos (lecore-mix) | 18,64 GB / 17,36 GiB |
| Tamano de pesos (Q4_K_M) | 19,76 GB / 18,40 GiB |
| Modelo base | Qwen/Qwen3-32B |
| Descargas | 1.401 |
| Libreria | gguf |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-32B original: un transformer denso de aproximadamente 32,8 mil millones de parametros. Este repositorio no aporta ningun entrenamiento adicional; se limita a la conversion y cuantizacion de los pesos bf16 originales mediante llama.cpp con K-quants. La variante lecore-mix se construye asignando a cada tensor lineal el K-quant correspondiente a la anchura de bits que leCore mide como optima (2 bits a Q2_K, 3 bits a Q3_K, 4 bits a Q4_K, 8 bits a Q8_0), mientras que embeddings y capa de salida siguen la asignacion del export MLX del mismo autor.

La model card advierte de dos cuestiones tecnicas relevantes. Primero, algunas anchuras de tensor no son multiplos de 256, por lo que llama.cpp puede recurrir a un tipo compatible alternativo para esos tensores. Segundo, el modo "circuits" figura como pendiente de bake: el repositorio incluye un fichero `model-qwencoin-circuits.safetensors` que ningun manifiesto cubre. Los loaders de TensorFold para ROCm, MLX y MPS estan en PRs abiertos y, segun la propia card, todavia no se ha generado ningun token desde esos checkpoints.

## Capacidades

- Generacion de texto conversacional y de un solo turno, heredada del modelo base Qwen3-32B.
- Razonamiento y matematicas: el modelo base soporta tareas de razonamiento, aunque la model card reporta degradacion en GSM8K tras la cuantizacion.
- Generacion de codigo: capacidad heredada del base, no evaluada especificamente en este checkpoint.
- Soporte multilingue: los metadatos del repo declaran unicamente ingles; el modelo base Qwen3-32B tiene cobertura mas amplia, pero este artefacto no la documenta.
- Compatibilidad con tool calling y function calling: heredada del base, no verificada en este checkpoint.
- Capacidades de agente y razonamiento multi-paso: heredadas del base, no verificadas.
- Modo thinking: el modelo base Qwen3 lo incorpora; no se documenta su comportamiento tras la cuantizacion.
- Ejecucion en llama.cpp, Ollama y LM Studio; builds HIP, Vulkan y Metal soportadas.

## Casos de uso

- Despliegue local en GPU de consumo: con 17,36-18,40 GiB de pesos, el modelo cabe en una RTX 4090 de 24 GB, permitiendo inferencia privada sin dependencia de la nube para tareas de generacion de texto general.
- Estaciones de trabajo Apple Silicon: en un Mac de 36 GB, la variante lecore-mix es la que encaja segun la model card, lo que habilita un asistente local de 32B en hardware de sobremesa.
- Prototipado rapido con Ollama o LM Studio: la integracion directa desde el Hub (`ollama run hf.co/staccs/Qwen3-32B-lecore-19g-GGUF:Q4_K_M`) permite evaluar el modelo en minutos sin infraestructura adicional.
- Servidores con Strix Halo de 128 GB: la model card confirma que ambas variantes caben en el pool HIP medido de 107,87 GiB, util para servir el modelo a varios usuarios en un unico nodo.
- Experimentacion con cuantizacion selectiva: investigadores interesados en comparar asignaciones por tensor (lecore-mix frente a Q4_K_M uniforme) pueden usar este repo como referencia reproducible.
- Generacion de texto en pipelines de CI o scripts: mediante `llama-cli` o la API de llama.cpp, para tareas de resumen, clasificacion o redaccion donde no se requiera precision matematica alta.
- Fine-tuning o evaluacion comparativa: al estar bajo Apache 2.0, el checkpoint puede usarse como punto de partida o linea base en estudios de degradacion por cuantizacion.

## Benchmarks y rendimiento

Los datos publicados corresponden al export MLX del mismo autor, no a estos ficheros GGUF, que segun la model card no fueron evaluados. Las cifras son subconjuntos (MMLU sobre las primeras 10 preguntas de cada una de las 57 materias; GSM8K sobre los primeros 100 problemas), con ruido de muestreo estimado de ±2-4 puntos.

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore MLX export (no estos GGUF) | 85,3% | 27,0% | 34,0% |
| stock 3-bit affine, group 64 (simulado) | 80,9% | 83,0% | 78,0% |

La discrepancia en GSM8K es llamativa: el export leCore obtiene 27,0% frente al 83,0% de la cuantizacion affine de 3 bits simulada, pese a un MMLU superior. La model card remite al diagnostico en la ficha del export MLX. No se publican cifras de throughput ni latencia para este checkpoint.

## Requisitos de hardware

- VRAM estimada: 19,36 GiB totales para lecore-mix y 20,40 GiB para Q4_K_M, incluyendo pesos mas KV en fp16 a 8.192 tokens (2,00 GiB); el estado de atencion lineal no se contabiliza.
- GPU de 24 GB: ambas variantes caben segun la tabla de la model card.
- GPU de 36 GB: ambas variantes caben con holgura.
- Strix Halo de 128 GB: ambas variantes caben en el pool HIP medido de 107,87 GiB.
- GPU recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion proporcionada; la card solo clasifica por capacidad de VRAM.
- Opciones de despliegue: llama.cpp (builds HIP, Vulkan y Metal), Ollama y LM Studio. TensorFold para ROCm, MLX y MPS esta en desarrollo (PRs abiertos, sin tokens generados).
- Latencia y throughput: no publicados para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-32B-lecore-19g-GGUF (este) | 32,8B | no disponible | GGUF | Apache 2.0 | Hugging Face, 1.401 descargas |
| Qwen/Qwen3-32B (base) | 32,8B | no disponible | safetensors | Apache 2.0 | Hugging Face oficial |
| Qwen3-32B-lecore-GGUF (mismo autor) | 32,8B | no disponible | GGUF | Apache 2.0 | Hugging Face, 32,88 GB |
| Qwen3-32B-lecore-19g-mlx (mismo autor) | 32,8B | no disponible | MLX | Apache 2.0 | Hugging Face, 18,64 GB |

No se dispone de datos de rendimiento de modelos de terceros comparables en la informacion proporcionada. Las alternativas del mismo autor comparten base y difieren en formato y tamano de pesos.

## Limitaciones y advertencias

- Regresion en GSM8K: el export MLX del mismo autor cae a 27,0% strict frente al 83,0% de la cuantizacion affine simulada; estos GGUF no se han evaluado, pero comparten metodologia.
- lecore-mix no es realmente selectivo: con este presupuesto todos los tensores lineales acabaron en 4 bits, por lo que equivale a un Q4_K uniforme con salida Q6_K.
- Fallback de tipos: algunas anchuras no son multiplos de 256 y llama.cpp puede sustituir el tipo por uno compatible, alterando la asignacion prevista.
- Fichero de circuits sin manifiesto: el repo incluye `model-qwencoin-circuits.safetensors` que ningun manifiesto cubre; el modo circuits figura como pendiente.
- TensorFold no verificado: los loaders para ROCm, MLX y MPS estan en PRs abiertos y no se ha generado ningun token desde esos checkpoints.
- Idiomas: los metadatos declaran solo ingles, aunque el base es multilingue; el comportamiento multilingue de este checkpoint no esta documentado.
- Riesgo de alucinacion: inherente al modelo base, agravado potencialmente por la cuantizacion a 4 bits.
- Sesgos: no documentados especificamente en este repo; se heredan los del base Qwen3-32B.
- Licencia: Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base y citar correctamente.
- Sin datos de throughput ni latencia: no apto para planificacion de capacidad en produccion sin mediciones propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3-32B-lecore-19g-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Licencia del base: https://huggingface.co/Qwen/Qwen3-32B/blob/main/LICENSE
- Export MLX con benchmarks: https://huggingface.co/staccs/Qwen3-32B-lecore-19g-mlx
- Otros builds del mismo autor: https://huggingface.co/staccs/Qwen3-32B-lecore-GGUF, https://huggingface.co/staccs/Qwen3-32B-lecore-hrr, https://huggingface.co/staccs/Qwen3-32B-lecore-mlx
- TensorFold: https://github.com/staccDOTsol/TensorFold
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- QwenCoin: https://github.com/staccDOTsol/qwencoin
- Perfil del autor en Hugging Face: https://huggingface.co/staccs
- Perfil del autor en GitHub: https://github.com/staccDOTsol
- Pagina de trabajo del autor: https://huggingface.co/spaces/staccs/work
- Servicio de inferencia: https://aichat.fyi
