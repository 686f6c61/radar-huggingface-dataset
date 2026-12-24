# signalpost/Opal-nano

## Resumen

Opal-nano es un ajuste fino de tipo instructivo desarrollado por Signalpost sobre el modelo base Qwen/Qwen4-35B-A3B, especializado en la redaccion de publicaciones para redes sociales en vietnamita. Su proposito concreto es generar borradores de posts con voz de creador que obtengan puntuaciones altas en ViralFit, una metrica propia de Signalpost que mide el percentil de ajuste de un texto a la distribucion social (escala 0-100). Hereda la arquitectura MoE del Qwen4-35B-A3B (familia qwen4_exp_text con decodificacion expandida), con 35 000 millones de parametros totales y unos 3 000 millones activos por token segun el nombre del modelo base.

Es relevante ahora porque muestra un patron creciente: ajustes finos verticales sobre modelos base MoE abiertos que renuncian a capacidades generalistas (aqui se elimina el modulo de vision y la cabeza MTP) para optimizar una tarea concreta de produccion. La release es solo de texto, bajo licencia Apache 2.0, e incluye pesos completos en bf16, una cuantizacion GGUF Q4_K_M de 35,5 GB y un adaptador LoRA para usar sobre el GGUF del modelo base via Unsloth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE derivado de Qwen4-35B-A3B (clase Qwen4ExpForCausalLM) |
| Parametros totales | ~35 000 millones (segun nombre del base; recuento sin verificar) |
| Parametros activos | ~3 000 millones (segun nombre del base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos completos), GGUF Q4_K_M, GGUF UD-Q4_K_XL via adaptador |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, 1102 tensores, 111 GB), GGUF (35,5 GB), LoRA adapter |

## Arquitectura y entrenamiento

Opal-nano parte del checkpoint Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos de la familia qwen4_exp_text de Qwen. La informacion del repositorio no detalla la composicion exacta de expertos, la longitud de contexto nativa ni el proceso de entrenamiento del modelo base. La variante publicada aqui es solo de texto: no incluye la torre de vision ni la cabeza MTP (multi-token prediction) del repositorio base, lo que reduce el tamano del repo a 150,3 GB en total y 111 GB en pesos bf16.

El ajuste fino de Signalpost esta orientado a una tarea vertical: seguir un "brief" del usuario y devolver unicamente el cuerpo de un post de Facebook en la voz de un canal tecnologico en vietnamita. El protocolo de prompt usado en evaluacion define un system prompt en vietnamita con el rol de redactor del canal de Alan Dao y desactiva el modo pensamiento (enable_thinking=False en la plantilla de chat). La evaluacion se hizo sobre 60 briefs retenidos con decodificacion fija: temperature=0,7, top_p=0,9 y max_new_tokens=380. No se documenta si el ajuste utilizo LoRA, RLHF, DPO u otro metodo, ni el numero de tokens de entrenamiento.

## Capacidades

- Generacion de texto en vietnamita para publicaciones sociales con voz de creador.
- Redaccion a partir de briefs estructurados, devolviendo solo el contenido del post sin explicaciones.
- Optimizacion implicita hacia la metrica ViralFit (fuera del entrenamiento no hay garantia de comportamiento).
- Inferencia con modo pensamiento desactivable (enable_thinking en la plantilla de chat).
- Solo texto: sin vision, sin audio y sin cabeza de prediccion multi-token.
- No se documentan soporte de tool calling, function calling ni razonamiento agente multi-paso.

## Casos de uso

- Generacion de borradores para redes sociales en vietnamita: a partir de un brief, el modelo devuelve un post listo para revision humana, lo que encaja con el flujo para el que fue ajustado.
- Automatizacion de calendarios editoriales: combinar briefs semanales por tema y dejar que Opal-nano produzca un borrador por dia para que el editor revise y publique.
- Reescritura y adaptacion de contenido tecnico: tomar notas o articulos y transformarlos en formato post conversacional usando el system prompt de canal.
- Prototipos de asistente de redaccion: integrar el modelo en una aplicacion web con el endpoint compatible (etiqueta endpoints_compatible) via Transformers para generar variantes A/B de un mismo brief.
- Produccion editorial con cuantizacion GGUF: usar la version Q4_K_M en llama.cpp para servir el modelo en CPU o GPU modesta sin salir de un flujo local.
- Experimentos academicos de evaluacion de ajustes finos: comparar la distribucion de puntuaciones ViralFit entre base y ajustado sobre nuevos briefs.
- Despliegue con adaptador LoRA sobre el GGUF base: usar el adaptador de `adapter/` con Unsloth cuando ya se disponga del Qwen4-35B-A3B cuantizado.

## Benchmarks y rendimiento

Unico resultado publicado: porcentaje de posts generados que obtienen 75 o mas en el percentil ViralFit Baseline, medido sobre 60 briefs retenidos con temperature=0,7, top_p=0,9 y max_new_tokens=380.

| Modelo | Posts con 75+ |
|---|---:|
| Qwen4-35B-A3B (base) | 86,7 % |
| Signalpost Opal-nano | 90,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Pesos bf16 completos: 111 GB en 33 shards, por lo que no caben en una GPU de 80 GB sin troceado o offload. Se necesita un nodo multi-GPU (por ejemplo, cuatro A100/H100 de 80 GB o similar) o mayor uso de RAM si se hace offload.
- Cuantizacion GGUF Q4_K_M: 35,5 GB de pesos, lo que permite ejecutarlo en tarjetas consumer de 48 GB (RTX A6000/RTX 6000 Ada) o en dos RTX 4090 de 24 GB.
- Adaptador LoRA sobre GGUF: la model card menciona offload_layers=20 y max_seq_length=2048 en Unsloth, señal de que el modelo completo sin cuantizar no cabe en una sola GPU consumer.
- Opciones de despliegue documentadas: Transformers (bf16), llama.cpp (Q4_K_M y UD-Q4_K_XL via adaptador) y Unsloth para el adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Signalpost Opal-nano | ~35B / ~3B activos | no disponible | Apache 2.0 | Ajuste vertical en vietnamita sobre Qwen4-35B-A3B; solo texto; ViralFit 90,0 % en 75+ |
| Qwen/Qwen4-35B-A3B | ~35B / ~3B activos | no disponible | no disponible en la informacion | Base multimodal con torre de vision y cabeza MTP; ViralFit 86,7 % en 75+ |
| Alternativas genericas para redaccion social | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo puede mezclar caracteres chinos en texto vietnamita; la model card recomienda anadir al system prompt la instruccion de escribir solo en vietnamita sin caracteres hanzi.
- Specializado en vietnamita y en posts sociales; su rendimiento en otros idiomas o tareas generales no esta documentado y probablemente sea inferior al del modelo base.
- El unico benchmark publicado es la metrica de casa ViralFit sobre 60 briefs, sin datos de MMLU, codigo ni matematicas; no se debe extrapolar rendimiento general a partir de ese 90,0 %.
- ViralFit favorece posts desarrollados; hay que revisar la longitud producida frente al estilo del canal.
- No incluye vision ni MTP; no sirve para tareas multimodales aunque el base si las soporte.
- Licencia Apache 2.0, sin restricciones documentadas adicionales para uso comercial, pero al derivar de Qwen4 conviene verificar la licencia del repositorio base antes de llevarlo a produccion.
- Repo con pocas descargas (30) y 0 likes; aun no hay ecosistema ni validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/signalpost/Opal-nano
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web de Signalpost: https://signalpost.fyi
- Demo de ViralFit: https://signalpost.fyi/live-demo
- Guia de uso de Signalpost: https://signalpost.fyi/how-to-use
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
