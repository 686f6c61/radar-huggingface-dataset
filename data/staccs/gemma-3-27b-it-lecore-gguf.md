# staccs/gemma-3-27b-it-lecore-GGUF

## Resumen

`staccs/gemma-3-27b-it-lecore-GGUF` es una cuantización GGUF del modelo `google/gemma-3-27b-it`, publicada por el usuario staccs dentro de un conjunto de exportaciones denominado "leCore". No es un modelo nuevo: los pesos derivan del Gemma 3 27B instruct de Google, con la particularidad de que la cuantización `lecore-mix` asigna a cada tensor lineal un tipo de K-quant distinto (Q2_K, Q3_K, Q4_K u Q8_0) según una medición de daño KL por tensor, en lugar de aplicar un ancho de bits uniforme.

El objetivo es ofrecer una versión de ~11,7 GB del modelo de 27.009.346.304 parámetros que quepa en equipos con 16-22 GiB de RAM/VRAM sin degradar tanto la calidad como una cuantización de 3 bits uniforme. Según la model card, en MMLU 5-shot la mezcla alcanza 75,1 % frente al 75,3 % de una cuantización afín de 3 bits con grupo 64 simulada, y en GSM8K strict 89,0 % frente al 68,0 % de esa misma referencia.

La relevancia es doble: por un lado, permite ejecutar un Gemma 3 27B en hardware de consumo; por otro, el autor añade capas de "circuitos" (Qwencoin, Leanify/1) con shards de enteros que afirman verificar la integridad de los pesos. Estas capas son ajenas al modelo original y deben tratarse con cautela, ya que no proceden de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3, base `google/gemma-3-27b-it`) |
| Parametros totales | 27.009.346.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (según el ejemplo de `llama-server -c 65536` de la model card) |
| Tipos de cuantizacion | GGUF K-quants; `Q4_K_M` (16,55 GB) y `lecore-mix` (11,69 GB) con mezcla por tensor Q2_K/Q3_K/Q4_K/Q8_0 |
| Idiomas soportados | en (según la model card; el Gemma 3 base es multilingüe, pero la ficha declara solo inglés) |
| Licencia | Gemma Terms of Use + Prohibited Use Policy |
| Formato de pesos | GGUF (llama.cpp); repo de 31,3 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 3 27B instruct de Google: un transformer decoder-only con atención multi-cabeza y las innovaciones propias de la familia Gemma 3 (atención con ventana local/global alternada y RoPE). No se ha reentrenado nada: la model card indica explícitamente "Only quantization was done here: no retraining". Los pesos se tomaron del espejo público `unsloth/gemma-3-27b-it`, idéntico al original.

La innovación del export es la asignación de bits por tensor. El autor mide el daño KL de cada capa lineal y elige el K-quant GGUF correspondiente (2→Q2_K, 3→Q3_K, 4→Q4_K, 8→Q8_0); embeddings y capa de salida siguen la asignación del export MLX hermano. Algunos anchos no son múltiplos de 256, por lo que llama.cpp puede sustituir el tipo por uno compatible en esos tensores. Además, el repo incluye shards laterales de enteros (`model-qwencoin-circuits.safetensors` con 252 tensores y `model-leanify-circuits.safetensors` con 242 tensores) que el autor describe como circuitos de verificación SHA-256, QWork/1 y un comprobador Lean 4; no forman parte del modelo de Google ni afectan a la inferencia estándar.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat instruct.
- Razonamiento y matemáticas de varios pasos (GSM8K reportado en la model card).
- Generación de código y respuesta a preguntas de conocimiento general (MMLU).
- Contexto largo de hasta 65.536 tokens, útil para documentos extensos.
- Compatibilidad con el ecosistema llama.cpp, Ollama y LM Studio, incluida API compatible con OpenAI `/v1` mediante `llama-server`.
- Capacidad de visión: no disponible en este export (la torre de visión fue eliminada; el export es solo texto).
- Tool calling / function calling: no documentado en la información disponible.
- Modo thinking: no documentado en la información disponible.

## Casos de uso

- Asistente conversacional local: con 65.536 tokens de contexto y ~11,7 GB en `lecore-mix`, se puede desplegar en un portátil con 16 GiB de RAM para atención al cliente o asistencia interna sin depender de la nube.
- Procesamiento de documentos largos en inglés: resumen y extracción de información de contratos, informes o artículos que superen los 20.000 tokens, aprovechando la ventana extendida.
- Generación de código en estación de trabajo: integración en editores mediante la API OpenAI-compatible de `llama-server` para autocompletado y refactorización, con la ventaja de no enviar código a terceros.
- Razonamiento matemático y tutoría: el 89,0 % en GSM8K strict del mix lo hace viable para resolver problemas paso a paso en entornos educativos offline.
- Prototipado de agentes y pipelines: servir el modelo con `llama-server --jinja` y conectarlo a orquestadores que consuman el endpoint `/v1`, útil para pruebas de flujos multi-turno antes de escalar a modelos mayores.
- Evaluación de técnicas de cuantización: investigadores pueden comparar `Q4_K_M` frente a `lecore-mix` sobre el mismo Gemma 3 27B para estudiar el impacto del ancho de bits por tensor en tareas concretas.
- Despliegue en Apple Silicon: el export MLX hermano y el mix GGUF permiten ejecutar el modelo en Macs de 36 GB, según la propia model card.

## Benchmarks y rendimiento

Datos de la model card (lm-eval-harness 0.4.9, pesos desquantizados a bf16 en GPU; MMLU 5-shot sobre las 10 primeras preguntas de cada una de las 57 materias; GSM8K 5-shot sobre los 100 primeros problemas, greedy, 320 tokens nuevos, sin plantilla de chat). Son subconjuntos, con un ruido de muestreo estimado de ±2-4 puntos.

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 75,1 % | 89,0 % | 89,0 % |
| Cuantización afín de 3 bits, grupo 64 (simulada) | 75,3 % | 68,0 % | 74,0 % |

No se han publicado en la información disponible resultados del `Q4_K_M` ni comparaciones con el Gemma 3 27B original en bf16.

## Requisitos de hardware

- VRAM/RAM mínima: 16 GiB+ para `lecore-mix` (10,88 GiB según la tabla de la model card) y 22 GiB+ para `Q4_K_M` (15,41 GiB).
- GPU recomendadas: no especificadas en la información disponible; por tamaño, una RTX 4090 (24 GB) puede alojar `Q4_K_M` completo, y una RTX 3090/4080 (16-24 GB) el mix con holgura.
- Consumer GPU: sí, el mix cabe en GPUs de 16 GB y en Macs de 36 GB según la model card.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama (`ollama run hf.co/staccs/gemma-3-27b-it-lecore-GGUF:Q4_K_M`), LM Studio, y el wrapper `uvx qwencoin run` del autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `staccs/gemma-3-27b-it-lecore-GGUF` (este) | 27,0 B | 65.536 | GGUF | Gemma Terms | Cuantización por tensor, solo texto |
| `google/gemma-3-27b-it` | 27,0 B | 128 K (según ficha oficial de Google) | safetensors | Gemma Terms | Modelo original, incluye visión |
| `staccs/gemma-3-27b-it-lecore-mlx` | 27,0 B | 65.536 | MLX | Gemma Terms | Export para Apple Silicon, 11,83 GB |
| `staccs/gemma-3-27b-it-lecore-hrr` | 27,0 B | no disponible | gated-HRR gates | Gemma Terms | Solo puertas de 29,7 KB, no pesos completos |

No se dispone de comparaciones con otras cuantizaciones GGUF de terceros (por ejemplo, las publicadas por unsloth o bartowski) en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés declarado en la model card, pese a que el Gemma 3 base es multilingüe; el rendimiento en otros idiomas no está verificado para este export.
- El export es text-only: la torre de visión del Gemma 3 original fue eliminada, por lo que no admite imágenes.
- Los benchmarks se calcularon sobre subconjuntos pequeños (10 preguntas por materia en MMLU, 100 problemas en GSM8K) con ruido de ±2-4 puntos; no deben tomarse como cifras definitivas.
- La cuantización `lecore-mix` usa anchos de bits no uniformes y algunos tensores pueden caer a un tipo compatible en llama.cpp, lo que introduce variabilidad respecto al export MLX.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de sesgo ni de seguridad específicas para este export.
- Licencia Gemma Terms of Use y Prohibited Use Policy: el uso comercial está permitido con condiciones, pero requiere revisar ambas políticas antes de producción.
- Las capas "Qwencoin" y "Leanify/1" son añadidos del autor ajenos a Google; su función de verificación no está avalada por el fabricante del modelo base y conviene tratarlas como no esenciales.
- El autor del repo es un particular (staccs), no Google; la trazabilidad de los pesos depende del espejo `unsloth/gemma-3-27b-it` citado en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/gemma-3-27b-it-lecore-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-27b-it
- Espejo de pesos usado: https://huggingface.co/unsloth/gemma-3-27b-it
- Export MLX hermano: https://huggingface.co/staccs/gemma-3-27b-it-lecore-mlx
- Export HRR: https://huggingface.co/staccs/gemma-3-27b-it-lecore-hrr
- Colección Qwencoin: https://huggingface.co/collections/staccs/qwencoin-universal-models-6b0f2c3099ecdf79a6e34e53
- Colección Leanify: https://huggingface.co/collections/staccs/leanify-6b14afe133d79537dcc10c04
- Kernel Leanify: https://huggingface.co/staccs/Leanify-1-Kernel
- Verificador de circuitos: https://huggingface.co/spaces/staccs/qwencoin-circuit-inspector
- Código fuente: https://github.com/staccdotsol/qwencoin
- Chat alojado: https://aichat.fyi/?model=staccs/gemma-3-27b-it-lecore-GGUF
- Términos de Gemma: https://ai.google.dev/gemma/terms
- Política de uso prohibido: https://ai.google.dev/gemma/prohibited_use_policy
