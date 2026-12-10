# udgamlabs/Vemana-Checkpoints

## Resumen

Vemana-Checkpoints es un repositorio de doce puntos de control (checkpoints) intermedios y finales del entrenamiento de Vemana-Base, un modelo de lenguaje base de 278 millones de parametros entrenado desde cero para telugu por Udgam Labs, un laboratorio de investigacion independiente. El entrenamiento cubrio 12.000 millones de posiciones de token en una sola GPU H100 durante aproximadamente 16 horas, entre el 26 y el 27 de octubre de 2026. Cada carpeta del repositorio es un modelo completo de Hugging Face con su tokenizer, de modo que puede cargarse y evaluarse de forma independiente.

El interes de este repositorio no esta en el modelo final (que se publica por separado como Vemana-Base), sino en la trazabilidad del proceso: permite estudiar como evoluciona la calidad de un modelo de lenguaje a lo largo del entrenamiento mediante una metrica de bits por byte sobre texto fresco, con doce instantaneas que van del 1,2 % al 100 % del recorrido. La tabla publicada muestra que la mejora se concentra en la fase final de enfriamiento (cool-down): los checkpoints estables se estancan alrededor de 0,398 bits por byte entre el 40 % y el 70 % del entrenamiento, y el ultimo 20 % baja hasta 0,361.

Se trata de un modelo base, sin ajuste por instrucciones ni alineamiento de seguridad: continua texto, no responde preguntas. Su contexto es de 1.024 tokens y su licencia es Apache-2.0. Es relevante ahora como material de investigacion reproducible sobre dinamica de entrenamiento en lenguas de bajos recursos, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (clase `Gemma4ForCausalLM`) |
| Parametros totales | 278 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | pesos publicados en float32; no se documentan variantes GGUF/AWQ/GPTQ |
| Idiomas soportados | telugu (te) |
| Licencia | Apache-2.0 (Copyright 2026 Udgam Labs LLP) |
| Formato de pesos | safetensors, float32, con tokenizer incluido en cada subcarpeta |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 278 millones de parametros, implementado en la clase `Gemma4ForCausalLM` de la libreria `transformers`. El modelo se entreno desde cero (trained-from-scratch), sin inicializacion desde pesos preentrenados, sobre un corpus de texto en telugu. El entrenamiento consumio 12.000 millones de posiciones de token en una unica GPU H100 en unas 16 horas, lo que da un throughput aproximado de 208.000 posiciones de token por segundo.

El repositorio documenta doce checkpoints, cada uno con su fichero `fresh.json` (puntuaciones por pagina) y `train_state.json` (paso, ajustes del schedule y texto generado en ese punto). La metrica de evaluacion es bits por byte sobre 416 paginas de texto fresco de septiembre y octubre de 2026, con un script y un conjunto de paginas identicos a los de la model card de Vemana-Base. No se documentan en la informacion disponible detalles sobre composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion y continuacion de texto en telugu: el modelo completa secuencias a partir de un prefijo.
- Modelo base sin ajuste instruccional: no sigue instrucciones, no responde preguntas y no mantiene dialogos.
- Sin modo de razonamiento explicito ni etiquetas think.
- Sin soporte documentado de tool calling ni function calling.
- Sin capacidades de agente ni razonamiento multi-paso.
- Sin capacidades de vision ni audio.
- Multilinguismo limitado al telugu; no se documenta competencia en otras lenguas.
- Checkpoints intermedios utilizables para analisis de dinamica de entrenamiento y ablaciones.

## Casos de uso

- Investigacion sobre dinamica de entrenamiento: comparar los doce checkpoints con la misma metrica de bits por byte permite estudiar cuando emerge la calidad y cuanto aporta la fase de enfriamiento; es el uso principal del repositorio.
- Reproduccion de curvas de escalado en lenguas de bajos recursos: el par (posiciones de token, bits por byte) de la tabla sirve como punto de referencia empirico para modelos de menos de 1.000 millones de parametros en telugu.
- Experimentos de destilacion: usar el checkpoint final o los intermedios como profesor o alumno en pipelines de compresion hacia modelos mas pequenos para telugu.
- Fine-tuning supervisado para tareas concretas de telugu: partir de Vemana-Base o de un checkpoint intermedio y anadir una cabeza de clasificacion o un ajuste instruccional ligero para tareas como etiquetado morfologico o correccion ortografica.
- Generacion de texto sintetico para aumento de datos: producir continuaciones de texto en telugu para ampliar corpus de entrenamiento de otros modelos, con revision humana por el riesgo de alucinacion.
- Analisis de estabilidad del entrenamiento: los ficheros `train_state.json` y `fresh.json` permiten auditar el schedule, detectar mesetas y correlacionar ajustes de hiperparametros con la metrica final.
- Evaluacion comparativa de metricas: el repositorio facilita replicar la comparacion con Sarvam-1 y Qwen3.5-0.8B sobre las mismas paginas y el mismo script.

## Benchmarks y rendimiento

Los unicos datos publicados son las puntuaciones de bits por byte sobre 416 paginas de texto fresco (septiembre-octubre de 2026), donde menor es mejor:

| Checkpoint | Paso | Posiciones de token | Bits por byte |
|---|---|---|---|
| m010-step-002289 | 2.289 | 1,2B | 0,420 |
| m020-step-004578 | 4.578 | 2,4B | 0,414 |
| stable-025-step-005722 | 5.722 | 3,0B | 0,405 |
| gate-step-005722 | 5.722 | 3,0B | 0,383 |
| m030-step-006866 | 6.866 | 3,6B | 0,406 |
| m040-step-009155 | 9.155 | 4,8B | 0,400 |
| m050-step-011444 | 11.444 | 6,0B | 0,398 |
| m060-step-013733 | 13.733 | 7,2B | 0,398 |
| m070-step-016022 | 16.022 | 8,4B | 0,398 |
| m080-step-018310 | 18.310 | 9,6B | 0,393 |
| m090-step-020599 | 20.599 | 10,8B | 0,371 |
| final-step-022888 | 22.888 | 12,0B | 0,361 |

Comparaciones publicadas en la model card:

| Modelo | Parametros | Bits por byte (sep-oct) | Bits por byte (jul-ago) |
|---|---|---|---|
| Vemana-Base | 278M | 0,361 | 0,385 |
| Sarvam-1 | 2,5B | 0,356 | 0,365 |

En pruebas de conocimiento y razonamiento el modelo queda a nivel de azar, igual que la mayoria de modelos abiertos de menos de 1.000 millones de parametros evaluados por el autor. Qwen3.5-0.8B obtiene mejores resultados en las formas de letras de Belebele (35,6 %) y MILU (31,1 %). No se publican resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 1,1 GB solo para pesos (278 millones de parametros), mas overhead de activaciones y KV cache; en la practica conviene reservar 2-3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; una H100 o A100 esta sobredimensionada para inferencia, aunque fue la unidad usada en entrenamiento.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o mas.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (formato nativo del repositorio); no se documentan pesos GGUF para llama.cpp u Ollama, ni configuracion para vLLM o TGI, aunque al ser un modelo de la clase `Gemma4ForCausalLM` podria adaptarse.
- Latencia y throughput: no disponibles. Como referencia, el entrenamiento proceso unas 208.000 posiciones de token por segundo en una H100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Bits por byte (sep-oct) |
|---|---|---|---|---|---|
| Vemana-Base | 278M | 1.024 | Apache-2.0 | Base, telugu, from-scratch | 0,361 |
| Sarvam-1 | 2,5B | no disponible | no disponible | Base, telugu | 0,356 |
| Qwen3.5-0.8B | 800M | no disponible | no disponible | Base multilingue | no disponible (mejor en Belebele y MILU) |

Sarvam-1, con aproximadamente nueve veces mas parametros, iguala a Vemana en las paginas de septiembre-octubre y lo supera en las de julio-agosto, lo que sugiere que el tamano del modelo sigue siendo el factor dominante en esta franja. Qwen3.5-0.8B, pese a ser mas pequeno que Sarvam-1, supera a Vemana en pruebas de conocimiento y razonamiento en formato de letras.

## Limitaciones y advertencias

- Modelos mas grandes rinden mejor: Sarvam-1 (2,5B) iguala o supera a Vemana con nueve veces mas parametros.
- Las pruebas de conocimiento y razonamiento estan a nivel de azar, como en la mayoria de modelos abiertos de menos de 1.000 millones de parametros.
- Alucinacion documentada: al continuar "తెలుగు భాష" afirmo que el Dia del Idioma Telugu se celebra el 21 de septiembre, cuando es el 29 de agosto.
- Perdida de coherencia en generaciones largas: un prompt de cuento corto deriva en la repeticion de la misma frase sobre un granjero y una vaca con variaciones menores.
- Solo modelo base: continua texto, no responde preguntas ni sigue peticiones, y no tiene ajuste de seguridad.
- Contexto de solo 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno.
- Los checkpoints anteriores al final son mas debiles; la mayor parte de la mejora llega en el enfriamiento final.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de alineamiento y la tasa de alucinacion desaconsejan su despliegue directo en produccion sin fine-tuning y filtros.
- Idioma limitado al telugu; no se documenta competencia en castellano ni en otras lenguas.
- No se documentan sesgos especificos del corpus de entrenamiento en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/udgamlabs/Vemana-Checkpoints
- Modelo final Vemana-Base: https://huggingface.co/udgamlabs/Vemana-Base
- Pagina del modelo en Udgam Labs: https://udgamlabs.com/models/vemana
- Notas de investigacion: https://udgamlabs.com/research/vemana
- Retransmision del entrenamiento: https://udgamlabs.com/live/vemana
- Sitio del laboratorio: https://udgamlabs.com
