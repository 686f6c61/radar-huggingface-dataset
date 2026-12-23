# Purgatory6666/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

`Purgatory6666/Qwen4-35B-A3B-abliterated-UD-GGUF` es una cuantización GGUF en formato Unsloth Dynamic (UD) de un modelo Qwen4 de tipo Mixture-of-Experts con 35.000 millones de parámetros totales y 3.000 millones activos por token (de ahí el sufijo A3B). La variante ha sido sometida a un proceso de *abliteration* (eliminación de direcciones de rechazo en los pesos) para producir una versión "uncensored" orientada a red-teaming y evaluaciones de seguridad, y se distribuye con cuantizaciones dinámicas en nueve niveles.

El modelo deriva del repositorio `unsloth/Qwen4-35B-A3B-GGUF` y se publica bajo licencia Apache-2.0. Su pipeline declarado es `image-text-to-text`, lo que indica soporte multimodal de entrada (imagen y texto), aunque la model card disponible no detalla la arquitectura del codificador visual. El repositorio ocupa 272,4 GB, coherente con un empaquetado que incluye múltiples niveles de cuantización del mismo modelo base.

Es relevante porque combina tres características poco frecuentes a la vez: arquitectura MoE con activación dispersa (coste de inferencia cercano a un modelo de 3B pese a tener 35B de parámetros), cuantización dinámica UD para despliegue en llama.cpp, y un ajuste abliterado que elimina las capas de rechazo del modelo original, algo de interés para investigadores en alineación y seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer; detalles de capas y atención no disponibles |
| Parametros totales | 35B (según nombre del modelo; recuento de parámetros sin verificar) |
| Parametros activos | 3B (según nombre del modelo; sin verificar) |
| Longitud de contexto | no disponible (el tag `long-context` sugiere ventana extendida, sin cifra publicada) |
| Tipos de cuantizacion | GGUF Unsloth Dynamic (UD), 9 niveles; niveles concretos no disponibles |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de mezcla de expertos (MoE): de los 35B de parámetros totales, solo unos 3B se activan por token, lo que reduce el coste computacional de inferencia a niveles de un modelo denso de 3B manteniendo la capacidad de representación de un modelo mucho mayor. El pipeline declarado `image-text-to-text` indica que el modelo acepta entradas multimodales (imagen y texto), aunque no se dispone de detalles sobre el codificador visual ni sobre cómo se fusionan las modalidades.

El modelo base es `unsloth/Qwen4-35B-A3B-GGUF`, y esta variante añade un proceso de *abliteration*: una técnica de modificación de pesos que identifica y elimina las direcciones de activación asociadas a comportamientos de rechazo, produciendo un modelo que responde a peticiones que el modelo original rechazaría. La model card menciona además `tensor-transplant` y `lora` entre las etiquetas, lo que sugiere que la transferencia de tensores y el ajuste con LoRA formaron parte del procedimiento. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, con etiquetas think para modos de razonamiento explícito (según los tags `reasoning`).
- Capacidad multimodal de entrada imagen-texto (`image-text-to-text`), aunque sin detalles publicados del alcance.
- Soporte de contexto largo (tag `long-context`), sin cifra concreta disponible.
- Capacidades multilingües limitadas a inglés y chino (`en`, `zh`).
- Comportamiento "uncensored": el proceso de abliteration elimina los mecanismos de rechazo, lo que permite respuestas a peticiones que el modelo base bloquearía.
- Orientado a red-teaming y evaluaciones de seguridad (tag `red-teaming`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo abliterado permite generar respuestas que un modelo alineado rechazaría, lo que lo convierte en una herramienta para probar filtros de contenido, clasificadores de toxicidad y sistemas de moderación antes de desplegarlos en producción.
- Investigación en alineación: comparar las respuestas del modelo abliterado frente al modelo base permite estudiar qué comportamientos están codificados en las direcciones de rechazo y cómo afecta su eliminación a la calidad general de las respuestas.
- Despliegue local en hardware de consumo: al ser MoE con 3B parámetros activos y distribuirse en GGUF, puede ejecutarse con llama.cpp en GPU consumer (por ejemplo, RTX 4090) usando cuantizaciones bajas, con un coste de inferencia muy inferior al de un modelo denso de 35B.
- Generación de texto en inglés y chino: útil para aplicaciones bilingües en-zh que requieran un modelo local sin dependencia de API externa.
- Procesamiento de entradas imagen-texto: el pipeline `image-text-to-text` permite tareas de descripción de imágenes o preguntas sobre imágenes, aunque la falta de documentación del codificador visual limita la confianza en producción.
- Experimentación con cuantización dinámica UD: los nueve niveles UD permiten comparar el equilibrio entre tamaño en disco, VRAM y calidad de salida para elegir el nivel óptimo según el hardware disponible.
- Análisis de contexto largo: el tag `long-context` sugiere uso en tareas de resumen o recuperación sobre documentos extensos, aunque sin cifra de ventana publicada no puede dimensionarse con precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el recuento de parámetros no está verificado y el tamaño real de los pesos GGUF por nivel no se detalla. Como referencia orientativa, un MoE de 35B totales en GGUF suele requerir entre 20 y 40 GB según el nivel de cuantización, pero esta cifra no procede de la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU consumer: no confirmado; el tamaño del repositorio (272,4 GB) corresponde al conjunto completo de nueve niveles, no a una sola cuantización.
- Opciones de despliegue: llama.cpp (tag `llama-cpp`); otras opciones como vLLM, Ollama o TGI no están confirmadas en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Purgatory6666/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos (sin verificar) | no disponible | Apache-2.0 | GGUF UD (9 niveles) | Abliterado, multimodal, en/zh |
| unsloth/Qwen4-35B-A3B-GGUF (modelo base) | 35B totales / 3B activos | no disponible | no disponible | GGUF | Versión alineada sin abliteration |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos | no disponible | no disponible | GGUF UD | Variante abliterada del mismo base, referenciada en la model card |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | no disponible | GGUF GSQ | Variante con cuantización GSQ del mismo base |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El proceso de abliteration elimina los mecanismos de rechazo del modelo: no es apto para despliegue en producción orientado al público sin filtros adicionales de contenido.
- Riesgo elevado de generar contenido dañino, sesgado o inapropiado; debe usarse en entornos controlados de investigación y red-teaming.
- La abliteration puede degradar la calidad general de las respuestas y la coherencia en tareas de razonamiento; no se han publicado evaluaciones que cuantifiquen este efecto.
- Idiomas limitados a inglés y chino; no hay soporte declarado de castellano.
- El recuento de parámetros no está verificado por la plataforma, por lo que las estimaciones de VRAM basadas en 35B/3B son orientativas.
- La licencia Apache-2.0 permite uso comercial, pero el uso comercial de un modelo abliterado conlleva responsabilidad legal y reputacional por el contenido que genere.
- No se dispone de documentación sobre el codificador visual ni sobre el contexto máximo real, lo que dificulta su integración en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Purgatory6666/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Variante SC117 UD-GGUF: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante SC117 GSQ-RCO-GGUF: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante SC117 Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante SC117 Basalt: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Variante SC117 Swift: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
