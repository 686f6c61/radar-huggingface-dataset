# UniversalMetricMismatch/KLM-1.6-Chat-V-CORE-L1

## Resumen

KLM-1.6-Chat-V-CORE-L1 es una cuantización dinámica del modelo conversacional MinimaLabs/KLM-1.6-Chat, publicada por el desarrollador independiente UniversalMetricMismatch (Efim Sergeevich Markov). El modelo base es una arquitectura híbrida de 99 millones de parámetros que combina Gated DeltaNet-2, atención y memoria de n-gramas; esta versión comprimida conserva 52.872.186 parámetros en safetensors y reduce el artefacto de 377,71 MB (FP32) a 55,98 MB, una compresión de 6,81x.

La propuesta diferencial es la verificación formal: el autor afirma que la asignación de bits por capa está certificada con Lean 4 sin `sorry` (es decir, sin pasos de prueba admitidos sin demostrar), bajo una métrica L1 de deriva máxima de bloque de 0,0525. La mezcla de precisión es heterogénea: de 484 tensores, 287 se cuantizan a INT4 con un componente llamado Optimus, 2 a 1.58 bits y 193 permanecen en FP16.

Es relevante ahora porque apunta a un nicho concreto: modelos conversacionales pequeños para edge AI con garantías formales de error de cuantización. No obstante, el rendimiento medido es muy bajo (1,37 a 1,48 tokens por segundo en CPU) y el modelo solo declara inglés, por lo que su interés es más experimental y de investigación que de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet-2 + atención + memoria de n-gramas (modelo base); envoltorio de cuantización V-CORE L1 |
| Parámetros totales | 52.872.186 (dato real de safetensors); el modelo base declara 99M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Mezcla por capa: INT4 + Optimus (287 tensores), 1.58-bit (2 tensores), FP16 (193 tensores); etiqueta 8-bit en metadatos |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors + bundle propietario `.vcore` |

## Arquitectura y entrenamiento

El modelo base MinimaLabs/KLM-1.6-Chat emplea una arquitectura híbrida que combina capas Gated DeltaNet-2 (una variante de atención lineal con estado recurrente), mecanismos de atención clásicos y una memoria de n-gramas, según la model card. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación de esta versión es el pipeline de cuantización V-CORE L1: una asignación dinámica de precisión por tensor guiada por una métrica L1 de deriva, con la cota de error formalizada en Lean 4 (repositorio l1-projection-complexity-lean4, sin `sorry`). El resultado se empaqueta en un bundle `.vcore` que se carga mediante una capa de inferencia propia (`VCoreLinear`) sobre el modelo base en FP32. La model card menciona además un modo de razonamiento activable mediante el parámetro `enable_thinking` en la plantilla de chat, con etiquetas think.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat multi-turno.
- Razonamiento aritmético y algebraico paso a paso (la model card muestra la resolución de `3x + 7 = 22`).
- Formateo de salida estructurada tipo JSON, verificado en la model card.
- Modo de razonamiento explícito activable mediante `enable_thinking` (etiquetas think).
- Uso de herramientas y razonamiento multi-paso: la model card incluye una sección de verificación de tool-use, aunque sin detalles de la interfaz.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Visión y audio: no disponibles.

## Casos de uso

- Evaluación de técnicas de cuantización formal: investigadores pueden reproducir el pipeline V-CORE L1 y comparar la deriva certificada frente a cuantizaciones estándar (GPTQ, AWQ) en un modelo pequeño.
- Despliegue en dispositivos edge con restricciones extremas de almacenamiento: los 56 MB del bundle permiten incluirlo en firmware o aplicaciones móviles donde un modelo de 378 MB no cabría.
- Asistentes conversacionales offline de bajo consumo: útil para prototipos de chat en inglés en hardware sin GPU, aceptando el coste de ~1,4 tok/s.
- Verificación de pipelines de razonamiento matemático: el modo paso a paso permite generar cadenas de resolución de ecuaciones simples para tests automáticos de corrección.
- Generación de JSON estructurado en entornos embebidos: la model card verifica formateo JSON, adecuado para rellenar plantillas de configuración o respuestas de API en dispositivos con poca memoria.
- Docencia y demostración de verificación formal: sirve como ejemplo didáctico de cómo certificar cotas de error de cuantización con Lean 4 en un modelo real.
- Pruebas de regresión de motores de inferencia personalizados: el formato `.vcore` y la clase `VCoreLinear` permiten validar la integración de capas cuantizadas en transformers con `trust_remote_code`.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estándar (MMLU, HumanEval, GSM8K). Solo incluye métricas de velocidad en CPU y de compresión:

| Métrica | Valor |
|---|---|
| Compresión total (FP32 a V-CORE) | 6,81x (377,71 MB a 55,98 MB) |
| Deriva máxima de bloque certificada (Lean 4) | 0,0525 |
| Throughput en aritmética (`147 * 23`) | 1,48 tok/s |
| Throughput en álgebra (`3x + 7 = 22`) | 1,37 tok/s |
| Throughput en formateo JSON | 1,43 tok/s |

No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el modelo base de 99M; el bundle cuantizado ocupa 56 MB en disco, aunque la carga requiere instanciar primero el modelo base en FP32 (unos 378 MB en memoria).
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier RTX, GTX o iGPU moderna; también en CPU.
- Opciones de despliegue: transformers con `trust_remote_code` y la librería `vcore-l1-certified` (instalable desde GitHub); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~1,4 tok/s en CPU según la model card; no se publican cifras en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| KLM-1.6-Chat-V-CORE-L1 | 52,9M (cuantizado) | no disponible | Apache 2.0 | Hugging Face, gated | Cuantización verificada formalmente, solo inglés |
| MinimaLabs/KLM-1.6-Chat (base) | 99M | no disponible | no disponible | Hugging Face | Modelo original en FP32, 378 MB |
| SmolLM2-135M-Instruct | 135M | 8.192 tokens | Apache 2.0 | Hugging Face | Alternativa pequeña con soporte amplio en llama.cpp y Ollama |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 tokens | Apache 2.0 | Hugging Face | Mayor calidad y contexto, pero 5-10x más pesado |

La comparativa con SmolLM2 y Qwen2.5 se basa en conocimiento general de esos modelos; la información proporcionada no incluye comparaciones oficiales.

## Limitaciones y advertencias

- Rendimiento muy bajo: ~1,4 tok/s en CPU limita cualquier uso interactivo en tiempo real.
- Solo inglés: no se declara soporte de castellano ni de otros idiomas.
- Longitud de contexto no documentada: riesgo alto para conversaciones largas o documentos extensos.
- Riesgo de alucinación propio de un modelo de 99M parámetros, agravado por la cuantización agresiva a INT4 y 1.58 bits en parte de las capas.
- La verificación Lean 4 certifica una cota de deriva de cuantización, no la calidad factual ni la seguridad del modelo.
- Dependencia de código personalizado (`trust_remote_code` y la librería `vcore-l1-certified`): superficie de ataque y mantenimiento a cargo de un único autor.
- El repositorio está marcado como gated y tiene 0 likes y 519 descargas, lo que sugiere poca validación por parte de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base MinimaLabs/KLM-1.6-Chat, cuya licencia no se detalla en la información disponible.
- La etiqueta de metadatos indica "8-bit" mientras la model card describe una mezcla INT4/1.58-bit/FP16: posible inconsistencia que conviene verificar antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/UniversalMetricMismatch/KLM-1.6-Chat-V-CORE-L1
- Modelo base: https://huggingface.co/MinimaLabs/KLM-1.6-Chat
- Motor de cuantización e inferencia: https://github.com/fomamarkov-creator/vcore-l1-certified
- Formalización Lean 4: https://github.com/fomamarkov-creator/l1-projection-complexity-lean4
