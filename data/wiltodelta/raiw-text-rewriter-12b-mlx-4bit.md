# wiltodelta/raiw-text-rewriter-12b-mlx-4bit

## Resumen

RAIW Text Rewriter 12B MLX 4-bit es una cuantizacion en 4 bits para Apple Silicon del modelo `wiltodelta/raiw-text-rewriter-12b`, un reescritor de texto orientado a la "humanizacion" de textos generados por IA manteniendo los hechos intactos (style transfer factual). Lo publica el usuario wiltodelta y esta construido sobre `google/gemma-4-12B-it` (Apache-2.0), del que hereda la arquitectura `gemma4_unified` de 12.000 millones de parametros.

El modelo resuelve un problema muy concreto: reescribir borradores con estilo de IA para que suenen mas humanos sin alterar cifras, listas, fechas ni relaciones semanticas. Se distribuye como checkpoint MLX (`q_bits=4`, `q_group_size=64`, 4,501 bits por peso, unos 6,27 GiB) para ejecutarse en macOS sobre Apple Silicon con Python 3.11-3.14 mediante `mlx-lm` o la herramienta `remove-ai-watermarks`.

Su relevancia actual es doble: por un lado cubre 9 idiomas (en, ru, de, fr, es, pt, zh, ja, ko) con una evaluacion declarada por el autor de 99,1% de exactitud en NLI bidireccional no ingles y 100% de preservacion exacta de numeros y listas en modo API; por otro, el propio autor advierte de que la tasa de deteccion humana en GPTZero 5.0b es solo del 50%, lo que acota mucho las expectativas de "evasion de detectores".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `gemma4_unified` (familia Gemma 4, modelo base `google/gemma-4-12B-it`) |
| Parametros totales | 12B (segun nombre del modelo y modelo base; recuento de parametros no verificado) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 4-bit (`q_bits=4`, `q_group_size=64`, 4,501 bpw, 6,27 GiB); existen variantes bf16, GGUF y MLX 4-bit de 4B y 9B |
| Idiomas soportados | en, ru, de, fr, es, pt, zh, ja, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |
| Modelo base | `wiltodelta/raiw-text-rewriter-12b` (relacion: quantized) |
| Checkpoint de referencia | `gemma4-12b-v11-2-dpo` |
| Tamano del repositorio | 6,7 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es la de Gemma 4 (`gemma4_unified`), un transformer de 12.000 millones de parametros del que este repositorio solo modifica la cuantizacion: se trata de una version MLX en 4 bits con tamano de grupo 64 generada con `mlx-lm`, que ocupa 6,27 GiB y rinde a 4,501 bits por peso. El checkpoint de referencia del autor es `gemma4-12b-v11-2-dpo`, lo que indica un ajuste posterior al preentrenamiento mediante DPO (Direct Preference Optimization); no se detallan el numero de tokens de entrenamiento, la composicion del dataset ni otros datos de alineacion (RLHF, SFT) en la informacion disponible.

La innovacion principal del proyecto no es arquitectonica sino de aplicacion: un ajuste de "style transfer factual" que decompa la tarea en reescritura estilistica y verificacion de preservacion de contenido. El propio autor ilustra el compromiso con un ejemplo en el que el numero (25%), la fecha (6 de mayo de 2025) y el sujeto (Mina Park) deben mantenerse, pero no la relacion temporal implicita ("required a second review" frente a "needed a second look"). El ajuste se evalua en 9 idiomas y en modo API con documentos de 18 referencias.

## Capacidades

- Reescritura de texto con transferencia de estilo: transforma borradores con marcas estilisticas de IA en variantes de estilo mas natural manteniendo cifras, listas, fechas y entidades.
- Preservacion exacta de numeros y listas en modo API: 100% de exactitud declarada sobre un conjunto de 18 documentos.
- Multilingue: 9 idiomas (ingles, ruso, aleman, frances, espanol, portugues, chino, japones y coreano); 99,1% de exactitud en NLI bidireccional para idiomas distintos del ingles, segun el autor.
- Generacion de texto conversacional: `pipeline_tag` text-generation, uso mediante prompts de reescritura.
- Integracion como backend de reescritura en la CLI `remove-ai-watermarks` (`--rewriter-backend mlx`).
- Ejecucion local en Apple Silicon sin GPU discreta, con huella de memoria de 6,27 GiB.
- No se declaran capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Edicion editorial asistida en espanol: el modelo reescribe un borrador con estructura y giros tipicos de IA y conserva fechas, cifras y nombres, por lo que un editor humano solo revisa estilo y matices de significado; adecuado por su cobertura de espanol y su evaluacion de preservacion de numeros.
- Contenido multilingue en 9 idiomas: un equipo puede pasar el mismo articulo por el modelo en en, de, fr, es, pt, ru, zh, ja o ko manteniendo entidades y datos; util para redacciones o medios con publicaciones paralelas.
- Normalizacion de textos en pipelines de documentacion: integrar el modelo como paso intermedio de un pipeline que recibe texto generado por otro LLM y lo "estiliza" antes de publicar, usando el modo API para garantizar preservacion exacta de listas y numeros.
- Herramientas de escritura local para usuarios de Apple Silicon: ejecucion en un Mac con 8-16 GB de memoria unificada con `mlx-lm` o `remove-ai-watermarks`, sin enviar el texto a servicios en la nube, apropiado por privacidad y por la disponibilidad del formato MLX.
- Procesamiento en lote de articulos y posts: el tamano de 6,27 GiB permite procesar documentos largos de uno en uno en portatiles Apple; el autor sugiere la variante de 4B para maquinas de 8 GB con borradores cortos.
- Investigacion sobre deteccion de texto IA: el modelo sirve como generador controlado en estudios de robustez de detectores como GPTZero, dado que el autor reporta tasas del 50% en textos largos reales.
- Prototipado de reescritura de parrafos en una aplicacion conversacional: peticiones de un turno por parrafo con salida en el mismo idioma de entrada.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el `model-index` de la model card:

| Metrica | Conjunto de evaluacion | Valor |
|---|---|---|
| NLI bidireccional no-EN (mDeBERTa-v3), exactitud | RAIW 28-Text H2H + 18-Doc Multilingual API Suite (v11) | 99,1% |
| Preservacion exacta de numeros y listas en modo API (N=18), exactitud | RAIW 28-Text H2H + 18-Doc Multilingual API Suite (v11) | 100% |
| Tasa humana en GPTZero 5.0b (posts y blogs largos reales, N=12), exactitud | RAIW 28-Text H2H + 18-Doc Multilingual API Suite (v11) | 50% |

Los tres valores proceden del propio autor y figuran como no verificados (`verified: false`). No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria requerida: 6,27 GiB para los pesos en 4-bit MLX; el autor presupone unos 10 GB de memoria para el modelo de 12B a 4 bits en ejecucion.
- Plataforma recomendada: macOS en Apple Silicon con Python 3.11-3.14 y `mlx-lm` (la cuantizacion MLX no usa CUDA).
- GPU discretas (A100, H100, RTX 4090) no aplican a este repositorio; para NVIDIA o CPU convendria la variante GGUF de `wiltodelta/ai-text-humanizer` o los pesos bf16 del modelo base.
- Cabe en equipos Apple de 16 GB o mas de memoria unificada; en maquinas de 8 GB el autor recomienda la variante de 4B (`wiltodelta/raiw-text-rewriter-4b-mlx-4bit`) con borradores cortos.
- Opciones de despliegue: `mlx-lm` (libreria declarada) y la CLI `remove-ai-watermarks` con `--rewriter-backend mlx`; para Ollama o `llama.cpp` se ofrece GGUF en `wiltodelta/ai-text-humanizer`; demo en ZeroGPU en el Space `wiltodelta/ai-text-humanizer`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion / formato | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wiltodelta/raiw-text-rewriter-12b-mlx-4bit (este) | 12B | MLX 4-bit (4,501 bpw, 6,27 GiB) | No disponible | Apache-2.0 | HF, solo Apple Silicon |
| wiltodelta/raiw-text-rewriter-4b-mlx-4bit | 4B | MLX 4-bit | No disponible | Apache-2.0 | HF, recomendado para 8 GB |
| wiltodelta/raiw-text-rewriter-9b-mlx-4bit (Qwen3.5-9B) | 9B | MLX 4-bit | No disponible | No disponible | HF, version "legacy" segun el autor |
| wiltodelta/raiw-text-rewriter-12b (bf16) | 12B | bf16 | No disponible | Apache-2.0 | HF, pesos completos y benchmarks |
| wiltodelta/ai-text-humanizer (GGUF) | No disponible | GGUF | No disponible | No disponible | HF / Ollama / llama.cpp |

## Limitaciones y advertencias

- La evaluacion declarada no esta verificada (`verified: false`) y procede del propio autor del modelo.
- Tasa de evasion de detectores limitada: solo el 50% de los textos largos (posts y blogs reales, N=12) pasaron como humanos en GPTZero 5.0b, segun el autor.
- Riesgo de perdida de matices semanticos: el autor ilustra como un cambio de "second review" a "second look" puede alterar si la accion ya ocurrio, incluso manteniendo todas las cifras.
- Riesgo de alucinacion y de reescritura infiel en documentos largos; el propio autor recomienda comprobar la distincion entre datos.
- Etiqueta `ai-watermark-removal`: el uso para eludir sistemas de deteccion de contenido IA plantea dudas eticas y de cumplimiento en plataformas academicas, editoriales y laborales; la licencia Apache-2.0 no restringe legalmente el uso, pero las condiciones de servicio de terceros pueden hacerlo.
- El repositorio solo ejecuta nativo en Apple Silicon (formato MLX); el contexto maximo no se declara, lo que dificulta planificar documentos largos.
- Solo se apoya en el conjunto de evaluacion del autor (28 textos H2H y 18 documentos API), lo que limita la generalizacion a otros dominios y estilos.
- Variante "legacy" Qwen3.5-9B: el autor la mantiene solo para reproducir evaluaciones antiguas o flujos fijados a ese checkpoint.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/wiltodelta/raiw-text-rewriter-12b-mlx-4bit
- Modelo base bf16 y benchmarks completos: https://huggingface.co/wiltodelta/raiw-text-rewriter-12b
- Variante 4B MLX 4-bit: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b
- Variante 4B MLX 4-bit (enlace de la model card): https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-mlx-4bit
- Variante 9B (Qwen3.5-9B, legacy): https://huggingface.co/wiltodelta/raiw-text-rewriter-9b
- Variante 9B MLX 4-bit: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b-mlx-4bit
- GGUF para Ollama / llama.cpp: https://huggingface.co/wiltodelta/ai-text-humanizer
- Demo ZeroGPU: https://huggingface.co/spaces/wiltodelta/ai-text-humanizer
- GitHub (proyecto humanizador): https://github.com/wiltodelta/ai-text-humanizer
- GitHub (CLI remove-ai-watermarks): https://github.com/wiltodelta/remove-ai-watermarks
- Pagina del proyecto: https://wiltodelta.com/projects/ai-text-humanizer/
- Herramientas alojadas: https://raiw.cc
