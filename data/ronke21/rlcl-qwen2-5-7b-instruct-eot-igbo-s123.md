# ronke21/rlcl-Qwen2.5-7B-Instruct-eot-igbo-s123

## Resumen

El modelo `rlcl-Qwen2.5-7B-Instruct-eot-igbo-s123`, publicado por el usuario ronke21, es un ajuste fino del conocido Qwen2.5-7B-Instruct de Alibaba. Por la nomenclatura del identificador (`rlcl`, `forgetting`, `lora-merged`, `eot-igbo`) y el tag `lora-merged`, se trata de un experimento de investigación centrado en el olvido catastrófico (catastrophic forgetting) durante el ajuste fino, probablemente orientado a preservar capacidades generales mientras se adapta el modelo al idioma igbo. El sufijo `eot` y `s123` sugieren una variante de entrenamiento concreto (posiblemente "end of training" y una semilla o paso de entrenamiento), aunque la model card no aporta documentación al respecto.

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5-7B-Instruct, con 7.615.616.512 parámetros totales según los pesos en safetensors, y un repositorio de 15,2 GB. Al derivar de Qwen2.5-7B-Instruct, hereda presumiblemente una ventana de contexto de 32.768 tokens nativos (extensible a 131.072 según la documentación oficial de Qwen2.5), aunque esta información no se confirma en la ficha del autor.

La relevancia de esta ficha es limitada para producción: no hay model card descriptiva, no se declaran idiomas, no hay licencia explícita y el acceso está restringido (gated). Su interés es fundamentalmente académico, como ejemplo de técnica de ajuste con mitigación de olvido sobre un modelo base bien conocido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), derivada de Qwen2.5-7B-Instruct |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; el modelo base Qwen2.5-7B-Instruct soporta 32.768 tokens nativos (hasta 131.072 con RoPE scaling) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors sin cuantizar; admite cuantizacion estandar GGUF/AWQ/GPTQ por ser compatible con transformers) |
| Idiomas soportados | no disponibles (el identificador sugiere adaptacion al igbo, sin confirmar) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repo | 15,2 GB |
| Acceso | restringido (gated), requiere aceptar condiciones en Hugging Face |
| Libreria | transformers |
| Etiquetas | rlcl, forgetting, lora-merged, conversational, endpoints_compatible |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct: un transformer decoder-only con atención de múltiples cabezas con query/key/value bias, activación SwiGLU, RMSNorm pre-normalización y RoPE para codificación posicional. El modelo base fue preentrenado por Alibaba con aproximadamente 18 billones de tokens y posteriormente ajustado con instrucciones (SFT) y optimización por preferencias (DPO), según la documentación pública de Qwen2.5.

Sobre esta base, el autor aplica un ajuste fino con LoRA que posteriormente se fusiona en los pesos (`lora-merged`), probablemente con un objetivo de regularización orientado a evitar el olvido catastrófico (`rlcl`, `forgetting`). El sufijo `eot-igbo` apunta a un corpus o tarea en igbo (posiblemente "end of turn" en diálogo o una variante de evaluación). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, hiperparámetros de LoRA ni si hubo una etapa de RLHF adicional. Tampoco se documenta ninguna innovación técnica específica más allá de la propia técnica de mitigación de olvido que sugiere el nombre.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen2.5-7B-Instruct.
- Razonamiento y matemáticas de nivel medio, típicas de un modelo de 7B instruido.
- Generación de código en lenguajes populares (Python, JavaScript, etc.), presumiblemente preservada por la técnica anti-olvido.
- Soporte de tool calling / function calling, característica nativa de Qwen2.5-Instruct.
- Capacidad de seguir instrucciones y mantener formato estructurado (JSON, tablas).
- Posible adaptación al idioma igbo (no confirmada en la documentación).
- Multilingüismo heredado del modelo base (chino, inglés y otros idiomas), aunque no se declara en la ficha.
- Compatible con text-generation-inference y endpoints de Hugging Face.

## Casos de uso

- Investigación sobre olvido catastrófico: comparar las capacidades del modelo ajustado frente al Qwen2.5-7B-Instruct original para medir cuánto se preserva tras el ajuste LoRA en igbo. Es el uso más directo dado el nombre del repositorio.
- Evaluación de técnicas de regularización en ajuste fino: servir como punto de referencia en experimentos que comparen `rlcl` frente a otras estrategias (EWC, replay, LoRA estándar).
- Prototipado de asistentes en igbo: si la adaptación es efectiva, podría emplearse para generar respuestas conversacionales en ese idioma, aunque la falta de documentación y de evaluación pública limita su uso en producción.
- Fine-tuning posterior controlado: al ser un modelo de 7B con pesos safetensors, puede servir como inicialización para nuevos ajustes en dominios específicos, siempre que se acepte la licencia gated.
- Benchmarking interno de pipelines de inferencia: probar el modelo en vLLM o TGI para medir throughput y latencia de un 7B denso con pesos fusionados.
- Docencia y formación: ejemplo práctico de cómo se publica un modelo derivado con LoRA fusionado y metadatos mínimos, útil para discutir buenas prácticas de documentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 15,2 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda un mínimo de 20-24 GB para inferencia cómoda.
- VRAM estimada en cuantización INT8: ~8 GB de pesos; en INT4 (GGUF Q4_K_M): ~4,5-5 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S, RTX 6000 Ada para FP16; RTX 4090 (24 GB) cabe en FP16 ajustado con contexto moderado.
- Consumer GPU: sí, en RTX 3090/4090 (24 GB) con FP16 y contexto moderado, o en GPUs de 12-16 GB con cuantización INT8/INT4.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp (tras convertir a GGUF), Ollama (tras conversión), SGLang.
- Latencia y throughput: no disponibles; para un 7B denso en A100 se espera un throughput del orden de miles de tokens por segundo en batch, pero no hay mediciones publicadas para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| rlcl-Qwen2.5-7B-Instruct-eot-igbo-s123 | 7,6B | no disponible (base: 32.768) | no disponible | gated | Ajuste LoRA fusionado, sin benchmarks |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | 32.768 (131.072 con RoPE scaling) | Apache 2.0 | publico | Modelo base, ampliamente evaluado |
| Mistral-7B-Instruct-v0.3 | 7,2B | 32.768 | Apache 2.0 | publico | Alternativa europea con tool calling |
| Llama-3.1-8B-Instruct | 8,0B | 131.072 | Llama 3.1 Community | gated | Contexto largo, buen rendimiento general |

La comparativa se limita a la clase de tamano; no hay datos de rendimiento de este ajuste que permitan una comparacion cuantitativa justa.

## Limitaciones y advertencias

- Ausencia total de model card: no se documentan datos de entrenamiento, hiperparámetros, evaluación ni limitaciones conocidas.
- Licencia no declarada: no se puede asumir uso comercial; el acceso gated implica condiciones adicionales que el usuario debe aceptar.
- Idiomas no declarados: la adaptación al igbo es una inferencia a partir del nombre, no una confirmación.
- Riesgo de olvido catastrófico residual: aunque el nombre sugiere mitigación, no hay evaluación que lo demuestre; las capacidades en inglés, código o matemáticas podrían haberse degradado.
- Riesgo de alucinación: inherente a los modelos de 7B instruidos, especialmente en dominios poco representados como el igbo.
- Sesgos: heredados del corpus de preentrenamiento de Qwen2.5 (predominantemente chino e inglés); en igbo podrían amplificarse por escasez de datos.
- Sin benchmarks ni evaluaciones de seguridad publicadas.
- Fecha de creación futura (2026-12-13) en los metadatos, lo que sugiere posible error de registro o republicación; conviene verificar la procedencia antes de usarlo.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-7B-Instruct-eot-igbo-s123
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Documentación de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Repositorio Qwen en GitHub: https://github.com/QwenLM/Qwen2.5
