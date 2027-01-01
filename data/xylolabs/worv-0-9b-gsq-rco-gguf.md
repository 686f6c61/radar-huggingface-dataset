# Xylolabs/WoRV-0-9B-GSQ-RCO-GGUF

## Resumen

WoRV-0-9B-GSQ-RCO-GGUF es una cuantización en formato GGUF del modelo WoRV-0-9B, un vision-language model de 9B parámetros orientado al control robótico nativo desarrollado por Xylolabs a partir del checkpoint original de worv-ai. El modelo base emplea la arquitectura Qwen3.5-9B (`Qwen3_5ForConditionalGeneration`) y está entrenado para conducir un robot a través de su propio texto en una única conversación multi-turno por episodio, sin cabeza de acción separada.

La relevancia de esta versión GGUF radica en que permite ejecutar el modelo con llama.cpp en entornos con memoria limitada: los cuatro ficheros cuantizados (de 2,5 GB a 4,4 GB) cubren distintos compromisos de precisión y tamaño, incluyendo un proyector F16 independiente para la entrada de imagen. La cuantización GSQ-RCO se evaluó frente a una referencia BF16 en WikiText-2, chat y texto retenido, reportando valores de KL y acuerdo top-1.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5-9B (`Qwen3_5ForConditionalGeneration`), vision-language model |
| Parámetros totales | 8.953.803.264 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 278.192 tokens (con `VLLM_ALLOW_LONG_MAX_MODEL_LEN=1`; base: 262.144 posiciones) |
| Tipos de cuantización | GSQ-RCO en 2,5 GB, 3,0 GB, 3,7 GB y 4,4 GB; proyector de imagen en F16 |
| Idiomas soportados | no disponible (la model card menciona comprobaciones en inglés y coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un Qwen3.5-9B con todos los parámetros ajustados desde WoRV-0-9B-Base, sin cabeza de acción independiente. El control se realiza mediante *Adaptive Keypose*: el modelo emite texto con unas pocas keyposes de la punta del gripper, cómo alcanzarlas, qué hace el gripper al llegar y cuándo solicitar feedback de nuevo; un ejecutor externo convierte esas keyposes en comandos articulares y vuelve a invocar al modelo. Cada episodio se mantiene como una conversación única que se abre con la tarea y la calibración de la cámara fija, y en cada turno se añaden fotogramas, la pose y apertura del gripper y el feedback del último comando.

El entrenamiento utilizó 26.000 demostraciones expertas simuladas de LIBERO, RoboMME y Mind2Act World, con ejemplos de razonamiento encarnado intercalados (8% de los tokens). En total, 4,23B de tokens en 5.698 actualizaciones, 401 horas-GPU en H200, con la pérdida calculada solo sobre tokens de respuesta. El checkpoint original incluye `model-mtp.safetensors`, la capa de predicción multi-token de Qwen3.5-9B sin modificar, para decodificación especulativa con vLLM.

## Capacidades

- Control robótico mediante texto en conversaciones multi-turno, con memoria explícita de lo observado y del plan.
- Entrada de imagen (vision-language) con proyector F16 incluido; se recomienda enviar cada fotograma al tamaño de entrenamiento (224 × 224 en RoboMME).
- Generación de comandos en formato Adaptive Keypose interpretables por un ejecutor externo.
- Razonamiento encarnado: el modelo escribe lo que ve, lo que debe recordar y cómo cambia el plan antes de emitir un comando.
- Soporte de decodificación especulativa mediante la capa MTP en vLLM.
- Capacidades multilingües: la model card reporta respuestas correctas en comprobaciones en inglés y coreano, sin listado completo de idiomas.
- Compatible con endpoints y con el ecosistema llama.cpp (`--jinja`, `--reasoning off`).

## Casos de uso

- Evaluación de política robótica en simulación: ejecutar el checkpoint en RoboMME o LIBERO mediante el servidor de vLLM del repositorio y el ejecutor Adaptive Keypose, reutilizando la caché de prefijo de la conversación por episodio.
- Despliegue en hardware con VRAM limitada: usar las cuantizaciones de 2,5 GB o 3,0 GB con llama.cpp y el proyector F16 para prototipar control robótico en GPU consumer.
- Investigación en razonamiento encarnado: analizar las trazas textuales de "qué veo, qué recuerdo, cómo cambia el plan" que el modelo genera en cada turno.
- Integración en pipelines de evaluación automatizada: el formato de conversación único por episodio y el servidor vLLM permiten ejecutar baterías de episodios con renderizado en CPU (`vla-eval`).
- Prototipado de brazos robóticos con gripper de dos dedos: el modelo emite keyposes de la punta del gripper y un ejecutor las traduce a objetivos articulares.
- Comparación de cuantizaciones en producción: los cuatro ficheros GSQ-RCO permiten medir el compromiso entre tamaño (2,5–4,4 GB) y fidelidad (KL medio de 0,487 a 0,039) frente a BF16.

## Benchmarks y rendimiento

Resultados del checkpoint original WoRV-0-9B en simulación:

| Benchmark | Split | Resultado |
|---|---|---|
| RoboMME (16 tareas de memoria) | test, 800 episodios | 93,1% de éxito |
| Mind2Act World, Clean | validación, 900 ensayos | 33,8 global (Mind 56,7; Act 43,0; Mind2Act 17,7) |
| LIBERO | 2.000 ensayos | 89,8% de éxito |
| LIBERO-PRO | 8.000 ensayos perturbados | 71,5% de éxito |

Fidelidad de las cuantizaciones GGUF frente a BF16 (medida en H200 con llama.cpp, `-ngl 99`; KL medio, menor es mejor):

| Cuantización | Tamaño (GB) | Con proyector (GB) | KL medio | Respuestas |
|---|---:|---:|---:|---:|
| GSQ-RCO-2.5GB | 2,500 | 3,418 | 0,486889 | 5/7 |
| GSQ-RCO-3.0GB | 3,016 | 3,934 | 0,225929 | 6/7 |
| GSQ-RCO-3.7GB | 3,666 | 4,584 | 0,122604 | 6/7 |
| GSQ-RCO-4.4GB | 4,405 | 5,323 | 0,039171 | 5/7 |
| Q4_K_M (referencia) | no disponible | no disponible | 0,011427 | 5/7 |

Los cuatro ficheros responden correctamente a las comprobaciones de imagen en inglés, coreano y cuadrado azul. En un turno LIBERO grabado con dos cámaras y calibración, BF16 y las cuatro cuantizaciones terminan con una línea de acción bien formada, aunque cada línea cuantizada difiere de BF16.

## Requisitos de hardware

- VRAM estimada: entre 3,4 GB (2,5 GB + proyector F16) y 5,3 GB (4,4 GB + proyector) solo para pesos; añadir espacio para la caché KV, que con contextos largos (hasta 278.192 tokens) puede dominar el consumo.
- GPU recomendadas: H200 para evaluación de referencia; cualquier GPU con al menos 8 GB de VRAM para las cuantizaciones pequeñas con contextos moderados.
- Cabe en GPU consumer: las cuantizaciones de 2,5 GB y 3,0 GB son aptas para GPUs de 8–12 GB según longitud de contexto.
- Opciones de despliegue: llama.cpp (versión v1.3.0, commit `f1abd29bce86`, y build de conversión `5f5071831712`) con `llama-server -m <gguf> --mmproj mmproj-WoRV-0-9B-F16.gguf --jinja --reasoning off`; vLLM para el checkpoint original con decodificación especulativa MTP.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs WoRV-0-9B-GSQ-RCO-GGUF | 8,95B | 278.192 | KL 0,039–0,487 según tamaño | Apache-2.0 | GGUF |
| worv-ai/WoRV-0-9B (BF16) | 9B | 278.192 | RoboMME 93,1%; LIBERO 89,8% | Apache-2.0 | safetensors |
| Q4_K_M del mismo modelo | no disponible | no disponible | KL medio 0,011427 | Apache-2.0 | GGUF |
| Alternativas de otros VLA | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las líneas de acción generadas por las cuantizaciones difieren de BF16 en el turno LIBERO comprobado; la verificación cubre una única decisión sin ejecutar las acciones.
- Las cuantizaciones por debajo de 4,5 bpw están pensadas para entornos con memoria limitada y pierden fidelidad (KL de hasta 0,487 en el fichero de 2,5 GB).
- El contexto de 278.192 tokens excede las 262.144 posiciones del modelo base y requiere `VLLM_ALLOW_LONG_MAX_MODEL_LEN=1` en vLLM.
- Los resultados de éxito (RoboMME, LIBERO, Mind2Act World) son de simulación; no hay evidencia publicada de transferencia a robots reales.
- Debe enviarse cada fotograma al tamaño de entrenamiento (224 × 224 en RoboMME); tamaños distintos pueden degradar el rendimiento.
- La lista completa de idiomas soportados no está disponible; solo se documentan comprobaciones en inglés y coreano.
- Licencia Apache-2.0: uso comercial permitido con atribución; el fichero NOTICE identifica la revisión upstream y los cambios de cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/WoRV-0-9B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/worv-ai/WoRV-0-9B
- Base de entrenamiento: https://huggingface.co/worv-ai/WoRV-0-9B-Base
- Paper: https://arxiv.org/abs/2612.47164
- Proyecto: https://worv-ai.github.io/worv-0/
- Código: https://github.com/worv-ai/WoRV-0
- Guía de ejecución: https://modelzoo.xylolabs.com/m/worv-0-9b-gsq-rco-gguf/
