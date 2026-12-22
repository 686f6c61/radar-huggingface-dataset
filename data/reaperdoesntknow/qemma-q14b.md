# reaperdoesntknow/Qemma-Q14B

## Resumen

Qemma-Q14B es un modelo de lenguaje experimental publicado por el usuario reaperdoesntknow (bajo la marca Convergent Intelligence LLC: Research Division) que fusiona a nivel de pesos dos arquitecturas distintas: el backbone de Gemma-3-1B-it de Google y la atención de Qwen3-14B de Alibaba. El resultado es un híbrido "HuggingFace-native" que combina el cuerpo MLP de Gemma con la atención y la cabeza de Qwen, proyectados y alineados al tamaño oculto de Gemma, y posteriormente ajustado con SFT para razonamiento paso a paso.

El modelo se presenta como una prueba de concepto de fusión cruzada de arquitecturas, apoyada en una formulación matemática propia del autor denominada Discrepancy Calculus (DISC) y, en concreto, el Gap Envelope Integral (GEI), que mide las discontinuidades en las fronteras de fusión entre geometrías de pesos distintas. Incorpora RoPE scaling de tipo YaRN con una ratio 1:* desde `max_position_embeddings = 524288`.

Es relevante ahora porque explora una línea poco habitual en el ecosistema open source: la fusión estructural de modelos de familias diferentes (Gemma y Qwen) sin adaptadores, en lugar del clásico model merging entre checkpoints de la misma arquitectura. No obstante, se trata de un modelo de investigación con entrenamiento muy limitado (unos cientos de pasos de SFT), lo que condiciona su madurez para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: backbone Gemma-3 (26 capas, hidden 1152, MLP 6912) + atención estilo Qwen (40 cabezas, KV heads 8, head_dim 128, hidden 5120, intermediate_size 17408, 40 capas) |
| Parametros totales | 1.009.478.016 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 524.288 tokens según `max_position_embeddings` con RoPE scaling YaRN (ratio 1:*) |
| Tipos de cuantizacion | No disponible (el repo solo distribuye safetensors en precisión completa; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | OSL-3.0 (Open Software License 3.0) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Qemma-Q14B es un transformer híbrido construido por fusión a nivel de pesos, sin adaptadores. El diseño toma el cuerpo MLP de Gemma-3-1B (26 capas, dimensión oculta 1152, MLP de 6912) y la atención de Qwen3-14B (40 cabezas de atención, 8 cabezas KV, head_dim 128, dimensión oculta 5120, intermediate_size 17408, 40 capas), reagrupada a las 4×256 cabezas de Gemma y proyectada al tamaño oculto de Gemma. El tokenizador y la plantilla de chat son los de Gemma-3 (`chat_template.jinja`). Esta variante añade además RoPE scaling de tipo YaRN con ratio 1:* sobre `max_position_embeddings = 524288`, y una lógica de fusión actualizada que permite fusión por capas y alineación de embeddings posterior a la fusión.

El entrenamiento es muy ligero: aproximadamente 512 pasos de warm-start con HuggingFaceH4/ultrachat_200k, una ronda corta de post-fusión de 8 pasos para favorecer la realineación de embeddings, y unas 256 iteraciones de SFT con TIGER-Lab/MathInstruct y HuggingFaceH4/ultrachat_200k. Se usó TRL 0.25.0, Transformers 4.57.1, PyTorch 2.8.0+cpu, Datasets 4.4.1 y Tokenizers 0.22.1. La justificación teórica de la fusión se apoya en el Discrepancy Calculus (DISC) del autor, que descompone las discontinuidades de funciones no diferenciables mediante el Gap Envelope Integral para cuantificar el desajuste en las fronteras de fusión entre arquitecturas.

## Capacidades

- Generación de texto en inglés con plantilla de chat de Gemma-3.
- Razonamiento paso a paso mediante SFT sobre MathInstruct y UltraChat; la model card muestra el uso de etiquetas think para estructurar el razonamiento.
- Seguimiento de instrucciones conversacionales, entrenado con UltraChat 200k.
- Resolución de problemas matemáticos básicos e intermedios (MathInstruct).
- Ayuda con código y análisis, según la sección de usos previstos del autor.
- Capacidad de contexto largo nominal de hasta 524.288 tokens gracias al RoPE scaling YaRN (aunque el entrenamiento efectivo fue con secuencias cortas, por lo que la extrapolación a contextos largos no está validada).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.
- No se documenta capacidad multilingüe: solo inglés.

## Casos de uso

- Investigación en fusión de arquitecturas: el modelo sirve como banco de pruebas para estudiar la fusión a nivel de pesos entre familias distintas (Gemma y Qwen) y validar empíricamente el marco DISC/GEI propuesto por el autor.
- Experimentos de SFT y RLHF posteriores: la model card lo declara explícitamente como base para "further SFT/RLHF", por lo que encaja en pipelines de investigación que parten de un checkpoint híbrido y aplican ajuste adicional sobre datos propios.
- Asistente conversacional de laboratorio en inglés: con la plantilla de chat de Gemma-3 y el SFT sobre UltraChat, puede gestionar diálogos multi-turno sencillos para pruebas internas de prompting y evaluación de plantillas.
- Razonamiento matemático guiado con etiquetas think: útil para experimentar con formatos de razonamiento estructurado (paso a paso) en tareas de MathInstruct, comparando el comportamiento del híbrido frente a sus modelos base.
- Evaluación de RoPE scaling YaRN: permite medir empíricamente hasta qué punto la extrapolación declarada a 524.288 tokens funciona tras un entrenamiento con secuencias cortas, como caso de estudio de degradación de contexto largo.
- Docencia y divulgación técnica: sirve para ilustrar cómo se construye un modelo híbrido en transformers, con tokenizador de una familia y atención de otra, y qué problemas de alineación de embeddings aparecen.
- Pruebas de compatibilidad con text-generation-inference y endpoints: el repo declara `text-generation-inference` y `endpoints_compatible`, por lo que puede desplegarse en infraestructura estándar de Hugging Face para validar pipelines de servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 24,3 GB en safetensors. En bfloat16 (precisión indicada en el ejemplo de la model card) el checkpoint ronda los 2 GB de pesos, pero el tamaño del repo sugiere que puede incluir ficheros adicionales o variantes; como referencia práctica, en bf16 se necesitan aproximadamente 2-3 GB de VRAM más el overhead de contexto, y en fp32 alrededor de 4 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para bf16 en contextos moderados; RTX 3060/4060 o superiores son suficientes. Para contextos muy largos (cientos de miles de tokens) se requeriría VRAM muy superior por la caché KV, no cuantificada en la documentación.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas de 8 GB o más en bf16, dado el tamaño de pesos de ~1.000 millones de parámetros.
- Opciones de despliegue: transformers (ejemplo oficial con `AutoModelForCausalLM`), text-generation-inference (declarado en los tags) y endpoints compatibles de Hugging Face. No se publican ficheros GGUF, por lo que llama.cpp u Ollama requerirían conversión propia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qemma-Q14B | ~1.009 M (híbrido Gemma-3-1B + Qwen3-14B) | Hasta 524.288 tokens (YaRN, no validado) | OSL-3.0 | Hugging Face, safetensors | Fusión experimental, SFT ligero (~768 pasos totales) |
| google/gemma-3-1b-it | ~1.000 M | 32.768 tokens (referencia habitual de Gemma-3) | Gemma Terms of Use | Hugging Face | Modelo base de la parte MLP; entrenamiento completo de Google |
| Qwen/Qwen3-14B | ~14.000 M | 32.768 tokens nativos, extensible | Apache 2.0 (según la familia Qwen3) | Hugging Face | Modelo base de la parte de atención; mucho mayor y con entrenamiento completo |
| Modelos de ~1B ajustados con SFT (p. ej. variantes de Gemma-3-1B) | ~1.000 M | 32.768 tokens | Variable | Hugging Face | Alternativas más convencionales para instrucciones en inglés sin fusión cruzada |

La comparación directa es difícil porque Qemma-Q14B no es equivalente en parámetros a ninguno de sus progenitores: hereda el tamaño efectivo de Gemma-3-1B pero incorpora la atención de un modelo de 14B. Frente a Gemma-3-1B-it, Qemma añade atención de mayor dimensión y contexto nominal mucho mayor, pero con un entrenamiento drásticamente menor. Frente a Qwen3-14B, es aproximadamente 14 veces más pequeño.

## Limitaciones y advertencias

- Entrenamiento muy limitado: ~512 pasos de warm-start, 8 pasos de post-fusión y ~256 pasos de SFT. Es insuficiente para competir con modelos ajustados de forma convencional; el riesgo de respuestas incoherentes o degeneradas es alto.
- Riesgo de alucinación elevado, reconocido explícitamente por el autor ("may hallucinate").
- No apto para decisiones críticas: la model card lo desaconseja para usos safety-critical, médicos, legales o financieros.
- Contexto largo no validado: aunque declara 524.288 tokens vía YaRN, el entrenamiento se hizo con secuencias cortas (el ejemplo usa `max_length=64`), por lo que la calidad en contextos largos es incierta.
- Solo inglés: no hay soporte multilingüe documentado.
- Licencia OSL-3.0: es una licencia de código abierto tipo copyleft (Open Software License 3.0), no una licencia de modelo permisiva como Apache 2.0 o MIT; conviene revisar obligaciones de distribución y atribución antes de uso comercial. Además, los modelos base (Gemma-3 y Qwen3) tienen sus propias licencias que pueden imponer condiciones adicionales.
- Fusión cruzada no estándar: combinar tokenizador de Gemma con atención de Qwen y cuerpo MLP de Gemma puede producir comportamientos impredecibles; la alineación de embeddings se reforzó con solo 8 pasos.
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos con llama.cpp u Ollama sin conversión manual.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Marco teórico (DISC/GEI) propio del autor y no revisado por pares en la información disponible; la cita es un manuscrito interno de Convergent Intelligence LLC.
- Repo de 24,3 GB para un modelo de ~1.000 millones de parámetros: conviene inspeccionar los ficheros antes de descargar, ya que el tamaño sugiere artefactos adicionales no descritos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-Q14B
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Modelo base Gemma-3-1B-it: https://huggingface.co/google/gemma-3-1b-it
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Dataset UltraChat 200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset MathInstruct: https://huggingface.co/datasets/TIGER-Lab/MathInstruct
- Repositorio TRL: https://github.com/huggingface/trl
- Colección DistilQwen del autor: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
