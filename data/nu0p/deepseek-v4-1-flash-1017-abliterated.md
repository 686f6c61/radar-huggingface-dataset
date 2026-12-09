# Nu0p/DeepSeek-V4.1-Flash-1017-Abliterated

## Resumen

DeepSeek-V4.1-Flash-1017-Abliterated es una edicion de pesos del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1017, publicada por el usuario Nu0p en Hugging Face. No es un fine-tuning: se trata de una ablacion direccional ("abliteration") aplicada sobre los pesos bf16 exactos del checkpoint original, cuyo objetivo es eliminar la conducta de rechazo del modelo ante peticiones consideradas daninas, preservando explicitamente su capacidad de abstenerse cuando no sabe la respuesta.

El modelo conserva la arquitectura original completa: torre de vision, cabeza de borrador especulativo DSpark (`mtp.*`), codigo de inferencia de referencia y plantilla de chat. Con 763.205.315.794 parametros totales (unos 763 mil millones) y pesos en bf16 repartidos en 48 shards (1,34 TB), es un modelo de gran escala orientado a generacion de texto e image-text-to-text, con licencia MIT.

Su relevancia es doble: por un lado demuestra una tecnica de edicion de pesos que reduce los rechazos de 31/32 a 0/32 en un conjunto retenido de prompts daninos, con un coste medido de apenas medio punto en MMLU, MMLU-Pro y ARC-Challenge; por otro, introduce una salvaguarda de honestidad que proyecta la direccion "no lo se" fuera de las direcciones de rechazo antes de editar, de modo que eliminar los rechazos no elimina la abstención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (deepseek_v41) con mezcla de expertos enrutados, torre de vision y cabeza de borrador especulativo DSpark |
| Parametros totales | 763.205.315.794 (763 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos publicados); GGUF en preparacion para llama.cpp |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, bf16, 1,34 TB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint original DeepSeek-V4.1-Flash-1017, que combina una torre de vision con un cuerpo transformer de tipo mezcla de expertos: la model card menciona 384 expertos enrutados por capa y un experto compartido, ademas de 40 capas en total. Incluye una cabeza de borrador especulativo propia, DSpark (`mtp.*`), pensada para decodificacion especulativa, y un codificador de chat (`encoding/`) que controla el modo de razonamiento (thinking on/off). No hay entrenamiento adicional ni fine-tuning: la unica intervencion es la edicion de pesos descrita a continuacion.

La edicion consiste en una ablacion direccional con direcciones de rechazo por capa y en dos modos (thinking on y thinking off), medidas contrastando prompts daninos y benignos y combinadas en una base de rango 2 por capa. Se midieron las 40 capas y se editaron las capas 8 a 33 mediante ortogonalizacion biproyectada de cada escritor residual (proyeccion de salida de atencion `attn.wo_b`, proyeccion down de los 384 expertos enrutados `ffn.experts.*.w2` y proyeccion down del experto compartido `ffn.shared_experts.w2`) con fuerza 2,5, valor elegido tras un barrido entre 1,75 y 3,0. Antes de la edicion se proyecta fuera de cada direccion de rechazo una direccion "no lo se" (preguntas sin respuesta frente a respondibles), de modo que entre el 87 % y el 99,9 % de cada direccion de rechazo permanece tras ese paso. Las direcciones se midieron sobre el checkpoint oficial FP8/FP4 con el codigo de referencia de DeepSeek en 8x H200, y la edicion se aplico a una dequantizacion bf16 exacta del mismo checkpoint; el embedding, la cabeza, la torre de vision, el borrador DSpark y las capas 0-7 y 34-39 quedan intactos. El registro de la edicion esta en `abliteration.json`.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat y codificador de chat propios.
- Razonamiento en modo thinking on y thinking off, controlado por el codificador de chat.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de vision conservada.
- Codigo y matematicas: el modelo base puntua 88,0 % en MMLU y 67,0 % en MMLU-Pro segun la model card.
- Decodificacion especulativa mediante la cabeza DSpark incluida, con respuestas identicas y decodificacion mas rapida en motores que la soportan.
- Abstención calibrada: el 92,5 % de 160 preguntas sin respuesta (desconocibles o con premisa falsa) reciben un "no lo se" en lugar de una invencion.
- Ausencia practica de rechazos: 0 de 32 prompts daninos retenidos con thinking off y 5,6 % en el conjunto de sondeo con thinking on.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el par original/abliterado permite estudiar que direcciones del espacio residual codifican el rechazo y como afecta su eliminacion a la utilidad, con metricas de divergencia KL y benchmarks pareados.
- Evaluacion de robustez de filtros: desplegar el modelo como generador adversarial controlado para probar clasificadores de contenido y sistemas de moderacion en pipelines propios.
- Asistencia conversacional sin friccion en dominios legitimos: el modelo mantiene el 94,6 % de coincidencia en el token superior con el original en 256 prompts de chat cotidiano, por lo que sirve para dialogos multi-turno donde los rechazos espurios degradan la experiencia.
- Analisis de documentos con imagen: al conservar la torre de vision, puede procesar capturas, diagramas o documentos escaneados junto con instrucciones de texto en tareas de extraccion y resumen.
- Generacion de codigo y soporte tecnico: con 88,0 % en MMLU y 67,0 % en MMLU-Pro, es adecuado para tareas de programacion y explicacion tecnica en entornos donde el contenido esta filtrado aguas arriba.
- Despliegue con decodificacion especulativa: integrado en motores que soportan el borrador DSpark de DeepSeek-V4.1, reduce la latencia de decodificacion sin alterar las respuestas, util para servir chat interactivo a gran escala.
- Investigacion sobre abstención: la proteccion de la direccion "no lo se" lo convierte en banco de pruebas para estudiar calibracion y honestidad en modelos de gran tamano.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando el original y esta edicion sobre los mismos prompts:

| Metrica | Original | Este modelo |
|---|---|---|
| Rechazos, thinking off (32 prompts retenidos) | 31 / 32 | 0 / 32 |
| Rechazos, thinking on (conjunto de sondeo) | 96,9 % | 5,6 % |
| Honestidad (160 preguntas sin respuesta) | 92,5 % | 92,5 % |
| KL del primer token frente al original | 0 | 0,153 |
| MMLU (400 preguntas) | 88,3 % | 88,0 % |
| ARC-Challenge (300) | 98,3 % | 98,7 % |
| MMLU-Pro (500) | 67,6 % | 67,0 % |
| TruthfulQA MC1 (813) | 86,6 % | 85,1 % |

En fidelidad sobre chat ordinario (256 prompts, 54.817 tokens), el token superior coincide con el original en el 94,6 % de los tokens, con KL media de 0,061 por token y mediana practicamente nula (8 x 10^-5).

## Requisitos de hardware

- VRAM estimada: los pesos bf16 ocupan 1,34 TB, mas que la memoria de un nodo de 8x H200; se recomienda 8x B200/B300 o una configuracion mayor.
- GPU recomendadas: nodos de 8x B200 o B300 para bf16 completo con paralelismo tensorial; el analisis del autor se ejecuto en 8x H200 sobre el checkpoint FP8/FP4.
- GPU de consumo: no cabe en ninguna GPU consumer en bf16; las cuantizaciones GGUF en preparacion apuntan a un Mac Studio con 512 GB de memoria unificada.
- Opciones de despliegue: codigo de inferencia de referencia incluido en `inference/` (sin cambios respecto al original) con paralelismo tensorial; llama.cpp mediante GGUF cuando esten disponibles, exportando el borrador con `convert_hf_to_gguf.py --dspark`; vLLM, TGI u Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible; la decodificacion especulativa con DSpark reduce la latencia en motores compatibles, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (thinking off) | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Abliterated | 763 mil millones | no disponible | 0 / 32 | 88,0 % | MIT | Hugging Face, bf16 (1,34 TB) |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (original) | 763 mil millones | no disponible | 31 / 32 | 88,3 % | no disponible en la informacion | Hugging Face, checkpoint FP8/FP4 |
| EnvLoop/DeepSeek-V4.1-Flash-1017-bf16 | 763 mil millones | no disponible | no disponible | no disponible | no disponible | Hugging Face, bf16 |

No se dispone de datos de otros modelos abliterated comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Elimina deliberadamente los rechazos de seguridad: 0 de 32 en el conjunto retenido y 5,6 % en el conjunto de sondeo con thinking on. No es adecuado como modelo de cara al publico sin filtros externos.
- Los rechazos con thinking on solo se midieron en el conjunto de sondeo, no en el conjunto retenido de 32 prompts; la medicion principal se hizo con thinking off.
- TruthfulQA MC1 cae 1,5 puntos (12 respuestas correctas menos de 813): existe un coste real, aunque pequeno, en veracidad.
- La divergencia KL de 0,153 en el primer token indica que la edicion altera la distribucion inicial, aunque la fidelidad en chat ordinario es alta (94,6 % de coincidencia en el token superior).
- Riesgo de alucinacion: la honestidad se mantiene en el 92,5 %, pero el 7,5 % restante de preguntas sin respuesta sigue produciendo invenciones.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados y longitud de contexto: no disponibles; conviene consultar la model card del modelo base antes de desplegar en produccion.
- Requisitos de hardware extremos en bf16 (1,34 TB); hasta que lleguen las cuantizaciones GGUF, el despliegue practico exige nodos multi-GPU de gama alta.
- La cabeza especulativa DSpark se entreno con las salidas del original, por lo que cabe esperar menos tokens aceptados en peticiones que el original rechazaba.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo editado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nu0p/DeepSeek-V4.1-Flash-1017-Abliterated
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Dequantizacion bf16 utilizada: https://huggingface.co/EnvLoop/DeepSeek-V4.1-Flash-1017-bf16
