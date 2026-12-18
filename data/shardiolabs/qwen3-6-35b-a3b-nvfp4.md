# shardiolabs/Qwen3.6-35B-A3B-NVFP4

## Resumen
Qwen3.6-35B-A3B-NVFP4 de shardiolabs es una cuantización híbrida del modelo Qwen3.6-35B-A3B de Qwen, construida a partir del build NVFP4 de NVIDIA. El checkpoint convierte las grandes proyecciones de DeltaNet a W4A16 NVFP4 con escalas de bloque buscadas por optimización, mantiene los expertos enrutados y la cabeza de salida en NVFP4 de NVIDIA, y conserva la atención completa en FP8. El objetivo es reducir el tráfico de pesos en inferencia sin recalibrar activaciones ni recuantizar los expertos ya empaquetados.

La ficha está orientada a despliegue con vLLM 0.32.0 y la herramienta Keystone 0.1.12, con mediciones realizadas en una única GPU GB10. El modelo base es un MoE de 35.000 millones de parámetros totales con 3.000 millones activos (según la nomenclatura A3B), lo que permite ejecutar un modelo de gran tamaño en hardware de gama workstation. La licencia es Apache 2.0 y el formato de pesos es safetensors con convención ModelOpt NVFP4.

La relevancia de esta variante radica en que reduce el tráfico lógico por token de 2.254.641.880 bytes (build de NVIDIA) a 1.814.239.600 bytes, con una concordancia offline del 96,4979 % frente al 97,0351 % del original, y mejora el throughput medido en GB10 en decodificación de contexto largo (137,6 tokens/s a 32k y 130,6 a 110k frente a 135,0 y 114,3 del build de NVIDIA).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas DeltaNet (atención lineal/recurrente) y atención completa; MTP incluido |
| Parametros totales | 35B (denominación del modelo base) |
| Parametros activos | 3B (denominación A3B; enrutado de 8/256 expertos según la model card) |
| Longitud de contexto | Hasta 262k tokens (pruebas de recuperación hasta 220k tokens de entrada; la model card advierte que no garantiza precisión arbitraria a 262k) |
| Tipos de cuantizacion | NVFP4 (W4A16 con escalas de bloque de 16, búsqueda de multiplicadores 0,60–1,10 en pasos de 0,025); FP8 en proyecciones de atención completa; expertos y cabeza en NVFP4; resto en BF16/FP8 heredado de NVIDIA |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (convención ModelOpt NVFP4, librería vLLM) |

## Arquitectura y entrenamiento
El modelo base Qwen3.6-35B-A3B combina capas de atención completa con capas DeltaNet, un mecanismo de atención lineal/recurrente que reduce el coste de contexto largo. La variante de shardiolabs no reentrena el modelo: parte de los pesos BF16 de Qwen y del build NVFP4 de NVIDIA, y aplica una conversión selectiva. Las proyecciones grandes de DeltaNet (`in_proj_qkv`, `in_proj_z`, `out_proj`) se convierten a W4A16 NVFP4 con escalas de bloque buscadas para minimizar el error cuadrático de pesos tras redondeo FP8; los módulos qkv/z fusionados comparten una escala global compatible. Los expertos enrutados y compartidos, la cabeza de salida, MTP, routers, proyecciones pequeñas, convoluciones, normas, embeddings y visión se mantienen byte a byte desde el build de NVIDIA.

No hay calibración de activaciones nueva y la aritmética recurrente de DeltaNet no se ejecuta en NVFP4 (solo el almacenamiento de pesos). La model card reporta que la concordancia offline de IDs de respuesta BF16 sobre 200 prompts y 20.102 posiciones es del 96,4979 % (19.398/20.102) frente al 97,0351 % del build de NVIDIA, con pensamiento desactivado y 124 de 200 continuaciones alcanzando el límite de 128 tokens. El tráfico lógico por token se reduce un 19,5 % respecto a NVIDIA. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre fases de RLHF/DPO en la documentación proporcionada.

## Capacidades
- Generación de texto conversacional y razonamiento con modo de pensamiento (thinking) activado por defecto en las mediciones.
- Generación de código: HumanEval 159/164 en el checkpoint frente a 156/164 del build de NVIDIA con el mismo setup.
- Matemáticas: GSM8K 234/250 frente a 229/250 de NVIDIA.
- Tool calling / function calling: 30/30 en el conjunto de pruebas de herramientas.
- Recuperación de contexto largo: 60/60 observaciones de tres códigos y 180/180 códigos en seis documentos sembrados a 32k, 64k, 96k, 111k y 220k tokens; copia estricta 100/100 en documentos de 2000 tokens.
- Decodificación especulativa con DFlash2 (bloque 8) y MTP; longitudes aceptadas de 3,513 a 4,231 tokens según contexto (8k a 110k).
- Capacidades de visión heredadas del build de NVIDIA (módulo de visión retenido byte a byte), aunque no se detallan en las mediciones.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso
- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con ventanas de hasta 262k tokens y buen rendimiento de recuperación verificada hasta 220k, lo que permite incluir historiales largos y documentación de producto sin truncar.
- Generación de código en producción: con tool calling 30/30 y HumanEval 159/164, puede integrarse en pipelines de CI/CD para revisión, generación de tests o parcheo asistido, ejecutándose en una sola GB10 con vLLM.
- Asistentes de análisis de documentos extensos: la copia estricta 100/100 en documentos de 2000 tokens y la recuperación exacta ordenada hasta 220k lo hacen adecuado para extracción de campos y resúmenes sobre contratos o informes largos.
- Razonamiento matemático en entornos educativos o de soporte financiero: GSM8K 234/250 con pensamiento activado permite resolver problemas de varios pasos con trazabilidad del razonamiento.
- Despliegue en hardware de gama workstation (GB10): el checkpoint reduce el tráfico de pesos un 19,5 % y mejora la decodificación a 32k y 110k frente al build de NVIDIA, lo que lo hace viable en equipos con memoria limitada.
- Agentes multi-paso con herramientas: la combinación de tool calling, MTP y decodificación especulativa DFlash2 (aceptación del 35,89 %–46,16 %) permite cadenas de llamadas a herramientas con latencia controlada en un solo stream (129,7 tokens/s).
- Servicio de inferencia con múltiples streams: 328,4 tokens/s agregados a 8 streams en GB10, adecuado para cargas concurrentes moderadas en una única GPU.

## Benchmarks y rendimiento

Mediciones en una GB10 con vLLM 0.32.0, DFlash2 bloque 8, temperatura 0, pensamiento por defecto, tres rondas medidas tras un calentamiento. Tokens/s agregados en las columnas cortas (límite de 512 tokens totales incluyendo razonamiento).

| Setup | Short 1 stream | Short 8 streams | Decode 32k / 110k | GSM8K | Tools | HumanEval |
|---|---:|---:|---|---:|---:|---:|
| Este checkpoint, vLLM 0.32 DFlash2 | 129,7 | 328,4 | 137,6 / 130,6 | 234/250 | 30/30 | 159/164 |
| NVIDIA, mismo setup DFlash2 | 119,0 | 336,5 | 135,0 / 114,3 | 229/250 | 30/30 | 156/164 |
| NVIDIA receta publicada GB10 vLLM MTP4 (reproducida en 0.32) | 103,7 | 304,3 | 101,8 / 90,0 | 231/250 | 30/30 | 159/164 |
| Alternativa combinada (atención completa también NVFP4), mismo DFlash2 | 127,1 | 338,7 | 133,0 / 114,0 | 231/250 | 30/30 | 154/164 |

Concordancia offline de IDs de respuesta BF16 (200 prompts, 20.102 posiciones, pensamiento desactivado):

| Layout | Bytes lógicos/token | Concordancia |
|---|---:|---:|
| NVIDIA | 2.254.641.880 | 19.506/20.102 (97,0351 %) |
| Este checkpoint | 1.814.239.600 | 19.398/20.102 (96,4979 %) |
| Alternativa combinada | 1.694.963.920 | 19.356/20.102 (96,2889 %) |

La model card advierte que este checkpoint pierde frente a NVIDIA en throughput corto a 8 streams con la configuración DFlash2 y que las diferencias pequeñas de precisión no establecen una ventaja de exactitud. Las truncaciones en las pruebas completas son 10/0/1 (GSM8K/tools/HumanEval) y el checkpoint pasa las puertas de cualificación definidas.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio es de 23,0 GB en safetensors, y el tráfico lógico activo por token es de 1,814 GB, lo que da una orientación sobre el peso activo en memoria.
- GPU recomendadas: GB10 (medido); el modelo usa NVFP4 y FP8, por lo que requiere hardware con soporte para esos formatos (generación Blackwell o posterior). No se han publicado mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no disponible; NVFP4 no está soportado en arquitecturas anteriores a Blackwell, por lo que las RTX 4090 (Ada) no ejecutarían este checkpoint sin conversión adicional.
- Opciones de despliegue: vLLM 0.32.0 con Keystone 0.1.12 (receta pineada en el repositorio de shardiolabs); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 129,7 tokens/s a 1 stream y 328,4 tokens/s a 8 streams en GB10; decodificación de 137,6 tokens/s a 32k y 130,6 a 110k; una ejecución separada con archivos enviados da 128,6/336,3 tokens/s a 1/8 streams y 140,3 tokens/s de decodificación en una única petición de 110k.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (GB10, DFlash2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-NVFP4 (shardiolabs) | 35B totales / 3B activos | Hasta 262k | 129,7 / 328,4 tok/s (1/8 streams); 137,6/130,6 decode 32k/110k; GSM8K 234/250; HumanEval 159/164 | Apache 2.0 | Hugging Face |
| Qwen3.6-35B-A3B-NVFP4 (NVIDIA) | 35B / 3B activos | Hasta 262k | 119,0 / 336,5 tok/s; 135,0/114,3 decode; GSM8K 229/250; HumanEval 156/164 | Apache 2.0 | Hugging Face |
| Alternativa combinada (atención completa NVFP4) | 35B / 3B activos | Hasta 262k | 127,1 / 338,7 tok/s; 133,0/114,0 decode; GSM8K 231/250; HumanEval 154/164 | Apache 2.0 | No disponible como checkpoint publicado en la información proporcionada |

No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias
- La aritmética recurrente de DeltaNet no se ejecuta en NVFP4; solo los pesos se almacenan en ese formato, por lo que la ganancia es de tráfico de memoria y no de cómputo.
- La concordancia offline (96,4979 %) no equivale a precisión de tarea ni emula la cuantización de activaciones/KV del motor; la model card indica explícitamente que las comprobaciones de formato y la concordancia offline no cualifican un motor.
- Las pruebas de recuperación hasta 220k tokens son finitas y no garantizan precisión arbitraria a 262k.
- Pierde throughput corto a 8 streams frente al build de NVIDIA (328,4 frente a 336,5 tokens/s) con la configuración DFlash2.
- Las diferencias de precisión en GSM8K y HumanEval son pequeñas y no establecen una ventaja estadística.
- Requiere hardware con soporte NVFP4 (Blackwell o posterior) y vLLM 0.32.0; no hay soporte documentado para llama.cpp, Ollama o TGI.
- Idiomas soportados no disponibles; sesgos conocidos no documentados en la información proporcionada.
- Riesgo de alucinación no cuantificado en la model card; se recomienda validación en producción.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el build de NVIDIA deben cumplir sus propias condiciones (Apache 2.0 en ambos casos según la información disponible).

## Enlaces
- Hugging Face: https://huggingface.co/shardiolabs/Qwen3.6-35B-A3B-NVFP4
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Build NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.6-35B-A3B-NVFP4
- Evidencia de tráfico y concordancia: https://github.com/shardiolabs/recipes/blob/main/comparisons/qwen3.6-35b-a3b-builds-gb10/tensors/results/family-ablation.json
- Keystone: https://github.com/shardiolabs/keystone
- Receta de despliegue pineada: https://github.com/shardiolabs/recipes/tree/main/vllm/qwen3.6-35b-a3b-shardiolabs-nvfp4-gb10
- Revisiones de pesos publicadas: `cb64dfd952ed32865b3a7420d02d730522f498d8` (este checkpoint), `1355db6a052410cfd62085d94b58866fd0f2c3c5` (NVIDIA), `345d467b117d1fd5eda9b879a5988de9ae5f47a7` (Qwen BF16)
