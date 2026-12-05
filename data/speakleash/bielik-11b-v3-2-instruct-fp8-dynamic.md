# speakleash/Bielik-11B-v3.2-Instruct-FP8-Dynamic

## Resumen

Bielik-11B-v3.2-Instruct-FP8-Dynamic es una versión cuantizada en FP8 del modelo Bielik-11B-v3.2-Instruct, desarrollado por SpeakLeash, una comunidad polaca de código abierto centrada en modelos de lenguaje en polaco. El modelo original resuelve el problema de disponer de un LLM de gran tamaño con un rendimiento sólido en polaco sin renunciar a capacidades multilingües amplias; esta variante reduce el coste de inferencia manteniendo los pesos en formato FP8 con activaciones también en FP8 de forma dinámica.

La cuantización se ha realizado con compressed-tensors, el formato de compresión de vLLM, lo que permite servir el modelo directamente en ese motor con kernels de FP8 en GPUs Hopper (H100) y Ada Lovelace (L40S, RTX 4090). El repositorio ocupa 11,4 GB frente a los aproximadamente 22 GB que requeriría el modelo en BF16, lo que prácticamente duplica la capacidad de despliegue por GPU.

Con 11.168.796.672 parámetros, licencia Apache 2.0 y soporte declarado para más de 50 idiomas, esta variante está pensada para entornos de producción donde el throughput y el coste por token importan, especialmente en despliegues multilingües con peso del polaco y de las lenguas eslavas y europeas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama, según tag `llama`) |
| Parámetros totales | 11.168.796.672 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 (pesos FP8 + activaciones FP8 dinámicas) |
| Idiomas soportados | más de 50, incluyendo pl, en, es, de, fr, it, pt, ru, uk, cs, zh, ja, ko, ar, hi, tr, entre otros |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 11.168 millones de parámetros, etiquetado como `llama` en Hugging Face, lo que sugiere una arquitectura compatible con la familia Llama (atención multi-cabeza con RoPE, SwiGLU, RMSNorm). Esta variante no modifica la arquitectura: solo aplica cuantización FP8 a los pesos y activaciones del modelo Instruct original mediante compressed-tensors.

No se dispone de información detallada en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset ni las fases de alineación (RLHF, DPO) del modelo base. La model card de esta variante se limita a indicar que se trata de una versión cuantizada del Instruct y que el formato es FP8 con activaciones dinámicas. La innovación técnica relevante es, por tanto, la propia cuantización: al mantener las activaciones en FP8 con escalado dinámico, se reduce el ancho de banda de memoria y se aprovechan los Tensor Cores FP8 de las GPU modernas sin necesidad de recalibrar por capa.

## Capacidades

- Generación de texto en más de 50 idiomas, con especial énfasis en polaco y otras lenguas europeas.
- Razonamiento y respuesta a instrucciones en formato conversacional (modelo Instruct).
- Generación de código y tareas de programación, presumiblemente heredadas del modelo base.
- Soporte multilingüe amplio: eslavas (pl, cs, sk, ru, uk, sr, hr, bg), germánicas (de, nl, da, sv, no, is), románicas (es, fr, it, pt, ro, ca, gl), entre otras.
- Capacidad de seguir instrucciones multi-turno, aunque el contexto máximo no está documentado.
- No se ha confirmado en la información disponible soporte explícito de tool calling, function calling, agentes o modo thinking.

## Casos de uso

- Atención al cliente multilingüe: el modelo puede gestionar conversaciones en decenas de idiomas europeos con un único despliegue, lo que simplifica la infraestructura frente a mantener un modelo por idioma.
- Procesamiento de documentos en polaco y lenguas eslavas: resumen, extracción y clasificación de textos legales o administrativos donde los modelos anglocéntricos rinden peor.
- Generación de contenido localizado: redacción de textos de marketing o soporte en varios idiomas europeos con calidad razonable y coste reducido gracias al FP8.
- Despliegue en GPUs de gama alta con FP8 nativo: al usar compressed-tensors, se puede servir con vLLM en H100 o L40S aprovechando los kernels FP8, lo que reduce el coste por token frente al modelo en BF16.
- Asistente de código en entornos con requisitos de soberanía de datos: la licencia Apache 2.0 permite autoalojamiento sin restricciones comerciales.
- Investigación en cuantización: sirve como referencia para comparar la degradación de calidad de FP8 dinámico frente al modelo original en tareas multilingües.
- Prototipado rápido en una sola GPU: los 11,4 GB del repositorio caben en GPUs consumer de 16 GB o más (RTX 4080, 4090), facilitando pruebas locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en FP8: aproximadamente 11,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 13 y 16 GB para contextos moderados.
- GPUs con soporte FP8 nativo: H100, H200, L40S, L4 y RTX 4090 (Ada Lovelace). En estas GPU se aprovechan los kernels FP8 de vLLM.
- GPUs sin FP8 nativo (A100, RTX 3090): es posible ejecutar el modelo, pero se pierde la ventaja de rendimiento del FP8 y puede requerir de-cuantización o kernels emulados.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB), RTX 4080 (16 GB) y modelos con 16 GB o más, siempre con contexto limitado.
- Opciones de despliegue: vLLM es la opción natural por el formato compressed-tensors; también es posible convertir a otros formatos, aunque no está documentado en la model card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Bielik-11B-v3.2-Instruct-FP8-Dynamic | 11,17 B | no disponible | Apache 2.0 | safetensors FP8 | Variante cuantizada, enfoque multilingüe europeo |
| Bielik-11B-v3.2-Instruct | 11,17 B | no disponible | Apache 2.0 | safetensors BF16 | Modelo base sin cuantizar, mayor VRAM |
| Llama 3.1 8B Instruct | 8,03 B | 128 K | Llama 3.1 Community | safetensors, GGUF | Menos idiomas europeos, contexto documentado |
| Mistral 7B Instruct | 7,24 B | 32 K | Apache 2.0 | safetensors, GGUF | Menor tamaño, menor cobertura multilingüe |

La comparativa con Llama 3.1 8B y Mistral 7B es orientativa: no se dispone de benchmarks que permitan comparar rendimiento real entre ellos en la información proporcionada.

## Limitaciones y advertencias

- La cuantización FP8 puede introducir una degradación de calidad respecto al modelo en BF16, especialmente en tareas de razonamiento complejo o generación de código; no se han publicado evaluaciones que cuantifiquen esta pérdida.
- Riesgo de alucinación inherente a los LLM de esta escala; no hay datos específicos sobre la tasa en este modelo.
- La longitud de contexto no está documentada, lo que dificulta planificar despliegues con ventanas largas.
- El soporte de tool calling y agentes no está confirmado en la model card, por lo que no debería asumirse en producción sin validación previa.
- Aunque la licencia es Apache 2.0, conviene revisar la licencia y condiciones del modelo base por si hubiera restricciones adicionales no reflejadas en esta variante.
- El formato compressed-tensors está optimizado para vLLM; otros motores (llama.cpp, Ollama, TGI) pueden no soportarlo directamente y requerir conversión.
- El rendimiento en idiomas distintos del polaco e inglés puede ser desigual; la lista de idiomas declarada no garantiza calidad homogénea.

## Enlaces

- Hugging Face: https://huggingface.co/speakleash/Bielik-11B-v3.2-Instruct-FP8-Dynamic
- Modelo base: https://huggingface.co/speakleash/Bielik-11B-v3.2-Instruct
- Organización SpeakLeash: https://huggingface.co/speakleash
- Formato compressed-tensors: https://github.com/vllm-project/compressed-tensors
- vLLM: https://github.com/vllm-project/vllm
