# richardyoung/Qwen2.5-32B-Instruct-ARA-heretic-GGUF

## Resumen

Qwen2.5-32B-Instruct-ARA-heretic-GGUF es una cuantización en formato GGUF del modelo richardyoung/Qwen2.5-32B-Instruct-ARA-heretic, que a su vez deriva del Qwen2.5-32B-Instruct de Alibaba. La modificación "heretic" hace referencia a una técnica de abliteration que elimina o atenúa los mecanismos de rechazo alineados del modelo original, dando lugar a una variante sin censura (uncensored) orientada a investigación sobre comportamiento de modelos y evaluación de salvaguardas. El autor de la cuantización y del modelo intermedio es el usuario de Hugging Face richardyoung.

El modelo conserva la arquitectura transformer densa de Qwen2.5-32B, con 32.763.876.352 parámetros totales (aproximadamente 32,8 mil millones) y una ventana de contexto de 32.768 tokens heredada del modelo base. Los pesos se distribuyen en formato GGUF con cuantizaciones generadas mediante imatrix, lo que permite su ejecución en llama.cpp y Ollama, incluyendo hardware de consumo con suficiente VRAM o mediante offloading a RAM.

Su relevancia es doble: por un lado, sirve como objeto de estudio para investigadores interesados en medir el efecto de la abliteration sobre capacidades y sesgos; por otro, ofrece una alternativa ejecutable localmente de un modelo de 32B con licencia Apache 2.0. El acceso está restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2.5) |
| Parámetros totales | 32.763.876.352 (≈32,8 B) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredado de Qwen2.5-32B-Instruct) |
| Tipos de cuantización | GGUF con imatrix (variantes múltiples; el repo ocupa 78,0 GB) |
| Idiomas soportados | en (inglés, según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base intermedio) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-32B-Instruct: un transformer decoder-only denso con atención de múltiples cabezas con consultas agrupadas (GQA), RoPE para codificación posicional y normalización RMSNorm. El modelo original fue preentrenado por Alibaba sobre un corpus multilingüe de varios billones de tokens y posteriormente ajustado con instrucciones y preferencias (SFT y optimización de preferencias). No se dispone en la información proporcionada de detalles sobre el número exacto de tokens de entrenamiento ni de la composición del dataset.

La modificación "heretic" aplica una técnica de abliteration: se identifican las direcciones de activación asociadas al comportamiento de rechazo y se proyectan fuera de los pesos, eliminando la tendencia a negarse a responder determinadas peticiones. El resultado es un modelo que responde a un espectro más amplio de prompts, a costa de potencialmente degradar la coherencia y las salvaguardas. La cuantización GGUF se realizó con calibración imatrix para preservar mejor la calidad en bits bajos. No se dispone de información sobre si hubo entrenamiento adicional tras la abliteration.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento general y resolución de problemas de complejidad media.
- Generación y explicación de código en lenguajes habituales.
- Matemáticas de nivel escolar y universitario básico.
- Respuesta a peticiones que el modelo original rechazaría, por efecto de la abliteration.
- Ejecución local mediante llama.cpp y Ollama gracias al formato GGUF.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documenta soporte explícito de tool calling, function calling ni modo thinking en la información disponible.
- Capacidades multilingües limitadas según la model card (solo se declara inglés).
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Investigación sobre alineación y salvaguardas: comparar las respuestas del modelo heretic con las del Qwen2.5-32B-Instruct original para medir qué comportamientos se han eliminado y con qué coste en calidad.
- Evaluación de robustez de filtros: usar el modelo como generador adversarial para probar clasificadores de contenido y sistemas de moderación en pipelines propios.
- Despliegue local en estaciones de trabajo: con cuantizaciones Q4_K_M o Q5_K_M cabe en GPUs de 24 GB o en configuraciones con offloading, permitiendo experimentación sin depender de APIs externas.
- Generación de texto creativo sin restricciones temáticas: escritura de ficción, guiones o narrativa que aborde temas sensibles, con revisión humana posterior obligatoria.
- Prototipado de asistentes conversacionales en inglés: su contexto de 32.768 tokens permite mantener conversaciones largas con historial extenso en entornos de desarrollo.
- Análisis de documentos largos en inglés: resumen y extracción de información de contratos, informes o artículos que quepan en la ventana de contexto.
- Estudio de sesgos: analizar cómo la abliteration afecta a la producción de estereotipos o contenido dañino en comparación con el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 20-22 GB para Q4_K_M, 24-26 GB para Q5_K_M y 35-40 GB para Q8_0; en FP16 serían necesarios unos 65 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para cuantizaciones altas; RTX 4090 (24 GB) para Q4_K_M o Q5_K_M con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con cuantizaciones Q4 o Q5 y contexto reducido; en GPUs de 16 GB requiere offloading parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el modelo base en safetensors podría servirse con vLLM o TGI, pero esta variante GGUF está pensada para llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán de la cuantización, el hardware y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2.5-32B-Instruct-ARA-heretic-GGUF | 32,8 B | 32.768 | Apache 2.0 | Gated en HF | Variante abliterated, solo inglés declarado |
| Qwen2.5-32B-Instruct (original) | 32,8 B | 32.768 | Apache 2.0 | Público en HF | Modelo alineado de referencia |
| Qwen2.5-Coder-32B-Instruct | 32,8 B | 32.768 | Apache 2.0 | Público en HF | Optimizado para código |
| Gemma-2-27B-it | 27 B | 8.192 | Gemma license | Público en HF | Menor contexto, licencia más restrictiva |

## Limitaciones y advertencias

- La abliteration elimina salvaguardas: el modelo puede generar contenido dañino, ilegal o sexualmente explícito; no es apto para producción orientada al usuario final sin filtros externos.
- Riesgo elevado de alucinación, agravado por la posible degradación de coherencia tras la proyección de direcciones de rechazo.
- La model card solo declara inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales o las políticas de la plataforma que lo aloja.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la distribución automatizada.
- No se documentan evaluaciones de seguridad ni benchmarks que permitan cuantificar la pérdida de capacidades respecto al modelo original.
- El tamaño del repo (78 GB) implica requisitos de almacenamiento considerables para descargar todas las cuantizaciones.

## Enlaces

- Hugging Face (modelo GGUF): https://huggingface.co/richardyoung/Qwen2.5-32B-Instruct-ARA-heretic-GGUF
- Modelo base intermedio: https://huggingface.co/richardyoung/Qwen2.5-32B-Instruct-ARA-heretic
- Modelo original Qwen2.5-32B-Instruct: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
