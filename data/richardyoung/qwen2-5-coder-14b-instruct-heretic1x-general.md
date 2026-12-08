# richardyoung/Qwen2.5-Coder-14B-Instruct-heretic1x-general

## Resumen

Qwen2.5-Coder-14B-Instruct-heretic1x-general es un ajuste fino (fine-tune) del modelo Qwen/Qwen2.5-Coder-14B-Instruct, publicado por el usuario richardyoung en Hugging Face. Se trata de una variante "abliterated" o "decensored" (eliminación de direcciones de rechazo en el espacio de activaciones) generada con la metodología Heretic 1.x, orientada a investigación sobre alineamiento y comportamiento de modelos. El modelo base es un transformer denso de 14.770.033.664 parámetros (aproximadamente 14,8 mil millones), con licencia Apache 2.0 y pesos en safetensors.

La relevancia de esta ficha es doble: por un lado, documenta un caso de modificación post-entrenamiento que altera el comportamiento de rechazo del modelo original; por otro, permite evaluar qué se conserva y qué se degrada en un modelo de código cuando se le aplica una técnica de abliteración. El repositorio está restringido (gated) y solo declara soporte para inglés, aunque el modelo base Qwen2.5 tiene capacidades multilingües más amplias.

Conviene subrayar que no se dispone de información publicada por el autor sobre el dataset de ajuste, hiperparámetros, número de tokens de entrenamiento ni evaluaciones de rendimiento. Todo lo que sigue distingue explícitamente entre datos verificables del modelo base y datos no disponibles del fine-tune.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), denso |
| Parámetros totales | 14.770.033.664 (14,8 B aprox.) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información del fine-tune; el modelo base Qwen2.5-Coder-14B-Instruct soporta 32.768 tokens nativos (ampliable con RoPE/YaRN según configuración) |
| Tipos de cuantización | No especificados por el autor; al ser safetensors en bf16/fp16, admite cuantización estándar (GGUF Q4_K_M, Q5_K_M, Q8_0; AWQ; GPTQ) mediante herramientas externas |
| Idiomas soportados | Inglés (declarado en la model card); el base es multilingüe (Qwen2.5 cubre decenas de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del base: transformer decoder-only con atención de múltiples cabezas con GQA (grouped-query attention), normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El base Qwen2.5-Coder-14B-Instruct fue entrenado por Alibaba Qwen sobre un corpus masivo de código y texto, con fases de preentrenamiento, ajuste supervisado y optimización por preferencias (DPO/RLHF según la documentación oficial de Qwen). No se dispone del número exacto de tokens de entrenamiento del base en la información proporcionada.

Sobre el fine-tune de richardyoung no hay datos publicados: ni composición del dataset, ni número de pasos, ni si se usó DPO, LoRA o ajuste completo. La etiqueta "heretic1x" y la referencia al paper arXiv:2612.06691 sugieren el uso de la metodología Heretic, que localiza y suprime direcciones de activación asociadas a rechazos (abliteración) mediante intervenciones en el espacio latente, sin reentrenar los pesos de forma convencional. El sufijo "general" indica que el ajuste busca preservar capacidades generales, no solo las de código. No hay información verificable sobre la innovación técnica concreta aplicada más allá de las etiquetas del repositorio.

## Capacidades

- Generación de texto y código: hereda del base Qwen2.5-Coder, orientado a tareas de programación, completado y explicación de código.
- Razonamiento y matemáticas: capacidades del base, presumiblemente conservadas aunque no verificadas tras la abliteración.
- Tool calling / function calling: el base Qwen2.5-Coder-Instruct lo soporta; el fine-tune no documenta si se preserva.
- Razonamiento multi-paso y uso como agente: no documentado en el fine-tune; el base tiene soporte para agentes y pipelines multi-turno.
- Multilingüismo: la model card solo declara inglés; el base cubre múltiples idiomas, pero el fine-tune no garantiza su conservación.
- Modo "thinking" o etiquetas think: no disponible en la información proporcionada.
- Visión o audio: no soportado (modelo solo texto).
- Comportamiento de rechazo reducido: la finalidad declarada del ajuste es eliminar respuestas de rechazo, lo que constituye una capacidad diferencial frente al base.

## Casos de uso

- Investigación sobre alineamiento y abliteración: comparar respuestas del modelo base y del fine-tune ante el mismo conjunto de prompts para medir cuánto se reduce la tasa de rechazos y qué se degrada en el proceso. Es el uso principal declarado por el autor (etiqueta "research").
- Evaluación de robustez de salvaguardas: analizar si técnicas de supresión de direcciones de activación comprometen la seguridad del modelo en dominios sensibles, como parte de estudios de red-teaming académico.
- Generación de código en entornos controlados: usar el modelo para autocompletar y explicar código en pipelines internos donde el modelo base ya estaba aprobado, verificando previamente que la abliteración no degrada la calidad del código.
- Experimentos de interpretabilidad: estudiar qué direcciones de activación codifican el rechazo y cómo se relacionan con otras capacidades, aprovechando que el modelo es un par controlado del base.
- Docencia y divulgación: ilustrar en cursos o talleres cómo un fine-tune puede alterar el comportamiento de un modelo sin cambiar su arquitectura ni su tamaño.
- Pruebas de pipelines de inferencia: validar despliegues con vLLM, TGI o llama.cpp usando un modelo de 14,8 B como sustituto del base cuando se necesita evaluar latencia y throughput en hardware concreto.
- Análisis de sesgos y toxicidad: medir si la supresión de rechazos incrementa la probabilidad de contenido dañino, como parte de auditorías internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones comparativas con el modelo base. Cualquier cifra de rendimiento del base Qwen2.5-Coder-14B-Instruct (por ejemplo, en HumanEval o MBPP) no es trasladable sin verificación al fine-tune, dado que la abliteración puede alterar el comportamiento en tareas de razonamiento y código.

## Requisitos de hardware

- VRAM estimada en bf16/fp16: aproximadamente 29,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 32-40 GB.
- Cuantización Q8_0: ~16 GB de VRAM; Q4_K_M: ~9-10 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para bf16 sin cuantizar; RTX 4090 (24 GB) solo con cuantización Q8 o inferior.
- Consumer GPU: cabe en RTX 4090/3090 con cuantización Q4/Q5; en GPUs de 16 GB (RTX 4080, 4070 Ti Super) con Q4_K_M y contexto reducido.
- Opciones de despliegue: transformers, vLLM, TGI (la model card declara compatibilidad con text-generation-inference y endpoints_compatible), llama.cpp y Ollama mediante conversión a GGUF.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantización. Como referencia orientativa para un denso de 14,8 B, en A100 80 GB con bf16 se esperan decenas de tokens por segundo por petición, pero no hay medición publicada para este fine-tune.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2.5-Coder-14B-Instruct (base) | 14,8 B | 32.768 tokens | Apache 2.0 | Público en HF | Referencia directa; comportamiento de rechazo estándar |
| Qwen2.5-Coder-14B-Instruct-heretic1x-general | 14,8 B | No disponible | Apache 2.0 | Restringido (gated) | Fine-tune abliterated orientado a investigación |
| DeepSeek-Coder-V2-Lite-Instruct | 15,7 B totales (2,4 B activos, MoE) | 128 K | Licencia propia (uso comercial con condiciones) | Público en HF | Alternativa MoE con mayor contexto y menor coste de inferencia |
| CodeLlama-13B-Instruct | 13 B | 16 K | Llama 2 (restricciones comerciales) | Público en HF | Más antiguo, menor rendimiento en código que Qwen2.5-Coder |

La comparación de rendimiento entre el fine-tune y el base no puede establecerse sin benchmarks publicados. La principal diferencia documentada es el comportamiento de rechazo y la restricción de acceso.

## Limitaciones y advertencias

- La abliteración reduce o elimina los rechazos del modelo, lo que aumenta el riesgo de generar contenido dañino, ilegal o inseguro. No debe desplegarse en producción orientada a usuarios sin filtros externos.
- Acceso restringido: requiere aceptar condiciones en Hugging Face; no es un modelo de descarga libre inmediata.
- Idiomas: la model card solo declara inglés; el rendimiento en castellano no está verificado y puede ser inferior al del base.
- Longitud de contexto: no documentada para el fine-tune; asumir la del base (32.768 tokens) sin garantía de conservación.
- Alucinación: riesgo inherente a los modelos de 14-15 B, no mitigado por el ajuste; el fine-tune no incluye evaluaciones de fidelidad.
- Sesgos: no hay análisis de sesgos publicado; la supresión de rechazos puede amplificar sesgos presentes en el base.
- Licencia: Apache 2.0 permite uso comercial, pero la responsabilidad legal del contenido generado recae en el desplegador; conviene revisar las condiciones de acceso del repositorio.
- Sin garantías de calidad: al no haber benchmarks, no se puede afirmar que las capacidades de código o razonamiento se conserven intactas tras la intervención.
- Etiquetas think: no se documenta si el modelo conserva el modo de razonamiento extendido del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/Qwen2.5-Coder-14B-Instruct-heretic1x-general
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Paper referenciado en las etiquetas: arXiv:2612.06691 (metodología Heretic)
- Documentación de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Repositorio de Qwen2.5-Coder: https://github.com/QwenLM/Qwen2.5-Coder
