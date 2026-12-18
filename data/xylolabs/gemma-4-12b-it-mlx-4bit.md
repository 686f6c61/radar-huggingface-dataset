# Xylolabs/gemma-4-12B-it-MLX-4bit

## Resumen

`Xylolabs/gemma-4-12B-it-MLX-4bit` es una cuantización a 4 bits en formato MLX del modelo `google/gemma-4-12B-it`, publicada por Xylolabs. No es un modelo entrenado desde cero: es una conversión de los pesos de texto del Gemma 4 12B Unified de Google DeepMind a MLX (el framework de Apple Silicon) y su posterior cuantización a 4 bits, eliminando las torres de visión y audio del modelo original. El resultado es un checkpoint de 6,896 GB pensado para ejecutarse con `mlx-lm` en hardware Apple.

El modelo base pertenece a la familia Gemma 4, que combina arquitecturas densas y Mixture-of-Experts, ventana de contexto de hasta 256K tokens en los modelos medianos (128K en los pequeños), soporte multilingüe en más de 140 idiomas y modos de razonamiento configurables. La versión 12B es multimodal en origen (texto, imagen, vídeo y audio), pero esta conversión descarta vídeo, imagen y audio y conserva únicamente la pila de texto, lo que reduce el tamaño de despliegue a costa de perder esas capacidades.

Su relevancia práctica es acotada pero clara: permite ejecutar un modelo de 12B parámetros en Mac con memoria unificada moderada usando MLX, con licencia Apache 2.0 y un compromiso de precisión documentado frente a los pesos BF16 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida (sliding window local + atención global, última capa global); familia Gemma 4, variante 12B densa |
| Parametros totales | 12B (según el nombre del modelo base; recuento de parámetros no verificado en el repo) |
| Parametros activos | No aplica (variante densa; la familia incluye también MoE 26B A4B) |
| Longitud de contexto | Hasta 256K tokens en el modelo base (los modelos pequeños de la familia: 128K) |
| Tipos de cuantizacion | 4 bits (este repo); existe también una versión 8 bits de Xylolabs |
| Idiomas soportados | Más de 140 idiomas según la model card del modelo base; no se detallan en el repo |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (`gemma4_unified`, librería `mlx`) |
| Tamano del repo | 6,9 GB (6,896 GB según la tabla de precisión) |
| Modelo base | `google/gemma-4-12B-it` |
| Modalidades en este repo | Solo texto (torres de visión y audio omitidas) |
| Librería | `mlx-lm` (probado con 0.32.2) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 12B parámetros de la familia Gemma 4 de Google DeepMind. Emplea un mecanismo de atención híbrido que intercala atención local de ventana deslizante con atención global completa, garantizando que la última capa sea siempre global; según la model card, este diseño busca combinar velocidad de procesamiento y baja huella de memoria. La familia Gemma 4 se publica en variantes densas y MoE (E2B, E4B, 12B, 26B A4B y 31B), con variantes preentrenadas e instruction-tuned.

El modelo base es multimodal nativo (texto, imagen, vídeo y audio, con audio nativo en E2B, E4B y 12B) y "encoder-free", es decir, sin codificadores separados para las modalidades no textuales. Esta conversión de Xylolabs conserva únicamente los pesos de texto y descarta las torres de visión y audio, por lo que las capacidades multimodales del original no están disponibles aquí.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO. La model card del modelo base menciona modos de razonamiento configurables, soporte nativo de rol `system` y mejoras en capacidades de código y agentes, pero sin cifras de entrenamiento. Tampoco se documentan innovaciones específicas de la cuantización más allá de la conversión a MLX y el ajuste a 4 bits.

## Capacidades

- Generación de texto conversacional en modo instruction-tuned (etiqueta `conversational`).
- Razonamiento con modos de pensamiento configurables, heredados del modelo base (la model card menciona "configurable thinking modes").
- Capacidades de código y flujos agénticos mejoradas respecto a generaciones anteriores de Gemma, según la model card del base.
- Soporte nativo de function calling / tool calling en el modelo base.
- Soporte del rol `system` nativo para conversaciones estructuradas.
- Multilingüe: más de 140 idiomas según la model card del base.
- **No** incluye visión, vídeo ni audio en este repo: las torres correspondientes se omitieron en la conversión.
- Ventana de contexto de hasta 256K tokens en el modelo base (aunque la cuantización a 4 bits degrada la fidelidad, ver más abajo).

## Casos de uso

- **Asistente conversacional local en Mac**: ejecutar `mlx_lm.chat` con el modelo para conversaciones multi-turno en Apple Silicon, aprovechando el soporte nativo del rol `system` y la ventana de contexto larga del base para mantener historial extenso sin salir del equipo.
- **Generación de código en local**: usar el modelo como autocompletado o asistente de programación en entornos sin GPU NVIDIA, con la ventaja de que el base incorpora mejoras en benchmarks de código y function calling; útil para prototipado y revisión de código en portátiles Apple.
- **Procesamiento por lotes de texto con `mlx_lm.generate`**: tareas de resumen, extracción de información o clasificación sobre documentos de hasta decenas de miles de tokens, ejecutadas en un Mac con memoria unificada de 16-32 GB, donde un modelo de 12B en 4 bits es viable.
- **Agentes de un solo paso con tool calling**: integrar el modelo en un bucle agéntico sencillo (llamada a herramientas, interpretación de resultados, siguiente acción) en un entorno de desarrollo local, aprovechando el soporte de function calling del base y el bajo coste de despliegue.
- **Evaluación de cuantizaciones y pipelines MLX**: el repo incluye métricas de KL y top-1 frente a BF16, por lo que sirve como caso de estudio para medir el impacto de la cuantización 4 bits en tareas de texto, útil para investigadores que calibran despliegues en Apple Silicon.
- **Traducción y atención multilingüe de bajo coste**: aprovechar el soporte de más de 140 idiomas del base para traducción o resumen en idiomas minoritarios en un entorno local, aceptando la pérdida de fidelidad de la cuantización 4 bits.
- **Prototipado de aplicaciones conversacionales en iOS/macOS**: usar los pesos MLX como backend de una app de escritorio o móvil Apple antes de decidir si migrar a una cuantización de 8 bits o a un modelo mayor.

## Benchmarks y rendimiento

La model card del repo publica métricas de fidelidad de la cuantización frente a los pesos MLX BF16 del modelo base, evaluadas con `mlx-lm` sobre WikiText-2 en texto crudo (fuera de la plantilla de chat):

| Cuantización | Tamano | WikiText-2 KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 6,896 GB | 1,004519 | 64,735% | 0,677568 | 73,902% | 6/7 |
| Xylolabs MLX 8-bit | 12,652452 GB | 0,261352 | 83,902% | 0,211011 | 88,284% | 7/7 |

La propia model card advierte de que, al ser un modelo instruction-tuned, sobre texto crudo la divergencia KL es alta y que las puntuaciones con plantilla de chat seguirán esa tendencia. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM/memoria unificada estimada**: el repo ocupa 6,9 GB en disco; en inferencia con MLX se necesita aproximadamente esa cantidad más el overhead de KV cache, por lo que un Mac con 16 GB de memoria unificada es el mínimo razonable y 24-32 GB da margen para contextos largos.
- **GPU recomendadas**: Apple Silicon (series M1/M2/M3/M4, con preferencia por variantes Pro/Max/Ultra por ancho de banda de memoria). No está pensado para GPUs NVIDIA: el formato MLX no es compatible con CUDA sin conversión.
- **¿Cabe en GPU de consumo?**: sí, en Mac con memoria unificada; en GPUs NVIDIA consumer requeriría reconvertir los pesos a otro formato (por ejemplo GGUF) y no es el propósito de este repo.
- **Opciones de despliegue**: `mlx-lm` (probado con la versión 0.32.2) mediante `mlx_lm.generate` y `mlx_lm.chat`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este formato.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-MLX-4bit | 12B (denso) | Hasta 256K (base) | MLX 4 bits | Apache 2.0 | Solo texto; 6,9 GB |
| Xylolabs/gemma-4-12B-it-MLX-8bit | 12B (denso) | Hasta 256K (base) | MLX 8 bits | Apache 2.0 | Solo texto; 12,65 GB; KL y top-1 claramente mejores |
| google/gemma-4-12B-it | 12B (denso) | Hasta 256K | Pesos originales (BF16) | Apache 2.0 | Multimodal completo (texto, imagen, vídeo, audio) |
| Gemma 4 26B A4B | MoE, 4B activos | Hasta 256K | Pesos originales | Apache 2.0 | Alternativa MoE de mayor capacidad para servidores |

No se dispone de datos comparativos con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- **Pérdida de fidelidad por cuantización**: el KL de 1,004519 y el top-1 de 64,735% en WikiText-2 frente a BF16 indican una degradación notable; la propia model card advierte de que en texto crudo la divergencia es alta y que las puntuaciones con plantilla de chat seguirán esa tendencia. Para tareas sensibles a precisión, la versión 8 bits es preferible.
- **Sin multimodalidad**: las torres de visión y audio se omitieron en la conversión; no se puede usar para imagen, vídeo ni audio aunque el modelo base sí lo soporte.
- **Exclusivo de MLX**: los pesos están en formato MLX y la librería es `mlx-lm`; no se pueden cargar directamente en vLLM, llama.cpp, Ollama o TGI sin reconversión.
- **Riesgo de alucinación**: inherente a los modelos de lenguaje instruction-tuned de 12B; no hay datos específicos de evaluación de alucinación en la información disponible.
- **Sesgos**: no se documentan sesgos conocidos en la información proporcionada; el modelo base es de Google DeepMind y hereda los sesgos de sus datos de entrenamiento, no detallados aquí.
- **Idiomas**: la model card del base declara más de 140 idiomas, pero no se especifica el rendimiento por idioma ni la cobertura real tras la cuantización.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene revisar el `NOTICE` del repo y la licencia del modelo base de Google por si hubiera condiciones adicionales.
- **Recuento de parámetros no verificado**: el tamaño de 12B proviene del nombre del modelo base, no de un recuento verificado en el repo.
- **Contexto**: aunque el base soporta 256K tokens, no hay datos sobre el rendimiento real de esta cuantización 4 bits en contextos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-4bit
- Versión 8 bits de Xylolabs: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Model card del base (commit referenciado): https://huggingface.co/google/gemma-4-12B-it/blob/43c9d014b231474fa7212dbb48a762566c2b255d/README.md
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4 12B: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv:2607.02770): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Google DeepMind sobre Gemma: https://deepmind.google/models/gemma/
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
