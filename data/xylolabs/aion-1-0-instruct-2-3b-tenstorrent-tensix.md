# Xylolabs/Aion-1.0-Instruct-2.3B-Tenstorrent-Tensix

## Resumen

Aion-1.0-Instruct-2.3B-Tenstorrent-Tensix es una version cuantizada en block-floating-point (BFP) del modelo instructivo microsoft/Aion-1.0-Instruct-2.3B, publicada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent (arquitectura Tensix). El paquete contiene pesos safetensors en BF16 cuyas matrices lineales cuantizadas caen de forma bit-exacta en la rejilla de los formatos nativos `ttnn.bfloat4_b` y `ttnn.bfloat8_b` de TT-NN, lo que permite cargarlos directamente en el stack tt-metal sin conversion adicional.

Se ofrecen dos variantes: BFP4 (MLP y expertos en `bfloat4_b`, atencion en `bfloat8_b`, normas y embeddings en BF16, 2,111 GB empaquetados) y BFP8 (capas lineales del decoder en `bfloat8_b`, normas y embeddings en BF16, 2,816 GB). El modelo base tiene 2,3B parametros y esta orientado a generacion de texto e instrucciones. La relevancia actual es la cuantizacion especifica para hardware Tenstorrent, un nicho en crecimiento frente a las alternativas centradas en GPU NVIDIA o AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Aion-1.0-Instruct-2.3B); pesos cuantizados en block-floating-point para Tensix |
| Parametros totales | 2,3B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (`ttnn.bfloat4_b` en MLP/expertos, `bfloat8_b` en atencion), BFP8 (`ttnn.bfloat8_b` en lineales del decoder); normas y embeddings en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16 con matrices cuantizadas bit-exactas en rejilla bfloat4_b/bfloat8_b) |

## Arquitectura y entrenamiento

El modelo subyacente es microsoft/Aion-1.0-Instruct-2.3B, un transformer decoder-only de 2,3B parametros afinado para instrucciones. La aportacion de esta release no es el entrenamiento del modelo base, sino la cuantizacion post-entrenamiento (OBS/GPTQ) realizada por Xylolabs para alinear los pesos con la aritmetica block-floating-point de los nucleos Tensix de Tenstorrent. Los pesos resultantes conservan el layout safetensors y se cargan directamente mediante `transformers` o TT-NN con las herramientas tensix-bfp-gptq y tensix-runner.

La cuantizacion BFP4 combina precision reducida en MLP/expertos con `bfloat8_b` en atencion, mientras que BFP8 mantiene todas las lineales del decoder en `bfloat8_b`. La release cita metricas de fidelidad frente a BF16: KL media de 0,037496 y Top-1 del 90,37% para BFP4, y KL media de 0,000716 y Top-1 del 98,69% para BFP8. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto e instrucciones en el modelo base Aion-1.0-Instruct-2.3B.
- Pesos cuantizados bit-exactos en la rejilla `ttnn.bfloat4_b` y `ttnn.bfloat8_b`, listos para TT-NN y tt-metal.
- Carga directa con `transformers` o con el stack TT-NN de Tenstorrent.
- Soporte de dos niveles de precision (BFP4 y BFP8) con metricas de fidelidad publicadas frente a BF16.
- Capacidades especificas del modelo base (tool calling, agentes, multilingue, thinking mode) no estan documentadas en la informacion disponible de esta ficha.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: desplegar el modelo en tarjetas Blackhole o Wormhole usando TT-NN y tt-metal, aprovechando los formatos nativos `bfloat4_b`/`bfloat8_b` sin conversion adicional.
- Evaluacion de cuantizacion BFP: comparar BFP4 frente a BFP8 en tareas de generacion de texto usando las metricas KL y Top-1 publicadas como referencia de fidelidad.
- Prototipado de pipelines de generacion de texto en entornos con hardware Tenstorrent, cargando los safetensors con `transformers` para validar comportamiento antes del despliegue en TT-NN.
- Servicio de asistente textual de baja huella de memoria: la variante BFP4 (2,111 GB empaquetados) reduce el espacio de pesos frente a BF16, adecuada para entornos con memoria limitada.
- Integracion en flujos de investigacion sobre cuantizacion post-entrenamiento: el repositorio tensix-bfp-gptq permite reproducir el proceso OBS/GPTQ sobre otros modelos.
- Benchmarking de hardware Tensix: usar el modelo como carga de trabajo de referencia para medir throughput y latencia en tt-metal con precisiones BFP4 y BFP8.

## Benchmarks y rendimiento

| Variante | Formatos | Tamano empaquetado (GB) | KL media a BF16 | Top-1 |
|---|---|---:|---:|---:|
| Xylolabs BFP4 (`bfp4/`) | MLP/expertos `bfloat4_b`, atencion `bfloat8_b`, normas/embeddings `bf16` | 2,111 | 0,037496 | 90,37% |
| Xylolabs BFP8 (`bfp8/`) | Lineales del decoder `bfloat8_b`, normas/embeddings `bf16` | 2,816 | 0,000716 | 98,69% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio de pesos: 2,111 GB empaquetados en BFP4 y 2,816 GB en BFP8; el repo completo ocupa 9,2 GB.
- Hardware objetivo: aceleradores Tenstorrent con nucleos Tensix (Blackhole, Wormhole) mediante tt-metal y TT-NN.
- Compatibilidad con GPU consumer: no documentada en la informacion disponible; los formatos `bfloat4_b`/`bfloat8_b` son especificos de TT-NN.
- Opciones de despliegue: TT-NN / tt-metal con tensix-runner; carga alternativa con `transformers` sobre los safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|
| Aion-1.0-Instruct-2.3B-Tenstorrent-Tensix (BFP4/BFP8) | 2,3B | no disponible | MIT | Tenstorrent Tensix |
| microsoft/Aion-1.0-Instruct-2.3B (BF16) | 2,3B | no disponible | no disponible en esta ficha | GPU generica |
| Otros modelos instructivos de ~2-3B | no disponible | no disponible | variable | GPU generica |

La comparativa se limita al modelo base del que deriva; no se dispone de datos de alternativas equivalentes para hardware Tenstorrent en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce perdida de fidelidad medible: KL media de 0,037496 y Top-1 del 90,37% frente a BF16, lo que puede degradar tareas sensibles a precision.
- BFP8 mantiene mayor fidelidad (KL 0,000716, Top-1 98,69%) a costa de mayor tamano (2,816 GB frente a 2,111 GB).
- Los formatos `bfloat4_b`/`bfloat8_b` son especificos de TT-NN; su uso fuera de Tenstorrent no esta documentado.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto del modelo base en esta ficha.
- Proyecto comunitario independiente: no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia MIT en esta release; verificar la licencia del modelo base microsoft/Aion-1.0-Instruct-2.3B antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
