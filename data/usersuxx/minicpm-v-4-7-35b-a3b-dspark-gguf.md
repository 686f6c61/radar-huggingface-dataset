# UserSuxx/MiniCPM-V-4.7-35B-A3B-DSpark-GGUF

## Resumen

Este repositorio no contiene un modelo independiente, sino una conversión a GGUF del modelo borrador (draft model) DSpark que acompaña a MiniCPM-V 4.7 35B-A3B de OpenBMB. DSpark es una pieza ligera diseñada específicamente para decodificación especulativa: propone tokens candidatos que el modelo objetivo (35B-A3B) verifica en paralelo, acelerando la generación sin alterar la distribución de salida. El autor de esta conversión es el usuario UserSuxx, que la publicó por comodidad propia ante la ausencia de una versión GGUF oficial en el momento de la subida, y remite explícitamente a la versión oficial de OpenBMB.

El interés práctico de este repositorio es que permite desplegar decodificación especulativa con DSpark en llama.cpp sin depender de pesos en formato safetensors ni de un stack de inferencia distinto. Se ofrecen tres cuantizaciones (BF16, Q8_0 y Q4_K_M) con tamaños de 789 MB, 425 MB y 237 MB respectivamente, lo que facilita encajar el borrador en GPUs con VRAM limitada junto al modelo objetivo.

Conviene subrayar que el dato de parámetros del repositorio (389.223.169) corresponde al borrador, no al modelo objetivo de 35B con arquitectura MoE de 3B activos. Cualquier evaluación de capacidades debe hacerse sobre MiniCPM-V 4.7 35B-A3B; este artefacto solo influye en la velocidad de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador para decodificación especulativa (DSpark) sobre MiniCPM-V 4.7 35B-A3B; arquitectura interna no detallada en la información disponible |
| Parametros totales | 389.223.169 (correspondientes al borrador DSpark) |
| Parametros activos | no disponible (el modelo objetivo MiniCPM-V 4.7 35B-A3B es MoE con 3B activos, pero este repo contiene solo el borrador) |
| Longitud de contexto | no disponible (depende del modelo objetivo y de la configuración de llama.cpp) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M |
| Idiomas soportados | no disponible (heredados del modelo objetivo, no declarados en este repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

DSpark es un modelo borrador pensado para decodificación especulativa. En este esquema, el borrador genera de forma barata varias propuestas de tokens (hasta 4 según el ejemplo de la model card, con `--spec-draft-n-max 4`) y el modelo objetivo las valida en una sola pasada, aceptando el prefijo correcto y corrigiendo el resto. El resultado es una reducción del número de pasos de decodificación del modelo grande y, por tanto, una mejora del throughput, manteniendo la calidad de salida del modelo objetivo.

La model card no detalla la arquitectura interna del borrador, el volumen de datos de entrenamiento ni si se aplicaron técnicas de alineación como RLHF o DPO. Sí se indica el procedimiento de conversión: se usó `convert_hf_to_gguf.py` de llama.cpp con `--target-model-dir` apuntando a la configuración y el tokenizer de MiniCPM-V 4.7 35B-A3B, lo que sugiere que el borrador comparte vocabulario y configuración con el modelo objetivo. Las versiones cuantizadas se generaron con `llama-quantize`.

Un detalle técnico relevante es que DSpark mantiene su propia caché KV además de la del modelo objetivo, lo que incrementa el consumo de memoria a medida que crece el contexto. La model card recomienda cuantizar esa caché del borrador (`--cache-type-k-draft q8_0` y `--cache-type-v-draft q8_0`) para mitigarlo.

## Capacidades

- Aceleración de inferencia mediante decodificación especulativa en llama.cpp, con el tipo `draft-dspark`.
- Generación de propuestas de tokens para validación por el modelo objetivo; no produce salida final por sí mismo.
- Compatible con las capacidades del modelo objetivo (MiniCPM-V 4.7 35B-A3B), incluidas las multimodales, aunque este repositorio no las implementa ni las documenta.
- Integración con `llama-server` y el ecosistema llama.cpp.
- Soporte de cuantización de la caché KV del borrador para reducir VRAM.
- No es un modelo autónomo: no soporta tool calling, agentes ni razonamiento multi-paso por sí mismo.

## Casos de uso

- Despliegue de MiniCPM-V 4.7 35B-A3B en llama.cpp con latencia reducida: se carga el modelo objetivo junto con el borrador DSpark y se activa `--spec-type draft-dspark`, obteniendo más tokens por segundo en el mismo hardware.
- Servidores de inferencia con VRAM ajustada: la cuantización Q4_K_M (237 MB) permite añadir el borrador a configuraciones donde el modelo objetivo ya consume casi toda la memoria disponible.
- Aplicaciones interactivas de chat o asistencia con el modelo objetivo: la decodificación especulativa reduce el tiempo hasta el primer token completado en respuestas largas, mejorando la percepción de fluidez.
- Procesamiento por lotes de documentos con MiniCPM-V 4.7: el aumento de throughput del borrador reduce el coste por documento en pipelines de extracción o resumen.
- Evaluación comparativa de técnicas de aceleración: sirve como referencia para medir la ganancia real de DSpark frente a decodificación estándar en un hardware concreto.
- Entornos de investigación que necesitan reproducir el stack oficial de OpenBMB en formato GGUF sin acceso a safetensors o a frameworks alternativos.
- Prototipado rápido en estaciones de trabajo con una sola GPU consumer, usando Q8_0 para el borrador y una cuantización del modelo objetivo que quepa en VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de aceptación de tokens, speedup ni latencia; solo indica que el borrador acelera la inferencia y que conviene probar el impacto de `q4_0` en la caché del borrador.

## Requisitos de hardware

- VRAM del borrador: 789 MB en BF16, 425 MB en Q8_0 y 237 MB en Q4_K_M, a los que se suma la caché KV propia del borrador (cuantizable a q8_0 o q4_0).
- VRAM total: la del modelo objetivo MiniCPM-V 4.7 35B-A3B (no especificada en este repositorio) más la del borrador y su caché.
- GPU recomendadas: no disponibles para el borrador; el modelo objetivo, por su tamaño, requiere GPUs de datacenter (A100, H100) o configuraciones multi-GPU. El borrador en Q4_K_M es lo bastante pequeño para caber en cualquier GPU consumer moderna junto al modelo objetivo si este se cuantiza adecuadamente.
- Despliegue: llama.cpp con soporte reciente de DSpark (`llama-server` con `--model-draft`, `--spec-type draft-dspark`, `--spec-draft-n-max`, `--spec-draft-ngl`). No se documenta soporte en vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles; dependen del hardware, de la cuantización del modelo objetivo y de la tasa de aceptación del borrador.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DSpark GGUF (este repo) | Borrador especulativo | 389 M | no disponible | Apache 2.0 | GGUF en HF (no oficial) |
| MiniCPM-V 4.7 35B-A3B DSpark GGUF oficial | Borrador especulativo | no disponible | no disponible | Apache 2.0 | GGUF en HF (OpenBMB) |
| MiniCPM-V 4.7 35B-A3B | Modelo objetivo multimodal MoE | 35B totales, 3B activos | no disponible | Apache 2.0 | safetensors y GGUF en HF |

La alternativa directa es la conversión oficial de OpenBMB, que el propio autor recomienda. No se dispone de datos de rendimiento para comparar la calidad de esta conversión frente a la oficial.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el modelo objetivo MiniCPM-V 4.7 35B-A3B no genera respuestas válidas.
- Conversión no oficial: el autor recomienda usar la versión de OpenBMB; pueden existir diferencias de metadatos o de compatibilidad con versiones futuras de llama.cpp.
- Requiere una build reciente de llama.cpp con soporte de DSpark; versiones anteriores no reconocerán `--spec-type draft-dspark`.
- La caché KV del borrador consume memoria adicional a contextos largos; sin cuantizarla, el ahorro de VRAM frente a no usar borrador se reduce.
- El impacto de cuantizar la caché del borrador a `q4_0` no está medido según la propia model card.
- Sin datos de benchmarks, no se puede garantizar una ganancia de velocidad concreta en un hardware dado; conviene medirla.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las limitaciones y sesgos del modelo objetivo, no documentados aquí.
- Idiomas soportados no declarados en este repositorio; deben consultarse en la model card de MiniCPM-V 4.7 35B-A3B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UserSuxx/MiniCPM-V-4.7-35B-A3B-DSpark-GGUF
- Modelo base (OpenBMB): https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-DSpark
- GGUF oficial recomendado: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-DSpark-gguf
- Modelo objetivo: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B
- Colección MiniCPM-V 4.7: https://huggingface.co/collections/openbmb/minicpm-v-47
- llama.cpp: https://github.com/ggml-org/llama.cpp
