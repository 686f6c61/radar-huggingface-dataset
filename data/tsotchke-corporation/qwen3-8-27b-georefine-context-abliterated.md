# Tsotchke-Corporation/Qwen3.8-27B-GeoRefine-Context-abliterated

## Resumen

`Tsotchke-Corporation/Qwen3.8-27B-GeoRefine-Context-abliterated` es un derivado multimodal (image-text-to-text) del modelo base `Qwen/Qwen3.8-27B`, publicado por Tsotchke Corporation bajo licencia Apache 2.0. Se trata de un checkpoint de 27.000 millones de parametros en BF16 al que se ha aplicado una tecnica propietaria de "abliteration" denominada MPOA (Multi-Projection Orthogonal Abliteration) en cinco etapas y precision completa BF16, con el objetivo de reducir la tasa de rechazos del modelo base (~100/100 en una suite de 100 prompts) hasta 7/100, manteniendo la fidelidad funcional del original.

El modelo combina, segun la model card, una arquitectura hibrida de 64 capas con Gated DeltaNet y atencion clasica, y conserva las capacidades de vision-lenguaje del Qwen3.8-27B original. La publicacion se distribuye mediante un codec de compresion sin perdida denominado GeoRefine BCTX v2, que reduce el paquete de 54,71 GB a 35,84 GB (ratio 1,5266x) con verificacion SHA-256 bit-exacta de los 1.184 tensores. Es relevante ahora porque propone una alternativa de "uncensoring" quirurgico con divergencia KL acumulada de 0,161 (el autor afirma que es 70 veces menor que la de metodos de proyeccion agresivos) y sin perdida medible en ARC-Challenge ni HumanEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida de 64 capas con Gated DeltaNet y atencion (vision-lenguaje, transformer multimodal) |
| Parametros totales | 27B (27.000 millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 / bfloat16 (checkpoint nativo); el codec BCTX v2 es compresion sin perdida, no cuantizacion con perdida |
| Idiomas soportados | en, zh, multilingual (segun tags de la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (reconstruible desde el paquete BCTX v2 mediante `package/decoder/bitexact_context_codec.py`); compatible con PyTorch, vLLM, SGLang y MLX |

## Arquitectura y entrenamiento

El modelo parte del checkpoint oficial `Qwen/Qwen3.8-27B`, que segun la model card emplea una arquitectura hibrida de 64 capas que mezcla Gated DeltaNet (una variante de atencion lineal con estado recurrente) y capas de atencion clasica, con soporte multimodal de vision. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF, DPO u otras tecnicas de alineamiento.

La intervencion de Tsotchke Corporation consiste en una ablacion de direcciones de rechazo mediante MPOA en cinco etapas sobre pesos BF16 completos, aplicada directamente al checkpoint oficial en lugar de a una abliteracion de terceros. El autor reporta una divergencia KL acumulada de 0,161 frente al modelo base y una tasa de rechazo de 7/100 en su suite de 100 prompts, con delta de 0,00% en ARC-Challenge (97,00%), HumanEval (87,50%) y GSM8K (96,88%), y -0,50% en MMLU (82,00% frente a 82,50%). La distribucion usa el codec GeoRefine BCTX v2 (`bitexact_context_ans` + `lzma_raw` para tensores pequenos o no BF16), con 1.184/1.184 tensores verificados por SHA-256 y 0 ULP de error en la reconstruccion.

## Capacidades

- Generacion de texto conversacional y multimodal (image-text-to-text): acepta imagenes y texto como entrada.
- Razonamiento y conocimiento general (ARC-Challenge 97%, MMLU 82%).
- Razonamiento matematico (GSM8K 96,88%).
- Generacion de codigo (HumanEval pass@1 87,5%).
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible, aunque los tags incluyen "agentic".
- Soporte de agentes y razonamiento multi-paso: etiquetado como "agentic" en los tags.
- Capacidades multilingues: ingles, chino y multilingue segun la model card.
- Modo "thinking" no confirmado; la evaluacion se realizo en modo non-thinking con decodificacion determinista (temperature=0).
- Comportamiento "uncensored" / abliterated: tasa de rechazo reducida a 7/100 segun el autor.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con entrada de imagenes (por ejemplo, capturas de pantalla o fotos de productos) gracias a su naturaleza vision-lenguaje; la reduccion de rechazos permite responder consultas sensibles sin bloqueos innecesarios.
- Generacion de codigo en produccion: con HumanEval pass@1 de 87,5% y soporte de despliegue en vLLM y SGLang, puede integrarse en pipelines de CI/CD para generacion de tests, revision de codigo o autocompletado asistido.
- Analisis de documentos con imagenes: extraccion de informacion de facturas, formularios o graficos combinando vision y razonamiento textual, aprovechando el pipeline image-text-to-text.
- Asistentes de investigacion sin filtros restrictivos: para equipos que necesitan explorar temas sensibles (seguridad, red teaming, analisis de contenido) donde los rechazos del modelo base resultan un obstaculo.
- Tutoria matematica y resolucion de problemas: con GSM8K de 96,88% en modo greedy, es adecuado para generar explicaciones paso a paso de problemas aritmeticos.
- Despliegue en infraestructura con VRAM limitada: gracias a la compresion sin perdida BCTX v2 (35,84 GB en disco frente a 54,71 GB en BF16), se reduce el almacenamiento y el ancho de banda de carga sin degradar los pesos.
- Evaluacion comparativa de tecnicas de abliteration: util como referencia reproducible (SHA-256 bit-exacto) para investigadores que comparan metodos de eliminacion de rechazos.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados externamente; evaluacion con temperature=0 y modo non-thinking):

| Benchmark | Qwen/Qwen3.8-27B (BF16) | Selenite-Qwen3.8-27B-Abliterated-Clear | Delta |
|---|---:|---:|---:|
| ARC-Challenge (N=200) | 97,00% | 97,00% | 0,00% |
| HumanEval (N=40, pass@1) | 87,50% | 87,50% | 0,00% |
| MMLU (N=200) | 82,50% | 82,00% | -0,50% |
| GSM8K (N=64, greedy 1024 tok) | 96,88% (62/64) | 96,88% (62/64) | 0,00% |
| Tasa de rechazo (100 prompts) | ~100/100 | 7/100 | -93 |
| Divergencia KL acumulada | 0,000 | 0,161 | — |

Las metricas del model-index coinciden con la tabla anterior (ARC 97, MMLU 82, GSM8K 96,88, HumanEval 87,5). No hay datos de benchmarks de vision publicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55 GB solo para pesos (54,71 GB), mas overhead de KV cache; en la practica requiere GPUs de 80 GB o superiores para contexto amplio.
- GPU recomendadas: A100 80GB, H100 80GB o H200 para BF16 completo; el paquete comprimido de 35,84 GB puede almacenarse en discos mas pequenos, pero la descompresion reconstruye los pesos BF16 completos.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16; requeriria cuantizacion adicional no incluida en este release (el autor menciona una variante "Facet" de ~17-20 GB que si cabe en 24 GB, pero es otro repositorio).
- Opciones de despliegue: vLLM, SGLang, MLX y PyTorch/transformers segun los tags; el paquete incluye un decoder C++/Python (`package/decoder/bitexact_context_codec.py`) para reconstruir safetensors o hacer streaming de tensores BF16 hacia PyTorch, vLLM o SGLang.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-GeoRefine-Context-abliterated (este) | 27B | no disponible | ARC 97, MMLU 82, GSM8K 96,88, HumanEval 87,5; rechazos 7/100 | Apache 2.0 | Hugging Face, 161 descargas |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | ARC 97, MMLU 82,5, GSM8K 96,88, HumanEval 87,5; rechazos ~100/100 | Apache 2.0 | Hugging Face |
| Selenite-Qwen3.8-27B-Clear | 27B | no disponible | No disponible | Apache 2.0 | Hugging Face (36,314 GB, 1,5307x) |
| Selenite-Qwen3.8-27B-Abliterated-Facet | 27B | no disponible | No disponible | Apache 2.0 | Hugging Face (20,225 GB, ~17 GB Low-VRAM) |
| Selenite-Qwen4-35B-A3B-Abliterated-Clear | 35B (A3B) | no disponible | No disponible (0/100 rechazos segun el autor) | Apache 2.0 | Hugging Face (74,553 GB) |

## Limitaciones y advertencias

- La abliteration elimina direcciones de rechazo del modelo; esto puede incrementar la probabilidad de generar contenido sensible, danino o inapropiado en produccion sin filtros adicionales.
- Los benchmarks son declarados por el autor y no estan verificados externamente (`verified: false` en el model-index); las muestras son pequenas (N=40 a N=200), lo que limita la significancia estadistica.
- La evaluacion se realizo en modo non-thinking y con decodificacion determinista; el rendimiento en otros modos puede diferir.
- No se detalla la longitud de contexto soportada ni el comportamiento en contextos largos.
- El codec BCTX v2 anade una capa de descompresion propietaria; el despliegue requiere integrar el decoder incluido o reconstruir los safetensors antes de usar frameworks estandar.
- El tamano en BF16 (~55 GB) exige hardware de gama alta; no es desplegable en GPU de consumo sin cuantizacion adicional.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos especificos del modelo base o de la intervencion de abliteration no documentados.
- El repositorio tiene pocas descargas (161) y un solo "like", lo que sugiere poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Tsotchke-Corporation/Qwen3.8-27B-GeoRefine-Context-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Selenite-Qwen3.8-27B-Clear: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Clear
- Selenite-Qwen3.8-27B-Abliterated-Clear: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Abliterated-Clear
- Selenite-Qwen4-35B-A3B-Clear: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen4-35B-A3B-Clear
- Selenite-Qwen4-35B-A3B-Abliterated-Clear: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen4-35B-A3B-Abliterated-Clear
- Selenite-Qwen3.8-27B-Facet: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Facet
- Selenite-Qwen3.8-27B-Abliterated-Facet: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Abliterated-Facet
