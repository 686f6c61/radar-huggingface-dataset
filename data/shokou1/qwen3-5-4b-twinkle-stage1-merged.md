# Shokou1/Qwen3.5-4B-Twinkle-Stage1-Merged

## Resumen

Qwen3.5-4B-Twinkle-Stage1-Merged es un ajuste fino (fine-tune) completo del modelo base Qwen/Qwen3.5-4B, publicado por el usuario Shokou1 en Hugging Face. Se trata de la versión con pesos fusionados (merged) del adaptador LoRA denominado `A_LongMix`, que resultó ganador en la frontera de Pareto de un estudio de cinco rondas sobre el modelo base. El resultado es un checkpoint autónomo en BF16 que conserva la torre visual (`model.visual.*`), el módulo de predicción multi-token (`mtp.*`) y los ficheros de tokenizador y plantilla de chat originales, por lo que puede cargarse directamente con `transformers`, `vLLM`, `SGLang` o convertirse a GGUF para `llama.cpp`.

El modelo hereda la arquitectura híbrida de Qwen3.5, con 32 capas que combinan Gated DeltaNet y atención GQA en una proporción 3:1, e incorpora atención lineal híbrida orientada a contexto largo. El ajuste se centra en mejorar el razonamiento matemático y la recuperación estricta en ventanas largas sin degradar el rendimiento en código ni la latencia de decodificación, que el autor reporta como idéntica (`1.000×`) respecto al base.

Es relevante porque demuestra que un ajuste LoRA de rango bajo (r=8, alpha=16) fusionado de forma limpia puede mejorar métricas concretas (GSM8K, recuperación 8K/16K, multi-hop) manteniendo el coste de inferencia intacto, lo que lo hace atractivo para despliegues en producción donde el presupuesto de latencia es fijo. El modelo tiene 4.659.865.088 parámetros reales según safetensors y una licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 32 capas con Gated DeltaNet + atención GQA en proporción 3:1 (hybrid-linear-attention) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo reporta evaluación en 8K/16K; ventana nativa no especificada) |
| Tipos de cuantizacion | BF16 en el repo; conversión a GGUF soportada para llama.cpp (otras cuantizaciones no detalladas) |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16); conversión a GGUF disponible |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer híbrido de 32 capas que intercala bloques de Gated DeltaNet (atención lineal con estado recurrente) y bloques de atención GQA en una proporción 3:1. Esta combinación busca reducir el coste computacional en secuencias largas manteniendo la calidad de la atención completa en una fracción de las capas. El checkpoint conserva la torre visual del modelo base, lo que habilita la pipeline `image-text-to-text`, así como el módulo `mtp.*` de predicción multi-token.

El ajuste se realizó mediante 72 adaptadores LoRA con r=8 y alpha=16, entrenados en un estudio de cinco rondas del que se seleccionó la variante `A_LongMix` como ganadora de la frontera de Pareto. Los adaptadores se fusionaron de forma sin pérdida (lossless) en `model.language_model.layers.*`, de modo que el checkpoint resultante es un modelo autónomo sin dependencia de PEFT en tiempo de inferencia. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. El autor menciona un componente denominado `T2_Fast_Coda128` (dual-clock) en el repositorio del adaptador, pero no se detalla su función técnica.

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Razonamiento matemático: el ajuste mejora GSM8K de 48 a 55 sobre 64 en modo greedy no-thinking.
- Generación de código: mantiene MBPP en 32 sobre 64 sin degradación respecto al base.
- Recuperación en contexto largo: 7 sobre 8 en recuperación estricta 8K/16K, frente a 0 del base.
- Razonamiento multi-paso y multi-restricción: 32 sobre 32 en pruebas held-out de 4K/8K con cuatro libros disjuntos.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), heredado de la torre visual del base.
- Modo thinking desactivable mediante `enable_thinking=False` en la plantilla de chat.
- Compatibilidad con endpoints (`endpoints_compatible`).
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.

## Casos de uso

- Razonamiento matemático asistido: el modelo mejora GSM8K respecto al base, por lo que encaja en asistentes de resolución de problemas aritméticos paso a paso en entornos educativos o de validación de cálculos.
- Recuperación de información en documentos largos: con resultados de 7/8 en recuperación estricta a 8K/16K, es adecuado para preguntas sobre contratos, informes o expedientes que superan la ventana típica de modelos pequeños.
- Análisis multi-documento con restricciones: su rendimiento del 100% en pruebas multi-hop con cuatro libros disjuntos lo hace útil para tareas de síntesis que requieren cruzar información de varias fuentes.
- Generación de código en pipelines: al mantener MBPP sin degradación, puede integrarse en asistentes de autocompletado o revisión de código sin coste adicional de latencia.
- Procesamiento de documentos con imágenes: la torre visual heredada permite extraer y razonar sobre texto en capturas, formularios o diagramas combinados con instrucciones textuales.
- Despliegue en producción con latencia fija: la fusión sin overhead (`1.000×`) permite sustituir el modelo base por este checkpoint sin recalibrar presupuestos de latencia ni infraestructura.
- Prototipado rápido en local: al ser un checkpoint autónomo en BF16 convertible a GGUF, puede ejecutarse en estaciones de trabajo con una sola GPU consumer para pruebas de concepto.

## Benchmarks y rendimiento

Resultados reportados por el autor (greedy no-thinking, BF16, RTX 5090 Laptop):

| Benchmark | Base Qwen3.5-4B | A_LongMix (este modelo) |
|---|---:|---:|
| GSM8K Math (/64) | 48 | 55 (+7) |
| MBPP Code WASI Sandbox (/64) | 32 | 32 (sin degradación) |
| Frozen Math + Code (/128) | 80 | 87 (+7) |
| Recuperación estricta 8K/16K (/8) | 0 (8 ord) | 7 (8 ord) |
| Multi-constraint y multi-hop held-out 4K/8K (/32, 4 libros disjuntos) | 21 | 32/32 (100%) |
| Latencia de decodificación batch=1 vs Base | 1.000× | 1.000× |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 9,3 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 16 GB para contexto moderado.
- GPU recomendadas: A100, H100, L40S para producción; RTX 4090 o RTX 5090 para inferencia en una sola tarjeta.
- Cabe en GPU consumer: sí, en tarjetas con 16 GB o más en BF16; con cuantización GGUF Q4/Q5 podría ejecutarse en GPUs de 8-12 GB, aunque el autor no publica esas conversiones.
- Opciones de despliegue: `transformers`, `vLLM`, `SGLang` y conversión a GGUF para `llama.cpp`; el autor no menciona Ollama ni TGI de forma explícita.
- Latencia y throughput: el autor reporta latencia de decodificación batch=1 idéntica al base (`1.000×`), sin cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-4B-Twinkle-Stage1-Merged | 4,66B | no disponible (evaluado a 8K/16K) | Apache 2.0 | Fine-tune fusionado, multimodal, mejoras en matemáticas y contexto largo |
| Qwen/Qwen3.5-4B (base) | ~4,6B | no disponible | Apache 2.0 | Punto de partida; GSM8K 48/64, recuperación 8K/16K 0/8 |
| Shokou1/Qwen3.5-4B-Twinkle-Stage1 | ~4,6B | no disponible | Apache 2.0 | Adaptador PEFT LoRA sin fusionar; requiere PEFT en carga |

No se dispone de datos de benchmarks de terceros para establecer comparaciones con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Solo se declaran los idiomas chino e inglés; el rendimiento en castellano u otros idiomas no está verificado.
- El modelo es un fine-tune de un base de 4B parámetros, por lo que el riesgo de alucinación persiste y no se han publicado evaluaciones de factualidad.
- Los benchmarks reportados son del propio autor, con tamaños de muestra pequeños (64, 128, 8 y 32 ítems) y una única GPU (RTX 5090 Laptop), lo que limita la significación estadística.
- La ventana de contexto nativa no se especifica; las pruebas a 8K/16K no garantizan comportamiento estable más allá de esas longitudes.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen3.5-4B antes de uso comercial.
- No hay evidencia documentada de soporte de tool calling, function calling ni comportamiento agéntico multi-paso.
- El repositorio tiene 0 descargas y 0 likes, sin validación independiente de la comunidad.
- El modo thinking está disponible pero los benchmarks se reportan en modo no-thinking; el rendimiento en modo thinking no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shokou1/Qwen3.5-4B-Twinkle-Stage1-Merged
- Adaptador PEFT: https://huggingface.co/Shokou1/Qwen3.5-4B-Twinkle-Stage1
- Space interactivo (Pareto Explorer): https://huggingface.co/spaces/Shokou1/Twinkle-4B-Stage1-Explorer
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
