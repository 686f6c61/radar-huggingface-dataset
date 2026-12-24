# netease-youdao/Confucius4-T3PO

## Resumen

Confucius4-T3PO es un modelo de traducción automática simultánea (SiMT) texto a texto de 14.770 millones de parámetros desarrollado por el equipo de IA de NetEase Youdao. Se construye sobre el modelo base Qwen2.5-14B mediante un proceso de ajuste en tres etapas: construcción de datos segmentados de alta calidad, arranque en frío para flujo continuo y aprendizaje por refuerzo con optimización de política consciente de la frontera de Pareto (de ahí el nombre T3PO). El modelo recibe fragmentos de texto muy granulares (a nivel de carácter y palabra) y decide dinámicamente, tras cada fragmento, si debe esperar más contexto o emitir ya una traducción incremental.

Su relevancia actual reside en que resuelve un problema difícil de la interpretación automática: el compromiso entre calidad y latencia. A diferencia de un traductor por lotes, Confucius4-T3PO mantiene un prefijo estable mediante un protocolo de historial intercalado que permite reutilizar la caché KV y reducir cómputo redundante, con traducciones confirmadas que son solo aditivas (nunca se reescriben). Ofrece además modos de latencia ajustables (baja, nativa y alta) y conserva la capacidad general de seguimiento de instrucciones del modelo Qwen base.

El modelo está orientado a los pares chino-inglés e inglés-chino, con licencia Apache 2.0, y se distribuye con pesos en safetensors. Existe también un modelo hermano de ASR en streaming (R2T2) para construir una tubería de voz a texto mediante cascada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de Qwen2.5-14B) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Chino (zh) e inglés (en); generalización observada a japonés-chino aunque no evaluada rigurosamente |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

Confucius4-T3PO se basa en la arquitectura Transformer densa de Qwen2.5-14B, adaptada para traducción simultánea en streaming. La innovación central está en el protocolo de inferencia y en el entrenamiento, no en cambiar la arquitectura del backbone. El modelo trabaja con fragmentos de entrada granulares y emite decisiones de tipo `READ` (esperar más contexto) o `WRITE` (producir traducción incremental), manteniendo un historial intercalado que preserva el prefijo ya traducido para reutilizar la caché KV.

El entrenamiento sigue tres fases. Primero se construyen datos segmentados de alta calidad mediante un algoritmo que deriva automáticamente datos de traducción en streaming de baja latencia a partir de corpus paralelos convencionales, sin depender de corpus de interpretación humana. Después se realiza un arranque en frío en streaming. Finalmente se aplica aprendizaje por refuerzo consciente de la frontera de Pareto (T3PO), que optimiza conjuntamente la calidad y la latencia y, según el autor, evita regímenes de latencia extrema donde la calidad colapsa, manteniendo la estabilidad del entrenamiento. El detalle completo de datos, método e implementación está en el informe técnico (arXiv:2612.36232).

## Capacidades

- Traducción simultánea texto a texto completamente en streaming, con entrada por fragmentos a nivel de carácter y palabra.
- Decisiones dinámicas `READ`/`WRITE` tras cada fragmento para equilibrar contexto y latencia.
- Traducciones confirmadas aditivas, sin reescritura; prefijo estable para reutilizar caché KV.
- Modos de latencia ajustables: niveles bajo, nativo y alto de calidad-latencia.
- Conserva la capacidad general de seguimiento de instrucciones de Qwen2.5-14B, lo que permite construir capacidades encima (por ejemplo, restricciones terminológicas).
- Traducción bidireccional chino-inglés e inglés-chino.
- Cierta generalización multilingüe observada (japonés-chino en streaming), sin evaluación rigurosa en otras direcciones.
- No es multimodal: no acepta entrada de voz de forma nativa; requiere un modelo de ASR en streaming en cascada (como R2T2) para tuberías de voz a texto.

## Casos de uso

- Interpretación simultánea de reuniones y conferencias: el modelo consume transcripciones parciales por fragmentos y emite subtítulos traducidos en tiempo real sin reescribir lo ya traducido, gracias a su prefijo estable y su protocolo de historial intercalado.
- Subtitulado en directo para plataformas audiovisuales: integrado con un sistema de ASR en streaming (R2T2) más un servidor de inferencia, permite subtítulos chino-inglés de baja latencia ajustando el modo de latencia al escenario.
- Atención al cliente multilingüe en tiempo real: en chats donde el cliente escribe en chino o inglés, el modelo traduce incrementalmente a medida que llegan los mensajes y conserva el seguimiento de instrucciones para aplicar glosarios o restricciones terminológicas.
- Traducción asistida por voz en aplicaciones de viaje o soporte presencial: en cascada con ASR en streaming, traduce intervenciones cortas con opción de latencia baja para respuestas casi instantáneas.
- Generación de subtítulos para vídeo bajo demanda con modo de alta calidad: al existir un nivel de latencia alta, puede usarse en transcripción semi-diferida donde prima la calidad sobre la inmediatez.
- Integración en pipelines de traducción documental incrementales: para transmisión de texto largo por bloques (por ejemplo, agentes que escriben respuestas largas), el modelo traduce a medida que se genera el texto, evitando esperar a la frase completa.
- Evaluación e investigación en traducción simultánea: como referencia abierta en chino-inglés, permite reproducir experimentos de compromiso calidad-latencia, comparar modos y usar su protocolo de streaming.

## Benchmarks y rendimiento

La model card publica resultados de evaluación en benchmarks públicos de traducción simultánea chino-inglés e inglés-chino, comparando con los modelos abiertos InfiniSST y EAST y con dos sistemas comerciales (denominados A y B). Los datos concretos se presentan únicamente en figuras del repositorio (por ejemplo, `assets/figures/external_comparison_comet_word_cw.png`), comparando COMET frente a latencia en palabras (word-CW) y mostrando los niveles de calidad-latencia `low`, `native` y `high`. El autor indica también que su método explora y mejora la frontera de Pareto frente a GRPO estándar.

No se proporcionan valores numéricos en texto para estos benchmarks en la información disponible, por lo que no se reproducen cifras específicas.

## Requisitos de hardware

- VRAM estimada para inferencia: pesos en precisión nativa (probablemente bf16), el repo ocupa 29,6 GB, por lo que la carga completa requiere en torno a 30 GB de VRAM sin optimizaciones extra.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB o GPUs de consumo de gama alta con 48 GB o más (por ejemplo, RTX A6000). No se detallan configuraciones oficiales en la información disponible.
- GPU de consumo: no cabe en GPUs de consumo habituales de 16-24 GB a bf16; sería necesario cuantización o descarga de capas, no documentada por el autor.
- Opciones de despliegue: se distribuye con transformers y es compatible con text-generation-inference y endpoints compatibles; el repositorio de GitHub incluye Web UI y cliente de streaming desplegables localmente. Otras opciones (vLLM, llama.cpp, Ollama) no están documentadas en la información disponible.
- Latencia y throughput estimados: no disponibles como cifras absolutas; el modelo ofrece modos de latencia ajustables (`low`, `native`, `high`) y la evaluación reporta compromisos calidad-latencia, pero sin valores de throughput ni milisegundos en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Confucius4-T3PO | 14.770 millones (14B) | No disponible | Traducción simultánea texto a texto (chino-inglés) | Apache 2.0 | Hugging Face, ModelScope, demo online |
| InfiniSST | No disponible | No disponible | Traducción simultánea (modelo abierto de referencia) | No disponible | Publicación ACL 2025 |
| EAST | No disponible | No disponible | Traducción simultánea (modelo abierto de referencia) | No disponible | Publicación ACL 2025 |
| Sistemas comerciales A y B | No disponible | No disponible | Traducción simultánea comercial | Propietaria | Cerrados |

La model card utiliza InfiniSST y EAST como referencias abiertas y dos sistemas comerciales anonimizados como comparación, pero sin detallar sus parámetros, contextos ni licencias en la información disponible.

## Limitaciones y advertencias

- Modelo de traducción texto a texto: no soporta entrada de voz de forma nativa; requiere un modelo de ASR en streaming en cascada para voz.
- Idiomas principales chino e inglés; la dirección japonés-chino es una generalización observada, sin evaluación rigurosa, y otras direcciones pueden degradarse.
- Riesgo de alucinación inherente a modelos de lenguaje: aunque las traducciones confirmadas son aditivas, no hay mecanismo de verificación semántica documentado.
- Compromiso calidad-latencia inherente al streaming: en modos de latencia muy baja la calidad se resiente; el autor advierte de que su entrenamiento evita regímenes extremos, pero el usuario debe elegir el modo adecuado.
- Longitud de contexto no documentada en la información disponible; planificar conversaciones o documentos largos requiere validación empírica.
- Licencia Apache 2.0: permite uso comercial y modificación, pero no se documentan restricciones adicionales de los datos de entrenamiento ni cláusulas específicas sobre sistemas comerciales comparados.
- Se recomienda validar la calidad en el par y dominio concretos antes de desplegar en producción, dado que la evaluación pública se centra en chino-inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netease-youdao/Confucius4-T3PO
- Repositorio de inferencia en GitHub: https://github.com/netease-youdao/Confucius4-T3PO
- Informe técnico (arXiv): https://arxiv.org/abs/2612.36232
- Demo online: https://t3po.youdao.com
- ModelScope: https://modelscope.cn/models/netease-youdao/Confucius4-T3PO
- Modelo de ASR en streaming relacionado (R2T2): https://huggingface.co/netease-youdao/Confucius4-R2T2
- Paper InfiniSST: https://aclanthology.org/2025.findings-acl.157.pdf
- Paper EAST: https://aclanthology.org/2025.findings-acl.1045.pdf
