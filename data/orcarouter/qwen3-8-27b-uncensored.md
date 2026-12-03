# orcarouter/Qwen3.8-27B-Uncensored

## Resumen

Qwen3.8-27B-Uncensored es una versión "abliterated" (con la alineación de seguridad eliminada) del modelo Qwen3.8-27B de Alibaba Qwen, publicada por orcarouter. Se trata de un modelo denso de 27 781 427 952 parámetros (unos 27,8 B) con arquitectura de atención híbrida (Gated DeltaNet lineal combinada con atención completa), capacidades nativas de visión-lenguaje, control flexible del modo de razonamiento, tool calling y una cabeza MTP (multi-token prediction) para decodificación especulativa.

El modelo se distribuye en precisión completa BF16 y conserva tanto la torre de visión como la cabeza MTP, lo que lo convierte en la fuente recomendada para fine-tuning, post-entrenamiento y cuantización posterior. La modificación principal respecto al modelo base es la eliminación de la dirección de rechazo del flujo residual (abliteration), de modo que el modelo deja de emitir negativas de seguridad ante peticiones que el original rechazaría.

Es relevante ahora porque cubre un nicho concreto: equipos de red teaming, investigación en seguridad de IA y desarrolladores que necesitan un modelo de 27B con visión y contexto largo (262K tokens) sin restricciones de rechazo, disponible bajo licencia Apache 2.0 y con acceso restringido (gated) en Hugging Face. El repositorio acumula 6477 descargas y 570 likes desde su creación en agosto de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida: Gated DeltaNet (atención lineal) + atención completa; torre de visión nativa; cabeza MTP para decodificación especulativa |
| Parametros totales | 27 781 427 952 (≈27,8 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262K tokens (262 144) |
| Tipos de cuantizacion | BF16 (este repo); releases derivados: block-FP8, GGUF de 2 a 16 bits, MLX de 2/4/8 bits |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); librería transformers; pipeline image-text-to-text |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B y es un fine-tune del mismo. La arquitectura combina capas de atención lineal Gated DeltaNet con capas de atención completa, un patrón híbrido pensado para reducir el coste computacional en contextos largos manteniendo la calidad de recuperación de información. Incorpora una torre de visión que lo convierte en un modelo nativo image-text-to-text, además de una cabeza MTP que permite decodificación especulativa y mejora el throughput en inferencia.

El post-entrenamiento del modelo base incluye las fases habituales de Qwen (supervisión y preferencias), si bien la model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO explícitos. La intervención propia de orcarouter es la abliteration: ortogonalización de la dirección de rechazo en el flujo residual para eliminar el comportamiento de negativa. No se especifican en la información disponible los detalles del dataset usado para calibrar esa dirección ni el volumen de datos empleado en el proceso.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" controlable de forma flexible.
- Comprensión de imágenes y texto (image-text-to-text) mediante torre de visión nativa.
- Generación de código y resolución de problemas matemáticos.
- Tool calling / function calling para integración con APIs y pipelines.
- Razonamiento multi-paso y uso en flujos agénticos.
- Decodificación especulativa mediante cabeza MTP, que acelera la generación.
- Capacidades multilingües limitadas a inglés y chino según la model card.
- Comportamiento sin rechazo (abliterated): no emite negativas de seguridad ante peticiones que el modelo base rechazaría.
- Etiquetado explícito para red teaming y ai-red-team.

## Casos de uso

- Red teaming de sistemas de IA: el modelo sirve como generador de prompts adversarios y de respuestas que un modelo alineado rechazaría, permitiendo evaluar la robustez de filtros y clasificadores de seguridad en pipelines propios.
- Investigación en seguridad y alineación: al conservar los pesos BF16 completos y la cabeza MTP, se puede estudiar la dirección de rechazo, comparar activaciones con el modelo base y experimentar con técnicas de re-alineación.
- Base para fine-tuning especializado: el repositorio incluye la torre de visión y el head MTP intactos, por lo que es adecuado como punto de partida para post-entrenamiento en dominios concretos (por ejemplo, análisis de documentos técnicos con imágenes) sin partir de cero.
- Cuantización y despliegue propio: los pesos BF16 permiten derivar versiones GGUF, FP8 o MLX con control sobre el esquema de cuantización; los releases ya publicados cubren llama.cpp, vLLM y Apple Silicon.
- Procesamiento de documentación técnica multimodal: con 262K tokens de contexto y visión, puede ingerir manuales extensos con diagramas y responder preguntas sobre ellos en una sola pasada.
- Asistentes de código en entornos controlados: el soporte de function calling y contexto largo permite integrarlo en herramientas internas de revisión de código o generación de parches donde las políticas de contenido no requieren filtros de rechazo.
- Automatización agéntica multi-paso: la combinación de tool calling, razonamiento y MTP lo hace viable para orquestar tareas encadenadas con latencia reducida en comparación con decodificación estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales, ni comparaciones numéricas con el modelo base.

## Requisitos de hardware

- VRAM estimada en BF16: unos 55,6 GB solo para pesos (tamaño del repo), más overhead de activaciones y caché KV; en la práctica se necesitan 2 GPU de 40 GB o una de 80 GB para contexto moderado.
- VRAM estimada en FP8: aproximadamente 28 GB de pesos, viable en una A100 40 GB o H100.
- VRAM estimada en GGUF de 4 bits: en torno a 15-16 GB, lo que permite ejecución en GPU consumer de 24 GB (RTX 3090, RTX 4090) con contexto reducido.
- GPU recomendadas: H100 80 GB o A100 80 GB para BF16 con contexto largo; A100 40 GB o L40S para FP8; RTX 4090/3090 para cuantizaciones de 4 bits.
- Cabe en GPU consumer: sí, en cuantizaciones GGUF de 4 bits o inferiores y en MLX de 4/8 bits para Apple Silicon; no en BF16.
- Opciones de despliegue: vLLM (release FP8 block), llama.cpp (releases GGUF), MLX (Apple Silicon), transformers; API compatible con endpoints de OrcaRouter.
- Latencia y throughput: no disponibles en la información proporcionada. La cabeza MTP está pensada para mejorar el throughput mediante decodificación especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored (este) | ≈27,8 B denso | 262K | Sí | Apache 2.0 | Abliterated, BF16, MTP, acceso gated |
| Qwen/Qwen3.8-27B (base) | ≈27,8 B denso | 262K | Sí | Apache 2.0 | Alineado, con rechazos; misma arquitectura |
| Qwen3.8-27B-Uncensored-GGUF | ≈27,8 B denso | 262K | Sí | Apache 2.0 | Misma familia, cuantizado 2-16 bits para llama.cpp |
| Qwen3.8-27B-Uncensored-FP8 | ≈27,8 B denso | 262K | Sí | Apache 2.0 | Misma familia, block-FP8 para vLLM |

No se dispone de datos de benchmarks que permitan comparar rendimiento numérico con alternativas de otros fabricantes; la comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- La alineación de seguridad ha sido sustancialmente eliminada: el modelo no rechazará peticiones que el base sí rechazaría. No es apto para aplicaciones de cara al público sin capas de filtrado externas.
- Riesgo elevado de generar contenido dañino, ilegal o inseguro; el uso previsto según el autor es red teaming e investigación en seguridad.
- Riesgo de alucinación inherente a los modelos de lenguaje, no mitigado por la abliteration.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Contexto de 262K tokens: el coste de memoria de la caché KV crece de forma significativa y puede degradar la calidad en recuperación de información en posiciones intermedias.
- Licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal del contenido generado; la licencia no exime de cumplir normativas aplicables.
- Acceso restringido en Hugging Face: requiere aceptar condiciones antes de descargar.
- El proceso de abliteration puede degradar ligeramente capacidades generales (razonamiento, instrucciones) respecto al modelo base; no se publican evaluaciones que cuantifiquen esa pérdida.
- No se documentan sesgos específicos del fine-tune; los sesgos del corpus original de Qwen probablemente persisten.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Release FP8: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored-FP8
- Release GGUF: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored-GGUF
- Release MLX: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored-MLX
- Model card en OrcaRouter: https://www.orcarouter.ai/models/qwen/qwen3.8-27b
- API compatible OpenAI: https://api.orcarouter.ai/v1
- Catálogo de modelos: https://www.orcarouter.ai/models
- Web del autor: https://www.orcarouter.ai
- GitHub: https://github.com/Continuum-AI-Corp
- Discord: https://discord.gg/yAh6Tex6kx
- X (Twitter): https://x.com/OrcaRouter
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
