# TheDrummer/Artemis-31B-v1.2-MTP

## Resumen

Artemis 31B v1.2 MTP es un *drafter* de predicción multi-token (MTP, *multi-token prediction*) desarrollado por TheDrummer como componente auxiliar para acelerar la inferencia de sus modelos Artemis 31B v1.2 y Spectre 37B v1. Los *drafters* MTP son modelos pequenos que proponen varios tokens candidatos por paso; el modelo principal los verifica en paralelo y acepta los que coinciden, lo que reduce el numero de pasos de decodificacion necesarios. Este drafter parte del drafter oficial de Google para Gemma 4 31B y se ha ajustado para que sus predicciones encajen con el estilo de escritura de Artemis.

La relevancia practica es directa: en las mediciones del autor con llama.cpp, Q8 GGUF y una RTX PRO 6000 de 96 GB, Artemis 31B v1.2 pasa de 44,2 tokens por segundo sin drafter a 102,4 tokens por segundo con este drafter (55,8 % de tokens propuestos aceptados), frente a 93,7 tokens por segundo con el drafter estandar de Google (47,9 % de aceptacion). Spectre 37B v1 sube de 37,1 a 85,2 tokens por segundo. El repo ocupa 2,8 GB e incluye pesos en formato Hugging Face (bf16) y GGUF en BF16, Q8_0 y Q4_0, con licencia Apache 2.0.

Es importante entender que este modelo no es un modelo generativo autonomo: no produce respuestas por si mismo, sino que se carga junto al modelo principal (`-md` en llama-server) y no modifica sus pesos ni su calidad de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de prediccion multi-token (MTP) derivado del drafter oficial de Gemma 4 31B; arquitectura interna no detallada |
| Parametros totales | No disponible (el recuento del repo no esta verificado y no debe inferirse) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo principal con el que se empareja) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_0 (en el repo); Q6_K, Q5_K_M, Q4_K_M generables desde BF16 con `llama-quantize` |
| Idiomas soportados | No disponibles (los del modelo principal Artemis 31B v1.2 / Spectre 37B v1) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) y GGUF (BF16, Q8_0, Q4_0) |

## Arquitectura y entrenamiento

El modelo es un drafter MTP: un modelo auxiliar de menor tamano que, dado el contexto y el token actual, propone hasta N tokens candidatos (en la configuracion recomendada, hasta 3 con `--spec-draft-n-max 3`). El modelo principal verifica esos candidatos en una sola pasada y acepta el prefijo coincidente, de modo que la decodificacion especulativa multiplica el throughput sin cambiar la distribucion de salida del modelo principal. El autor indica explicitamente que no altera el modelo principal.

El punto de partida es el drafter de Google para Gemma 4 31B (`google/gemma-4-31B-it-assistant`), afinado para que sus predicciones coincidan con la distribucion de Artemis 31B v1.2 y Spectre 37B v1. Los modelos base declarados son TheDrummer/Spectre-37B-v1, TheDrummer/Artemis-31B-v1.2 y google/gemma-4-31B-it-assistant. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Prediccion multi-token para decodificacion especulativa en llama.cpp (`--spec-type draft-mtp`).
- Emparejamiento especifico con Artemis 31B v1.2 y Spectre 37B v1; no esta pensado para otros modelos.
- Mayor ganancia en roleplay y escritura creativa; en codigo, matematicas y salida estructurada el rendimiento es aproximadamente igual al del drafter estandar de Google.
- No genera respuestas de forma autonoma ni soporta tool calling, agentes o vision por si mismo: esas capacidades dependen del modelo principal.
- Compatible con el ecosistema GGUF de llama.cpp; el repo incluye tambien pesos en safetensors para conversion o cuantizacion adicional.

## Casos de uso

- Aceleracion de inferencia local de Artemis 31B v1.2: cargar el drafter con `llama-server -m Artemis-31B-v1.2-Q8_0.gguf -md mtp-Artemis-31B-v1.2-Q8_0.gguf --spec-type draft-mtp --spec-draft-n-max 3 --spec-draft-ngl 999 --jinja` para pasar de 44,2 a 102,4 tokens por segundo en el hardware medido.
- Servidores de roleplay y escritura creativa: es el dominio donde la tasa de aceptacion (55,8 %) y la ganancia de velocidad son mayores, por lo que reduce la latencia percibida en respuestas largas.
- Despliegue de Spectre 37B v1 en produccion interactiva: con este drafter el modelo pasa de 37,1 a 85,2 tokens por segundo, mas del doble, con un coste de VRAM adicional de unos 0,5 GB en Q8_0.
- Optimizacion de coste en GPU de gama alta: al duplicar el throughput en una RTX PRO 6000 de 96 GB, se puede atender aproximadamente el doble de peticiones concurrentes con el mismo hardware.
- Cuantizacion a medida para entornos con VRAM limitada: generar Q6_K, Q5_K_M o Q4_K_M desde el BF16 con `llama-quantize` manteniendo una aceptacion de 55,1-55,5 % y velocidades de 102,4-102,8 tokens por segundo.
- Evaluacion comparativa de decodificacion especulativa: usar el drafter como referencia reproducible (25 prompts, primeros 400 tokens, greedy, Q8 GGUF) para medir el impacto de MTP en pipelines propios.

## Benchmarks y rendimiento

Resultados publicados por el autor: 25 prompts, primeros 400 tokens de cada respuesta, Q8 GGUF, llama.cpp, decodificacion greedy, hasta 3 tokens de borrador, una RTX PRO 6000 de 96 GB.

| Modelo principal | Drafter | Tokens aceptados | Tokens por segundo |
|---|---|---|---|
| Artemis 31B v1.2 | ninguno | n/a | 44,2 |
| Artemis 31B v1.2 | stock de Google | 47,9 % | 93,7 |
| Artemis 31B v1.2 | este drafter | 55,8 % | 102,4 |
| Spectre 37B v1 | ninguno | n/a | 37,1 |
| Spectre 37B v1 | stock de Google | 47,0 % | 78,7 |
| Spectre 37B v1 | este drafter | 53,8 % | 85,2 |

Rendimiento por cuantizacion del drafter (modelo principal Artemis 31B v1.2 Q8_0, mismo test):

| Cuantizacion | Tamano | Tokens aceptados | Diferencia vs Q8_0 | Tokens por segundo |
|---|---|---|---|---|
| BF16 | 0,955 GB | 55,8 % | 0,0 | 99,7 |
| Q8_0 | 0,515 GB | 55,8 % | n/a | 102,4 |
| Q6_K | 0,401 GB | 55,4 % | -0,3 | 102,8 |
| Q5_K_M | 0,377 GB | 55,5 % | -0,2 | 102,8 |
| Q4_K_M | 0,353 GB | 55,1 % | -0,7 | 102,4 |
| Q4_0 | 0,349 GB | 54,7 % | -1,1 | 102,4 |

## Requisitos de hardware

- VRAM adicional del drafter: 0,955 GB en BF16, 0,515 GB en Q8_0 (recomendado), 0,349 GB en Q4_0. Se suma a la VRAM del modelo principal.
- Hardware de referencia del autor: una RTX PRO 6000 de 96 GB con Artemis 31B v1.2 Q8_0 como modelo principal.
- El drafter se descarga en GPU con `--spec-draft-ngl 999`; la memoria del modelo principal domina el presupuesto total.
- Opciones de despliegue: llama.cpp (llama-server con `--spec-type draft-mtp`), que es el unico runtime documentado en la informacion disponible.
- Throughput medido: 102,4 tokens por segundo con Q8_0 y 99,7 con BF16 en el hardware de referencia; no se dispone de datos de latencia en otras GPU.
- No se han publicado mediciones en GPU de consumo (RTX 4090, etc.) en la informacion disponible.

## Comparativa con modelos similares

| Drafter | Modelo objetivo | Tokens aceptados (Artemis 31B v1.2) | Tokens por segundo | Tamano (Q8_0) | Licencia |
|---|---|---|---|---|---|
| Artemis 31B v1.2 MTP (este) | Artemis 31B v1.2, Spectre 37B v1 | 55,8 % | 102,4 | 0,515 GB | Apache 2.0 |
| Drafter stock de Google (Gemma 4 31B assistant) | Gemma 4 31B y finetunes | 47,9 % | 93,7 | No disponible | No disponible |
| Sin drafter (decodificacion estandar) | Cualquiera | n/a | 44,2 | n/a | n/a |

En Spectre 37B v1 la comparacion es 53,8 % / 85,2 tokens por segundo frente a 47,0 % / 78,7 del drafter stock y 37,1 sin drafter.

## Limitaciones y advertencias

- Especificidad: el drafter solo esta ajustado para Artemis 31B v1.2 y Spectre 37B v1. En Gemma 4 31B base y en finetunes no relacionados debe usarse el drafter stock de Google; en una prueba con otro finetune este drafter fue ligeramente peor que el stock.
- No es un modelo autonomo: no puede generar texto por si mismo y no mejora la calidad ni el conocimiento del modelo principal.
- Ganancia desigual por dominio: en codigo, matematicas y salida estructurada el rendimiento es aproximadamente igual al del drafter stock; la mejora se concentra en roleplay y escritura creativa.
- Los resultados publicados corresponden a un unico hardware (RTX PRO 6000 de 96 GB), Q8 GGUF, decodificacion greedy y hasta 3 tokens de borrador; no hay datos de otros entornos.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni cobertura idiomatica del drafter; dependen del modelo principal.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Gemma 4 31B del que deriva el drafter.
- El recuento de parametros del repo no esta verificado; no deben inferirse tamano de pesos ni requisitos de VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/TheDrummer/Artemis-31B-v1.2-MTP
- Modelo principal Artemis 31B v1.2: https://huggingface.co/TheDrummer/Artemis-31B-v1.2
- Modelo principal Spectre 37B v1: https://huggingface.co/TheDrummer/Spectre-37B-v1
- Modelo base del drafter: https://huggingface.co/google/gemma-4-31B-it-assistant
