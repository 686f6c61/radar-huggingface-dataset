# Xylolabs/gemma-4-E2B-it-MLX-3bit

## Resumen

Gemma 4 E2B IT MLX 3-bit es una cuantización de 3 bits de los pesos de `google/gemma-4-E2B-it`, la variante instructiva de 2 mil millones de parámetros efectivos de la familia Gemma 4 de Google DeepMind. La conversión y cuantización la firma Xylolabs mediante una técnica propia de cuantización OBS/GPTQ sobre el formato MLX, pensada para ejecución en Apple Silicon. El resultado es un repositorio de 2,0 GB que reduce drásticamente el espacio ocupado frente a las variantes de 4 y 8 bits del mismo autor, a costa de una pérdida medible de fidelidad respecto al modelo BF16 de referencia.

El modelo base es multimodal (texto e imagen, con audio nativo en las variantes E2B, E4B y 12B), soporta más de 140 idiomas y una ventana de contexto de 128K tokens en los modelos pequeños de la familia. Incorpora modo de razonamiento configurable, soporte nativo de rol `system` y function calling, lo que lo sitúa como una opción orientada a despliegue en portátiles y dispositivos de borde.

La relevancia de esta ficha concreta es práctica: permite ejecutar un modelo Gemma 4 instructivo en Macs con memoria unificada limitada, a cambio de asumir una divergencia de distribución notable frente al BF16 (KL de 0,49 en WikiText-2 y un 73,08% de acuerdo top-1). Es una opción de compromiso para prototipado y entornos con restricciones de memoria, no para producción de alta fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, imagen y audio en variantes E2B/E4B/12B); el modelo base E2B pertenece a la familia Gemma 4 con variantes densas y MoE |
| Parametros totales | no disponible (el recuento del repositorio no está verificado; no se infiere del tamaño de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K tokens (según la documentación de la familia Gemma 4 para modelos pequeños) |
| Tipos de cuantizacion | 3 bits mixtos por grupo de capas: 2, 3, 4, 6 y 8 bits afín con group_size variable; RMSNorm y layer_scalar en BF16 |
| Idiomas soportados | más de 140 idiomas según la familia Gemma 4; el repositorio no declara lista propia |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia Gemma 4, que combina variantes densas y de mezcla de expertos según el tamaño. La variante E2B es la más pequeña de la familia y está diseñada para ejecución en dispositivo: procesa texto e imagen con resolución y relación de aspecto variables, y añade audio de forma nativa. La familia incorpora razonamiento con modos de pensamiento configurables, soporte nativo del rol `system` y function calling. Los detalles de composición del dataset de preentrenamiento, número de tokens y etapas de alineación (RLHF/DPO) no están disponibles en la información proporcionada; la model card remite al informe técnico de Gemma 4.

La aportación de esta ficha es la cuantización. Xylolabs aplica OBS/GPTQ con un mapa de precisión por grupos de capas: embeddings y `lm_head` atados a 6 bits (group_size 128) con recorte L2-MSE y ALS; `embed_tokens_per_layer` a 2 bits (group_size 64, con reducción de MSE del 48,9%); proyecciones específicas por capa a 8 bits; proyecciones de atención q/k/v/o a 6 bits; `down_proj` del MLP a 4 bits; y `gate`/`up_proj` a 3 bits. Las normas RMS y el escalar de capa se mantienen en BF16. El resultado es una media inferior a 4,5 bits por peso, con un tamaño de 2,017 GB.

## Capacidades

- Generación de texto conversacional con plantilla de chat instructiva y modo de pensamiento configurable (etiquetas think), desactivable en decodificación voraz.
- Razonamiento multi-paso y resolución de problemas, heredado del diseño de la familia Gemma 4.
- Codificación y tareas de agente, con soporte nativo de function calling según la documentación de la familia.
- Procesamiento de imagen con relación de aspecto y resolución variables (capacidad del modelo base, sujeta a la fidelidad de la cuantización).
- Entrada de audio nativa en las variantes E2B, E4B y 12B del modelo base.
- Soporte multilingüe de más de 140 idiomas según la familia.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Ejecución local en Apple Silicon mediante `mlx-lm`.

## Casos de uso

- Prototipado en Mac con memoria unificada limitada: cargar el modelo con `mlx_lm.generate` para validar flujos conversacionales antes de pasar a una cuantización de 4 u 8 bits, ya que 2,0 GB caben en equipos con 8 GB de RAM unificada.
- Asistentes de texto locales y sin conexión: el modelo puede gestionar conversaciones multi-turno con contexto largo (hasta 128K tokens en el modelo base) en un portátil, útil para entornos con requisitos de privacidad.
- Generación de código asistida en el editor: con soporte de function calling, puede integrarse en herramientas de autocompletado o agentes de refactorización locales, aceptando la pérdida de fidelidad del 3 bits para tareas de sugerencia.
- Clasificación y extracción de información sobre documentos: usar el contexto extendido para resumir o etiquetar textos largos en pipelines por lotes ejecutados en local.
- Evaluación comparativa de cuantizaciones: sirve como punto de referencia de bajo bit para medir el impacto de la cuantización frente a las variantes 4 y 8 bits del mismo autor con las métricas KL y top-1 publicadas.
- Educación e investigación: reproducir experimentos de cuantización OBS/GPTQ en MLX con un modelo multimodal pequeño y licencia Apache 2.0.
- Demos interactivas en dispositivos de borde: aplicaciones de chat o descripción de imágenes en hardware Apple sin GPU dedicada.

## Benchmarks y rendimiento

Métricas publicadas por el autor, medidas en `mlx-lm` contra la referencia BF16 (`bos=2`) sobre WikiText-2 (80x512), chat de texto plano (38x512) y prosa reservada (40x512). La comprobación de respuestas usa decodificación voraz con `enable_thinking=False` y referencia BF16 de 6/7.

| Cuantización | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 2,017 | 0,489960 | 73,08% | 0,423991 | 79,16% | 0,451081 | 77,40% | 6/7 |
| Xylolabs MLX 4-bit | 3,160 | 0,064860 | 89,93% | 0,056787 | 92,69% | 0,062832 | 91,54% | 6/7 |
| Xylolabs MLX 8-bit | 4,918 | 0,008656 | 96,49% | 0,010666 | 97,23% | 0,007009 | 97,31% | no disponible |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta cuantización concreta.

## Requisitos de hardware

- VRAM o memoria unificada estimada para inferencia: en torno a 2,0 GB para los pesos en 3 bits, más el espacio de trabajo del runtime MLX (KV cache y activaciones), que crece con la longitud de contexto.
- Cabe en GPUs de consumo y en Apple Silicon: el tamaño de 2,0 GB permite ejecución en Macs con 8 GB de memoria unificada, y en GPUs de consumo con al menos 4-6 GB de VRAM considerando el overhead.
- GPUs recomendadas: no aplica de forma nativa, ya que el formato es MLX y está orientado a Apple Silicon (series M1 a M4). Para CUDA se requeriría reconvertir a otro formato.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), y herramientas compatibles con MLX. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Xylolabs gemma-4-E2B-it MLX 3-bit | no disponible | 128K (modelo base) | 2,017 GB | apache-2.0 | MLX safetensors | KL WikiText-2 0,490; top-1 73,08% |
| Xylolabs gemma-4-E2B-it MLX 4-bit | no disponible | 128K (modelo base) | 3,160 GB | apache-2.0 | MLX safetensors | KL 0,065; top-1 89,93% |
| Xylolabs gemma-4-E2B-it MLX 8-bit | no disponible | 128K (modelo base) | 4,918 GB | apache-2.0 | MLX safetensors | KL 0,009; top-1 96,49% |
| google/gemma-4-E2B-it (BF16) | no disponible | 128K | no disponible | apache-2.0 | safetensors | Referencia de fidelidad |

## Limitaciones y advertencias

- Pérdida de fidelidad significativa: el KL de 0,49 en WikiText-2 y el 73,08% de acuerdo top-1 indican una divergencia considerable respecto al BF16; no es adecuado para tareas que exijan alta precisión factual.
- Riesgo de alucinación acentuado por la cuantización agresiva a 2 y 3 bits en varias capas, incluida la proyección por capa de embeddings.
- El recuento de parámetros del repositorio no está verificado; no deben inferirse tamaños ni requisitos de VRAM a partir de él.
- La licencia Apache 2.0 del repositorio debe conciliarse con la licencia del modelo base de Google; conviene revisar los términos de Gemma 4 antes de uso comercial.
- Formato MLX: no es directamente portable a CUDA sin reconversión; limita el despliegue a entornos Apple Silicon o a herramientas que lean MLX.
- Idiomas: aunque la familia declara más de 140 idiomas, la cuantización puede degradar el rendimiento en lenguas de bajos recursos; no hay evaluación específica por idioma.
- Capacidades multimodales (imagen, audio) heredadas del modelo base, pero sin métricas publicadas que confirmen su preservación tras la cuantización.
- Sesgos: no se documentan sesgos específicos en la información disponible; se heredan los del modelo base.
- Uso en producción: se recomienda validar con la propia evaluación del equipo antes de desplegar, y considerar la variante de 4 u 8 bits si la fidelidad es crítica.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Variante 4 bits: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-4bit
- Variante 8 bits: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-8bit
- Repositorio de la técnica de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
