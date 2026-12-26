# nokeepai/Inkling-2-Mini-Honed-GGUF

## Resumen

Inkling-2-Mini-Honed-GGUF es la distribucion en formato GGUF de Inkling-2-Mini-Prime (v1.1), un ajuste del modelo de razonamiento multimodal de pesos abiertos Inkling 2 Mini, desarrollado por Thinking Machines Lab y modificado por nokeepai. El modelo original recibe texto e imagenes y ejecuta un razonamiento interno antes de responder; la variante Prime anade un paso ligero de entrenamiento (un adaptador LoRA entrenado solo con tareas inocuas) para reducir el exceso de razonamiento, acortar las cadenas de pensamiento y disminuir los bucles en sesiones de agente multi-turno.

La version v1.1 se centra precisamente en esos bucles: repite 20 pasos de entrenamiento adicionales del adaptador y baja la tasa de bucles del 1,6 % al 0,8 % en prompts no vistos, a temperatura 0,6 y sobre los pesos de precision completa. El repositorio incluye cuantizaciones desde BF16 (52,23 GB) hasta IQ2_M (11,16 GB), ademas de un proyector de vision (`mmproj`) necesario para procesar imagenes, lo que permite ejecutarlo en llama.cpp, LM Studio y Ollama sobre hardware de consumo.

Es relevante ahora porque ofrece un modelo de ~26.000 millones de parametros con vision, razonamiento y soporte conversacional en un formato que cabe en una GPU de 24 GB (Q4_K_M, 17,78 GB) o incluso de 12 GB con cuantizaciones agresivas, con licencia Apache 2.0 y mas de 74.000 descargas acumuladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision) con razonamiento interno; detalles de la arquitectura base no disponibles |
| Parametros totales | 26.070.385.152 (~26,1 mil millones) |
| Parametros activos | No disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ3_M, IQ2_M (mas proyector de vision mmproj en Q8_0 y BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp, LM Studio y Ollama) |

## Arquitectura y entrenamiento

Inkling 2 Mini es un modelo de pesos abiertos de tipo transformer multimodal que acepta texto e imagenes (pipeline `image-text-to-text`) y produce un razonamiento interno antes de la respuesta final, gestionado mediante etiquetas think. La lectura de imagenes se realiza con un componente separado, el proyector de vision o `mmproj`, que convierte la imagen en una representacion legible por el modelo de lenguaje; llama.cpp lo almacena en un archivo GGUF independiente.

Sobre el modelo original, nokeepai aplico el denominado "Prime add-on": un conjunto pequeno de cambios de pesos (un adaptador LoRA) entrenado exclusivamente con tareas inocuas, cuyo objetivo es acortar y hacer mas decisivo el razonamiento, ademas de favorecer la escritura de codigo en depuraciones multi-paso. La version v1.1 entrena el adaptador 20 pasos mas para combatir bucles (repeticion de bloques de razonamiento o llamadas repetidas a la misma herramienta con los mismos argumentos). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento interno en modo "thinking" mediante etiquetas think antes de responder.
- Comprension de imagenes (entrada image-text-to-text) a traves del proyector `mmproj`.
- Generacion y depuracion de codigo, incluyendo escritura efectiva de codigo en tareas de depuracion multi-paso en lugar de solo describirlo.
- Uso de herramientas (tool calling) en sesiones de agente.
- Razonamiento multi-paso y flujos de agente con llamadas encadenadas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modos o capacidades adicionales (audio, thinking mode configurable, etc.): no disponibles.

## Casos de uso

- Agentes de depuracion automatizada: el modelo escribe y aplica codigo durante depuraciones multi-paso, y reduce el riesgo de bucles de llamadas repetidas gracias a la mejora de v1.1, por lo que encaja en pipelines de desarrollo asistido.
- Automatizacion de tareas de agente multi-turno: al acortar el razonamiento y las repeticiones, resulta adecuado para sesiones largas en las que la latencia del pensamiento interno penalizaba versiones anteriores.
- Analisis de imagenes en local: con el proyector `mmproj`, puede procesar capturas, diagramas o documentos escaneados en un equipo personal con llama.cpp, LM Studio u Ollama.
- Asistente conversacional on-premise: la licencia Apache 2.0 y la disponibilidad de cuantizaciones desde 11 GB permiten desplegarlo en entornos con GPU de consumo sin depender de servicios en la nube.
- Generacion de codigo integrada en IDE: el soporte de tool calling y la respuesta mas directa lo hacen usable como asistente de codigo local en estaciones de trabajo con 16-24 GB de VRAM.
- Prototipado y evaluacion de modelos de razonamiento: los distintos niveles de cuantizacion permiten medir el impacto de la compresion (de BF16 a IQ2_M) en tareas de razonamiento y vision.
- Servicios de inferencia basados en llama.cpp: el repositorio esta etiquetado como `endpoints_compatible`, lo que facilita su exposicion mediante endpoints compatibles en infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato cuantitativo facilitado es la tasa de bucles medida sobre los pesos de precision completa, a temperatura 0,6, en prompts no utilizados en entrenamiento:

| Metrica | Prime v1.0 | Prime v1.1 | Diferencia emparejada |
|---|---|---|---|
| Tasa de bucles (IC 95 %) | 1,6 % [0,8; 2,9] | 0,8 % [0,3; 1,8] | -0,8 puntos [-1,9; +0,2] |

## Requisitos de hardware

- VRAM estimada (tamano de archivo mas unos GB para la conversacion, segun el autor):
  - BF16: 52,23 GB, solo para generar cuantizaciones propias.
  - Q8_0: 27,82 GB, requiere 32 GB o mas de VRAM o bastante RAM de sistema.
  - Q6_K: 23,64 GB, para 24-32 GB de VRAM.
  - Q5_K_M: 20,14 GB, para 24-32 GB de VRAM.
  - Q4_K_M (recomendado): 17,78 GB, para 16-24 GB de VRAM; es la opcion para "la mayoria".
  - IQ3_M: 13,26 GB, para 12-16 GB de VRAM; con perdida notable.
  - IQ2_M: 11,16 GB, para menos de 12 GB de VRAM; con perdida.
- GPU recomendadas: no se indican modelos concretos; por capacidad de memoria encajan tarjetas de 12-16 GB con IQ3_M o inferior, de 16-24 GB con Q4_K_M y de 24-32 GB con Q5_K_M o Q6_K. Los niveles Q8_0 y BF16 requieren hardware de 32 GB o mas o descarga en RAM de sistema.
- Cabe en GPU de consumo: si, desde 12 GB de VRAM con cuantizaciones IQ2_M o IQ3_M, o en el rango de 16-24 GB con Q4_K_M.
- Opciones de despliegue: llama.cpp, LM Studio y Ollama (el repositorio esta etiquetado como `endpoints_compatible`). No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.
- Nota sobre vision: para enviar imagenes se requiere ademas el archivo `mmproj-Inkling-2-Mini-Q8_0.gguf` (o su version BF16).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Honed-GGUF (este) | 26,1 mil millones | No disponible | Si (via mmproj) | Apache 2.0 | GGUF en Hugging Face |
| Inkling-2-Mini-Prime (base del adaptador) | 26,1 mil millones | No disponible | Si | Apache 2.0 | Pesos en Hugging Face (`nokeepai/Inkling-2-Mini-Prime`); pesos completos no disponibles en detalle |
| Inkling 2 Mini (original, Thinking Machines Lab) | No disponible | No disponible | Si | No disponible en la informacion | Hugging Face (`thinkingmachines/Inkling-2-Mini`) |
| Inkling-2-Mini-Unbound (variante sin censura) | No disponible | No disponible | Si | No disponible en la informacion | Hugging Face (`nokeepai/Inkling-2-Mini-Unbound`) |

No se dispone de comparativas con benchmarks frente a modelos de otros proveedores.

## Limitaciones y advertencias

- No es un modelo "sin censura": rechaza peticiones sensibles con una frecuencia similar al original, y la v1.1 es ligeramente mas cauta que la v1.0 en solicitudes sensibles.
- Los bucles no estan eliminados, solo reducidos: la tasa pasa del 1,6 % al 0,8 % en prompts no vistos; el intervalo de confianza de la diferencia emparejada incluye el cero (-1,9 a +0,2), por lo que la mejora no es concluyente estadisticamente.
- Las cuantizaciones IQ3_M e IQ2_M introducen perdida de calidad consciente; el autor las describe como "notablemente con perdida" y "con perdida" respectivamente.
- El modelo consume espacio de contexto con su razonamiento interno (etiquetas think); la longitud de contexto disponible no se documenta en la informacion proporcionada.
- Idiomas soportados no disponibles; no se puede asumir buen rendimiento fuera de los idiomas no especificados.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con obligaciones de atribucion y inclusion de la licencia; no hay restricciones adicionales documentadas.
- El tamano del repositorio (499,1 GB) se debe a la multiplicidad de cuantizaciones; descargar solo el archivo necesario.
- Los nombres de archivo de v1.1 incluyen la version (`Inkling-2-Mini-Prime-v1.1-<TIPO>.gguf`); los archivos de v1.0 solo estan en la etiqueta `v1.0` y no en la rama principal.
- El modelo no esta disponible a traves de la API de nokeep, segun la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nokeepai/Inkling-2-Mini-Honed-GGUF
- Modelo base Prime (tarjeta principal): https://huggingface.co/nokeepai/Inkling-2-Mini-Prime
- Modelo original Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante sin censura Unbound: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Etiqueta v1.0 de los GGUF: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime-GGUF/tree/v1.0
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Sitio de nokeep: https://nokeep.ai/?ref=huggingface
- API de nokeep: https://nokeep.ai/api?ref=hf-prime
- Comunidad: X @nokeepai (https://x.com/nokeepai), X @nikshepsvn (https://x.com/nikshepsvn), X @mad3man0 (https://x.com/mad3man0), Discord (https://discord.gg/DPyCnbFE6b)
- Perfil de nokeepai en Hugging Face: https://huggingface.co/nokeepai
