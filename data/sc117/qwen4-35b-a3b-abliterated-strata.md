# SC117/Qwen4-35B-A3B-abliterated-Strata

## Resumen

Qwen4-35B-A3B-abliterated-Strata es una versión modificada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario SC117 en Hugging Face. Se trata de una abliteración (eliminación de la dirección de rechazo en el espacio de activaciones) aplicada mediante un transplante de tensores in-situ sobre el pack nativo `strata_v1.2` del modelo base, manteniendo el resto de tensores byte a byte idénticos al original. El resultado es un modelo sin los mecanismos de rechazo habituales, orientado a red-teaming y a usos donde las respuestas filtradas del modelo original resultan un obstáculo.

El modelo base es un MoE de 35B parámetros totales con aproximadamente 3B activos por token, e incorpora visión, MTP (multi-token prediction) y un mecanismo de capas con PLE de n-gramas de 20,5B parámetros. La abliteración afecta únicamente a 52 escritores densos y 6.656 bloques `down_proj` de expertos enrutados en las capas L8–L33, reencodeados en bloques FWHT-128 nativos (S8_K, S6_K, S5_K, S4_K, S2_E8P, S1.5). El resto de los 842 tensores del tronco permanecen intactos.

La relevancia de esta ficha radica en que documenta una de las variantes abliteradas más descargadas del ecosistema Qwen4 (más de 511.000 descargas), con un formato de cuantización propio (Strata) que convive con alternativas GGUF del mismo autor. Es importante señalar que el propio autor advierte de una penalización de rendimiento en prefill con el formato `.strata` nativo frente a GGUF, y recomienda su release UD-GGUF para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts) transformer con visión, MTP (multi-token prediction) y capas PLE de n-gramas |
| Parámetros totales | 35B (20.480.395.008 según safetensors del repo) |
| Parámetros activos | ~3B por token |
| Longitud de contexto | 1M tokens (según referencia a "Strata Vision/MTP/1M" en la model card) |
| Tipos de cuantización | Strata nativo: S8_K, S6_K, S5_K, S4_K, S2_E8P, S1.5 (FWHT-128); releases GGUF: UD-IQ2_XS a UD-Q8_K_XL, IQ3_XXS, IQ2_S, NVFP4 (Basalt) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` nativo (packs Ultra, Balanced, Compact); GGUF en releases companion; NVFP4 en Basalt |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura mixture-of-experts: 35B parámetros totales con aproximadamente 3B activos por token, lo que reduce el coste computacional de inferencia manteniendo capacidad de representación. Incorpora un módulo de visión (pipeline `image-text-to-text`), predicción multi-token (MTP) para decodificación especulativa y un mecanismo de capas con PLE (probablemente "per-layer embeddings" o componente similar) de n-gramas que aporta 20,5B parámetros adicionales por capa. Soporta contexto largo de hasta 1M tokens.

La modificación de SC117 no reentrena el modelo: aplica una abliteración in-situ sobre el pack `strata_v1.2` del modelo oficial (`strata-engine/Qwen4-35B-A3B-Strata`). Concretamente, se abliteran los 52 escritores densos y los 6.656 bloques `down_proj` de expertos enrutados en las capas L8–L33, partiendo de BF16 sin pérdida y bajo la receta bloqueada `P3`, y se reencodean en bloques FWHT-128 nativos con las escalas de suavizado WSP por experto preservadas byte a byte. Los 842 tensores restantes del tronco, los 3.584 expertos no objetivo y todos los ficheros companion permanecen idénticos al oficial. No se dispone de información sobre el dataset de entrenamiento original ni sobre el proceso de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso, con soporte de modo de razonamiento (reasoning) según los tags del modelo.
- Comprensión de imágenes (pipeline `image-text-to-text`): el modelo acepta entradas imagen-texto.
- Generación de código y matemáticas (capacidades heredadas del modelo base Qwen4, aunque no se detallan benchmarks específicos).
- Predicción multi-token (MTP) para decodificación especulativa y mayor throughput.
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidades multilingües limitadas a inglés y chino según la model card.
- Comportamiento "uncensored": la abliteración elimina la dirección de rechazo, por lo que el modelo no aplica los filtros de seguridad del original.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Soporte de agentes: no confirmado explícitamente en la información disponible.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo sirve para probar la robustez de pipelines de moderación y filtros de contenido, ya que su abliteración permite generar respuestas que el modelo original rechazaría, facilitando la identificación de fallos en clasificadores.
- Investigación sobre alineación y abliteración: permite estudiar el efecto de eliminar la dirección de rechazo en un MoE de 35B con visión y contexto de 1M, comparando comportamiento antes y después del transplante de tensores.
- Análisis de documentos largos con imágenes: gracias al contexto de 1M tokens y a la entrada image-text-to-text, puede procesar informes extensos con figuras, tablas escaneadas y anexos en una sola pasada.
- Generación de contenido creativo sin restricciones: para proyectos de ficción, guiones o narrativa que requieran explorar temas sensibles sin los filtros del modelo base, con la advertencia de revisión humana posterior.
- Experimentación con cuantizaciones Strata: el pack permite evaluar el rendimiento de los bloques FWHT-128 (S8_K a S1.5) frente a GGUF en cargas de trabajo reales, útil para investigadores de compresión de modelos.
- Despliegue en entornos de investigación con GPUs de gama alta: la variante Basalt NVFP4 está pensada para Blackwell, y la GSQ-RCO en IQ3_XXS/IQ2_S permite ejecutar el modelo en 12–16 GB de VRAM para tareas de código y razonamiento.
- Evaluación comparativa de formatos: útil para medir la penalización de prefill del formato `.strata` nativo frente a GGUF en llama.cpp, tal como advierte el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo completo en BF16 ronda los 70 GB (35B parámetros × 2 bytes, más los 20,5B de PLE); el repo ocupa 97,3 GB. Las cuantizaciones reducen sustancialmente este requisito.
- La variante GSQ-RCO en IQ3_XXS e IQ2_S está pensada para 12–16 GB de VRAM, según la model card, orientada a código y razonamiento.
- La variante Basalt NVFP4 está optimizada para GPUs Blackwell (serie RTX 50xx, B100/B200).
- GPU recomendadas: A100 80GB o H100 para el modelo completo en BF16; RTX 4090 (24 GB) para cuantizaciones intermedias tipo Q4/Q5; GPUs de 12–16 GB para las variantes IQ2/IQ3.
- Cabe en GPU de consumo: sí, en cuantizaciones bajas (IQ2_S, IQ3_XXS) según el autor; en Q4-lite y superiores requiere 24 GB o más.
- Opciones de despliegue: llama.cpp (modo GGUF y modo Strata GGUF), motor Strata nativo para packs `.strata`, y presumiblemente vLLM/TGI para el modelo base (no confirmado para el formato Strata).
- Latencia y throughput: el autor advierte de un prefill notablemente más lento en el formato `.strata` nativo frente a GGUF en algunas plataformas y releases; no se proporcionan cifras concretas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SC117/Qwen4-35B-A3B-abliterated-Strata | 35B totales / ~3B activos | 1M | Apache 2.0 | `.strata` nativo + GGUF companion | Abliterado, visión, MTP, PLE |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | 1M | Apache 2.0 | safetensors | Modelo original con filtros de seguridad |
| strata-engine/Qwen4-35B-A3B-Strata | 35B totales / ~3B activos | 1M | Apache 2.0 | `.strata` | Pack oficial Strata sin abliterar |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / ~3B activos | 1M | Apache 2.0 | GGUF (8 tiers) | Misma receta P3, recomendado por el autor para producción |

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo del modelo: puede generar contenido dañino, ilegal o explícitamente sensible sin filtro. No debe desplegarse en aplicaciones de cara al público sin una capa de moderación externa.
- Sesgos conocidos: no se documentan en la información disponible, pero al derivar del modelo base Qwen4 hereda los sesgos de sus datos de entrenamiento, además de los posibles sesgos introducidos por la abliteración en las capas L8–L33.
- Riesgo de alucinación: inherente a los modelos de lenguaje; la abliteración no lo mitiga y puede incrementarlo en dominios donde el rechazo actuaba como salvaguarda.
- Limitaciones de idioma: solo inglés y chino según la model card; el rendimiento en castellano no está garantizado ni documentado.
- Penalización de rendimiento del formato `.strata` nativo: prefill más lento y limitaciones de features en algunas plataformas frente a GGUF, según el propio autor; se recomienda el release UD-GGUF para producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y la responsabilidad del uso recae en el desplegador.
- El modelo base Qwen4-35B-A3B y sus derivados pueden estar sujetos a las condiciones de uso de Alibaba Qwen; conviene revisar la licencia del modelo base antes de un despliegue comercial.
- No se confirma soporte de tool calling ni de agentes en la información disponible; verificar antes de integrar en pipelines agénticos.

## Enlaces

- Hugging Face: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack Strata oficial: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Release UD-GGUF: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Release GSQ-RCO-GGUF: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Release Basalt NVFP4: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata/blob/main/README.zh-CN.md
