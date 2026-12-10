# royc6/within-gemma-4-e4b

## Resumen

`royc6/within-gemma-4-e4b` es una conversión y cuantización del modelo `google/gemma-4-E4B-it` realizada por el desarrollador independiente royc6 para ejecutarse íntegramente en el Apple Neural Engine de un iPhone. No se trata de un checkpoint de propósito general: los pesos están empaquetados en el formato propietario que consume el motor Swift `within_core` y requieren esa librería para funcionar. El objetivo es claro: sacar la inferencia del modelo del GPU del dispositivo y colocarla en el Neural Engine, con el ahorro de energía y la liberación de recursos gráficos que eso implica.

El repositorio distribuye cinco paquetes (etiquetados como revisiones) que cubren distintos compromisos entre capacidad de contexto, velocidad y huella de memoria. Los paquetes "Full" y "Balanced" usan paletas de 6 bits con tablas FP16 y ocupan 10,5 GB de descarga, mientras que los paquetes "Lite" parten del checkpoint QAT de Google con paletas de 2 bits y reducen la descarga a 3,18 GB. La capacidad de KV cache oscila entre 4.096 y 32.000 tokens según la variante.

La relevancia de esta ficha es doble: por un lado documenta un caso real de despliegue on-device de un modelo Gemma 4 en hardware Apple, con métricas de rendimiento medidas y verificadas; por otro, sirve de advertencia sobre la fragmentación de formatos en el ecosistema on-device, donde un modelo publicado en Hugging Face puede no ser utilizable fuera de su motor específico. La licencia declarada es Apache 2.0, heredada de Gemma 4, con las políticas de uso prohibido de Google aplicables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E4B-it), adaptado a Neural Engine por chunks |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base E4B es una variante eficiente; no se confirma MoE en la informacion) |
| Longitud de contexto | 4.096 tokens (Balanced, Lite 4K); 16.384 tokens (Full); 32.000 tokens (Lite 32K) |
| Tipos de cuantizacion | Paletas de 6 bits con tablas FP16 (Full, Balanced); paletas QAT con tablas de 2 bits (Lite) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con politica de uso prohibido de Google aplicable) |
| Formato de pesos | Paquetes propietarios para el motor `within_core` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E4B-it`, un transformer decoder-only de la familia Gemma 4 en su variante eficiente E4B. La conversión de royc6 no reentrena el modelo: parte de los pesos originales (o del checkpoint QAT de Google en el caso de los paquetes Lite) y los reorganiza en "chunks" de decoder que se compilan para el Neural Engine en la primera carga. La cuantizacion se realiza mediante paletas (lookup tables) de 6 bits con tablas de precisión FP16 para Full y Balanced, y paletas derivadas del checkpoint QAT con tablas de 2 bits para Lite.

La innovación técnica principal es la colocación íntegra del decoder en el Neural Engine en lugar del GPU. El autor reporta una verificación de placement en la que 96 de 96 llamadas al Neural Engine coinciden con predicciones del Neural Engine y 0 de 96 se solapan con trabajo de GPU del proceso. En el plano numérico, 71 de 71 salidas de chunk quedan dentro de PSNR 35 dB y coseno 0,999 respecto a una recomputación FP32 del mismo grafo cuantizado (peor caso 45,6 dB). No se documentan en la información disponible detalles sobre el dataset de entrenamiento original, número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Gemma 4 E4B-it.
- Razonamiento y respuesta a instrucciones en modo chat (la API expone un flag `thinking` para activar o desactivar el modo de razonamiento).
- Generación de código y matemáticas, sujeto a las capacidades del modelo base.
- Soporte multilingüe: no confirmado en la información disponible; depende de Gemma 4 E4B-it.
- Tool calling y function calling: no documentado en la model card de esta conversión.
- Capacidades de agente y razonamiento multi-paso: no documentadas específicamente.
- Inferencia on-device con KV cache configurable (4.096, 16.384 o 32.000 tokens según paquete).
- Control de sampling mediante `temperature`, `topK` y `maxOutputTokens` en la API del motor.

## Casos de uso

- Asistente conversacional offline en iOS: el paquete Balanced (4.096 tokens de KV, 22,4 tok/s de decode) permite mantener conversaciones multi-turno sin conexión, con una latencia de primer token de 0,6 s en iPhone 18 Pro.
- Procesamiento de documentos largos en el dispositivo: el paquete Full con 16.384 tokens de KV cache encaja en escenarios de resumen o extracción sobre textos extensos sin enviar datos a la nube.
- Transcripción y reescritura de notas de voz: la integración con el motor Swift permite encadenar ASR local con el modelo para pulir texto, manteniendo todo el pipeline en el Neural Engine.
- Autocompletado y redacción en apps de productividad: el paquete Lite 4K, con 29,2 tok/s de decode y solo 3,25 GB de memoria pico, es adecuado para sugerencias en tiempo real dentro de editores de texto en el móvil.
- Chat privado para datos sensibles: al ejecutarse íntegramente on-device, el modelo evita el envío de información personal a servidores externos, lo que encaja en sectores regulados (salud, legal, finanzas) que exigen residencia local de datos.
- Prototipado de funciones de IA en apps iOS 27: desarrolladores que quieran experimentar con Gemma 4 en el Neural Engine pueden usar `within_core` como motor y estos paquetes como pesos de referencia, sin necesidad de montar infraestructura de servidor.
- Demos de inferencia energéticamente eficiente: el uso del Neural Engine en lugar del GPU reduce el consumo y la thermally throttling en sesiones prolongadas, útil para apps de uso continuado como diarios o asistentes personales.

## Benchmarks y rendimiento

Métricas medidas en iPhone 18 Pro con iOS 27.2, bajo condiciones de la model card de Google (prompt de 1.024 tokens, 256 tokens generados, medianas de cinco ejecuciones):

| Paquete | Revision | Pesos | KV | Descarga | Prefill (tok/s) | Decode (tok/s) | Primer token | Memoria pico |
|---|---|---|---|---|---|---|---|---|
| Full | `lut6-c16384-p64-20261008-01` | 6-bit paletas, tablas FP16 | 16.384 | 10,5 GB | 1.135 | 16,9 | 0,9 s | 5,71 GB |
| Balanced | `lut6-c4096-p64-20261009-01` | idem | 4.096 | 10,5 GB | 1.705 | 22,4 | 0,6 s | 5,02 GB |
| Lite 32K | `qat-lut-srq-p128-c32000-20261002-01` | QAT, paletas 2-bit | 32.000 | 3,18 GB | 871 | 13,5 | 1,2 s | 4,91 GB |
| Lite 4K | `qat-lut-srq-p128-c4096-20261002-01` | idem | 4.096 | 3,18 GB | 1.760 | 29,2 | 0,6 s | 3,25 GB |
| Referencia: Google LiteRT-LM GPU, iPhone 17 Pro | — | Google | 2.048 | 3,66 GB | 1.189 | 25,1 | 0,9 s | 3,38 GB |

Calidad medida como NLL negativa por token respecto al original FP32 sobre 200 prompts congelados: +0,0213 nats/token para los pesos Full (límite 0,05); +0,2075 para los paquetes Lite, en línea con la implementación de referencia de Google (+0,215). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- iPhone con chip A19 Pro o posterior y 12 GB de memoria, ejecutando iOS 27.
- Entitlement de límite de memoria ampliado en la app anfitriona.
- Almacenamiento: 10,5 GB para Full o Balanced; 3,2 GB para un paquete Lite.
- Primera carga: compilación de chunks para el Neural Engine de 4,5 a 8 minutos según tier; cargas posteriores desde la caché del sistema.
- No cabe en GPU de consumo convencional (RTX 4090, etc.) porque el formato es propietario y depende del Neural Engine; no es desplegable en vLLM, llama.cpp, Ollama ni TGI.
- Memoria pico en dispositivo: 3,25 GB (Lite 4K) a 5,71 GB (Full).
- Throughput: 13,5 a 29,2 tok/s de decode y 871 a 1.760 tok/s de prefill según paquete (iPhone 18 Pro).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| royc6/within-gemma-4-e4b (este) | no disponible | 4.096–32.000 | 16,9–29,2 tok/s decode en A19 Pro | Apache 2.0 | Solo iOS 27 con `within_core` |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | no disponible en esta informacion | Apache 2.0 | Hugging Face, múltiples runtimes |
| Google LiteRT-LM GPU (referencia) | no disponible | 2.048 | 25,1 tok/s decode en iPhone 17 Pro | no disponible | Runtime LiteRT-LM |
| Gemma 3n E4B (generación anterior) | no disponible | no disponible | no disponible | Gemma license | Hugging Face, LiteRT, etc. |

La comparativa directa con otros modelos on-device de tamaño similar no está disponible en la información proporcionada; las alternativas más cercanas son el propio Gemma 4 E4B-it sin cuantizar y la implementación de referencia de Google en LiteRT-LM.

## Limitaciones y advertencias

- No es un checkpoint de propósito general: requiere el motor Swift `within_core` y no funciona en vLLM, llama.cpp, Ollama, TGI ni transformers.
- Solo se ejecuta en iPhone con A19 Pro o posterior, 12 GB de RAM e iOS 27; no hay soporte para iPad, Mac o Android documentado.
- La primera carga implica una compilación de 4,5 a 8 minutos; la experiencia de arranque en frío es lenta.
- La cuantización introduce degradación medible: +0,0213 nats/token en Full y +0,2075 en Lite respecto al FP32, lo que puede afectar a tareas sensibles a la precisión.
- Idiomas soportados no confirmados; la cobertura multilingüe depende del modelo base y no está verificada en esta conversión.
- Riesgo de alucinación inherente a un modelo de lenguaje de este tamaño; no se han publicado evaluaciones específicas de factualidad.
- Sesgos conocidos del modelo base no documentados en esta información; se aplican los de Gemma 4.
- Licencia Apache 2.0, pero con la política de uso prohibido y la declaración de uso previsto de Google aplicables; revisar antes de uso comercial.
- El repositorio tiene 13 descargas y 0 likes en el momento de la consulta: es un proyecto de autor individual, sin garantías de mantenimiento a largo plazo.
- El tamaño del repo (26,4 GB) incluye todas las revisiones; descargar solo la revisión necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/royc6/within-gemma-4-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Motor Swift within_core: https://github.com/royc6/within_core
- Informe técnico: https://github.com/royc6/within_core/blob/main/REPORT.md
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Política de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Declaración de uso previsto de Gemma: https://ai.google.dev/gemma/intended_use_statement
