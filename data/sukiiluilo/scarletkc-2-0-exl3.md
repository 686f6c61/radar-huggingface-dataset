# sukiiluilo/ScarletKc-2.0-exl3

## Resumen

ScarletKc-2.0-exl3 es la versión cuantizada con ExLlamaV3 del modelo ScarletKc-2.0, un modelo multimodal de 27 000 millones de parámetros desarrollado por el usuario ScarletKc y cuantizado por sukiiluilo. Se trata de un transformer híbrido que combina atención lineal con atención completa, incorpora un codificador visual y dispone de una cabeza MTP (multi-token prediction) para decodificación especulativa. El repositorio ofrece cinco variantes de cuantización (3.0, 3.5, 4.0, 5.0 y 6.0 bits por peso) distribuidas como ramas independientes del repositorio.

La relevancia de esta ficha reside en su metodología de cuantización: en lugar de repartir el mismo número de bits entre todos los tensores, el autor genera datos de calibración con el propio modelo a 6.0 bpw, mide la sensibilidad de cada tensor mediante inyección de ruido con la distribución del error real y asigna los bits disponibles a los tensores que más reducen la divergencia KL total. El resultado son cuantizaciones que, según las mediciones publicadas, se acercan más al modelo BF16 original que la asignación por defecto de ExLlamaV3.

El modelo base está orientado a conversación, razonamiento, uso de herramientas y comprensión de imágenes, con soporte únicamente de chino e inglés. La licencia es Apache 2.0 y los pesos se distribuyen en formato safetensors con configuración de cuantización propia de ExLlamaV3, lo que limita su despliegue a TabbyAPI con backend ExLlamaV3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal y atención completa, codificador visual y cabeza MTP |
| Parametros totales | 27 000 millones (27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada; el ejemplo de configuración de TabbyAPI usa 32 768 tokens |
| Tipos de cuantizacion | EXL3 a 3.0, 3.5, 4.0, 5.0 y 6.0 bpw; visión en 6 bits; cabeza MTP en 4 bits (6 bits en 5.0 y 6.0); embeddings BF16 en memoria |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con quantization_config.json (ExLlamaV3), 2 o 3 fragmentos según la variante |

## Arquitectura y entrenamiento

El modelo base ScarletKc-2.0 emplea una arquitectura transformer híbrida que intercala capas de atención lineal con capas de atención completa, una elección habitual para reducir el coste del contexto largo manteniendo la calidad de recuperación de información. Incorpora un módulo de visión que lo convierte en un modelo image-text-to-text y una cabeza MTP que permite decodificación especulativa con el propio modelo como borrador, sin necesidad de un modelo draft separado. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La aportación técnica diferencial de este repositorio es el proceso de cuantización. Primero se produce una versión a 6.0 bpw y se usa para generar un corpus de calibración con la propia plantilla de chat del modelo, incluyendo trazas de razonamiento y conversaciones multilingües. Después se mide la sensibilidad de cada tensor inyectando en el modelo BF16 ruido con la distribución del error de cuantización observado a 2.0 bpw y calculando el impacto en la divergencia KL de salida. Finalmente, un optimizador reparte los bits disponibles entre tensores para minimizar la desviación total, y se cuantiza con el esquema resultante y los datos de calibración propios. El autor reporta que esta asignación por sensibilidad reduce la divergencia entre un 5 % y un 29 % frente a la asignación por defecto de ExLlamaV3, y que los datos autocalibrados aportan una mejora adicional de alrededor del 30 % en el caso de 4.0 bpw.

## Capacidades

- Generación de texto conversacional multi-turno en chino e inglés.
- Razonamiento explícito con modo de pensamiento activado por defecto en la plantilla de chat, desactivable mediante la variable `enable_thinking`.
- Comprensión de imágenes: descripción de contenido visual, respuesta a preguntas sobre imágenes y conversación image-text-to-text.
- Uso de herramientas y function calling, con aproximadamente un tercio del corpus de evaluación en chino dedicado a diálogos con llamadas a herramientas.
- Razonamiento multi-paso y flujos de agente, apoyados por el modo de pensamiento y la ventana de contexto configurable.
- Decodificación especulativa mediante la cabeza MTP integrada, que acelera la generación sin modelo borrador externo.
- Escritura creativa: el autor evalúa narrativa, poesía, reescritura de estilo, roleplay y conversación de acompañamiento emocional.
- Soporte de API compatible con OpenAI a través de TabbyAPI, incluyendo entrada multimodal por data URL o URL remota.

## Casos de uso

- Asistente conversacional multi-turno en producción: el modelo mantiene el contexto de la conversación con 32 768 tokens configurados en TabbyAPI y su plantilla de chat gestiona el modo de pensamiento de forma nativa, lo que simplifica la integración en aplicaciones de atención al cliente en chino o inglés.
- Análisis de documentos con imágenes: con `vision: true`, el modelo procesa capturas, diagramas o fotografías junto con texto, adecuado para extracción de información de facturas, informes escaneados o interfaces de usuario.
- Agentes con uso de herramientas: la capacidad de function calling y el razonamiento multi-paso permiten construir agentes que consultan APIs, ejecutan búsquedas y encadenan llamadas dentro de un mismo turno.
- Generación literaria y creativa asistida: la variante 5.0 bpw conserva mejor el estilo y la voz del modelo original en tareas de escritura, según las mediciones de divergencia KL del autor, lo que la hace preferible para redacción narrativa o poesía.
- Despliegue en una sola GPU de consumo: la variante 3.0 bpw ocupa 9,4 GB de pesos y 13,5 GB de archivos, por lo que cabe en tarjetas de 16 GB o 24 GB junto con la caché KV cuantizada a Q4, habilitando inferencia local de un modelo de 27B.
- Servicio interno con API compatible con OpenAI: TabbyAPI expone endpoints `/v1/chat/completions` con autenticación por token, lo que permite sustituir proveedores externos en entornos con requisitos de privacidad.
- Evaluación comparativa de cuantizaciones: el repositorio incluye los scripts, los datos de calibración y las tablas de divergencia KL, útiles para reproducir el método en otros modelos o para elegir la variante adecuada a un presupuesto de VRAM concreto.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). La evaluación disponible mide la divergencia KL y la perplejidad frente al modelo BF16 original:

| Version | KLD chino general | KLD escritura y dialogo (zh) | KLD literatura inglesa | Perplejidad zh | VRAM de pesos |
|---|---|---|---|---|---|
| BF16 | — | — | — | 1,6248 | No disponible |
| Limite de medicion | 0,0006 | 0,0007 | 0,0009 | 1,6251 | — |
| 6.0 bpw | 0,0012 | 0,0016 | 0,0016 | 1,6230 | 18,2 GB |
| 5.0 bpw | 0,0022 | 0,0042 | 0,0038 | 1,6277 | 15,4 GB |
| 4.0 bpw | 0,0075 | 0,0164 | 0,0131 | 1,6349 | 12,3 GB |
| 3.5 bpw | 0,0149 | 0,0334 | 0,0245 | 1,6463 | 10,9 GB |
| 3.0 bpw | 0,0291 | 0,0686 | 0,0497 | 1,6685 | 9,4 GB |
| 2.0 bpw (media, no publicada) | 0,2243 | 0,3757 | 0,2099 | 2,0504 | No disponible |

El autor señala que cada descenso de aproximadamente 0,5 bits duplica la divergencia, y que las tareas de escritura y diálogo son cerca del doble de sensibles que la evaluación general. La comparación con la asignación por defecto de ExLlamaV3 indica reducciones de divergencia del 5 % a 3.0, 29 % a 3.5, 5 % a 4.0 y 5 % a 5.0 bpw, considerando solo el reparto de bits.

## Requisitos de hardware

- VRAM de pesos: 9,4 GB (3.0 bpw), 10,9 GB (3.5 bpw), 12,3 GB (4.0 bpw), 15,4 GB (5.0 bpw) y 18,2 GB (6.0 bpw), medidos con `qbench` incluyendo el tronco y la cabeza de salida.
- VRAM adicional: los embeddings BF16 residen en memoria del sistema; el módulo visual en 6 bits, la cabeza MTP y la caché KV suman varios GB según la longitud de contexto configurada.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para las variantes de 3.0 a 4.0 bpw con contexto moderado; A100 40 GB, H100 o RTX PRO 6000 para 5.0 y 6.0 bpw con contextos largos.
- Cabe en GPU de consumo: sí, la variante 3.0 bpw entra en tarjetas de 16 GB con caché KV cuantizada a Q4 y contexto reducido; 4.0 bpw requiere 24 GB para un uso cómodo.
- Opciones de despliegue: TabbyAPI con backend ExLlamaV3 es el único soportado; no hay conversión a GGUF ni soporte en llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada, más allá de la aceleración cualitativa que aporta la decodificación especulativa con la cabeza MTP (`draft_mode: mtp`, `draft_num_tokens: 1`).
- Entorno de cuantización de referencia: ExLlamaV3 1.6.7 sobre una RTX PRO 6000 de 96 GB, con el modelo BF16 completo residente (unos 70 GB) para la fase de medición de sensibilidad.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar del modelo base ni de sus cuantizaciones, por lo que la comparación se limita a características estructurales.

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formatos de despliegue |
|---|---|---|---|---|---|
| ScarletKc-2.0-exl3 | 27B | No disponible (32 768 en el ejemplo) | Sí (visión) | Apache 2.0 | Solo EXL3 / TabbyAPI |
| Qwen2.5-VL-32B (referencia de categoria) | 32B | No disponible en esta ficha | Sí (visión) | Apache 2.0 | safetensors, GGUF, vLLM, TGI |
| Gemma 3 27B (referencia de categoria) | 27B | No disponible en esta ficha | Sí (visión) | Términos propios de Google | safetensors, GGUF, vLLM, Ollama |

La comparación de rendimiento con alternativas no está disponible: el autor solo publica divergencia frente al propio BF16, no evaluaciones absolutas que permitan situar el modelo frente a otros de su tamaño.

## Limitaciones y advertencias

- Solo se distribuyen pesos EXL3; no hay versión GGUF ni safetensors sin cuantizar en este repositorio, lo que obliga a usar TabbyAPI con ExLlamaV3.
- El modelo solo declara soporte de chino e inglés; el rendimiento en castellano no está evaluado y previsiblemente será inferior.
- La model card no documenta sesgos, composición del dataset de entrenamiento ni filtros de seguridad, por lo que no se pueden evaluar riesgos de sesgo de forma informada.
- Riesgo de alucinación inherente a los modelos generativos; el modo de pensamiento activado por defecto puede aumentar la latencia y el consumo de tokens sin garantizar mayor veracidad.
- Las variantes de 3.0 y 3.5 bpw presentan una divergencia notablemente mayor en escritura y diálogo (0,0686 y 0,0334 frente a 0,0016 de 6.0 bpw), por lo que no son adecuadas para tareas creativas sensibles al estilo.
- El repositorio tiene 14 descargas y 0 likes en el momento de la consulta, sin validación independiente de las mediciones de divergencia publicadas por el autor.
- El modelo base es de un autor individual sin documentación pública sobre el proceso de entrenamiento, alineamiento o evaluación; la licencia Apache 2.0 permite uso comercial, pero no hay garantías de calidad en producción.
- El repositorio ocupa 88,2 GB porque incluye todas las ramas de cuantización, los datos de calibración y los resultados de evaluación; conviene descargar solo la rama necesaria con `--revision`.
- La fecha de creación del repositorio (noviembre de 2026) es posterior a la fecha actual conocida, lo que conviene verificar antes de citar el modelo en documentación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sukiiluilo/ScarletKc-2.0-exl3
- Modelo base: https://huggingface.co/ScarletKc/ScarletKc-2.0
- ExLlamaV3 (repositorio del motor de cuantización e inferencia): https://github.com/turboderp-org/exllamav3
- TabbyAPI (servidor compatible con OpenAI): https://github.com/theroyallab/tabbyAPI
- Ejemplos de escritura y diálogo por versión: https://huggingface.co/sukiiluilo/ScarletKc-2.0-exl3/blob/main/eval/samples/samples.md
- Rama 6.0 bpw: https://huggingface.co/sukiiluilo/ScarletKc-2.0-exl3/tree/6.0bpw
- Rama 5.0 bpw: https://huggingface.co/sukiiluilo/ScarletKc-2.0-exl3/tree/5.0bpw
- Rama 4.0 bpw: https://huggingface.co/sukiiluilo/ScarletKc-2.0-exl3/tree/4.0bpw
- Rama 3.5 bpw: https://huggingface.co/sukiiluilo/ScarletKc-2.0-exl3/tree/3.5bpw
- Rama 3.0 bpw: https://huggingface.co/sukiiluilo/ScarletKc-2.0-exl3/tree/3.0bpw
