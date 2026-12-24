# Xylolabs/TML-d24-varloop-research-Tenstorrent-Tensix

## Resumen
TML-d24-varloop-research-Tenstorrent-Tensix es una cuantizacion funcional de `thinkingmachines/TML-d24-varloop-research` (modelo base de 24 capas, segun nomenclatura `d24`, y arquitectura MoE recurrente de tipo "loop" esbozada por los tags `moe` e `inkling2-loop`), publicada por el usuario comunitario Xylolabs el 3 de diciembre de 2026 y actualizada el 23 de diciembre del mismo ano. No es un modelo nuevo: es una conversion de pesos disenada para ejecutarse directamente sobre las NPU Tensix de Tenstorrent (Wormhole y Blackhole) mediante el stack `tt-metal`/`ttnn`.

El modelo resuelve un problema muy concreto de despliegue: llevar un modelo MoE de investigacion al formato de bloque de coma flotante (`bfp4`/`bfp8`) que consumen las unidades Tensix, manteniendo la fidelidad numerica respecto a la referencia en F32. Segun la propia model card, la cuantizacion ocupa 20,041 GB empaquetados (frente a los 52,2 GB del repositorio completo) y logra un KL de 0,011966 en WikiText-2 (95,29 %), 0,033081 en un conjunto de chat (90,33 %) y 0,009906 en datos held-out (96,60 %), medidos en emulacion host a 3 pasadas de bucle y sobre trozos de 512 tokens.

Es relevante ahora porque demuestra un camino reproducible de cuantizacion BFP (block-floating-point) GPTQ orientada a aceleradores no-GPU, un nicho de creciente interes para inferencia en edge y servidores alternativos. Sin embargo, se trata de un artefacto de investigacion con 0 descargas y 0 me gusta en el momento de los datos, dirigido unicamente a lenguas inglesas y sin benchmarks de calidad aguas abajo publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle iterativo ("varloop", tag `inkling2-loop`), 24 capas (`layers-00` a `layers-23`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las metricas se midieron sobre trozos de 512 tokens) |
| Tipos de cuantizacion | Bloque de coma flotante Tensix: `bfloat4_b` (gate/up de expertos enrutados), `bfloat8_b` (down de expertos enrutados, proyecciones de atencion y head LM), bf16 (embeddings, normas, convoluciones y pesos de router), fp32 (sesgos de router y consultas de bucle) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`top.safetensors`, `layers-00.safetensors` a `layers-23.safetensors`), indexados en `export.json`, en la carpeta `bfp4/` |
| Tamano empaquetado | 20,041 GB (repositorio completo: 52,2 GB) |
| Revision del modelo base | `657b53ba5da7baefe9ff15dca5cd25f5bd3dbaa2` |

## Arquitectura y entrenamiento
La model card no describe el proceso de entrenamiento del modelo base. Los metadatos y la estructura del repositorio indican una arquitectura de mezcla de expertos (MoE) con un mecanismo de bucle que reaplica un bloque de capas una o varias veces antes de continuar; la evaluacion de fidelidad se hizo con 3 pasadas de bucle ("at 3 loop passes"). El tag `inkling2-loop` apunta a un diseño recurrente de tipo looped transformer/MoE, aunque no se detalla numero de expertos, top-k de enrutamiento ni dimension oculta. La nomenclatura `d24` sugiere 24 capas, coherente con los 24 ficheros `layers-NN.safetensors`.

La innovacion del artefacto aqui es la propia cuantizacion: un esquema GPTQ en formato block-floating-point de Tensix, donde cada tensor se almacena como valores bf16 posados sobre la rejilla BFP destino (`bfloat4_b` o `bfloat8_b`) y la asignacion de precision es heterogenea por tipo de tensor. Las proyecciones de atencion, la head LM y las capas down de expertos mantienen 8 bits de mantisa/exponente compartido, mientras que las capas gate/up, que suelen ser mas robustas numericamente, bajan a 4 bits; embeddings, normas, convoluciones y router se dejan en bf16, y los parametros sensibles al enrutamiento (sesgos de router y consultas de bucle) permanecen en fp32 para evitar deriva en la seleccion de expertos. El script de cuantizacion parece residir en el repositorio `XylolabsInc/tensix-bfp-gptq`.

## Capacidades
- Generacion de texto autorregresiva en ingles.
- Ejecucion en NPU Tensix de Tenstorrent (Wormhole y Blackhole) mediante `tt-metal`/`ttnn`.
- Inferencia con bucle iterativo habilitado (evaluado a 3 pasadas).
- Cuantizacion BFP4/BFP8 optimizada para el modelo de memoria de Tensix.
- Razonamiento multi-paso via bucle recurrente (no confirmado explicitamente por el autor).
- Soporte de tool calling / function calling: no disponible.
- Capacidades de vision, audio o multimodalidad: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible en los datos.

## Casos de uso
- Prototipado de inferencia en NPU Tenstorrent: cargar `bfp4/` en un Wormhole o Blackhole para evaluar el rendimiento del stack `ttnn` sin GPU, usando `tensix-runner` como referente de ejecucion.
- Investigacion en cuantizacion BFP: reproducir el pipeline `tensix-bfp-gptq` sobre otros checkpoints MoE y comparar el KL con la referencia F32 usando el protocolo del autor (512 tokens, posiciones 256-510).
- Evaluacion de modelos recurrentes de investigacion: medir como degrada la calidad al aumentar las pasadas de bucle (1, 2, 3...) con y sin cuantizacion, gracias a que los pesos de router y las consultas de bucle quedan en fp32.
- Despliegue en servidores de energia restringida o hosts sin GPU: usar 20 GB en disco frente a 52 GB del repositorio completo reduce la huella de memoria y los requisitos de E/S.
- Generacion de texto en ingles para experimentos academicos: aplicaciones de bajo perfil (resumen, parafraseo) donde se prioriza medir latencia en hardware Tenstorrent antes que la calidad maxima.
- Validacion numerica de una NPU: usar el `KL` de WikiText-2 (95,29 %) y held-out (96,60 %) como test de regresion al actualizar firmware o drivers `tt-metal`.
- Benchmark de throughput de red: comparar el rendimiento de `bfloat4_b` en gate/up frente a `bfloat8_b` para cuantificar cuanto ahorra bajar esos tensores a 4 bits en memoria y ancho de banda.

## Benchmarks y rendimiento

| Metrica | Valor | Interpretacion |
|---|---:|---|
| KL WikiText-2 | 0,011966 (95,29 %) | Fidelidad respecto a la referencia F32 |
| KL Chat | 0,033081 (90,33 %) | Fidelidad en dominio conversacional |
| KL Held-out | 0,009906 (96,60 %) | Fidelidad en datos no vistos |

Metodologia declarada: KL emulada en host contra la referencia des-cuantizada en F32, a 3 pasadas de bucle, sobre trozos de 512 tokens (posiciones 256-510). El autor remite a `BENCHMARKS.md` para la comparativa con "rivals". No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware
- Huella en disco: 20,041 GB empaquetados en `bfp4/` (52,2 GB para el repositorio completo).
- VRAM/HBM estimada para inferencia: no disponible de forma explicita; el autor no publica cifra de memoria en dispositivo para Wormhole ni Blackhole.
- GPU recomendadas: no aplica; el artefacto esta pensado para NPU Tenstorrent Wormhole y Blackhole. En GPU no se puede ejecutar tal cual, ya que los pesos estan sobre la rejilla BFP de Tensix.
- GPU de consumo (RTX 4090, etc.): no compatible sin re-cuantizacion previa a bf16/fp8/gguf desde el modelo base.
- Opciones de despliegue: `tt-metal`/`ttnn` sobre Tenstorrent, con `XylolabsInc/tensix-runner` y la guia de Model Zoo (`modelzoo.xylolabs.com`). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Metodo de descarga: `hf download Xylolabs/TML-d24-varloop-research-Tenstorrent-Tensix --include "bfp4/*"` y exportar `WEIGHTS_DIR` apuntando a `bfp4`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs/TML-d24-varloop-research-Tenstorrent-Tensix | no disponible | no disponible | BFP4/BFP8 Tensix | Apache-2.0 | Tenstorrent Wormhole/Blackhole |
| thinkingmachines/TML-d24-varloop-research (base) | no disponible | no disponible | bf16 nativa | Apache-2.0 (heredada) | GPU/CPU generica |
| Otros rivales listados en `BENCHMARKS.md` | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada; la comparativa metodologica se limita al modelo base sin cuantizar, respecto al cual la cuantizacion reporta retencion de 90-97 % de fidelidad KL.

## Limitaciones y advertencias
- Solo ingles: no hay evaluacion multilingue ni garantia de calidad fuera de `en`.
- Alucinacion: riesgo no medido; no se han publicado evaluaciones de verdad o seguridad.
- Naturaleza experimental: es un proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc., y no es un modelo de produccion.
- Sin benchmarks aguas abajo: no hay MMLU, HumanEval, GSM8K ni evaluaciones de chat reales; el KL solo mide fidelidad respecto al modelo base, no su calidad absoluta.
- Repositorio joven: 0 descargas y 0 me gusta, creado hace dias; puede desaparecer o cambiar sin aviso.
- Fidelidad imperfecta: la retencion KL en chat es del 90,33 %, es decir, un ~9,7 % de divergencia frente a la referencia F32; sensible en tareas conversacionales.
- Dependencia de la rejilla BFP Tensix: los tensores no son GGUF ni safetensors estandar consumibles por vLLM/llama.cpp; requieren hardware Tenstorrent o conversion inversa.
- Contexto no documentado: no se especifica la ventana de contexto, y las metricas se limitan a trozos de 512 tokens, por lo que no hay evidencia de comportamiento en contextos largos.
- Licencia Apache-2.0 permisiva, incluido uso comercial, pero sin compromisos de soporte ni parches de seguridad.
- Emulacion host: las cifras KL provienen de emulacion, no de ejecucion en chip; el rendimiento real en NPU no esta publicado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/TML-d24-varloop-research-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/tml-d24-varloop-research-tenstorrent-tensix/
- Repositorio de ejecucion `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark interno (ruta relativa en el repo): `./BENCHMARKS.md`
