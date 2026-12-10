# staccs/Llama-3.3-70B-Instruct-lecore-GGUF

## Resumen

Llama-3.3-70B-Instruct-lecore-GGUF es una cuantización en formato GGUF del modelo meta-llama/Llama-3.3-70B-Instruct, publicada por el usuario staccs dentro del denominado "QwenCoin fleet" y construida con el motor TensorFold. No se trata de un modelo nuevo ni de un fine-tuning: es un derivado puramente de cuantización, sin reentrenamiento, que empaqueta los pesos originales de Meta en dos variantes GGUF para su uso con llama.cpp, Ollama y LM Studio. El interés principal reside en la variante `lecore-mix`, que aplica una asignación de bits por tensor basada en la medición del daño KL de cada capa lineal, en lugar de una cuantización uniforme.

El modelo base es un transformer denso de 70.553.706.560 parámetros (unos 70,6 mil millones) con licencia Llama 3.3 Community License. La propuesta de esta ficha es ofrecer una versión de 27,20 GB que, según el autor, conserva buena parte del rendimiento del modelo original en MMLU y GSM8K, lo que la hace viable en equipos con 36 GB de memoria unificada o en GPUs de 48 GB o más. La variante Q4_K_M estándar ocupa 42,52 GB y requiere hardware más holgado.

Es relevante ahora porque demuestra una técnica de cuantización mixta por tensor que reduce el tamaño hasta un 36 % respecto a Q4_K_M manteniendo cifras de razonamiento y matemáticas razonables en subconjuntos de benchmarks, aunque con las cautelas propias de un artefacto experimental y de un ecosistema (QwenCoin/TensorFold) con soporte de runtime aún incompleto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Llama 3.3), arquitectura `llama` en llama.cpp |
| Parametros totales | 70.553.706.560 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el autor indica que no hay configuracion de atencion utilizable en el repo para dimensionar la KV cache) |
| Tipos de cuantizacion | `lecore-mix` (mezcla K-quant por tensor: 2→Q2_K, 3→Q3_K, 4→Q4_K, 8→Q8_0) y `Q4_K_M` estándar de llama.cpp |
| Idiomas soportados | en (ingles; el modelo base de Meta soporta multilingue, pero la model card solo declara ingles) |
| Licencia | llama3.3 (Llama 3.3 Community License Agreement) |
| Formato de pesos | GGUF (safetensors para el modelo base) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Llama-3.3-70B-Instruct de Meta: un transformer denso con atención por grupos (GQA), activación SwiGLU y normalización RMSNorm, entrenado originalmente por Meta con un pipeline que incluye preentrenamiento, ajuste supervisado y optimización por preferencias humanas (RLHF/DPO). Esta publicación no aporta información sobre el volumen de tokens de entrenamiento, la composición del dataset ni los detalles del alineamiento, ya que no se ha realizado ningún entrenamiento adicional: únicamente cuantización de los pesos bf16 originales.

La innovación técnica está en el esquema `lecore-mix`. Cada capa lineal recibe el tipo K-quant de GGUF que corresponde al ancho de bits medido por leCore según su contribución al daño KL, de modo que las capas sensibles conservan más precisión (hasta Q8_0) y las robustas se comprimen a Q2_K o Q3_K. El autor advierte que algunos anchos de tensor no son múltiplos de 256, por lo que llama.cpp puede sustituir el tipo por uno compatible en esos tensores. El motor TensorFold (ROCm, MLX, MPS) aún no está operativo: sus loaders están en PRs abiertos y, según la propia model card, no se ha generado ningún token desde esos checkpoints. El repo incluye además un fichero `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra, y el "circuits mode" figura como pendiente.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo Instruct de Meta.
- Razonamiento y matemáticas de nivel medio-alto, con resultados medidos en GSM8K (ver sección de benchmarks).
- Generación de código y respuesta a instrucciones técnicas, propias del Llama-3.3-70B-Instruct.
- Soporte de plantilla de chat instruct (el modelo base la incorpora; los benchmarks del autor se ejecutaron sin plantilla de chat).
- Capacidades multilingües del modelo base, aunque la model card solo declara inglés.
- Ejecución local en llama.cpp, Ollama y LM Studio; compatibilidad con builds HIP, Vulkan y Metal.
- No se documentan en esta ficha capacidades de tool calling, agentes, visión, audio ni modo thinking específicas de este artefacto; deben asumirse las del modelo base, sin verificación por parte del autor.

## Casos de uso

- Asistente conversacional local en estación de trabajo: con el fichero `lecore-mix` (27,20 GB) cabe en un Mac de 36 GB de memoria unificada y permite conversaciones multi-turno sin conexión, usando LM Studio o Ollama.
- Razonamiento matemático asistido: los resultados de GSM8K (82,0 % estricto) lo hacen apto para resolver problemas aritméticos de varios pasos en herramientas internas de cálculo o tutoría.
- Generación de código en entornos con GPU de 48 GB: la variante Q4_K_M (42,52 GB) se puede servir con llama.cpp o vLLM (este último requiere conversión) para autocompletado y revisión de parches.
- Prototipado de pipelines RAG: la ventana de contexto del modelo base y su calidad instruct permiten indexar documentación y responder con citas en un servidor modesto.
- Evaluación de técnicas de cuantización: el par `lecore-mix` frente a Q4_K_M sirve como caso de estudio reproducible para medir la pérdida de calidad por tensor en MMLU y GSM8K.
- Despliegue en hardware de gama alta de consumo: en una GPU de 48 GB (RTX 6000 Ada, A6000) o en un Strix Halo de 128 GB, el modelo completo en `lecore-mix` se ejecuta sin offloading agresivo.
- Fines educativos y de investigación: al ser un derivado de solo cuantización, permite estudiar el efecto del ancho de bits por capa sin tocar los pesos originales.

## Benchmarks y rendimiento

Datos publicados por el autor, ejecutados con lm-eval-harness 0.4.9 sobre los pesos desquantizados a bf16 en GPU. MMLU 5-shot sobre las primeras 10 preguntas de cada una de las 57 materias; GSM8K 5-shot sobre los primeros 100 problemas de test (greedy, 320 tokens nuevos, sin plantilla de chat). Son subconjuntos, con un ruido de muestreo estimado de ±2–4 puntos.

| Modelo | MMLU (5-shot) | GSM8K estricto | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 72,6 % | 82,0 % | 84,0 % |
| 3-bit affine estándar, grupo 64 (simulado) | 24,2 % | 0,0 % | 0,0 % |

No se han publicado resultados de throughput ni latencia para este checkpoint. El autor tampoco publica comparación directa con el modelo base sin cuantizar en estos subconjuntos.

## Requisitos de hardware

- VRAM estimada (solo pesos): 25,33 GiB para `lecore-mix` y 39,60 GiB para `Q4_K_M`.
- La KV cache no se puede dimensionar con la información del repo; hay que reservar memoria adicional según la longitud de contexto efectiva que se configure en llama.cpp.
- GPU de 24 GB: ninguna de las dos variantes cabe completa; sería necesario offloading a RAM o usar una cuantización menor no incluida en este repo.
- GPU de 36 GB: cabe `lecore-mix` (25,33 GiB) con margen para KV cache moderada; no cabe `Q4_K_M`.
- GPU de 48 GB o más (A6000, RTX 6000 Ada, A100 80 GB, H100): caben ambas variantes con holgura.
- Strix Halo de 128 GB: ambas variantes caben en el pool HIP medido de 107,87 GiB.
- Opciones de despliegue: llama.cpp (builds HIP, Vulkan y Metal), Ollama (`ollama run hf.co/staccs/Llama-3.3-70B-Instruct-lecore-GGUF:Q4_K_M`) y LM Studio. TensorFold para ROCm, MLX y MPS está en PRs sin verificar.
- Latencia y throughput: no publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.3-70B-Instruct-lecore-GGUF (este) | 70,6 B | no disponible | lecore-mix / Q4_K_M | Llama 3.3 Community | Hugging Face, 1.491 descargas |
| meta-llama/Llama-3.3-70B-Instruct (base) | 70,6 B | 128 K (modelo base) | bf16 / safetensors | Llama 3.3 Community | Hugging Face oficial |
| Llama-3.1-70B-Instruct | 70,6 B | 128 K | bf16 y múltiples GGUF de la comunidad | Llama 3.1 Community | Amplia |
| Qwen2.5-72B-Instruct | 72,7 B | 128 K | bf16 y GGUF | Apache 2.0 (con matices) | Amplia |

La ventaja de esta publicación frente a los GGUF estándar de la comunidad es el tamaño reducido de `lecore-mix` (27,20 GB frente a 42,52 GB de Q4_K_M) con un MMLU declarado del 72,6 %. La desventaja es la ausencia de verificación independiente, el soporte de runtime incompleto y la falta de datos de contexto y throughput.

## Limitaciones y advertencias

- Solo se ha realizado cuantización; no hay reentrenamiento ni corrección de sesgos del modelo base, por lo que persisten los sesgos de Llama 3.3.
- Riesgo de alucinación inherente al modelo base, no mitigado en este artefacto.
- La model card solo declara inglés; el multilingüismo del base no está verificado en esta cuantización.
- Los benchmarks son subconjuntos pequeños (10 preguntas por materia en MMLU, 100 problemas en GSM8K) con ruido de ±2–4 puntos; no deben tomarse como cifras de producción.
- El autor no publica throughput, latencia ni tamaño de KV cache; el dimensionado de contexto queda a cargo del usuario.
- El ecosistema TensorFold (ROCm, MLX, MPS) no está operativo: los loaders están en PRs y no se ha generado ningún token desde esos checkpoints.
- El fichero `model-qwencoin-circuits.safetensors` no está cubierto por ningún manifiesto y el modo circuits figura como pendiente.
- Algunos anchos de tensor no son múltiplos de 256, por lo que llama.cpp puede sustituir el tipo K-quant previsto, alterando el perfil de precisión real.
- Uso comercial sujeto a la Llama 3.3 Community License y a la Acceptable Use Policy de Meta; es obligatorio cumplir ambas y conservar la atribución "Built with Llama".
- La licencia y la marca del ecosistema QwenCoin/TensorFold no añaden garantías sobre la calidad del artefacto; conviene validar en el propio entorno antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Llama-3.3-70B-Instruct-lecore-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- Espejo de pesos usado: https://huggingface.co/unsloth/Llama-3.3-70B-Instruct
- Export MLX con las perplexities medidas: https://huggingface.co/staccs/Llama-3.3-70B-Instruct-lecore-mlx
- Build HRR: https://huggingface.co/staccs/Llama-3.3-70B-Instruct-lecore-hrr
- TensorFold (motor): https://github.com/staccDOTsol/TensorFold
- PRs de loaders TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- QwenCoin: https://github.com/staccDOTsol/qwencoin
- Servicio de inferencia: https://aichat.fyi
- Perfil del autor: https://huggingface.co/staccs y https://github.com/staccDOTsol
- Licencia Llama 3.3: https://www.llama.com/llama3_3/license/
- Política de uso aceptable: https://www.llama.com/llama3_3/use-policy/
