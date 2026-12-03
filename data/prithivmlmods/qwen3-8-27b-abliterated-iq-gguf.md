# prithivMLmods/Qwen3.8-27B-abliterated-IQ-GGUF

## Resumen

Qwen3.8-27B-abliterated-IQ-GGUF es una conversión a formato GGUF del modelo huihui-ai/Huihui-Qwen3.8-27B-abliterated, una variante "abliterated" (sin comportamiento de rechazo) del modelo denso Qwen/Qwen3.8-27B de Alibaba. La abliteración es una técnica de edición de activaciones que elimina la conducta de negativa directamente de los pesos del transformer, sin necesidad de TransformerLens. El resultado es un modelo que responde a solicitudes que el modelo original rechazaría.

El modelo subyacente emplea una arquitectura híbrida de 64 capas que combina Gated DeltaNet y Gated Attention, con un codificador de visión nativo para comprensión de imagen y vídeo, una ventana de contexto de 262 000 tokens extensible a 1 millón mediante YaRN, y un parámetro ajustable de `reasoning_effort`. Cuenta con 27 320 697 856 parámetros totales y se distribuye bajo licencia Apache 2.0.

Esta versión GGUF está pensada para despliegue local mediante llama.cpp y runtimes compatibles. Es importante señalar que el formato GGUF descarta las cabeceras de Multi-Token Prediction (MTP), por lo que el modelo funciona estrictamente como un decodificador autorregresivo de un token por paso, sin los beneficios de decodificación especulativa que ofrecería la variante MTP original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido de 64 capas (Gated DeltaNet + Gated Attention) con codificador de visión nativo |
| Parametros totales | 27 320 697 856 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262 000 tokens, extensible a 1 000 000 mediante YaRN |
| Tipos de cuantizacion | IQ4_NL (16 GB), IQ4_XS (15,3 GB); proyección multimodal mmproj-bf16 (931 MB) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero mmproj separado para visión) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de 27 000 millones de parámetros con 64 capas organizadas en un diseño híbrido que alterna Gated DeltaNet y Gated Attention. Incorpora un codificador de visión nativo que habilita tareas de imagen-a-texto y comprensión de vídeo. Dispone de un mecanismo de `reasoning_effort` ajustable que permite modular la profundidad del razonamiento en tiempo de inferencia. La ventana de contexto nativa es de 262 000 tokens y puede ampliarse hasta 1 millón mediante escalado YaRN.

Sobre el modelo base se aplicó abliteración, una técnica de edición de activaciones que identifica y suprime las direcciones de activación asociadas al comportamiento de rechazo, eliminándolas directamente de los pesos sin emplear TransformerLens. Posteriormente se realizó la cuantización a GGUF mediante llama.cpp con cuantizaciones de importancia (IQ). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO en la información proporcionada. La conversión GGUF elimina las cabeceras MTP, de modo que no se aprovecha la decodificación especulativa integrada en pesos que sí ofrece la variante MTP original.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (262 000 tokens nativos).
- Razonamiento avanzado con nivel de esfuerzo ajustable mediante `reasoning_effort`.
- Comprensión de imagen y vídeo gracias al codificador de visión nativo y al fichero mmproj.
- Generación y razonamiento sobre código, con resultados destacados en SWE-bench Pro (61,7).
- Razonamiento científico y de conocimiento experto, con 89,2 en GPQA Diamond.
- Ejecución de tareas de agente e interacción con entornos (84,3 en OSWorld-Verified).
- Comportamiento sin rechazo (abliterated): responde a solicitudes que el modelo original declinaría.
- Capacidades multilingües limitadas al inglés según la model card.
- Compatibilidad con llama.cpp, llama-cli y runtimes que acepten GGUF.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un modelo sin capas de rechazo, comparando respuestas frente al Qwen3.8-27B original para analizar qué direcciones de activación codifican la negativa.
- Generación de código en local: con 61,7 en SWE-bench Pro, puede integrarse en flujos de trabajo de desarrollo sobre llama.cpp para autocompletado, refactorización y resolución de issues en un entorno sin conexión.
- Análisis de documentos e imágenes: el codificador de visión y el fichero mmproj permiten procesar capturas, diagramas o fotogramas de vídeo junto con texto en tareas de extracción de información.
- Procesamiento de contextos extensos: la ventana de 262 000 tokens (ampliable a 1M con YaRN) habilita el análisis de bases de código completas, expedientes largos o transcripciones extensas en una sola pasada.
- Agentes autónomos en escritorio: el rendimiento en OSWorld-Verified (84,3) lo hace adecuado para prototipos de automatización de tareas de interfaz en entornos controlados y con supervisión.
- Despliegue en hardware de consumo: las cuantizaciones IQ4_XS (15,3 GB) e IQ4_NL (16 GB) permiten ejecutar un modelo de 27B en GPUs con 16-24 GB de VRAM, algo inviable con los pesos en BF16.
- Asistente técnico sin filtros para documentación interna: útil en entornos donde las políticas de rechazo del modelo base interfieren con consultas legítimas sobre temas sensibles (seguridad ofensiva, análisis de malware) bajo un marco de uso autorizado.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base Qwen3.8-27B según la model card. No se han publicado resultados específicos de esta variante abliterated ni de sus cuantizaciones GGUF.

| Benchmark | Qwen3.8-27B (base) |
|---|---|
| SWE-bench Pro | 61,7 |
| OSWorld-Verified | 84,3 |
| GPQA Diamond | 89,2 |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB con IQ4_NL y 15,3 GB con IQ4_XS para los pesos; añadir ~1 GB para el proyector multimodal mmproj-bf16 y espacio adicional para la caché KV, que crece con la longitud de contexto.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para las cuantizaciones IQ4 con contexto moderado; A100 40/80 GB o H100 para contexto largo o procesamiento por lotes.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más (RTX 4080, RTX 4090, RTX 3090, RTX 4060 Ti 16 GB) usando IQ4_XS o IQ4_NL, con margen limitado para la caché KV.
- Opciones de despliegue: llama.cpp, llama-cli, y runtimes compatibles con GGUF (Ollama, LM Studio, llama-cpp-python). El pipeline declarado es image-text-to-text, por lo que para visión se requiere cargar el fichero mmproj junto al modelo.
- Latencia y throughput: no disponibles en la información proporcionada. Al carecer de cabeceras MTP en esta conversión GGUF, no se dispone de la aceleración por decodificación especulativa integrada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-abliterated-IQ-GGUF (este) | 27,3B denso | 262k (1M con YaRN) | Apache 2.0 | GGUF (IQ4) | Sin rechazo; visión; sin MTP en GGUF |
| Qwen/Qwen3.8-27B (base) | 27,3B denso | 262k (1M con YaRN) | Apache 2.0 | safetensors | Modelo original con alineación de seguridad |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | 27,3B denso | 262k (1M con YaRN) | Apache 2.0 | safetensors | Abliterado en precisión completa; origen de esta conversión |

No se dispone de datos de benchmarks de las variantes abliterated que permitan comparar el impacto de la edición de activaciones sobre el rendimiento. No se han identificado en la información disponible otros modelos abliterated comparables de tamaño similar con codificador de visión.

## Limitaciones y advertencias

- La abliteración puede degradar capacidades generales y aumentar la probabilidad de respuestas dañinas, inexactas o fuera de política; no se han publicado evaluaciones que cuantifiquen este impacto.
- Riesgo elevado de alucinación y de afirmaciones no verificadas, especialmente en temas sensibles donde el modelo ya no aplica rechazo.
- Idiomas soportados limitados al inglés según la model card; el rendimiento en castellano no está garantizado ni evaluado.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue de un modelo sin capas de rechazo exige revisión legal y de cumplimiento propia, especialmente en la UE.
- La conversión GGUF elimina las cabeceras MTP: no se obtienen los beneficios de decodificación especulativa integrada y el throughput será inferior al de la variante MTP.
- La ventana de 1M tokens requiere YaRN y consume cantidades muy elevadas de memoria para la caché KV; en hardware de consumo el contexto práctico será mucho menor que el nominal.
- El uso del codificador de visión requiere cargar el fichero mmproj-bf16 por separado; sin él, el modelo funciona solo como texto.
- Solo 2 likes y ~3 000 descargas en el momento de la ficha: comunidad pequeña, menor validación empírica y soporte limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prithivMLmods/Qwen3.8-27B-abliterated-IQ-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo abliterated de origen: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor: https://huggingface.co/prithivMLmods
