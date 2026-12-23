# Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4

## Resumen

`Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4` es un checkpoint cuantizado en formato block floating point (BFP) del modelo `openai/gpt-oss-20b`, preparado especificamente para ejecutarse en aceleradores Tenstorrent Tensix (Blackhole y, presumiblemente, Wormhole) mediante la pila `tt-metal`/`ttnn` y el runtime `tensix-runner` de Xylolabs. No es un modelo nuevo: es una conversion de pesos del MoE de OpenAI a los formatos nativos del hardware Tensix (`bfloat4_b` y `bfloat8_b`), que permiten almacenar los expertos enrutados en 4 bits por bloque y el resto de capas en 8 bits, manteniendo las demas matrices en BF16.

El modelo base `gpt-oss-20b` es un transformer MoE de 21.000 millones de parametros totales con 3.600 millones activos por token, entrenado con el formato de respuesta `harmony` y cuantizacion MXFP4 en los pesos del MoE. Este derivado de Xylolabs empaqueta esos pesos en dos variantes (`bfp4-packed` de 13,246 GB y `bfp8-packed` de 22,802 GB), lo que permite desplegar el modelo en un unico chip Blackhole p300c (180 W TDP) o en configuraciones TP2/TP4, con tasas de generacion de 123,60 tok/s (batch 1, un chip, BFP4) y un consumo de 0,569 J/token.

Su relevancia es acotada pero clara: es una de las pocas conversiones publicas de un modelo abierto de OpenAI a un formato de cuantizacion propio de un acelerador no-NVIDIA, y demuestra que el ecosistema Tensix puede ejecutar modelos MoE de 20B con calidad cercana al original (KL medio de 0,0636 sobre texto en ingles y coreano). Para desarrolladores con hardware Tenstorrent es una alternativa directa a la inferencia en GPU; para el resto de la comunidad, es material de referencia sobre cuantizacion en bloque y portabilidad de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), derivado de openai/gpt-oss-20b |
| Parametros totales | 21.000 millones (modelo base; el recuento de este repo no esta verificado) |
| Parametros activos | 3.600 millones por token (modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (expertos enrutados) y `bfloat8_b` (atencion, LM head y expertos), con el resto en BF16; el modelo base usa MXFP4 en los pesos del MoE |
| Idiomas soportados | No disponible (la evaluacion KL cubre 8.188 posiciones de texto en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en carpetas `bfp4-packed/` (13,246 GB) y `bfp8-packed/` (22,802 GB); tamano total del repo 34,2 GB |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con capas de mezcla de expertos (MoE) de 21B parametros totales y 3,6B activos, entrenado por OpenAI y publicado bajo licencia Apache 2.0. OpenAI declara que fue post-entrenado con cuantizacion MXFP4 de los pesos del MoE para reducir la huella de memoria, y que todas las evaluaciones se realizaron con esa misma cuantizacion. El modelo se entreno sobre el formato de respuesta `harmony`, que estructura los turnos de razonamiento, llamadas a herramientas y contenido final; la model card advierte que solo debe usarse con ese formato porque, de lo contrario, no funciona correctamente. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La aportacion de Xylolabs es exclusivamente de cuantizacion y empaquetado. El repositorio `tensix-bfp-gptq` convierte los pesos a los formatos nativos de Tensix: `bfloat4_b` para los expertos enrutados y `bfloat8_b` para atencion y LM head en la variante BFP4, o `bfloat8_b` para atencion, expertos y LM head en la variante BFP8. El resto de matrices permanece en BF16. Los pesos se empaquetan con `tensix_bfp.packed pack` y se descomprimen a BF16 con `tensix_bfp.packed unpack`. La fidelidad se mide con divergencia KL frente al modelo original: 0,0636 para `bfp4-packed` y 0,0488 para `bfp8-packed`, sobre 8.188 posiciones de texto plano en ingles y coreano. En Blackhole p300c se reporta paridad greedy 32/32 con el modelo de referencia.

## Capacidades

- Generacion de texto en ingles y coreano (idiomas verificados en la evaluacion KL); el resto de idiomas no esta documentado en esta ficha.
- Razonamiento con esfuerzo configurable (bajo, medio, alto) y acceso completo a la cadena de pensamiento del modelo base.
- Llamada a funciones y herramientas nativa (`function calling`), salidas estructuradas y ejecucion de codigo Python, heredadas del modelo base.
- Navegacion web asistida mediante las utilidades del repositorio `openai/gpt-oss`.
- Modo agente con razonamiento multi-paso, segun las capacidades declaradas para `gpt-oss-20b`.
- Formato de respuesta `harmony` obligatorio para el correcto funcionamiento de turnos y herramientas.
- No se documentan capacidades de vision ni audio en la informacion disponible.
- Inferencia en hardware Tenstorrent Tensix via `tensix-runner` (v0.2.0 o superior) y `ttnn` 0.83.0 en las pruebas publicadas.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso principal. Con `bfp4-packed` en un unico Blackhole p300c se obtienen 123,60 tok/s en decodificacion batch 1 y 721,02 tok/s en prefill de 512 tokens, con 78,7 W de consumo y 0,569 J/token, lo que lo hace adecuado para inferencia local de bajo consumo en hardware no-NVIDIA.
- Servicio de inferencia con paralelismo de tensor: en configuracion TP2 con `bfp4-packed` se alcanzan 1.146,40 tok/s en pp512 y 183,63 tok/s en tg128, adecuado para servir varios usuarios concurrentes en un nodo de dos chips.
- Agentes con llamada a herramientas: el modelo base soporta `function calling` y salidas estructuradas, por lo que puede integrarse en pipelines que consulten APIs o bases de datos y devuelvan respuestas en JSON validado.
- Asistente de codigo en local: el modelo base incluye ejecucion de Python y razonamiento configurable; con esfuerzo bajo se reduce la latencia para autocompletado y con esfuerzo alto para depuracion de fragmentos complejos.
- Evaluacion de cuantizacion en bloque: las dos variantes publicadas (`bfp4` y `bfp8`) con KL medido permiten comparar el compromiso entre tamano (13,2 GB frente a 22,8 GB), velocidad (123,60 frente a 91,05 tok/s en un chip) y fidelidad (KL 0,0636 frente a 0,0488) en un caso real.
- Razonamiento multi-paso con traza auditable: al exponer la cadena de pensamiento completa, es util en entornos donde se necesita inspeccionar el proceso de decision, como analisis de incidencias o generacion de informes tecnicos.
- Prototipado de modelos MoE en entornos de investigacion con presupuesto energetico restringido: 0,569 J/token en BFP4 es una cifra medible y reproducible para comparar eficiencia entre aceleradores.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole p300c (180 W TDP por chip, relojes de fabrica, batch 1, decodificacion con trazado, MTP desactivado, `ttnn` 0.83.0, fuente `tensix-runner` de 2026-12-15):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | d4096 (tok/s) | Steady (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 721,02 | 123,60 | 119,00 | 138,46 | 78,7 | 0,569 |
| `bfp8-packed/` | 1 | 686,97 | 91,05 | 90,63 | 86,61 | 70,5 | 0,814 |
| `bfp4-packed/` | 2 (TP2) | 1.146,40 | 183,63 | 162,62 | 186,39 | 117,7 | 0,631 |
| `bfp8-packed/` | 2 (TP2) | 1.050,40 | 147,56 | 137,43 | 155,79 | 132,4 | 0,850 |
| `bfp4-packed/` | 4 (TP4) | 670,45 | 171,65 | 162,62 | 176,43 | 187,9 | 1,065 |
| `bfp8-packed/` | 4 (TP4) | 996,60 | 180,24 | 164,77 | 177,84 | 197,8 | 1,112 |

Calidad frente al modelo base (divergencia KL sobre 8.188 posiciones de texto plano en ingles y coreano):

| Carpeta | Tamano empaquetado (GB) | KL medio |
|---|---:|---:|
| `bfp4-packed/` | 13,246 | 0,0636 |
| `bfp8-packed/` | 22,802 | 0,0488 |

Paridad greedy 32/32 con el modelo de referencia en Blackhole p300c. No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente en Tensix: `bfp4-packed` ocupa 13,246 GB empaquetados y cabe en un unico chip Blackhole p300c; `bfp8-packed` ocupa 22,802 GB y requiere dos chips en TP2 o un chip con memoria suficiente.
- GPU recomendadas: no aplica; el checkpoint esta empaquetado para Tensix y no es directamente consumible por CUDA. Para el modelo base `openai/gpt-oss-20b` en GPU, OpenAI indica que cabe en 16 GB de memoria gracias a la cuantizacion MXFP4.
- Cabe en GPU de consumo: no en el formato publicado; el modelo base en MXFP4 si cabe en GPUs de 16 GB o mas.
- Opciones de despliegue: `tensix-runner` v0.2.0 o superior (unico runtime documentado para estos pesos); el modelo base se ejecuta con Transformers y, presumiblemente, con vLLM, llama.cpp u Ollama, aunque no se documenta en esta ficha.
- Latencia y throughput: en un chip Blackhole p300c con `bfp4-packed`, 123,60 tok/s en tg128 y 138,46 tok/s en regimen estable; con TP2, 183,63 tok/s en tg128 y 186,39 tok/s en estable.
- Consumo: 78,7 W en un chip con BFP4 (0,569 J/token) y 117,7 W en TP2 (0,631 J/token).

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4 | 21B (base) | 3,6B | No disponible | BFP4/BFP8 empaquetado | Apache 2.0 | Hugging Face, solo Tensix |
| openai/gpt-oss-20b | 21B | 3,6B | No disponible | MXFP4 | Apache 2.0 | Hugging Face, GPU/CPU |
| openai/gpt-oss-120b | 117B | 5,1B | No disponible | MXFP4 | Apache 2.0 | Hugging Face, una GPU de 80 GB |
| Xylolabs/gpt-oss-20b-Tenstorrent-Tensix (BFP8) | 21B (base) | 3,6B | No disponible | BFP8 empaquetado | Apache 2.0 | Hugging Face, solo Tensix |

La diferencia clave frente al modelo base es el formato de pesos y el hardware objetivo: el derivado de Xylolabs no es portable a GPU y su rendimiento solo es comparable en Tensix. Frente a `gpt-oss-120b`, el 20B sacrifica capacidad de razonamiento a cambio de latencia y huella de memoria mucho menores.

## Limitaciones y advertencias

- Los pesos estan empaquetados para Tenstorrent Tensix y no se pueden cargar directamente en Transformers, vLLM o llama.cpp; requieren `tensix-runner` y, para inspeccionarlos, desempaquetarlos a BF16 con `tensix_bfp.packed unpack`.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,0636 frente al modelo base; en tareas sensibles a la fidelidad conviene usar `bfp8-packed` (KL 0,0488) o el modelo original.
- El modelo base solo funciona correctamente con el formato de respuesta `harmony`; usarlo con otras plantillas de chat produce resultados incorrectos.
- La cadena de pensamiento completa no debe mostrarse a usuarios finales, segun la documentacion de OpenAI.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion especificas para este derivado; aplican las del modelo base, no documentadas aqui.
- Idiomas: la evaluacion KL solo cubre ingles y coreano; no hay datos de calidad en castellano ni en otros idiomas.
- Sesgos conocidos: no se documentan en la informacion proporcionada.
- Licencia Apache 2.0 con avisos adicionales del modelo base (`LICENSE`, `USAGE_POLICY`, `NOTICE`); revisar `USAGE_POLICY` antes de uso comercial.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM necesaria.
- La model card no documenta la longitud de contexto del modelo base; verificar en la ficha de `openai/gpt-oss-20b` antes de planificar despliegues con ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo base 120B: https://huggingface.co/openai/gpt-oss-120b
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/gpt-oss-20b-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper del modelo base: https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Formato harmony: https://github.com/openai/harmony
- Repositorio gpt-oss: https://github.com/openai/gpt-oss
- Guias de uso: https://cookbook.openai.com/topic/gpt-oss
- Sitio del modelo: https://gpt-oss.com
- Benchmarks detallados: https://huggingface.co/Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
