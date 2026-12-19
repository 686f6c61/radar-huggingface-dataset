# Xylolabs/granite-4.2-30b-Tensix-BFP4

## Resumen

`Xylolabs/granite-4.2-30b-Tensix-BFP4` es una cuantizacion del modelo base `ibm-granite/granite-4.2-30b` de IBM, publicada por Xylolabs y orientada especificamente a las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo aplica cuantizacion de bloque en punto flotante (`bfloat4_b`) a las capas de atencion y MLP, manteniendo el resto de los pesos en BF16, con el objetivo de reducir el peso en disco y habilitar la ejecucion en aceleradores Tensix mediante el stack `tt-metal`/`ttnn`.

El repositorio ocupa 17,7 GB en su variante empaquetada (`bfp4-packed/`) y se distribuye en formato `safetensors`. La cuantizacion reporta una divergencia media de KL de 0,09391 frente al modelo BF16, medida sobre 16.216 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). Es relevante porque demuestra una via practica de servir un modelo de 30.000 millones de parametros en hardware no GPU, con cifras de rendimiento medidas en chips Blackhole `p300c`.

La ficha describe la variante cuantizada; los datos de arquitectura, entrenamiento y capacidades del modelo base se indican como derivados de `ibm-granite/granite-4.2-30b` cuando la informacion disponible lo permite, y como "no disponible" en caso contrario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base `ibm-granite/granite-4.2-30b`); detalles internos no disponibles |
| Parametros totales | 30.000 millones (segun el nombre del modelo base); recuento no verificado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (block floating point) en atencion y MLP; resto de pesos en BF16 |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `bfp4-packed/`, 17,658 GB empaquetados) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base `ibm-granite/granite-4.2-30b` de IBM, un transformer de 30.000 millones de parametros. La informacion disponible no detalla el numero de capas, dimensiones de atencion ni si emplea mecanismos adicionales como atencion lineal o decodificacion especulativa; estos datos figuran como no disponibles en esta ficha.

El proceso de cuantizacion es el elemento diferencial: Xylolabs aplica cuantizacion de bloque en punto flotante (`bfloat4_b`) a las matrices de atencion y MLP, dejando el resto de los pesos en BF16. La calibracion se evaluo con una metrica de divergencia KL frente al modelo BF16 sobre 16.216 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en formato plano como con plantilla de chat, obteniendo un valor medio de 0,09391. El repositorio incluye utilidades (`pack_tensix.py`, `verify_grid.py`) y un modulo `tensix_bfp.packed` para desempaquetar a BF16. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el uso de RLHF/DPO ni innovaciones tecnicas del entrenamiento original.

## Capacidades

- Generacion de texto en 12 idiomas (en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, sin datos especificos en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: confirmadas por la lista de idiomas del modelo base.
- Modo de razonamiento extendido (etiquetas think), vision o audio: no disponible en la informacion proporcionada.
- Ejecucion en NPU Tensix (Wormhole, Blackhole) mediante `tt-metal`/`ttnn` y `tensix-runner`.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el modelo esta empaquetado para ejecutarse en chips Wormhole y Blackhole con `tensix-runner`. En Blackhole `p300c` con 1 chip se miden 1.338 tok/s en prefill (pp512) y 10,2 tok/s en decodificacion (tg128), lo que lo hace adecuado para entornos que ya dispongan de hardware Tensix y quieran evitar GPU.
- Servicio de chat multilingue en produccion: al cubrir 12 idiomas, puede atender conversaciones en ingles, espanol, aleman, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino desde un unico modelo.
- Evaluacion de cuantizacion de bajo bit en hardware no GPU: la carpeta `bfp4-packed/` y las utilidades de desempaquetado permiten reproducir la comparativa KL frente a BF16, util para investigacion en cuantizacion de bloque.
- Prototipado de asistentes con contexto de chat: la calibracion KL cubre tanto texto plano como plantilla de chat, lo que respalda su uso en pipelines conversacionales.
- Inferencia en entornos con restricciones termicas: con 1 chip Blackhole a 125 W TDP y 65,2 W medidos en la configuracion de 1 chip, el modelo encaja en despliegues con presupuesto de potencia ajustado.
- Escalado horizontal en configuraciones multi-chip: con 2 y 4 chips Blackhole se alcanzan 13,38 y 14,16 tok/s en decodificacion (tg128, d=0), permitiendo ajustar el rendimiento segun el numero de chips disponibles.
- Generacion de codigo y tareas tecnicas: aunque no se publican benchmarks especificos, el modelo base de 30.000 millones de parametros es adecuado para asistencia de programacion; se recomienda validar con evaluaciones propias antes de produccion.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole `p300c` (batch 1, decodificacion trazada simple, MTP desactivado, `ttnn 0.83.0`):

| Configuracion | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.338,00 | 10,20 | 9,80 | 10,17 | 65,2 | 6,410 |
| `bfp4-packed/` | 2 | 1.905,20 | 13,38 | 12,73 | 13,31 | 103,4 | 7,772 |
| `bfp4-packed/` | 4 | 1.924,94 | 14,16 | 13,44 | 14,09 | 183,7 | 13,030 |

Calidad de cuantizacion:

| Metrica | Valor |
|---|---|
| Divergencia KL media frente a BF16 | 0,09391 |
| Posiciones evaluadas | 16.216 (WikiText-2 test + Wikipedia coreana, plano y chat) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en el sentido tradicional; el modelo esta pensado para NPU Tensix. El repositorio empaquetado ocupa 17,7 GB.
- Hardware objetivo: Tenstorrent Wormhole y Blackhole (chips `p300c` en Blackhole). TT-QuietBox 2 mencionado en la model card.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole, con tensor parallel (TP2/TP4) sobre `tensix-runner 2b70968`, TDP de 180 W en TP2/TP4 y 125 W en 1 chip.
- Encaje en GPU de consumo: no disponible; el modelo esta cuantizado para Tensix y no se documenta ejecucion en RTX 4090 ni similares.
- Opciones de despliegue: `tensix-runner` (>= `2b70968`), `oTensix` (sirve el modelo como `granite4.2:30b`), `tt-metal`/`ttnn`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; en 1 chip Blackhole, 10,17 tok/s sostenidos con 6,41 J/tok; en 4 chips, 14,09 tok/s sostenidos con 13,03 J/tok.
- Desempaquetado a BF16: `python -m tensix_bfp.packed unpack` (repositorio `tensix-bfp-gptq`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| `Xylolabs/granite-4.2-30b-Tensix-BFP4` | 30.000 M (no verificado) | no disponible | safetensors (BFP4 empaquetado) | Apache 2.0 | NPU Tensix (Wormhole, Blackhole) |
| `ibm-granite/granite-4.2-30b` (base) | 30.000 M | no disponible | safetensors (BF16) | Apache 2.0 | GPU/CPU estandar |
| Otras cuantizaciones del mismo base (GPTQ, AWQ, GGUF) | 30.000 M | no disponible | segun formato | Apache 2.0 | GPU/CPU |

La comparativa se limita al modelo base y a cuantizaciones genericas del mismo, ya que la informacion disponible no incluye otros modelos de la misma categoria con datos verificables. No se dispone de comparativas de rendimiento frente a alternativas en GPU.

## Limitaciones y advertencias

- La cuantizacion introduce una divergencia media de KL de 0,09391 frente a BF16; en tareas sensibles a precision puede degradar la calidad respecto al modelo base.
- La evaluacion de la cuantizacion se limita a 16.216 posiciones de ingles y coreano; el comportamiento en el resto de los idiomas (espanol, arabe, japones, etc.) no esta medido en la informacion disponible.
- El modelo esta empaquetado para Tensix y requiere `tensix-runner` >= `2b70968`; no se documenta su ejecucion en GPU ni en CPU, por lo que no es portable sin desempaquetar a BF16.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los avisos de licencia y el fichero `NOTICE` con los cambios realizados.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la informacion disponible; se recomienda validacion propia antes de produccion.
- El recuento de parametros de 30.000 millones proviene del nombre del modelo base y no ha sido verificado; no debe inferirse VRAM ni tamano de pesos a partir de el.
- La model card enlaza `Xylolabs/granite-4.2-30b-Tenstorrent-Tensix` en el comando de descarga, distinto del ID del repositorio; conviene verificar la ruta antes de automatizar descargas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-30b-Tensix-BFP4
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `oTensix`: https://github.com/XylolabsInc/oTensix
- `BENCHMARKS.md` (referenciado en la model card, ruta relativa del repositorio): https://huggingface.co/Xylolabs/granite-4.2-30b-Tensix-BFP4/blob/main/BENCHMARKS.md
