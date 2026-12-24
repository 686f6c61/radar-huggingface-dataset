# Polydim-Einsof/einsof2-eurollm-9b-stiefel-gguf

## Resumen

`einsof2-eurollm-9b-stiefel-gguf` es un repositorio de cuantizaciones GGUF independientes del modelo `utter-project/EuroLLM1.5-9B-SFT`, un transformer de 9.152.319.488 parámetros (9,15 mil millones) compuesto por 16 modelos y publicado por el consorcio Utter Project como parte del esfuerzo europeo por modelos lingüísticos abiertos en lenguas europeas.

El repositorio lo mantiene el usuario Polydim-Einsof, quien distribuye dos variantes cuantizadas (Q4_K_M y Q8_0) listas para ejecutarse con `llama.cpp` y ecosistemas compatibles como Ollama, LM Studio y Text Generation WebUI. Se trata, por tanto, de una redistribución ejecutable de un modelo base de tipo generativo conversacional, no de una nueva arquitectura entrenada desde cero.

Su relevancia ahora es logística: permite ejecutar un modelo de escala 9B en hardware de consumo sin necesidad de GPUs de datacenter. No obstante, la propia model card del repositorio advierte de que no hay benchmarks de valores held-out post-merge comparados con el modelo base sin modificar, por lo que cualquier mejora derivada del ajuste fino debe considerarse no verificada hasta que se publique un registro de evaluación reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo de decodificacion, familia de peso indicada como `qwen` en la model card |
| Parametros totales | 9.152.319.488 (aproximadamente 9,15 mil millones) |
| Parametros activos | no disponible (el modelo no es MoE segun los metadatos del Hub) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF: Q4_K_M (5,20 GiB) y Q8_0 (9,06 GiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es `utter-project/EuroLLM1.5-9B-SFT`, que pertenece a la familia de pesos etiquetada como `qwen` segun la documentacion del propio repositorio. Es un transformer de decodificacion con 9.152.319.488 parametros, y la variante distribuida aqui es un modelo de chat (SFT, supervised fine-tuning) orientado a generacion de texto conversacional. El repositorio `einsof2-eurollm-9b-stiefel-gguf` aplica cuantizacion GGUF sobre esos pesos, produciendo binarios de 5,20 GiB en Q4_K_M y 9,06 GiB en Q8_0.

Las etiquetas del repositorio incluyen `stiefel-manifold` y `polydim-einsof`, y la model card menciona un directorio `qlora_2027_core/` para integracion downstream, asi como un adaptador complementario en un repositorio separado (`Polydim-Einsof/einsof2-eurollm-9b-stiefel-adapter`). Sin embargo, no se detalla el procedimiento de ajuste fino, los datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La propia model card declara que `peft_loadable=false` y `repo_type=GGUF_QUANTIZED`, y advierte de que los deltas de evaluación sobre el modelo base no se han publicado en este repositorio. No se dispone de informacion sobre el dato de tokens de entrenamiento del modelo base, la composicion multilingue del corpus ni innovaciones tecnicas como decodificacion especulativa o atencion lineal; todos ellos quedan como no disponibles a partir de la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva en modo conversacional (pipeline `text-generation`, tag `conversational`).
- Inferencia local mediante `llama.cpp`, Ollama, LM Studio y Text Generation WebUI, segun la model card.
- Dos variantes cuantizadas de compromiso entre huella de memoria y calidad: Q4_K_M (5,20 GiB) y Q8_0 (9,06 GiB).
- No se documenta soporte para vision, audio ni modalidades multimodales.
- No se documenta soporte de tool calling o function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta un modo de razonamiento o etiquetas think.
- Las capacidades multilingues no estan detalladas en la informacion disponible, aunque el nombre del modelo base apunta a EuroLLM, un proyecto orientado a lenguas europeas.

## Casos de uso

- Generacion de texto conversacional en local: el modelo puede servirse como endpoint compatible con Ollama o LM Studio mediante la variante Q4_K_M de 5,20 GiB, lo que permite ejecutar un modelo de 9B en GPUs de consumo.
- Prototipado de aplicaciones NLG: con `llama-cli` y el binario Q4_K_M, un desarrollador puede construir un prototipo de asistente de escritura en un portatil con GPU de 8-12 GB.
- Incrustacion en herramientas de escritorio: la integracion con `llama.cpp` y la licencia Apache-2.0 permiten distribuir el modelo dentro de aplicaciones ofimaticas o IDE sin restricciones de redistribucion derivadas de la licencia base.
- Experimentacion con adaptadores: la model card indica que existe un repositorio de adaptador separado (`Polydim-Einsof/einsof2-eurollm-9b-stiefel-adapter`); los investigadores pueden emplearlo para explorar ajuste fino sobre el modelo base.
- Evaluacion comparativa de cuantizaciones: las dos variantes (Q4_K_M y Q8_0) permiten medir la degradacion de calidad frente a la huella de memoria en un mismo modelo base.
- Procesamiento de texto sin envio a la nube: la ejecucion local con `llama.cpp` hace posible usar el modelo en entornos con requisitos de privacidad, sujeto a las limitaciones de calidad no verificadas.

Advertencia: la model card no valida mejoras sobre el modelo base; los casos anteriores se describen a partir del formato y la compatibilidad declarados, no de ganancias de rendimiento confirmadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte explicitamente de que los deltas de evaluacion post-merge sobre el modelo base sin modificar no estan publicados en el repositorio y que cualquier ganancia atribuida al ajuste fino debe considerarse no verificada hasta que se publique un registro de evaluacion reproducible.

## Requisitos de hardware

- Huella de pesos: 5,20 GiB para Q4_K_M y 9,06 GiB para Q8_0, sin contar KV cache ni overhead del runtime.
- VRAM estimada para inferencia: en Q4_K_M alrededor de 6-7 GiB en escenarios de contexto moderado; en Q8_0 alrededor de 10-11 GiB. Las cifras dependen de la longitud de contexto, no disponible en la informacion proporcionada.
- GPU de consumo: cabe en tarjetas de 8 GB con Q4_K_M y en tarjetas de 12 GB o superiores con Q8_0; queda fuera de GPUs de menos de 8 GB en la cuantizacion Q4_K_M.
- GPU de datacenter: cualquier GPU con 16 GB o mas (A100 40/80 GB, H100 80 GB, L40S 48 GB) ejecuara ambas cuantizaciones con margen amplio; no se han publicado mediciones de latencia o throughput.
- Opciones de despliegue declaradas: `llama.cpp`, Ollama, LM Studio y Text Generation WebUI. La model card cita el tag `endpoints_compatible` del Hub, por lo que el repo esta marcado como compatible con endpoints gestionados, aunque no se especifican detalles.
- Latencia y throughput estimados: no disponible; no se han publicado valores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento publicado |
|---|---|---|---|---|---|
| `Polydim-Einsof/einsof2-eurollm-9b-stiefel-gguf` | 9,15B | no disponible | Apache-2.0 | GGUF (Q4_K_M, Q8_0) | no disponible |
| `utter-project/EuroLLM1.5-9B-SFT` (modelo base) | no disponible en esta ficha | no disponible | no disponible en esta ficha | safetensors (según modelo base) | no disponible en esta ficha |
| `Polydim-Einsof/einsof2-eurollm-9b-stiefel-adapter` (adaptador citado) | n/a (adaptador) | no disponible | no disponible en esta ficha | adaptador | no disponible |

El modelo base asumible comparte la misma familia (`qwen` segun la model card) y el mismo conteo de parametros. No se dispone de datos comparativos con otros modelos de escala 9B (por ejemplo, de la familia Qwen o Llama) a partir de la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado benchmarks propios del repositorio ni deltas frente al modelo base; la model card declara explicitamente que las ganancias del ajuste fino estan sin verificar.
- El modelo base SFT podria presentar sesgos heredados del preentrenamiento (sesgos de genero, nacionalidad y estereotipos comunes en modelos conversacionales); no se han documentado mitigaciones en este repositorio.
- Riesgo de alucinacion: no existen mediciones publicadas de fidelidad factual o de tasa de alucinacion en este repositorio; se debe tratar como modelo generativo no verificado en produccion.
- Idiomas soportados no documentados en la model card; aunque el nombre del modelo base remite a EuroLLM, no se puede confirmar la cobertura de lenguas europeas sin documentacion adicional.
- Contexto no disponible: se desconoce la longitud maxima de contexto, lo cual impide recomendar el modelo para tareas que dependan de ventanas largas.
- Restricciones de licencia: la licencia del repo es Apache-2.0; el uso comercial debe atenerse a dicha licencia y a la licencia del modelo base, no recogida en la informacion proporcionada.
- el repositorio incluye codigo auxiliar (`qlora_2027_core/`) y referencias a rutado de tipo "telepathy routing via PMTP" sin descripcion tecnica en la model card, por lo que no se puede validar su funcionamiento ni su utilidad.
- La ultima actualizacion del repositorio es del 2026-12-23, y la model card recoje un aviso de honestidad y verificacion de merge con esa misma fecha; conviene revisar si esta version sustituye a la publicada el 2026-11-19.
- El autor se declara investigacion independiente (`POLYDIM-EinsofOS Research Initiative`, Ariel Garcia Traba), sin afiliacion institucional conocida en la informacion proporcionada.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Polydim-Einsof/einsof2-eurollm-9b-stiefel-gguf
- Modelo base: https://huggingface.co/utter-project/EuroLLM1.5-9B-SFT
- Repositorio de adaptador citado: https://huggingface.co/Polydim-Einsof/einsof2-eurollm-9b-stiefel-adapter
- Otros enlaces (papers, blogs, demos, repos de codigo): no disponibles en la informacion proporcionada.
