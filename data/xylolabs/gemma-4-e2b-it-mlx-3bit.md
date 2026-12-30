# Xylolabs/gemma-4-E2B-it-MLX-3bit

## Resumen

`Xylolabs/gemma-4-E2B-it-MLX-3bit` es una cuantización de 3 bits en formato MLX del modelo `google/gemma-4-E2B-it`, el miembro de 2.000 millones de parámetros de la familia Gemma 4 de Google DeepMind. Xylolabs aplica una pipeline propia de cuantización OBS/GPTQ con mapas de precisión por capa (entre 2 y 8 bits según el grupo de parámetros) para reducir el peso del repositorio de referencia a 2,0 GB, lo que permite ejecutar el modelo en equipos Apple Silicon con memoria unificada limitada.

El modelo base es un transformer multimodal de Gemma 4 con ventana de contexto de 128.000 tokens en las variantes pequeñas, soporte de más de 140 idiomas, modos de razonamiento configurables, soporte nativo de rol `system` y capacidad de function calling. La cuantización MLX de 3 bits es especialmente relevante para desarrolladores que despliegan inferencia local en macOS usando `mlx-lm`, donde el ahorro de memoria es crítico.

La ficha refleja la información disponible en la model card y los metadatos de Hugging Face. Varios datos del modelo base (parámetros exactos, detalles de entrenamiento, benchmarks publicados) no están presentes en la información proporcionada y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4, familia Google DeepMind); arquitectura exacta del modelo base no disponible |
| Parametros totales | No disponible (designación E2B; el recuento de índices de Hugging Face no está verificado y no debe usarse para inferir tamaño) |
| Parametros activos | No disponible (no se especifica si E2B es MoE) |
| Longitud de contexto | 128.000 tokens (según la documentación de Gemma 4 para modelos pequeños) |
| Tipos de cuantizacion | Cuantización MLX de 3 bits con precisión mixta por capa: embed_tokens 6 bits (group_size 128), embed_tokens_per_layer 2 bits (group_size 64), proyecciones per_layer 8 bits (group_size 64), proyecciones de atención 6 bits (group_size 64), down_proj 4 bits (group_size 128), gate/up_proj 3 bits (group_size 128), RMSNorm y layer_scalar en BF16 |
| Idiomas soportados | Más de 140 idiomas según Gemma 4; lista concreta no disponible en la ficha del modelo cuantizado |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (library_name: mlx) |

## Arquitectura y entrenamiento

La cuantización parte de `google/gemma-4-E2B-it` (revisión `4adf15748de9`), un modelo de la familia Gemma 4 con arquitectura transformer multimodal que procesa texto e imagen, y audio de forma nativa en las variantes E2B, E4B y 12B. Gemma 4 introduce modos de razonamiento configurables, soporte nativo del rol `system`, mayor ventana de contexto (128.000 tokens en los modelos pequeños) y function calling como característica nativa. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO, arquitectura interna exacta) no están disponibles en la información proporcionada.

La innovación principal de esta ficha es el proceso de cuantización de Xylolabs: cuantización OBS/GPTQ en MLX con un mapa de precisión heterogéneo por capa. Los embeddings y proyecciones de atención se mantienen a 6 bits con `group_size=128` o 64, las proyecciones `gate`/`up_proj` del MLP se comprimen a 3 bits, `down_proj` a 4 bits y `embed_tokens_per_layer` a 2 bits, con optimización de clipping L2-MSE y ALS en los grupos de embeddings (reducción declarada del 48,9 % de MSE en `embed_tokens_per_layer`). Las normas RMSNorm y los escalares de capa permanecen en BF16 para preservar la estabilidad numérica.

## Capacidades

- Generación de texto conversacional optimizada para instrucciones (variante `-it`).
- Razonamiento con modos de pensamiento configurables (etiquetas think) según la documentación de Gemma 4.
- Capacidades multimodales del modelo base: texto e imagen con soporte de resolución y relación de aspecto variable, y audio nativo en las variantes E2B.
- Soporte de function calling / tool calling nativo en Gemma 4, orientado a agentes autónomos.
- Soporte de rol `system` nativo para prompts estructurados.
- Capacidades multilingües en más de 140 idiomas.
- Capacidad de trabajo con contexto largo (hasta 128.000 tokens en modelos pequeños).
- Nota: estas capacidades provienen de la documentación del modelo base; la cuantización de 3 bits puede degradar parcialmente algunas de ellas (véase la sección de benchmarks y rendimiento).

## Casos de uso

- Asistente de programación local en macOS: se integra en `mlx-lm` para autocompletado, explicación de código y generación de funciones con function calling opcional, ejecutando un modelo de 2 GB de pesos en un Mac con 8 o 16 GB de memoria unificada.
- Chat conversacional en el dispositivo: el tamaño reducido (2,017 GB en disco) permite mantener el modelo residente en memoria en portátiles Apple Silicon para conversaciones multi-turno sin depender de la nube, aprovechando el contexto de 128.000 tokens en los usos que lo requieran.
- Prototipado rápido de agentes: con `mlx-lm` y el soporte de tool calling de Gemma 4, sirve para experimentar con bucles de razonamiento multi-paso antes de migrar a variantes de mayor precisión o tamaño.
- Generación de texto en aplicaciones de escritorio nativas para macOS: al estar integrado en la librería MLX de Apple, se puede incrustar en apps Swift/Objective-C que requieren inferencia local con baja huella de memoria.
- Análisis de documentos e imágenes en entornos sin conexión: el soporte multimodal del modelo base permite clasificar o resumir imágenes localmente, con la advertencia de que la cuantización de 3 bits reduce la fidelidad de salida (73–79 % de acuerdo top-1 frente a BF16).
- Evaluación de calidad de cuantizaciones: la ficha incluye métricas KL frente al modelo BF16 de referencia, por lo que es útil como punto de partida para pruebas de degradación en pipelines de evaluación propias.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de fidelidad frente al modelo BF16 de referencia (`bos=2`) medidos en `mlx-lm` sobre tres corpus. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Cuantización | Tamaño (GB) | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit (esta ficha) | 2,017 | 0,489960 | 73,08 % | 0,423991 | 79,16 % | 0,451081 | 77,40 % |
| Xylolabs MLX 4-bit | 3,160 | 0,064860 | 89,93 % | 0,056787 | 92,69 % | 0,062832 | 91,54 % |
| Xylolabs MLX 8-bit | 4,918 | 0,008656 | 96,49 % | 0,010666 | 97,23 % | 0,007009 | 97,31 % |

La KL de la variante de 3 bits es aproximadamente 7,5 veces mayor que la de 4 bits y más de 50 veces mayor que la de 8 bits, con una caída de 13–23 puntos porcentuales en acuerdo top-1 respecto a 4 bits. El ahorro de memoria frente a 4 bits es de 1,14 GB.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 2,017 GB de pesos en disco; en inferencia hay que sumar el estado de la caché KV, que a 128.000 tokens de contexto es significativa (no se proporciona cifra exacta).
- GPU recomendadas: hardware Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra), dado que MLX está optimizado para memoria unificada en macOS. No se mencionan GPUs NVIDIA ni AMD en la información disponible.
- ¿Cabe en GPU de consumo? En GPUs dedicadas estándar no es el formato previsto (MLX no está optimizado para CUDA); en Macs con 8 GB de memoria unificada es viable para contextos cortos, y con 16 GB o más para contextos mayores.
- Opciones de despliegue: `mlx-lm` es la librería indicada en la ficha (`pip install -U mlx-lm`; `mlx_lm.generate --model Xylolabs/gemma-4-E2B-it-MLX-3bit --prompt "Hello"`). No se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles.
- Repositorio: 2,0 GB; 739 descargas y 0 likes en el momento de la consulta.

## Comparativa con modelos similares

| Modelo | Tamaño en disco | Precisión | KL (WikiText-2) | Top-1 (WikiText-2) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Xylolabs gemma-4-E2B-it-MLX-3bit | 2,017 GB | 3-bit mixta | 0,489960 | 73,08 % | Apache 2.0 | HF, librería mlx |
| Xylolabs gemma-4-E2B-it-MLX-4bit | 3,160 GB | 4-bit | 0,064860 | 89,93 % | Apache 2.0 | HF, librería mlx |
| Xylolabs gemma-4-E2B-it-MLX-8bit | 4,918 GB | 8-bit | 0,008656 | 96,49 % | Apache 2.0 | HF, librería mlx |
| google/gemma-4-E2B-it (BF16) | no disponible | BF16 | referencia | referencia | Apache 2.0 | HF |

No se dispone en la información proporcionada de modelos comparables de otros autores con la misma configuración (MLX, 3 bits) para el modelo base gemma-4-E2B-it.

## Limitaciones y advertencias

- Degradación de calidad: la cuantización de 3 bits presenta una divergencia KL elevada (0,42–0,49) frente al BF16 y un acuerdo top-1 de solo 73–79 %, claramente inferior al de las variantes de 4 y 8 bits; no es adecuada para tareas que exijan máxima fidelidad (código crítico, matemáticas precisas, agentes con herramientas donde un error de razonamiento encadena fallos).
- La model card recomienda explícitamente esta variante solo para uso con memoria limitada ("below 4.5 bits per weight: for memory-limited use").
- Riesgo de alucinación: inherente al modelo base y probablemente incrementado por la cuantización agresiva de las capas MLP (`gate`/`up_proj` a 3 bits, `down_proj` a 4 bits).
- Sesgos: no se documentan sesgos conocidos en la información disponible; el modelo base de Google DeepMind no incluye análisis específico en la ficha.
- Contexto: la ficha del modelo cuantizado no documenta el impacto de la cuantización en el uso de contexto largo; las mediciones publicadas cubren ventanas de 512 tokens (hasta 80 secuencias en WikiText-2).
- Restricciones de licencia: Apache 2.0, con uso comercial permitido, pero hereda las obligaciones y avisos del modelo base Gemma 4 (consulta los términos específicos de Google Gemma 4).
- Requisito de dependencias: la ejecución requiere `mlx-lm` actualizado; el flujo de trabajo está orientado a macOS/Apple Silicon.
- No se han publicado resultados de benchmarks académicos que verifiquen el rendimiento tras la cuantización en tareas de razonamiento, código o matemáticas.

## Enlaces

- [Hugging Face: Xylolabs/gemma-4-E2B-it-MLX-3bit](https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-3bit)
- [Modelo base: google/gemma-4-E2B-it](https://huggingface.co/google/gemma-4-E2B-it)
- [Versión MLX 4-bit](https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-4bit)
- [Versión MLX 8-bit](https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-8bit)
- [BENCHMARKS.md](https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-3bit/blob/main/BENCHMARKS.md)
- [Guía de ejecución del Model Zoo de Xylolabs](https://modelzoo.xylolabs.com/m/gemma-4-e2b-it-mlx-3bit/)
- [ml-explore/mlx-lm](https://github.com/ml-explore/mlx-lm)
- [Repositorio de la pipeline Xylolabs (tensix-bfp-gptq)](https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg)
- [Colección Gemma 4 en Hugging Face](https://huggingface.co/collections/google/gemma-4)
- [GitHub de Google Gemma](https://github.com/google-gemma)
- [Blog de lanzamiento de Gemma 4](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/)
- [Documentación de Gemma 4](https://ai.google.dev/gemma/docs/core)
- [Informe técnico (arXiv:2607.02770)](https://arxiv.org/abs/2607.02770)
- [Licencia Gemma 4](https://ai.google.dev/gemma/docs/gemma_4_license)
- [Licencia Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)
- [Google DeepMind Gemma](https://deepmind.google/models/gemma/)
