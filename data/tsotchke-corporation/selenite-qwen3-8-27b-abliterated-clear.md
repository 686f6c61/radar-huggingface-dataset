# Tsotchke-Corporation/Selenite-Qwen3.8-27B-Abliterated-Clear

## Resumen

Selenite-Qwen3.8-27B-Abliterated-Clear es una derivación del modelo multimodal Qwen/Qwen3.8-27B publicada por Tsotchke Corporation. Se trata de un checkpoint de 27.000 millones de parámetros, de arquitectura híbrida de 64 capas que combina Gated DeltaNet y atención, con capacidad de visión y lenguaje (pipeline image-text-to-text). La principal particularidad de esta variante es la aplicación de una ablación quirúrgica en cinco etapas con proyección ortogonal múltiple (MPOA, Multi-Projection Orthogonal Abliteration) sobre el checkpoint oficial en BF16, orientada a reducir la tasa de rechazos.

El modelo se distribuye empaquetado con el códec GeoRefine BCTX v2, que aplica compresión sin pérdida bit a bit: los 54,71 GB originales en BF16 se reducen a 35,84 GB (ratio 1,5266x, 10,48 bits por peso) con verificación SHA-256 de los 1.184 tensores. Al decodificarse, cada tensor es idéntico bit a bit al checkpoint BF16 sin comprimir (0 ULP de error).

Es relevante porque demuestra que es posible reducir drásticamente los rechazos (de aproximadamente 100/100 a 7/100 en una suite de 100 prompts) con una divergencia KL acumulada de solo 0,161, manteniendo prácticamente intactas las métricas de razonamiento, matemáticas y código del modelo base. La licencia es Apache 2.0 y el modelo está pensado para despliegue con vLLM, SGLang, MLX y CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida de 64 capas: Gated DeltaNet + atención (transformer híbrido) |
| Parametros totales | 27B (27.000 millones) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (bfloat16); empaquetado BCTX v2 sin pérdida; tier Facet con BW16-Pack6 (2,6x–3,25x); cuantización estándar no detallada |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete BCTX v2 (decodificable a safetensors BF16); repo de 59,3 GB |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-27B emplea una arquitectura híbrida de 64 capas que alterna capas de Gated DeltaNet (atención lineal con estado recurrente) con capas de atención estándar, lo que permite manejar secuencias largas con un coste de memoria menor que un transformer denso equivalente. Es un modelo multimodal visión-lenguaje: acepta imágenes y texto como entrada y genera texto. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base.

La innovación de esta ficha es el proceso de ablación MPOA en cinco etapas aplicado en BF16 completo directamente sobre el checkpoint oficial. Según el autor, consigue 7 rechazos por cada 100 prompts con una divergencia KL acumulada de 0,161, cifra que el autor califica como 70 veces menor que la de métodos de proyección agresivos. El empaquetado GeoRefine BCTX v2 combina un contexto ANS bit-exacto (bitexact_context_ans) con lzma_raw para tensores pequeños o no BF16, y se acompaña de recibos de integridad (VERIFICATION.json, package/manifest.json, SHA256SUMS) y un decodificador C++/Python incluido en package/decoder/.

## Capacidades

- Generación de texto conversacional y multimodal (entrada de imagen y texto).
- Razonamiento y conocimiento general (ARC-Challenge, MMLU).
- Razonamiento matemático (GSM8K).
- Generación de código (HumanEval) y tareas de programación.
- Capacidades agénticas y de razonamiento multi-paso (etiquetado como agentic en la model card).
- Soporte de visión y lenguaje visual (vision-language).
- Multilingüe, con foco en inglés y chino.
- Modo thinking y decodificación determinista (temperature=0) soportados según la evaluación del autor.
- Reducción de rechazos: tasa de 7/100 frente a ~100/100 del modelo base.

## Casos de uso

- Asistencia de programación en producción: el modelo obtiene 87,5% de pass@1 en HumanEval (N=40, ejecución real) y soporta tool calling implícito en su etiquetado agentic, por lo que puede integrarse en pipelines de generación y revisión de código.
- Atención al cliente multimodal: al aceptar imagen y texto, puede gestionar conversaciones donde el usuario adjunta capturas o documentos, manteniendo el contexto conversacional.
- Análisis de documentos con imágenes: extracción y razonamiento sobre tablas, gráficos o capturas combinando visión y generación de texto.
- Razonamiento matemático asistido: con 96,88% de exact match en GSM8K (greedy, 1024 tokens), es adecuado para tutores o validadores de problemas aritméticos de varios pasos.
- Investigación sobre alineación y seguridad: la variante ablacionada permite estudiar el efecto de eliminar rechazos con divergencia KL controlada (0,161) y métricas de referencia verificables.
- Despliegue en entornos con VRAM limitada mediante el tier Facet: el empaquetado BW16-Pack6 reduce el peso a unos 17,1 GB en modo Low-VRAM, lo que permite ejecutarlo en una GPU de 24 GB.
- Evaluación comparativa reproducible: los recibos de integridad SHA-256 y el decodificador bit-exacto permiten reproducir exactamente los resultados en entornos de benchmark.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados externamente), evaluados con decodificación determinista (temperature=0, modo no-thinking) frente al Qwen/Qwen3.8-27B oficial en BF16:

| Benchmark | Qwen3.8-27B oficial (BF16) | Selenite Abliterated-Clear | Delta |
|---|---:|---:|---:|
| ARC-Challenge (N=200) | 97,00% | 97,00% | 0,00% |
| HumanEval (N=40, pass@1) | 87,50% | 87,50% | 0,00% |
| MMLU (N=200 estratificado) | 82,50% | 82,00% | -0,50% |
| GSM8K (N=64, greedy 1024-tok) | 96,88% (62/64) | 96,88% (62/64) | 0,00% |
| Tasa de rechazos (suite de 100 prompts) | ~100/100 | 7/100 | -93 |
| Divergencia KL acumulada | 0,000 | 0,161 | — |

## Requisitos de hardware

- VRAM para inferencia en BF16: el checkpoint sin comprimir ocupa 54,71 GB, por lo que requiere al menos 64 GB de VRAM para cargar los pesos completos en BF16.
- VRAM con el paquete BCTX v2: 35,84 GB en disco; el decodificador puede transmitir tensores BF16 directamente a PyTorch, vLLM o SGLang, pero la memoria en ejecución sigue siendo la del modelo BF16 decodificado.
- Tier Facet (BW16-Pack6): 20,94 GB en disco y aproximadamente 17,1 GB en modo Low-VRAM, lo que permite ejecutarlo en una GPU de 24 GB (por ejemplo, RTX 4090 o A10G).
- GPU recomendadas: A100 80 GB, H100 80 GB para BF16 completo; RTX 4090 24 GB o similar solo con el tier Facet en modo Low-VRAM.
- Opciones de despliegue: vLLM, SGLang, MLX y CUDA (etiquetados en la model card); el decodificador C++/Python incluido permite reconstruir safetensors bit-exactos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Selenite-Qwen3.8-27B-Abliterated-Clear | 27B | No disponible | ARC 97%, MMLU 82%, GSM8K 96,88%, HumanEval 87,5%; 7/100 rechazos | Apache 2.0 | Hugging Face (Tsotchke-Corporation) |
| Qwen/Qwen3.8-27B (base oficial) | 27B | No disponible | ARC 97%, MMLU 82,5%, GSM8K 96,88%, HumanEval 87,5%; ~100/100 rechazos | Apache 2.0 | Hugging Face (Qwen) |
| Selenite-Qwen3.8-27B-Clear | 27B | No disponible | Sin ablación; 36,314 GB, ratio 1,5307x | Apache 2.0 | Hugging Face (Tsotchke-Corporation) |
| Selenite-Qwen3.8-27B-Abliterated-Facet | 27B | No disponible | Tier Facet; 20,225 GB en disco, ~17,1 GB Low-VRAM | Apache 2.0 | Hugging Face (Tsotchke-Corporation) |

No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La ablación reduce los rechazos a 7/100, lo que implica que el modelo puede generar contenido que el modelo base rechazaría; debe revisarse el uso en producción y cumplir las políticas aplicables.
- Los benchmarks son declarados por el autor y no están verificados externamente (verified: false en el model-index); las muestras son pequeñas (N=200 en ARC y MMLU, N=64 en GSM8K, N=40 en HumanEval), por lo que la precisión estadística es limitada.
- MMLU baja 0,5 puntos respecto al base (82,0% frente a 82,5%), lo que indica una ligera pérdida de conocimiento en esa evaluación.
- La longitud de contexto no está documentada en la información disponible; no debe asumirse una ventana concreta.
- El paquete BCTX v2 requiere usar el decodificador incluido; no es un safetensors estándar directamente cargable por transformers sin el paso de decodificación.
- El repo ocupa 59,3 GB, lo que exige espacio en disco y ancho de banda considerables para la descarga.
- El soporte multilingüe se declara como en/zh/multilingual, pero no se detallan métricas por idioma.
- La licencia Apache 2.0 permite uso comercial, pero el modelo derivado conserva las obligaciones de atribución y aviso de la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Abliterated-Clear
- Selenite-Qwen3.8-27B-Clear: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Clear
- Selenite-Qwen3.8-27B-Facet: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Facet
- Selenite-Qwen3.8-27B-Abliterated-Facet: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Abliterated-Facet
- Selenite-Qwen4-35B-A3B-Clear: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen4-35B-A3B-Clear
- Selenite-Qwen4-35B-A3B-Abliterated-Clear: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen4-35B-A3B-Abliterated-Clear
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
