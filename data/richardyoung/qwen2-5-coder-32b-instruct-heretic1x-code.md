# richardyoung/Qwen2.5-Coder-32B-Instruct-heretic1x-code

## Resumen

Qwen2.5-Coder-32B-Instruct-heretic1x-code es una variante "abliterated" (decensored) del modelo Qwen2.5-Coder-32B-Instruct desarrollado por Alibaba Qwen, publicada por el usuario richardyoung en Hugging Face. El modelo parte de los pesos del instruct de código de 32.700 millones de parámetros y les aplica una intervención de tipo "heretic" (técnica de abliteración que elimina direcciones de rechazo en el espacio de activaciones) para reducir las negativas del modelo ante peticiones que el original rechazaría. El resultado es un modelo orientado a generación de texto y código sin los mecanismos de rechazo habituales.

La relevancia de esta ficha es doble: por un lado documenta una técnica de modificación de pesos cada vez más común en la comunidad open source; por otro, advierte de que el modelo resultante conserva la arquitectura y capacidades del Coder-32B original pero pierde parte de sus salvaguardas de seguridad. El acceso está restringido en Hugging Face y requiere aceptar condiciones, lo que refleja la sensibilidad del contenido.

Con 32.763.876.352 parámetros en safetensors y un repositorio de 65,6 GB, el modelo mantiene el contexto nativo de 32.768 tokens del Qwen2.5-Coder-32B-Instruct (extensible a 131.072 con RoPE scaling, según la documentación del modelo base). La licencia declarada es Apache 2.0, aunque el modelo base se distribuye bajo licencia Apache 2.0 con condiciones adicionales de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), con atención de causalidad completa, GQA y RoPE |
| Parametros totales | 32.763.876.352 (32,7 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos (modelo base); extensible a 131.072 con YaRN/RoPE scaling según el modelo base |
| Tipos de cuantizacion | No disponible en la información proporcionada (el modelo base admite GGUF, AWQ, GPTQ, bitsandbytes 4/8 bits) |
| Idiomas soportados | Inglés (tag `en`); el modelo base soporta multilingüe (chino, inglés y otros) |
| Licencia | Apache 2.0 (declarada); el modelo base Qwen2.5-Coder-32B-Instruct tiene su propia licencia Qwen |
| Formato de pesos | safetensors (transformers) |
| Libreria | transformers |
| Pipeline | text-generation |
| Acceso | Restringido (gated) en Hugging Face |
| Tamano del repo | 65,6 GB |
| Descargas | 716 |
| Likes | 0 |
| Creado / actualizado | 2026-11-09 / 2026-12-07 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del Qwen2.5-Coder-32B-Instruct: un transformer decoder-only denso de 32.700 millones de parámetros con atención de grupo de consultas (GQA), normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El modelo base fue entrenado por Alibaba Qwen sobre un corpus masivo de código y texto, con una fase de preentrenamiento seguida de post-entrenamiento (SFT y preferencia) orientada a instrucciones y generación de código. No se dispone de datos detallados sobre el número exacto de tokens de entrenamiento del modelo base en la información proporcionada.

La modificación "heretic1x-code" consiste en una intervención de abliteración: se identifican direcciones en el espacio de activaciones asociadas a la negativa a responder y se proyectan fuera de los pesos (o se ajustan los componentes que las generan). El resultado es un modelo con menor tendencia a rechazar peticiones, pero que conserva el resto de capacidades del original. No se dispone de información sobre el dataset o procedimiento exacto empleado por richardyoung, ni sobre si se realizó un fine-tuning posterior tras la abliteración. El tag `heretic-1.x` sugiere el uso de la herramienta HereThic o una versión equivalente.

## Capacidades

- Generación de texto y código en inglés, con soporte de conversación multi-turno.
- Razonamiento de código: completado, explicación, refactorización y depuración en múltiples lenguajes (herencia del Coder-32B).
- Matemáticas y razonamiento lógico (capacidades del modelo base).
- Soporte de tool calling / function calling (heredado del instruct original, aunque puede verse alterado por la abliteración).
- Capacidades de agente y razonamiento multi-paso (heredadas del modelo base).
- Multilingüe limitado: el tag declara solo inglés, aunque el modelo base soporta más idiomas.
- Sin mecanismos de rechazo ante peticiones sensibles (característica principal de la variante).
- No se declara soporte de visión ni audio.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la abliteración afecta a la distribución de respuestas y a las capacidades del modelo original, comparando pares de pesos antes y después de la intervención.
- Generación de código en entornos controlados: puede usarse como asistente de programación en pipelines internos donde se requiera baja tasa de rechazos, con revisión humana posterior.
- Evaluación de robustez de salvaguardas: sirve como caso de prueba para medir la eficacia de filtros de contenido externos en producción.
- Análisis de sesgos y comportamiento: útil para investigadores que necesiten un modelo con menos restricciones para estudiar respuestas en dominios sensibles.
- Prototipado de agentes de código: integrable en flujos de generación de parches o tests donde el modelo base rechazaría ciertas peticiones legítimas.
- Docencia y experimentación: permite comparar el comportamiento de un modelo alineado frente a uno abliterated sobre el mismo prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El modelo base Qwen2.5-Coder-32B-Instruct reporta resultados conocidos (por ejemplo, en HumanEval, MBPP, MMLU y GSM8K), pero no se dispone de mediciones específicas para esta variante abliterated. No se deben asumir los números del modelo base como válidos para esta versión.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 65 GB (32,7 B × 2 bytes), más overhead de KV cache.
- VRAM en cuantización 8 bits: ~33-35 GB.
- VRAM en cuantización 4 bits (GPTQ/AWQ/bitsandbytes): ~18-20 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB, 2× RTX 4090 (24 GB cada una) en tensor parallel para FP16, o una sola RTX 4090/3090 en 4 bits.
- Cabe en GPU de consumo (RTX 4090, 3090, 4080) solo con cuantización de 4 bits y contexto reducido.
- Opciones de despliegue: transformers, vLLM, TGI, llama.cpp (si se generan GGUF), Ollama (si se publica versión GGUF), text-generation-inference (tag `text-generation-inference` presente).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Qwen2.5-Coder-32B-Instruct (base) | 32,7 B | 32.768 (ext. 131.072) | Apache 2.0 (Qwen) | Abierto | Modelo original alineado; referencia de capacidades |
| Qwen2.5-Coder-32B-Instruct-heretic1x-code | 32,7 B | 32.768 (heredado) | Apache 2.0 (declarada) | Restringido | Variante abliterated; sin benchmarks publicados |
| DeepSeek-Coder-V2-Instruct | 236 B totales (21 B activos, MoE) | 128 K | DeepSeek License | Abierto | Alternativa MoE de mayor tamaño y contexto |
| Codestral-22B | 22 B | 32 K | MNPL (no comercial) | Abierto | Alternativa de Mistral, licencia restrictiva |

No se dispone de datos de rendimiento comparativo para la variante heretic1x-code. La comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- La abliteración elimina parte de los mecanismos de rechazo, lo que puede producir respuestas dañinas, ilegales o inseguras sin filtro. No debe desplegarse en producción sin moderación externa.
- Riesgo elevado de alucinación, especialmente en dominios fuera del código.
- El tag de idiomas declara solo inglés; el rendimiento en castellano no está verificado y puede degradarse respecto al modelo base.
- Licencia declarada Apache 2.0, pero el modelo base Qwen2.5-Coder-32B-Instruct tiene su propia licencia Qwen con condiciones; conviene revisar la compatibilidad para uso comercial.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso en pipelines automatizados.
- Sin benchmarks publicados: no se puede garantizar que las capacidades del modelo base se conserven tras la intervención.
- El modelo no ha sido validado por el equipo de Qwen/Alibaba; cualquier uso en producción es responsabilidad del usuario.
- Posibles artefactos o degradación en tool calling y razonamiento multi-paso tras la abliteración.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Qwen2.5-Coder-32B-Instruct-heretic1x-code
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct
- Paper referenciado en tags (arxiv:2612.06691): no verificable en la información disponible
- Repositorio de la herramienta heretic: no disponible en la información proporcionada
- Blog o demo: no disponible en la información proporcionada
