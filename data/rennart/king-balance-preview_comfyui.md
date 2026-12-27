# Rennart/king-balance-preview_comfyui

## Resumen
`Rennart/king-balance-preview_comfyui` es un repack no oficial para ComfyUI del modelo KING Balance Preview, orientado a generación de música a partir de texto. Lo publica el usuario Rennart como conversión independiente y no está afiliado ni respaldado por los autores originales del modelo, Longyu Labs.

La distribución no entrena ni afina ningún componente: parte del checkpoint de ComfyUI de ACE-Music-V1-Flash, sustituye su decodificador de lenguaje por el LM de KING Balance Preview en BF16 y conserva el bloque DiT en INT8 ConvRot, el VAE/decodificador de audio, los codificadores de prompt y letra, los tokenizadores y los parámetros de bucle. El repo aloj en un único archivo safetensors de 8,3 GB, `king-balance-preview_bf16lm_int8dit_convrot.safetensors`.

La relevancia práctica es acotada: el paquete permite usar el LP de KING Balance Preview dentro de flujos ComfyUI con menos VRAM que la configuración completa en BF16. No obstante, el lanzamiento tiene 0 descargas y 0 likes, y la model card no aporta detalles sobre arquitectura interna, entrenamiento ni métricas de calidad.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida para generación de música: LM de planificación y DiT de síntesis de audio, según la nomenclatura del checkpoint base |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 para el LM de lenguaje y INT8 ConvRot para el DiT; no se documentan otras variantes |
| Idiomas soportados | No disponible |
| Licencia | ACE Music v1 Flash Community License Agreement, más los términos de los modelos fuente |
| Formato de pesos | Safetensors (`king-balance-preview_bf16lm_int8dit_convrot.safetensors`) |

## Arquitectura y entrenamiento
El modelo se estructura como un pipeline de generación musical en dos fases: un LM que produce la planificación de la pieza y un DiT que sintetiza el audio. En este repack, la arquitectura del LM corresponde al checkpoint BF16 post-entrenado de KING Balance Preview, mientras que el DiT se mantiene en formato INT8 ConvRot y el decodificador VAE de audio conserva el estado original de ACE-Music-V1-Flash.

No hubo entrenamiento adicional ni fine-tuning durante la conversión. La model card advierte explícitamente de que se trata de una conversión de precisión mixta y no de una réplica exacta de la configuración FULL BF16 de los autores. No hay datos sobre corpus de entrenamiento, número de tokens, composición del dataset, RLHF/DPO ni innovaciones técnicas simplemente porque la información proporcionada no los incluye.

## Capacidades
- Generación de música a partir de texto, con entrada por prompt descriptivo.
- Generación condicionada por letra, gracias a los codificadores de prompt y lyrics heredados del checkpoint base.
- Modo `plan_mode = generate` para la fase de planificación estructural de la pieza.
- Control de profundidad de bucle (`loop_depth = 2`) para reciclado iterativo de la generación.
- Muestreo con scheduler `ab3` y 15 pasos recomendados.
- Integración directa en ComfyUI como checkpoint en `ComfyUI/models/checkpoints/`.
- Capacidades multilingües no disponibles.
- Tool calling, agentes y razonamiento multi-paso no disponibles: el modelo es text-to-audio, no un asistente general.

## Casos de uso
- Prototipado de ideas musicales en ComfyUI: desplegar el safetensors en `ComfyUI/models/checkpoints/` y generar piezas cortas con los parámetros recomendados para evaluar ideas en pocos pasos.
- Acompañamiento instrumental con letra: usar los encoders de lyrics incluidos en el checkpoint para generar canciones a partir de un texto con estructura de letra.
- Generación controlada de piezas por planificación: activar `plan_mode = generate` para que el LM construya el plan estructural y el DiT sintetice el audio según ese plan.
- Bucle de refinamiento iterativo: con `loop_depth = 2` y `sampler = ab3`, encadenar una vuelta corta sobre el resultado para reajustar coherencia global sin regenerar desde cero.
- Producción de audio en pipelines de vídeo o podcast: generar fondos musicales breves de forma local, sin depender de APIs, integrando ComfyUI en un flujo automatizado.
- Investigación sobre cuantización de modelos musicales: comparar cualitativamente la salida BF16-LM/INT8-DiT frente a ACE-Music-V1-Flash original para estudiar el impacto de la cuantización en calidad percibida.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. No hay métricas objetivas como FAD, CLAP score, MOS ni comparativas numéricas con otros modelos de audio.

## Requisitos de hardware
- Tamaño en disco: 8,3 GB por el safetensors único; VRAM de inferencia estimada no disponible en la model card.
- La combinación BF16 para el LM e INT8 para el DiT reduce el peso respecto a una configuración completa BF16, lo que en principio permite inferencia en GPU consumer de gama alta, aunque no hay datos oficiales de VRAM mínima.
- GPUs recomendadas: no disponibles. El despliegue recomendado es vía ComfyUI, no vLLM, llama.cpp ni TGI.
- Latencia y throughput: no disponibles; la model card solo especifica 15 pasos con `sampler = ab3` y `loop_depth = 2`.
- Opciones de cuantización adicionales: no disponibles; el checkpoint es de precisión mixta fija.

## Comparativa con modelos similares
| Modelo | Tipo | Tamaño | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `Rennart/king-balance-preview_comfyui` | Repack ComfyUI | 8,3 GB | ACE Music v1 Flash Community License | Hugging Face, 0 descargas | BF16 LM + INT8 DiT; no oficial |
| `ACE-Music/ACE-Music-V1-Flash` | Base de text-to-audio | No disponible | ACE Music v1 Flash Community License | Hugging Face | Modelo base sobre el que se construye |
| `Comfy-Org/ACE-Music-V1-Flash` | Checkpoint para ComfyUI | No disponible | Misma licencia | Hugging Face | Paquete ComfyUI original del que parte este repack |
| `longyu1315/king-balance-preview` | Modelo KING Balance Preview | No disponible | No disponible en la información | Hugging Face | Publicación original del KING Balance Preview |

## Limitaciones y advertencias
- Es una conversión comunitaria no oficial; los autores originales no la respaldan ni la han validado.
- Es una conversión de precisión mixta (BF16 LM + INT8 DiT), no replica la configuración FULL BF16 original, por lo que la calidad de salida puede diferir.
- No añade entrenamiento ni fine-tuning; cualquier defecto del modelo base persiste.
- Licencia restrictiva de tipo community: hay que revisar la ACE Music v1 Flash Community License Agreement antes de cualquier uso comercial.
- Sin datos de sesgos, rendimiento real, VRAM mínima ni benchmarks públicos.
- Uso limitado al ecosistema ComfyUI; no es un modelo para chat, agentes, código ni razonamiento.
- Idiomas soportados no documentados; el encoders de texto/lyrics no indica cobertura lingüística.
- El repo tiene 0 descargas y 0 likes a fecha de creación; sin evidencia de adopción ni validación por parte de la comunidad.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/Rennart/king-balance-preview_comfyui
- Modelo original KING Balance Preview: https://huggingface.co/longyu1315/king-balance-preview
- Modelo base ACE-Music-V1-Flash: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- ACE-Music-V1-Flash para ComfyUI: https://huggingface.co/Comfy-Org/ACE-Music-V1-Flash
- Licencia: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash/blob/main/LICENSE
