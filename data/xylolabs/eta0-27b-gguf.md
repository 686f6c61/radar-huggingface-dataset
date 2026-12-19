# Xylolabs/ETA0-27B-GGUF

## Resumen

ETA0-27B-GGUF es la versión cuantizada en formato GGUF del modelo ETA0-27B, un modelo multimodal de tipo image-text-to-text desarrollado por el equipo OpenETA del Shanghai Innovation Institute y publicado en Hugging Face por Xylolabs. El modelo base es un derivado fine-tuned de Qwen3.8-27B, con 26.895.998.464 parámetros (aproximadamente 27B), diseñado específicamente como agente encarnado (embodied agent): lee múltiples vistas de cámara y el estado de un robot, razona sobre el siguiente paso y emite llamadas a herramientas estructuradas que un entorno de ejecución (OpenETA) ejecuta y devuelve como observaciones para que el modelo verifique el resultado y ajuste su siguiente acción.

La relevancia de esta versión GGUF radica en que permite ejecutar el modelo con llama.cpp en hardware con memoria limitada, ofreciendo cuantizaciones desde Q8_0 (28,60 GB) hasta IQ1_S (6,23 GB), con métricas de degradación medidas frente al checkpoint BF16. El modelo soporta un contexto máximo de 262.144 tokens y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en pipelines de robótica y automatización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3_5ForConditionalGeneration), derivado de Qwen3.8-27B |
| Parámetros totales | 26.895.998.464 (~27B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (máximo configurado; el contexto usable depende del runtime y la memoria) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_XS, IQ2_XXS, IQ1_S; mmproj en BF16 y Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); el checkpoint base usa Safetensors en 18 shards numerados más model-mtp.safetensors |

## Arquitectura y entrenamiento

El modelo base ETA0-27B se configura como `Qwen3_5ForConditionalGeneration` en Transformers 5.12.1, es decir, un transformer multimodal que procesa entradas de imagen y texto. Es un derivado fine-tuned de Qwen3.8-27B, entrenado por el equipo OpenETA del Shanghai Innovation Institute para tareas de agente encarnado. El checkpoint publicado corresponde al "JSON Step 2279" en BF16 e incluye un archivo adicional `model-mtp.safetensors` con pesos entrenados de multi-token prediction (MTP), que la cuantización GGUF omite (MTP con inicialización a cero en upstream). Los pesos de draft DFlash2 y los pesos NVFP4 se distribuyen como artefactos separados.

El bucle de control del agente funciona así: el modelo recibe múltiples vistas de cámara y el estado del robot, razona sobre el siguiente paso y emite llamadas a herramientas estructuradas; OpenETA ejecuta esas llamadas y devuelve observaciones para que el modelo compruebe el resultado y ajuste la siguiente acción. La evaluación del equipo utilizó simulación en CPU e inferencia TP2 con DFlash2 (K=7). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal: procesa imágenes (vistas de cámara) junto con texto y estado estructurado.
- Emisión de llamadas a herramientas estructuradas (tool calling) para ejecutar acciones en un entorno de control.
- Razonamiento multi-paso con verificación de resultados: el modelo recibe observaciones tras cada acción y ajusta su siguiente paso.
- Capacidades de agente encarnado: planificación de manipulación robótica de horizonte largo en simulación.
- Soporte de entrada de imagen mediante el proyector multimodal `mmproj-ETA0-27B-{BF16,Q8_0}.gguf`.
- Contexto largo de hasta 262.144 tokens, útil para historiales de observaciones y trayectorias extensas.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Control de robots manipuladores en simulación: el modelo recibe vistas de cámara y estado del robot, emite llamadas a herramientas estructuradas y OpenETA las ejecuta devolviendo observaciones; es adecuado porque el bucle de verificación permite corregir acciones tras cada paso.
- Evaluación de políticas de manipulación de horizonte largo: con 262.144 tokens de contexto puede mantener el historial completo de una trayectoria de episodios largos (los episodios de RoboCasa Cosmos promedian 19 min 20 s) y razonar sobre estados acumulados.
- Prototipado de agentes robóticos en hardware con memoria limitada: las cuantizaciones IQ4_XS (14,07 GB) o Q4_K_M (16,30 GB) permiten ejecutar el modelo en GPUs de consumo con llama.cpp, manteniendo una concordancia top-1 superior al 94% frente a BF16.
- Integración en pipelines de automatización con tool calling: el modelo emite llamadas estructuradas que pueden conectarse a APIs o entornos de ejecución; su formato GGUF y compatibilidad con `--jinja` facilitan el despliegue con llama-server.
- Investigación en agentes multimodales: como checkpoint abierto Apache 2.0 derivado de Qwen3.8-27B, sirve de base para experimentos de fine-tuning en tareas de percepción-acción.
- Asistencia en entornos de laboratorio con restricciones de VRAM: la versión IQ2_XXS (7,34 GB) o IQ3_S (12,00 GB) permite desplegar el modelo en estaciones de trabajo modestas para pruebas de concepto, aceptando la degradación de calidad documentada.

## Benchmarks y rendimiento

Resultados de simulación del modelo base ETA0-27B (checkpoint BF16, 1.640 episodios, simulación en CPU e inferencia TP2 con DFlash2 K=7):

| Benchmark | Épicas exitosas / válidas | Tasa de éxito | Tiempo medio por episodio exitoso |
|---|---:|---:|---:|
| LIBERO | 359 / 400 | 89,75% | 6 min 13 s |
| LIBERO-Pro | 823 / 999 | 82,38% | 8 min 01 s |
| RoboCasa Cosmos | 125 / 239 | 52,30% | 19 min 20 s |
| Total | 1.307 / 1.638 | 79,79% | — |

Desglose en LIBERO: 100/100 en Spatial, 98/100 en Object, 96/100 en Goal y 65/100 en LIBERO-10. Los timeouts cuentan como fallos; se excluyeron dos fallos de compresión de contexto clasificados como errores de infraestructura (uno en LIBERO-Pro y otro en RoboCasa Cosmos).

Métricas de fidelidad de las cuantizaciones GGUF frente a BF16 (medidas en NVIDIA H200 con llama.cpp b12973, `-ngl 99`, sobre WikiText-2, chat y texto held-out):

| Cuantización | Tamaño | KL WikiText-2 | Top-1 | KL Chat | Top-1 | KL Held-out | Top-1 | KL medio | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Q8_0 | 28,60 GB | 0,000767 | 99,00% | 0,029965 | 98,02% | 0,000885 | 98,80% | 0,010539 | 38/40 |
| Q6_K | 21,77 GB | 0,001712 | 98,28% | 0,050997 | 97,18% | 0,002995 | 98,21% | 0,018568 | 36/40 |
| Q5_K_M | 19,70 GB | 0,003076 | 97,72% | 0,058843 | 96,95% | 0,005651 | 97,46% | 0,022523 | 39/40 |
| Q4_K_M | 16,30 GB | 0,009758 | 95,37% | 0,107512 | 94,67% | 0,018343 | 95,08% | 0,045204 | 39/40 |
| Q4_K_S | 15,25 GB | 0,012316 | 95,18% | 0,127915 | 94,06% | 0,024201 | 95,16% | 0,054811 | 39/40 |
| IQ4_XS | 14,07 GB | 0,017091 | 94,36% | 0,158258 | 93,40% | 0,031674 | 94,16% | 0,069008 | 40/40 |
| Q3_K_M | 12,94 GB | 0,035436 | 91,50% | 0,203889 | 91,44% | 0,063045 | 91,72% | 0,100790 | 38/40 |
| IQ3_S | 12,00 GB | 0,047791 | 90,30% | 0,325821 | 89,18% | 0,083048 | 90,03% | 0,152220 | 36/40 |
| IQ3_XXS | 11,47 GB | 0,068247 | 88,56% | 0,426601 | 86,51% | 0,113606 | 88,55% | 0,202818 | 37/40 |
| Q2_K | 9,68 GB | 0,110507 | 85,18% | 0,444262 | 85,04% | 0,180393 | 84,82% | 0,245054 | 38/40 |
| IQ2_XS | 9,52 GB | 0,172757 | 82,22% | 0,818224 | 78,37% | 0,261935 | 81,54% | 0,417639 | 38/40 |
| IQ2_XXS | 7,34 GB | 0,284173 | 76,45% | 0,776469 | 76,37% | 0,410765 | 75,25% | 0,490469 | 38/40 |
| IQ1_S | 6,23 GB | 0,658222 | 65,27% | 1,296433 | 65,83% | 0,756456 | 66,25% | 0,903704 | 30/40 |

Las cuantizaciones marcadas como inferiores a 4,5 bpw están destinadas a entornos con memoria limitada. No se han publicado resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde 6,23 GB (IQ1_S) hasta 28,60 GB (Q8_0) solo para los pesos; hay que añadir el proyector multimodal (mmproj en BF16 o Q8_0) y la caché KV, que con contexto de 262.144 tokens puede ser significativa.
- GPU recomendadas: para Q8_0, GPUs de 40 GB o más (A100 40/80 GB, H100); para Q4_K_M (16,30 GB), GPUs de 24 GB como RTX 4090 o A6000; para IQ4_XS (14,07 GB), GPUs de 16 GB.
- Cabe en GPU de consumo: sí, con cuantizaciones Q4_K_S, IQ4_XS o inferiores en RTX 4090 (24 GB); las variantes Q2/IQ2 (7-10 GB) caben en GPUs de 12 GB o menos.
- Opciones de despliegue: llama.cpp (build b12973 o superior) con `llama-server -m ETA0-27B-Q4_K_M.gguf -ngl 99 --jinja`; para entrada de imagen, añadir `--mmproj mmproj-ETA0-27B-BF16.gguf` (o Q8_0). El modelo base usa el repositorio OpenETA para el bucle de control y el entorno de simulación.
- Latencia y throughput: no disponibles para las versiones cuantizadas; los tiempos de episodio de la tabla de benchmarks incluyen simulación e inferencia con TP2 y DFlash2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| ETA0-27B-GGUF (este) | ~27B | 262.144 tokens | Apache 2.0 | GGUF en HF; base en Safetensors | Agente encarnado multimodal, derivado de Qwen3.8-27B |
| Qwen3.8-27B | ~27B | No disponible | No disponible | No disponible | Modelo base del que deriva ETA0-27B; sin datos de rendimiento en la información proporcionada |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos de otros modelos de agente encarnado en la información proporcionada |

## Limitaciones y advertencias

- La manipulación de horizonte largo sigue siendo difícil, especialmente en LIBERO-10 (65/100 episodios exitosos).
- Los resultados de simulación no establecen tasas de éxito para robots físicos ni para variantes cuantizadas; el propio autor recomienda validar las llamadas a herramientas y el comportamiento de la tarea en simulación antes de usar hardware.
- Para pruebas físicas deben mantenerse límites de movimiento independientes y supervisión humana.
- Las cuantizaciones por debajo de 4,5 bpw (IQ4_XS y menores) degradan notablemente la calidad: IQ1_S baja al 65,27% de concordancia top-1 y 30/40 en answer check.
- El contexto usable de 262.144 tokens depende del runtime de servicio y de la memoria disponible; se documentaron fallos de compresión de contexto en la evaluación.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es un derivado de Qwen3.8-27B y no se detallan condiciones adicionales de upstream en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/ETA0-27B-GGUF
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-27B
- Proyecto y demos: https://openmoss.ai/OpenETA/
- Código OpenETA: https://github.com/OpenMOSS/OpenETA
- Colección de modelos: https://huggingface.co/collections/OpenMOSS-Team/openeta
- Benchmarks completos: https://huggingface.co/Xylolabs/ETA0-27B-GGUF/blob/main/BENCHMARKS.md
