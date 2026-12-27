# Renesas/DeepSeek-R1-Distill-Qwen-7B-GGUF

## Resumen
Repositorio de cuantización GGUF de DeepSeek-R1-Distill-Qwen-7B publicado por Renesas, orientado a ejecutar el modelo en la NPU NPX6 del SoC R-Car X5H mediante el SDK NPX_Toolkit (una variante de llama.cpp con backend NPU). El modelo base es un transformer de 7.615.616.512 parámetros obtenido por destilación de DeepSeek-R1 sobre la familia Qwen2.5, con capacidad de razonamiento explícito mediante etiquetas think.

El repositorio aporta un archivo cuantizado W8A8 (Q8_0 con escala por fila y `ffn_down` en FP16) construido por Renesas a partir del GGUF FP16 de bartowski, y enlaza ese FP16 en el commit exacto con el que se midieron los resultados. Es relevante para desarrolladores de sistemas embebidos y automoción que quieran inferencia local de un modelo de razonamiento de 7B en hardware Renesas con API compatible con OpenAI.

Se publican cifras de rendimiento reales del modelo en un instancia NPX6 (12 núcleos a 1066 MHz): 4,71 tok/s en decodificación con FP16 y 6,99 tok/s con W8A8, con divergencia KL frente a CPU F32 de 9,9e-05 y 0,021 respectivamente. El contexto usado en las pruebas es de 4096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (destilado de DeepSeek-R1 sobre Qwen2.5); familia Qwen2.5 |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens en los ejemplos y pruebas publicados (ventana nativa del base Qwen2.5 de 7B: no disponible en esta ficha) |
| Tipos de cuantizacion | FP16 (GGUF f16) y W8A8 (Q8_0 con escala por fila, `ffn_down` en FP16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp / NPX_Toolkit) |

## Arquitectura y entrenamiento
El modelo base es DeepSeek-R1-Distill-Qwen-7B, un transformer denso de aproximadamente 7,6 mil millones de parámetros que DeepSeek obtuvo por destilación de su modelo R1 sobre la arquitectura Qwen2.5. No es un modelo MoE: todos los parámetros participan en cada inferencia. El base destila el comportamiento de razonamiento de R1, por lo que genera cadenas de pensamiento que la model card upstream delimita con etiquetas think antes de la respuesta final.

Renesas no reentrena ni modifica los pesos: toma el GGUF FP16 publicado por bartowski (verificado como el mismo archivo con el que se midieron las cifras) y genera con `llama-quantize --q8-0-row-scale --tensor-type ffn_down=f16` un archivo W8A8 con pesos de 8 bits y una escala por fila, manteniendo `ffn_down` en FP16 para limitar la degradación. No se documentan en esta ficha datos sobre número de tokens de entrenamiento, composición del dataset ni etapas de RLHF/DPO del modelo base.

## Capacidades
- Generación de texto conversacional y de razonamiento paso a paso (modo de pensamiento con etiquetas think).
- Resolución de problemas matemáticos, lógicos y de código, heredados de la destilación de R1.
- Generación y comprensión de código en varios lenguajes de programación según el modelo base.
- Integración como servidor con API compatible con OpenAI mediante `llama-server` de NPX_Toolkit.
- Ejecución en dispositivo (edge) sobre NPU NPX6 del SoC R-Car X5H, con backend de llama.cpp.
- Soporte de `llama-cli` y `llama-bench` para pruebas interactivas y de rendimiento.
- Capacidades multilingües: no disponible (los idiomas declarados en el Hub no están informados en la ficha).

## Casos de uso
- Asistente de a bordo en automoción: el modelo corre en la NPU del R-Car X5H sin depender de la nube, útil en vehículos donde la conectividad no es fiable y las respuestas de razonamiento deben generarse localmente con una ventana de 4096 tokens.
- Servicios de diagnóstico técnico en campo: con el SDK NPX_Toolkit y `llama-server`, se puede exponer una API compatible con OpenAI en un dispositivo embebido para consultas de manuales, códigos de error y procedimientos, con el coste de un W8A8 equivalente a 8 bits por peso.
- Prototipado de agentes en hardware embebido: la etiqueta think permite obtener justificaciones antes de ejecutar acciones, adecuado para pipelines de decisión en los que se requiere trazabilidad del razonamiento.
- Evaluación de modelos cuantizados en NPU: las cifras de divergencia KL (9,9e-05 en FP16, 0,021 en W8A8) y de coincidencia del token top (99,5 % y 94,5 %) permiten calibrar la pérdida de fidelidad frente a CPU F32 en aplicaciones críticas.
- Generación de código en dispositivos perimetrales: el modelo base es competente en tareas de código; sobre R-Car X5H con W8A8 (6,99 tok/s) resulta viable para autocompletado o generación de scripts cortos en gateways y equipos industriales.
- Análisis de documentos cortos en movilidad: con prefill de 276 tok/s en W8A8, es posible procesar prompts de varios cientos de tokens y responder en segundos, apto para resumen de informes breves o extracción estructurada en un dispositivo con restricciones de conectividad.
- Investigación reproducible: los archivos están identificados por SHA-256 y por commit exacto de bartowski, lo que facilita la reproducción de resultados en entornos de laboratorio con R-Car X5H.

## Benchmarks y rendimiento
Resultados publicados por Renesas sobre una instancia NPX6 (12 núcleos, 1066 MHz, batch 1) con NPX_Toolkit 1.0-rc5:

| SDK | Precision | Decode (tok/s) | Prefill, prompt de 512 tokens (tok/s) | Divergencia KL frente a CPU F32 | Mismo token top |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 4,71 | 265 | 9,9e-05 | 99,5 % |
| NPX_Toolkit 1.0-rc5 | W8A8 | 6,99 | 276 | 0,021 | 94,5 % |
| NPX_Toolkit 1.0-rc5 | FP16 (con 2048 tokens en caché) | 4,07 | 222 | no disponible | no disponible |
| NPX_Toolkit 1.0-rc5 | W8A8 (con 2048 tokens en caché) | 5,67 | 231 | no disponible | no disponible |

Las cifras de decode corresponden a `llama-bench` tg64 y las de prefill a pp512. La divergencia KL se midió con `llama-perplexity --kl-divergence` frente a CPU F32 (6 x 256 tokens). No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- Memoria: el repositorio ocupa 9,9 GB y las instrucciones usan `NPX_MEMORY_MB=18432` (18 GB) para cargar el modelo FP16 o W8A8 en la NPU.
- Hardware objetivo principal: Renesas R-Car X5H con una instancia NPX6 de 12 núcleos a 1066 MHz; la driver de NPU debe cargarse antes de ejecutar (probado con xOS v4.32).
- GPU de consumo: no disponible en la documentación de este repositorio; no se indican GPUs compatibles.
- Opciones de despliegue: NPX_Toolkit 1.0-rc5 (binomio `start-llama-cli.sh`, `start-llama-server` con API compatible con OpenAI, `start-llama-bench.sh`); los archivos GGUF son también consumibles por llama.cpp estándar.
- Latencia y throughput: los descritos en la tabla de benchmarks (decode 4,71 tok/s en FP16 y 6,99 tok/s en W8A8; prefill 265 y 276 tok/s respectivamente, con caída a 4,07 y 5,67 tok/s en decode cuando la caché ya contiene 2048 tokens).
- Requisitos de disco: ~9,9 GB para descargar el repositorio completo; los archivos individuales requieren descarga separada con `hf download`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Renesas/DeepSeek-R1-Distill-Qwen-7B-GGUF | 7,62 B | 4096 tokens (mencionados en ejemplos) | 4,71 tok/s FP16 / 6,99 tok/s W8A8 en NPX6 X5H | MIT | Hub, descarga abierta |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (upstream) | 7,62 B | no disponible en esta ficha | no disponible | MIT | Hub |
| bartowski/DeepSeek-R1-Distill-Qwen-7B-GGUF (FP16) | 7,62 B | no disponible en esta ficha | no disponible | MIT (heredada) | Hub, commit 3610041 referenciado |

No se dispone en la información proporcionada de comparativas con otros modelos de tamaño similar ejecutados sobre la misma NPU.

## Limitaciones y advertencias
- El modelo base es destilado de R1 y puede generar cadenas de razonamiento largas antes de la respuesta, lo que reduce el throughput efectivo percibido; las cifras de tok/s solo miden generación de tokens.
- Riesgo de alucinación inherente a un modelo de 7,6 B: no debe usarse como fuente de verdad en dominios sensibles sin validación adicional.
- La cuantización W8A8 introduce una divergencia KL frente a FP32 de 0,021 y reduce el porcentaje de coincidencia del token top al 94,5 %; en aplicaciones donde la fidelidad exacta es crítica conviene usar FP16.
- El repositorio está pensado para R-Car X5H y NPX_Toolkit; otras plataformas no están oficialmente soportadas en la documentación.
- La ventana de contexto en los ejemplos de lanzamiento es de 4096 tokens; el contexto nativo del modelo base no está declarado en esta ficha, por lo que debe verificarse antes de diseñar aplicaciones de contexto largo.
- La licencia MIT aplica al modelo base; el repositorio incluye `LICENSE` y `LICENSE-Qwen2.5`, por lo que los términos de Qwen2.5 pueden ser también aplicables a partes del modelo. Revisar ambos textos antes del uso comercial.
- No se declaran sesgos específicos ni idiomas soportados; conviene validar el comportamiento en español antes de desplegar en producción.
- El SDK NPX_Toolkit se distribuye a través del portal seguro de Renesas, no por descarga pública directa; su acceso requiere cuenta myRenesas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Renesas/DeepSeek-R1-Distill-Qwen-7B-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- GGUF FP16 de bartowski (commit 3610041): https://huggingface.co/bartowski/DeepSeek-R1-Distill-Qwen-7B-GGUF/blob/361004151d4f4f6b446dc5e6d46fbf4422a80d5f/DeepSeek-R1-Distill-Qwen-7B-f16.gguf
- NPX_Toolkit (Space): https://huggingface.co/spaces/Renesas/NPX_Toolkit
- Guía de inicio de NPX_Toolkit: https://renesas-npx-toolkit.static.hf.space/getting-started.html
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro de descarga del SDK (Gen5 R-Car X5x SW AI): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Texto de la licencia MIT: https://opensource.org/license/mit
