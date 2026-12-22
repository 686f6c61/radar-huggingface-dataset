# oneiron-dev/afterglow-dflash-drafter

## Resumen

`afterglow-dflash-drafter` es un modelo borrador (drafter) de decodificacion especulativa desarrollado por oneiron-dev para acelerar la inferencia de Muse Glimmer 30B, el modelo asistente de 30.000 millones de parametros de meta-models. No es un modelo conversacional autonomo: su funcion es proponer bloques de tokens candidatos que el modelo objetivo verifica en un solo paso, reduciendo el numero de pasos de decodificacion necesarios. Con 2.555.985.152 parametros, es un transformer pequeno derivado del drafter original de Meta y reentrenado sobre respuestas propias de Glimmer en prompts de asistente personal.

El interes practico del modelo es acotado pero claro: esta pensado para quienes han hecho fine-tuning de Muse Glimmer 30B y quieren un drafter que puedan reentrenar para que se ajuste a su propio dominio. En las mediciones del autor (25 prompts reservados, un usuario, decodificacion greedy, una RTX 4090), el par Glimmer + drafter alcanza 81,2 tok/s frente a 51,3 tok/s de Glimmer solo, es decir, 1,58x de aceleracion, ligeramente por debajo del 1,62x del drafter oficial de Meta. El repositorio incluye pesos en safetensors (BF16) para seguir entrenando y una version GGUF Q4_K_M lista para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador para decodificacion especulativa DFlash (base: drafter de Muse Glimmer 30B) |
| Parametros totales | 2.555.985.152 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo objetivo; el ejemplo de llama-server usa `-c 8192`) |
| Tipos de cuantizacion | GGUF Q4_K_M (fichero `dflash-tuned-lr2e-05-Q4_K_M.gguf`); checkpoint BF16 en safetensors para entrenamiento |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0, sujeta ademas a la Muse Glimmer Usage Policy |
| Formato de pesos | safetensors (BF16) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa de tipo DFlash: un transformer de 2.555.985.152 parametros que se ejecuta junto al modelo objetivo (Muse Glimmer 30B) y propone hasta 15 tokens por paso (`--spec-draft-n-max 15`). Glimmer verifica el bloque propuesto en una unica pasada y conserva el prefijo de tokens con el que coincide, de modo que cada paso de verificacion produce varios tokens aceptados en lugar de uno.

El entrenamiento parte del drafter oficial de Meta (`meta-models/Muse-Glimmer-30B-assistant`) y lo reentrena sobre respuestas generadas por Glimmer en prompts de asistente personal. El autor documenta dos rondas: la primera, con learning rate 2e-5 (de ahi el nombre del fichero `dflash-tuned-lr2e-05`), empata con el drafter de Meta en turnos cortos de asistente y rinde peor en chat publico largo; la segunda, entrenada sobre trafico real servido por el agente Afterglow, supera al drafter de Meta en ese trafico concreto (2,85x frente a 2,59x). No se detalla la composicion exacta del dataset, el numero de tokens de entrenamiento ni si se aplico RLHF o DPO. El codigo de entrenamiento esta en el repositorio `oneiron-dev/afterglow`.

## Capacidades

- Decodificacion especulativa: genera bloques candidatos de hasta 15 tokens para verificacion por Muse Glimmer 30B.
- Compatibilidad con llama.cpp mediante `--spec-type draft-dflash` (requiere un build con esa opcion; el autor uso el commit `69f201a`).
- Reentrenamiento: los pesos BF16 en safetensors permiten seguir afinando el drafter sobre el trafico o el dominio de un Glimmer previamente ajustado.
- No es un modelo generativo autonomo: no produce respuestas finales, no hace razonamiento ni tool calling por si mismo, y no debe usarse sin el modelo objetivo.
- No dispone de capacidades multimodales; el ejemplo de despliegue incluye `--no-mmproj`.
- Idiomas soportados: no disponibles (heredados implicitamente del modelo objetivo, sin datos publicados).

## Casos de uso

- Aceleracion de inferencia de Muse Glimmer 30B en local: el drafter se carga junto a Glimmer en llama.cpp y reduce la latencia de decodificacion de 51,3 a 81,2 tok/s en una RTX 4090 con greedy decoding, lo que mejora la experiencia en asistentes interactivos de un solo usuario.
- Base para reentrenamiento en dominios propios: si se ha hecho fine-tuning de Glimmer para un dominio concreto (soporte tecnico, documentacion interna, codigo), este drafter sirve como punto de partida entrenable con el codigo de `oneiron-dev/afterglow` para que las propuestas se ajusten a la distribucion de salida del modelo ajustado.
- Despliegue en estaciones de trabajo con una sola GPU consumer: al ser un drafter cuantizado a Q4_K_M, el coste adicional de memoria es reducido frente al modelo de 30B objetivo, y la ganancia de velocidad se obtiene sin cambiar el hardware.
- Prototipado de pipelines de decodificacion especulativa: util para equipos que quieran evaluar el impacto real de DFlash en su carga de trabajo antes de invertir en un drafter propio o en el drafter oficial de Meta.
- Servicio de asistente personal con turnos cortos: segun las mediciones del autor, el drafter empata con el de Meta en turnos cortos de asistente, por lo que es una alternativa valida en ese regimen de interaccion.
- Investigacion sobre adaptacion de drafters: permite estudiar como cambia la tasa de aceptacion de propuestas al especializar el drafter sobre el trafico de un agente concreto, con resultados comparables publicados (1,58x frente a 1,62x en el mismo banco de pruebas).

## Benchmarks y rendimiento

Mediciones publicadas por el autor: 25 prompts reservados, un usuario, decodificacion greedy, una RTX 4090 a 400 W, llama.cpp commit `69f201a`, modelo objetivo `Muse-Glimmer-30B-KQuant-17GB-Q4_K_M.gguf`.

| Metrica | Glimmer solo | Glimmer + este drafter | Glimmer + drafter de Meta |
|---|---|---|---|
| Velocidad de decodificacion (tok/s) | 51,3 | 81,2 | No disponible en tok/s |
| Aceleracion frente a Glimmer solo | 1,00x | 1,58x | 1,62x |
| Aceleracion en trafico del agente Afterglow (ronda 20261103) | No disponible | 2,85x | 2,59x |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor advierte que las cifras de 2,85x y 1,58x corresponden a cargas de trabajo distintas y no son comparables entre si, y que las mediciones se hicieron con un solo usuario.

## Requisitos de hardware

- VRAM estimada: el autor indica que el drafter debe residir en GPU junto a Glimmer y que no registro el consumo de memoria exacto. Con 2.555.985.152 parametros, el fichero Q4_K_M ocupa del orden de 1,5-2 GB adicionales; el checkpoint BF16 completo rondaria los 5 GB, aunque el tamano total del repo (62,5 GB) incluye otros artefactos.
- GPU recomendadas: el autor valido el par sobre una RTX 4090 (24 GB). El modelo objetivo de 30B en Q4_K_M ocupa aproximadamente 17 GB, por lo que una GPU de 24 GB es el minimo practico para el par completo.
- Cabe en GPU consumer: si, en tarjetas de 24 GB o superiores (RTX 3090, RTX 4090) con el modelo objetivo cuantizado a Q4_K_M y `-ngl 99` para volcar todas las capas a GPU.
- Opciones de despliegue: llama.cpp / llama-server con `--spec-type draft-dflash` (requiere un build que incluya esa opcion, commit `69f201a` en las pruebas del autor). No se documentan soportes para vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput estimados: 81,2 tok/s con el drafter frente a 51,3 tok/s sin el, en una RTX 4090 y con un solo usuario. El autor senala que, para servir a varios usuarios, la decodificacion por lotes puede ser mas rapida que el drafting.

## Comparativa con modelos similares

| Modelo | Parametros | Funcion | Aceleracion medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| afterglow-dflash-drafter (este) | 2.555.985.152 | Drafter DFlash para Muse Glimmer 30B, reentrenable | 1,58x (25 prompts, 1 usuario); 2,85x en trafico Afterglow | Apache-2.0 + Muse Glimmer Usage Policy | Hugging Face, safetensors y GGUF |
| Drafter oficial de Meta (`meta-models/Muse-Glimmer-30B-assistant`) | No disponible | Drafter general para Muse Glimmer 30B | 1,62x en el mismo banco; 2,59x en trafico Afterglow | No disponible en la informacion proporcionada | Hugging Face |
| DFlash2 drafter de oneiron-dev (`oneiron-dev/Muse-Glimmer-30B-DFlash2-GGUF`) | No disponible | Drafter alternativo para Glimmer orientado a velocidad | No disponible (medido en otros prompts, no comparable) | No disponible en la informacion proporcionada | Hugging Face, GGUF |

## Limitaciones y advertencias

- Exclusivo para Muse Glimmer 30B: no funciona con otros modelos objetivo.
- Fidelidad de salida: con el drafter activado, el texto de Glimmer coincidio con su salida sin drafting en solo 14 de 25 prompts de prueba, incluso con decodificacion greedy. El drafter de Meta produjo la misma salida que este en los 25. El autor no ha descartado un fallo en la verificacion de propuestas del build de llama.cpp; si se necesita exactamente el texto que Glimmer genera por si solo, no debe usarse drafting.
- Rendimiento dependiente de la carga: empata con el drafter de Meta en turnos cortos de asistente y rinde peor en chat publico largo. Las ganancias de 2,85x corresponden a una carga distinta (trafico del agente Afterglow) y no son extrapolables.
- Un solo usuario: las mediciones se hicieron con un usuario cada vez; en servicio multiusuario la decodificacion por lotes puede superar al drafting.
- Restricciones de licencia: Apache-2.0 con la obligacion adicional de cumplir la Muse Glimmer Usage Policy; Muse Glimmer no esta destinado a menores de 18 anos.
- Memoria no medida: se desconoce el consumo exacto de VRAM del par, por lo que hay que verificar que la GPU tenga espacio antes de desplegar.
- Requiere un build especifico de llama.cpp con `--spec-type draft-dflash`; no hay soporte documentado en otros motores de inferencia.
- Sesgos y alucinaciones: no hay informacion publicada sobre sesgos del drafter; al no generar respuestas finales, el riesgo de alucinacion recae en el modelo objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/afterglow-dflash-drafter
- Metadatos de la release en JSON: https://huggingface.co/oneiron-dev/afterglow-dflash-drafter/resolve/main/oneiron-release.json
- Politica de uso de Muse Glimmer: https://huggingface.co/oneiron-dev/afterglow-dflash-drafter/blob/main/USAGE_POLICY.md
- Drafters de la ronda 20261103: https://huggingface.co/oneiron-dev/afterglow-dflash-drafter/tree/main/20261103
- Codigo de entrenamiento (repositorio afterglow): https://github.com/oneiron-dev/afterglow
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Drafter oficial de Meta: https://huggingface.co/meta-models/Muse-Glimmer-30B-assistant
- DFlash2 drafter de oneiron-dev: https://huggingface.co/oneiron-dev/Muse-Glimmer-30B-DFlash2-GGUF
- GGUF de Muse Glimmer 30B: https://huggingface.co/meta-models/Muse-Glimmer-30B-GGUF
