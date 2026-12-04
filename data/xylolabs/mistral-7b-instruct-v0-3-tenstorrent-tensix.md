# Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix

## Resumen

Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix es una redistribución cuantizada del modelo Mistral-7B-Instruct-v0.3 de Mistral AI, publicada por Xylolabs y optimizada específicamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El objetivo no es otro que permitir ejecutar un modelo de 7.000 millones de parámetros en hardware de aceleración dedicado con un formato de coma flotante por bloques (block floating point, BFP) que aprovecha las unidades de cómputo tensorial de Tensix.

El modelo base conserva la arquitectura transformer decoder-only de Mistral 7B Instruct v0.3, con 7.000 millones de parámetros, ventana de contexto de 32.768 tokens y capacidades de function calling nativas. La contribución de Xylolabs es una cuantización GPTQ adaptada al formato BFP de Tensix, con dos variantes: bfloat4_b (BFP4) para las capas de atención y MLP, y bfloat8_b (BFP8), manteniendo el resto de pesos en bf16.

La relevancia actual radica en que ofrece una vía práctica para desplegar un modelo instructivo consolidado en aceleradores Tenstorrent, un ecosistema alternativo a las GPU de NVIDIA, con métricas de degradación medidas (KL divergence) frente al modelo en BF16 y frente a una cuantización Q4_K_M de llama.cpp. El repositorio incluye scripts de empaquetado y verificación, junto con instrucciones para tt-metal y tt-transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral 7B), pesos cuantizados en formato BFP para Tensix |
| Parametros totales | 7.000 millones (modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Mistral-7B-Instruct-v0.3) |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) en atención y MLP; resto en bf16. Referencia Q4_K_M incluida en la model card |
| Idiomas soportados | No disponible (la model card menciona evaluación en inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas bfp4/ y bfp8/) |
| Tamano del repo | 28,5 GB (incluye ambas variantes) |
| Tamano empaquetado bfp4 | 4,463 GB |
| Tamano empaquetado bfp8 | 7,953 GB |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) |
| Versión tt-metal requerida | v0.81.1 (con --use_hf_rope) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de 7.000 millones de parámetros con atención de múltiples cabezas y ventana de contexto de 32.768 tokens. Mistral-7B-Instruct-v0.3 fue afinado por instrucciones sobre Mistral 7B, incluyendo soporte de function calling y una plantilla de chat específica. No se dispone en la información proporcionada de detalles sobre el número exacto de tokens de entrenamiento, composición del dataset ni si se empleó RLHF, DPO u otra técnica de alineamiento.

La innovación técnica de esta ficha es la cuantización en formato block floating point (BFP) para las NPU Tensix. Cada matriz de atención y MLP se empaqueta en bfloat4_b o bfloat8_b, mientras que el resto de pesos permanece en bf16. La model card reporta la divergencia KL media frente al modelo en BF16 sobre 16.288 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat: 0,03221 para BFP4 y 0,00070 para BFP8, frente a 0,02242 de la referencia Q4_K_M de llama.cpp. El límite de aceptación fijado es 1,5 veces el KL de Q4_K_M. Se incluyen scripts pack_tensix.py y verify_grid.py para empaquetar matrices y verificar el round-trip en dispositivo.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat de Mistral Instruct v0.3.
- Razonamiento y respuesta a instrucciones en el estilo del modelo base.
- Generación de código y matemáticas (capacidades heredadas del modelo base; no se reportan benchmarks específicos en la información disponible).
- Soporte de function calling / tool calling nativo (heredado de Mistral-7B-Instruct-v0.3).
- Contexto largo de 32.768 tokens para conversaciones y documentos extensos.
- Capacidades multilingües del modelo base (la model card solo documenta evaluación en inglés y coreano).
- Ejecución en NPU Tenstorrent Tensix mediante ttnn (bfloat4_b, bfloat8_b) y tt-transformers.
- Compatibilidad con transformers estándar para inferencia en GPU/CPU usando los pesos empaquetados.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: equipos con Wormhole o Blackhole pueden ejecutar el modelo en BFP8 (7,95 GB) o BFP4 (4,46 GB) usando tt-metal v0.81.1 y tt-transformers, reduciendo la dependencia de GPU NVIDIA en entornos de investigación.
- Atención al cliente automatizada: la ventana de 32.768 tokens permite gestionar conversaciones multi-turno con historial largo y documentos de referencia adjuntos, usando la plantilla de chat nativa.
- Asistentes con function calling: el soporte de tool calling heredado permite integrar el modelo en agentes que consultan APIs, bases de datos o servicios internos mediante llamadas estructuradas.
- Generación de código en pipelines internos: puede integrarse en flujos de revisión o generación de código donde el hardware disponible sea una NPU Tenstorrent, con la variante BFP8 para preservar mayor fidelidad.
- Evaluación comparativa de cuantizaciones: los scripts pack_tensix.py y verify_grid.py permiten validar la fidelidad numérica de BFP4/BFP8 frente a BF16 y Q4_K_M, útil para investigación en cuantización.
- Prototipado en entornos de bajo consumo: la variante BFP4 de 4,46 GB cabe en memoria de NPU y permite iterar en prototipos de asistentes conversacionales con recursos limitados.
- Investigación en formatos block floating point: el repositorio sirve como referencia reproducible para estudiar el impacto de BFP4/BFP8 en la calidad del modelo mediante KL divergence.

## Benchmarks y rendimiento

La model card no reporta resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). El único dato de rendimiento publicado es la divergencia KL media frente al modelo en BF16:

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| bfp4/ (BFP4) | 4,463 | 0,03221 |
| bfp8/ (BFP8) | 7,953 | 0,00070 |
| BF16 (base) | 14,50 | 0 |
| Q4_K_M (llama.cpp) | 4,373 | 0,02242 |

La evaluación cubre 16.288 posiciones de WikiText-2 test y Wikipedia en coreano, en texto plano y con plantilla de chat. No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 4,46 GB para BFP4 y 7,95 GB para BFP8 (tamaños empaquetados); el modelo en BF16 ocupa 14,5 GB.
- GPU/NPU recomendadas: NPU Tenstorrent Wormhole o Blackhole con tt-metal v0.81.1 y tt-transformers; también puede ejecutarse en GPU convencionales mediante transformers (device_map="auto").
- GPU de consumo: la variante BFP4 (4,46 GB) es apta para GPU con 6-8 GB de VRAM; BFP8 requiere al menos 10-12 GB.
- Opciones de despliegue: tt-metal / tt-transformers (--use_hf_rope), transformers estándar con dtype bfloat16, y llama.cpp únicamente para la referencia Q4_K_M (no para los pesos BFP).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix (BFP4/BFP8) | 7B | 32.768 | BFP4, BFP8, bf16 | Apache 2.0 | Hugging Face (Xylolabs) |
| mistralai/Mistral-7B-Instruct-v0.3 (BF16) | 7B | 32.768 | BF16 | Apache 2.0 | Hugging Face (Mistral AI) |
| Mistral-7B-Instruct-v0.3 Q4_K_M (llama.cpp) | 7B | 32.768 | Q4_K_M | Apache 2.0 | Hugging Face (TheBloke u otros) |

La comparativa se limita al ecosistema Mistral 7B porque la información proporcionada no incluye otros modelos comparables. La diferencia clave es el formato BFP específico para Tensix y las métricas KL publicadas frente a BF16 y Q4_K_M.

## Limitaciones y advertencias

- Modelo base: hereda los sesgos y riesgos de alucinación de Mistral-7B-Instruct-v0.3; no se documentan evaluaciones de sesgo en la información disponible.
- Idiomas: la model card solo documenta evaluación en inglés y coreano; el rendimiento en otras lenguas no está verificado.
- Licencia: Apache 2.0 permite uso comercial, pero debe conservarse el archivo NOTICE con los cambios realizados.
- Hardware: el formato BFP4/BFP8 está pensado para Tensix; fuera de ese hardware los pesos empaquetados no ofrecen ventaja y deben usarse los pesos BF16 o Q4_K_M.
- Requisitos de software: tt-transformers exige tt-metal v0.81.1 y el flag --use_hf_rope; versiones distintas pueden no ser compatibles.
- Precisión: BFP4 presenta una KL media de 0,03221, superior a la de Q4_K_M (0,02242), aunque dentro del límite de 1,5x fijado por el autor; para tareas sensibles a la fidelidad se recomienda BFP8.
- Repositorio: 28,5 GB en total; conviene descargar solo la carpeta necesaria (--include "bfp8/*" o "bfp4/*").
- Sin benchmarks de tareas: no hay datos publicados de MMLU, HumanEval o GSM8K para estas variantes cuantizadas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Repositorio de código (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- tt-metal (v0.81.1): https://github.com/tenstorrent/tt-metal
- Licencia: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix/blob/main/LICENSE
