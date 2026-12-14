# toriset/Qwen4-35B-A3B-v2-DFlash2-EXL3-3.0bpw

## Resumen

Qwen4-35B-A3B-v2-DFlash2-EXL3-3.0bpw es una cuantizacion EXL3 a 3.0 bits por peso de un modelo borrador (drafter) de decodificacion especulativa, derivado de RadixArk/Qwen4-35B-A3B-Dflash2, publicado por el usuario toriset. No es un modelo de lenguaje autonomo: es un componente auxiliar que propone tokens candidatos para acelerar la decodificacion de un modelo principal, en este caso el quant EXL3 a 2.0 bpw del mismo autor (toriset/Qwen4-35B-A3B-EXL3-2.0bpw-v2). El modelo base pertenece a la familia Qwen4 con arquitectura MoE de 35B parametros totales y 3B activos, segun la nomenclatura A3B.

El interes de esta publicacion es practico: reduce el borrador a 148,2 MB (3,00 bpw almacenados) frente a los 456,6 MB de la variante a 6.0 bpw, manteniendo una tasa de aceptacion practicamente identica (32,24 % frente a 32,85 %) y una velocidad de decodificacion de 311,5 tok/s frente a 309,0 tok/s en una RTX 4080 SUPER. El ahorro principal es de espacio en disco, no de VRAM.

Es relevante para quienes despliegan Qwen4-35B-A3B cuantizado con ExLlamaV3 y quieren anadir decodificacion especulativa sin penalizar el rendimiento. La calibracion esta ajustada estrictamente a un quant concreto, de modo que su uso con otros quants del mismo modelo puede degradar notablemente la aceptacion y la velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4, segun nomenclatura del modelo base); cuantizacion EXL3 |
| Parametros totales | 35B (modelo base); pesos del repo: 96.682.752 parametros |
| Parametros activos | 3B (modelo base, nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 3,0 bpw (3,00 bpw almacenados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base RadixArk/Qwen4-35B-A3B-Dflash2 es un borrador de decodificacion especulativa construido sobre la familia Qwen4, con arquitectura MoE de 35B parametros totales y 3B activos. Este repositorio no contiene el modelo completo, sino una cuantizacion EXL3 del borrador a 3,0 bits por peso, generada con la libreria exllamav3. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica relevante es el propio mecanismo DFlash2 de decodificacion especulativa: el borrador propone tokens que el modelo principal verifica en paralelo, acelerando la generacion. La cuantizacion EXL3 a 3,0 bpw reduce el borrador a 148,2 MB. Segun la model card, el modelo esta calibrado estrictamente para el quant toriset/Qwen4-35B-A3B-EXL3-2.0bpw-v2; con otros quants del mismo modelo la aceptacion del borrador puede caer de forma significativa. Para ExLlamaV3 1.7.0 estandar es necesario ejecutar `python unpack.py ./expanded` en la carpeta descargada (requiere PyTorch y safetensors) y usar `./expanded` como borrador DFlash2; tambien es compatible directamente con un loader exl3x que reconozca el selector Q3.

## Capacidades

- Decodificacion especulativa: actua como drafter para acelerar la generacion del modelo principal Qwen4-35B-A3B cuantizado en EXL3.
- Generacion de tokens candidatos con verificacion posterior por el modelo objetivo.
- Integracion con ExLlamaV3 (via unpack.py) y con loaders exl3x compatibles con el selector Q3.
- No es un modelo autonomo: no genera texto de forma independiente ni soporta tool calling, agentes o razonamiento multi-paso por si mismo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan modos especiales (thinking, vision, audio) para este artefacto.

## Casos de uso

- Aceleracion de inferencia en produccion: desplegar Qwen4-35B-A3B-EXL3-2.0bpw-v2 con este borrador para elevar el throughput de decodificacion hasta 311,5 tok/s en una RTX 4080 SUPER, reduciendo coste por token en servicios de generacion de texto.
- Despliegue en estaciones de trabajo con VRAM limitada: al ocupar solo 148,2 MB, el borrador deja casi intacto el presupuesto de VRAM para el modelo principal y el cache KV, algo critico en GPUs de 16 GB.
- Servicios de chat de baja latencia: la decodificacion especulativa reduce el tiempo hasta el primer token completado en flujos conversacionales multi-turno servidos con ExLlamaV3.
- Distribucion de artefactos en pipelines CI/CD: el tamano reducido (148,2 MB frente a 456,6 MB del borrador a 6.0 bpw) simplifica el versionado y la descarga de imagenes de contenedor en entornos de despliegue automatizado.
- Evaluacion comparativa de borradores: usar esta build y la K6 para medir aceptacion y velocidad en un hardware concreto antes de fijar la configuracion de produccion.
- Entornos de investigacion en decodificacion especulativa: estudiar el efecto del nivel de cuantizacion del drafter (3,0 frente a 6,0 bpw) sobre la tasa de aceptacion con un modelo objetivo fijo.

## Benchmarks y rendimiento

Datos publicados en la model card (RTX 4080 SUPER, exl3x, 84 peticiones muestreadas por build, excluyendo prompts de calibracion):

| Borrador sobre v2 | Tamano | Decodificacion (tok/s) | Aceptacion |
|---|---:|---:|---:|
| Esta build (3.0 bpw) | 148,2 MB | 311,5 | 32,24 % |
| K6 (6.0 bpw) | 456,6 MB | 309,0 | 32,85 % |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible, lo cual es coherente con la naturaleza del artefacto: es un borrador, no un modelo evaluable de forma independiente.

## Requisitos de hardware

- VRAM estimada: aproximadamente 148,2 MB adicionales sobre el modelo principal; el ahorro frente a la variante de 6.0 bpw es de disco, no de VRAM, segun la model card.
- GPU recomendadas: RTX 4080 SUPER es la referencia medida; cualquier GPU capaz de ejecutar el modelo principal Qwen4-35B-A3B-EXL3-2.0bpw-v2 con ExLlamaV3.
- Cabe en GPU de consumo: si, siempre que el modelo principal y su cache KV quepan; el borrador apenas anade huella.
- Opciones de despliegue: ExLlamaV3 (1.7.0 con unpack.py) y loaders exl3x con soporte del selector Q3.
- Latencia y throughput: 311,5 tok/s de decodificacion y 32,24 % de aceptacion en la configuracion medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decodificacion (tok/s) | Aceptacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Esta build (3.0 bpw) | 96.682.752 pesos | no disponible | 311,5 | 32,24 % | Apache 2.0 | Hugging Face |
| toriset/Qwen4-35B-A3B-DFlash2-EXL3-6.0bpw (K6) | no disponible | no disponible | 309,0 | 32,85 % | Apache 2.0 | Hugging Face |

No se dispone de informacion sobre otros borradores comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje autonomo: solo funciona como borrador de decodificacion especulativa junto a un modelo objetivo compatible.
- Calibrado estrictamente para toriset/Qwen4-35B-A3B-EXL3-2.0bpw-v2; con otros quants la aceptacion y la velocidad pueden degradarse de forma notable.
- Requiere un loader compatible (exl3x con selector Q3) o el paso previo de unpack.py con ExLlamaV3 1.7.0; el flujo estandar no lo consume directamente.
- Sin datos publicados sobre sesgos, tasas de alucinacion o cobertura idiomatica; al no generar texto de forma autonoma, estos riesgos recaen en el modelo principal.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y del quant objetivo.
- El rendimiento medido corresponde a un unico hardware (RTX 4080 SUPER) y a 84 peticiones muestreadas; la extrapolacion a otros entornos no esta garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/toriset/Qwen4-35B-A3B-v2-DFlash2-EXL3-3.0bpw
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Quant objetivo calibrado: https://huggingface.co/toriset/Qwen4-35B-A3B-EXL3-2.0bpw-v2
- Variante K6 a 6.0 bpw: https://huggingface.co/toriset/Qwen4-35B-A3B-DFlash2-EXL3-6.0bpw
