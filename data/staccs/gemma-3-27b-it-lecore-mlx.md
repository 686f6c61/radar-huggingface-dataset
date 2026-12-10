# staccs/gemma-3-27b-it-lecore-mlx

## Resumen

gemma-3-27b-it-lecore-mlx es una cuantización de precisión mixta del modelo google/gemma-3-27b-it, publicada por el usuario staccs dentro de su conjunto de builds denominado leCore (y asociado al proyecto QwenCoin). El modelo base es un transformer decoder-only de Google con 27.009.346.304 parámetros, orientado a generación de texto conversacional y ajustado con instrucciones (variante "it"). Esta exportación concreta no reentrena ni modifica los pesos más allá de la cuantización: su interés está en reducir el peso de 54 GB en bf16 a unos 11,79 GB manteniendo una calidad cercana al original.

La innovación principal es el método de asignación de bits: en lugar de aplicar una cuantización uniforme de 3 bits a todas las capas lineales, se mide el daño de cada tensor por separado a 2, 3 y 4 bits mediante la divergencia KL sobre distribuciones de siguiente token, y se asignan los bits de forma voraz para ajustar un presupuesto de tamaño. El resultado es un histograma de 57 tensores a 2 bits, 271 a 3 bits y 106 a 4 bits, con embeddings a 4 bits y lm_head a 6 bits, todo con grupo de 64.

El formato es MLX (safetensors cuantizados), por lo que está pensado para ejecutarse en Apple Silicon con mlx-lm. La relevancia actual es práctica: permite ejecutar un modelo de 27B en un Mac de 24-36 GB de memoria unificada, algo imposible con los pesos en bf16. El modelo es solo texto: la torre de visión del Gemma 3 original se ha eliminado en esta exportación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), cuantización mixta MLX affine con grupo 64 |
| Parametros totales | 27.009.346.304 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso fija max-kv-size 8192) |
| Tipos de cuantizacion | MLX 3-bit efectivo (bpw 3,491), precisión mixta: 57 tensores a 2 bits, 271 a 3 bits, 106 a 4 bits; embeddings 4 bits, lm_head 6 bits |
| Idiomas soportados | en (ingles) segun la model card; el modelo base Gemma 3 es multilingue, pero esta ficha no documenta otros idiomas |
| Licencia | Gemma Terms of Use (licencia "gemma"), sujeta a la Prohibited Use Policy de Google |
| Formato de pesos | safetensors cuantizados para MLX, en 3 archivos (5,36 GB + 5,36 GB + 1,06 GB) |

## Arquitectura y entrenamiento

El modelo base google/gemma-3-27b-it es un transformer decoder-only de Google con aproximadamente 27B parámetros. Esta exportación no incluye información sobre el entrenamiento original (número de tokens, composición del dataset, fases de RLHF o DPO), por lo que esos datos deben consultarse en la model card de Google. Lo que sí documenta esta ficha es el proceso de cuantización, que constituye la única transformación aplicada: no hay reentrenamiento.

El método de cuantización, denominado leCore Unicron `requantize`, funciona en tres pasos. Primero, cada tensor lineal del decoder se cuantiza de forma aislada a 2, 3 y 4 bits (MLX affine, grupo 64 durante la medición) y se mide el daño como divergencia KL entre las distribuciones de siguiente token en fp16 y cuantizado, sobre una mezcla de calibración de 3066 tokens de WikiText-2 de entrenamiento, 1022 tokens de código Python y una sonda estructurada propia (prosa, código, SQL, markdown). Segundo, se asignan bits de forma voraz: se parte de 4 bits en todas las capas y se aplica repetidamente la degradación con menor daño medido por byte ahorrado hasta encajar en el presupuesto de tamaño. Tercero, la conversión se realiza con `mlx_lm.convert` y un `quant_predicate` por capa. El resultado son 11,79 GB de pesos con 3,491 bits por peso efectivos, frente a 11,82 GB y 3,500 bpw de la cuantización MLX estándar de 3 bits.

## Capacidades

- Generación de texto y conversación multi-turno, gracias al ajuste de instrucciones del modelo base.
- Razonamiento y matemáticas: la model card reporta un 89,0% en GSM8K (subconjunto de 100 problemas, 5-shot, greedy), lo que indica capacidad sólida de razonamiento aritmético.
- Conocimiento general y académico: 75,1% en MMLU (subconjunto de 10 preguntas por asignatura, 5-shot).
- Generación de código: se evaluó perplejidad sobre código Python (5,4731 frente a 4,9757 en bf16) y la calibración incluyó tokens de código, SQL y markdown.
- Capacidades multilingües del modelo base Gemma 3, aunque esta exportación solo declara el idioma inglés en sus metadatos.
- No incluye visión: la torre visual fue eliminada en esta exportación, que es solo texto.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistente conversacional local en Apple Silicon: un Mac con 24 GB o más de memoria unificada puede ejecutar el modelo con mlx-lm, gestionando conversaciones multi-turno sin conexión a servicios externos. Es adecuado porque los 11,79 GB de pesos dejan margen para la caché KV.
- Prototipado rápido de aplicaciones de chat en macOS: desarrolladores que quieran probar prompts y plantillas de chat (el repo incluye `chat_template.jinja`) antes de desplegar en infraestructura mayor, con la ventaja de no necesitar GPU dedicada.
- Evaluación de técnicas de cuantización: investigadores que comparen precisión mixta frente a cuantización uniforme pueden usar este repo como referencia, ya que la model card publica perplejidad y benchmarks medidos sobre los pesos exactos distribuidos.
- Generación de código asistida en local: con una perplejidad de 5,47 en código Python y un rendimiento razonable en GSM8K, sirve para autocompletado y explicación de fragmentos en entornos de desarrollo sin acceso a la nube.
- Educación y experimentación con modelos de 27B: estudiantes e investigadores pueden estudiar el comportamiento de un modelo grande en hardware de consumo, algo que el bf16 original no permite.
- Procesamiento de documentos de longitud media: con una ventana de contexto configurable (el ejemplo usa 8192 tokens) y 3,88 GiB de caché KV en fp16 a esa longitud, es viable para resumir y extraer información de documentos técnicos en inglés.
- Base para ajuste fino ligero: al ser un checkpoint MLX cuantizado, puede servir como punto de partida para experimentos de LoRA sobre el modelo base, aunque conviene verificar la compatibilidad del pipeline con pesos de precisión mixta.

## Benchmarks y rendimiento

Resultados medidos por el autor con lm-eval-harness 0.4.9 sobre los pesos distribuidos, de-cuantizados a bf16 en GPU. MMLU 5-shot sobre las primeras 10 preguntas de cada una de las 57 asignaturas; GSM8K 5-shot sobre los primeros 100 problemas del conjunto de test (greedy, 320 tokens nuevos, sin plantilla de chat). Son subconjuntos, con un ruido de muestreo estimado de ±2-4 puntos.

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 75,1% | 89,0% | 89,0% |
| MLX 3-bit affine estándar, grupo 64 (simulado) | 75,3% | 68,0% | 74,0% |

Perplejidad en conjuntos de retención (WikiText-2 test de 32704 tokens y una porción distinta de código Python de 8176 tokens, secuencia 512):

| Modelo | Tamano (GB, pesos) | bpw | WikiText-2 ppl | Python-code ppl |
|---|---|---|---|---|
| Referencia bf16 | – | 16 | 10,7867 | 4,9757 |
| Este repo (leCore Unicron mix) | 11,79 | 3,491 | 12,5122 | 5,4731 |
| MLX 3-bit estándar, grupo 64 | 11,82 | 3,500 | 13,1617 | 5,5558 |

## Requisitos de hardware

- Pesos: 10,98 GiB en safetensors de 3 bits, distribuidos en tres archivos.
- VRAM/memoria estimada: 14,85 GiB en total con pesos más caché KV en fp16 a 8192 tokens (3,88 GiB, sin contar el estado de atención lineal). El autor clasifica el modelo como apto para GPUs de 24 GB, 36 GB y el Strix Halo de 128 GB (con su pool HIP medido de 107,87 GiB).
- GPU recomendadas: el formato es MLX, por lo que el destino natural es Apple Silicon (memoria unificada). En Macs de 36 GB puede ser necesario elevar el límite de memoria cableada de la GPU, por ejemplo `sudo sysctl iogpu.wired_limit_mb=30000`.
- GPU de consumo: cabe en Macs con 24 GB o más de memoria unificada. No hay soporte documentado para GPUs NVIDIA o AMD en esta exportación; los loaders de TensorFold para ROCm, MLX y MPS están en pull requests abiertos y, según el autor, todavía no se ha generado ningún token desde ningún checkpoint con ellos.
- Opciones de despliegue: mlx-lm en Apple Silicon. También existe una build GGUF del mismo autor (gemma-3-27b-it-lecore-GGUF) para llama.cpp, pero esta ficha describe la versión MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-27b-it-lecore-mlx (este repo) | 27,0B | no disponible (ejemplo a 8192) | MLX safetensors, 3-bit mixto, 11,79 GB | Gemma Terms of Use | Hugging Face, 70 descargas |
| google/gemma-3-27b-it (base) | 27,0B | no disponible | safetensors bf16, ~54 GB | Gemma Terms of Use | Hugging Face |
| gemma-3-27b-it-lecore-GGUF (mismo autor) | 27,0B | no disponible | GGUF, 28,23 GB | Gemma Terms of Use | Hugging Face |
| MLX 3-bit affine estándar (referencia de la model card) | 27,0B | no disponible | MLX safetensors, 3-bit, 11,82 GB | Gemma Terms of Use | no disponible como repo concreto |

La comparación directa con otras cuantizaciones de 27B en MLX (por ejemplo, builds de 4 bits de la comunidad) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo texto: la torre de visión del Gemma 3 original se ha eliminado, por lo que no puede procesar imágenes.
- Idiomas: los metadatos declaran únicamente inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Riesgo de alucinación inherente al modelo base; la cuantización agresiva (57 tensores a 2 bits) puede ampliar ligeramente las desviaciones respecto a bf16, como muestra la perplejidad (12,51 frente a 10,79 en WikiText-2).
- Los benchmarks publicados son subconjuntos reducidos (10 preguntas por asignatura en MMLU, 100 problemas en GSM8K) con ruido de ±2-4 puntos; no se ejecutaron benchmarks de tareas downstream.
- La perplejidad de contexto corto no captura toda la calidad del modelo; conviene validar las salidas en el caso de uso concreto.
- Licencia Gemma Terms of Use y Prohibited Use Policy de Google: el uso comercial está permitido bajo esas condiciones, pero existen restricciones de uso prohibido que deben revisarse antes de desplegar en producción.
- El ecosistema de ejecución es limitado: solo mlx-lm en Apple Silicon está confirmado; el soporte en ROCm, MPS y otros backends mediante TensorFold está en pull requests sin validación de generación.
- El repositorio incluye un archivo `model-qwencoin-circuits.safetensors` sin manifiesto asociado y el modo de circuitos figura como "pending bake", lo que indica que parte del contenido del repo no está documentado ni validado.
- No se documenta soporte de tool calling ni de agentes; no asumir su disponibilidad sin probarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/gemma-3-27b-it-lecore-mlx
- Modelo base: https://huggingface.co/google/gemma-3-27b-it
- Espejo público de los pesos usado por el autor: https://huggingface.co/unsloth/gemma-3-27b-it
- Build GGUF del mismo autor: https://huggingface.co/staccs/gemma-3-27b-it-lecore-GGUF
- Build gated-HRR del mismo autor: https://huggingface.co/staccs/gemma-3-27b-it-lecore-hrr
- Motor TensorFold: https://github.com/staccDOTsol/TensorFold
- Pull requests de loaders TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Proyecto QwenCoin: https://github.com/staccDOTsol/qwencoin
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
