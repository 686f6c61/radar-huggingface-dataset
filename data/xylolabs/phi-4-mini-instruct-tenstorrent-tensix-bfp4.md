# Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4

## Resumen

Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo microsoft/Phi-4-mini-instruct realizada por Xylolabs para el hardware de aceleracion Tensix de Tenstorrent. El modelo base es un transformer denso de Microsoft orientado a instrucciones, con soporte de contexto largo y entrenamiento centrado en razonamiento, codigo y matematicas. Esta version adapta los pesos a formatos de bloque de coma flotante (`bfloat4_b` y `bfloat8_b`) y a la disposicion de tiles nativa de Tensix, de modo que el modelo pueda ejecutarse directamente en chips Blackhole y Wormhole mediante la libreria `ttnn` y el runner `tensix-runner`.

La relevancia de esta variante reside en que permite desplegar un modelo de instrucciones de tamano compacto en aceleradores Tenstorrent con un consumo medido de 75,6 W a 1 chip y 202,8 W a 4 chips, manteniendo una fidelidad declarada frente a BF16 con una KL media de 0,050273 sobre 16.312 posiciones de ingles y coreano. El repositorio ocupa 4,7 GB en pesos empaquetados y se distribuye bajo licencia MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Phi-4-mini-instruct) |
| Parametros totales | no disponible (el recuento de parametros del repo figura sin verificar) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | `bfloat4_b` (MLP), `bfloat8_b` (atencion), BF16 para el resto de tensores, almacenados como tiles Tensix |
| Idiomas soportados | en (la evaluacion de KL cubre ingles y coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`) |

## Arquitectura y entrenamiento

El modelo base, microsoft/Phi-4-mini-instruct, es un transformer denso de la familia Phi-4 de Microsoft, disenado para instrucciones con enfasis en razonamiento, generacion de codigo y resolucion de problemas matematicos. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base; esos datos deben consultarse en la model card original de Microsoft.

La innovacion de esta version es la cuantizacion en bloques de coma flotante (`block-floating-point`) adaptada a la microarquitectura Tensix. Las capas MLP se cuantizan a `bfloat4_b` y las capas de atencion a `bfloat8_b`, mientras que el resto de tensores permanece en BF16. Los pesos se empaquetan en tiles Tensix y se cargan mediante `tensix-runner` (v0.2.0 o superior) o se desempaquetan a BF16 con `python -m tensix_bfp.packed unpack` de la herramienta `tensix-bfp-gptq`. La fidelidad frente a BF16 se reporta como una divergencia KL media de 0,050273 sobre 16.312 posiciones de evaluacion en ingles y coreano, y las capas 0, 16 y 31 alcanzan un PCC de al menos 0,999988 con coincidencia de decodificacion greedy en 32 de 32 tokens frente a Transformers.

## Capacidades

- Generacion de texto en ingles orientada a instrucciones.
- Razonamiento, resolucion de problemas matematicos y generacion de codigo, heredados del modelo base Phi-4-mini-instruct.
- Ejecucion en hardware Tenstorrent Tensix (Blackhole y Wormhole) mediante `ttnn` y `tensix-runner`.
- Decodificacion greedy verificada frente a Transformers en 32 de 32 tokens.
- Soporte de decodificacion con trazado (`traced decode`) y evaluacion de latencia con `pp512`, `tg128` y decodificacion sostenida.
- Capacidades multilingues limitadas: la model card declara solo `en`, aunque la evaluacion de KL incluye posiciones en coreano.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion proporcionada.

## Casos de uso

- Inferencia en chips Tenstorrent Blackhole (TT-QuietBox 2): el modelo se ejecuta con `tensix-runner` sobre 1, 2 o 4 chips `p300c`, con 114,34 a 153,60 tok/s en `tg128 d=0` segun el numero de chips, lo que permite desplegar generacion de texto en entornos con aceleradores Tenstorrent.
- Asistentes de instrucciones en ingles: el modelo base Phi-4-mini-instruct esta entrenado para seguir instrucciones, por lo que esta variante sirve para tareas de preguntas y respuestas, redaccion y transformacion de texto en ingles.
- Generacion de codigo y asistencia de programacion: el modelo base cubre generacion y explicacion de codigo; la version cuantizada permite ejecutarlo en hardware Tenstorrent con menor huella de memoria al usar `bfloat4_b` en MLP y `bfloat8_b` en atencion.
- Razonamiento matematico de complejidad media: el modelo base esta orientado a problemas matematicos; la cuantizacion mantiene una KL media de 0,050273 frente a BF16, lo que hace viable su uso en tareas de calculo y explicacion paso a paso.
- Evaluacion de fidelidad de cuantizacion: el repositorio incluye `BENCHMARKS.md` y permite desempaquetar tiles a BF16 con `tensix_bfp.packed unpack`, util para investigar el impacto de `bfloat4_b` y `bfloat8_b` frente a BF16.
- Despliegue con restricciones energeticas: con 75,6 W a 1 chip y 0,629 J/tok, el modelo es adecuado para entornos donde el consumo por token es un criterio de seleccion.
- Pruebas de integracion en pipelines de investigacion: la licencia MIT y la disponibilidad de codigo en `tensix-runner` y `tensix-bfp-gptq` facilitan la integracion en entornos de experimentacion con `ttnn`.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fabrica, batch 1, decodificacion con trazado, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificacion sostenida (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.399,67 | 114,34 | 95,85 | 120,48 | 75,6 | 0,629 |
| `bfp4-packed/` | 2 | 7.505,50 | 148,35 | 121,82 | 154,63 | 123,0 | 0,796 |
| `bfp4-packed/` | 4 | 9.339,22 | 153,60 | 132,57 | 158,71 | 202,8 | 1,278 |

Fidelidad de cuantizacion: KL media de 0,050273 frente a BF16 sobre 16.312 posiciones de ingles y coreano. Las capas 0, 16 y 31 alcanzan un PCC de al menos 0,999988 y la decodificacion greedy coincide con Transformers en 32 de 32 tokens.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: chips Tenstorrent Blackhole `p300c` (180 W TDP) y, segun las etiquetas del repo, tambien Tensix en general (Blackhole y Wormhole).
- Tamano del repositorio: 4,7 GB en pesos empaquetados (`bfp4-packed/`), con 4,689 GB declarados en la model card.
- VRAM estimada para GPU convencional: no disponible; los pesos estan en formato de tiles Tensix y no se documenta su ejecucion en GPU.
- GPU recomendadas: no aplica; el modelo esta orientado a aceleradores Tenstorrent.
- Despliegue: `tensix-runner` (v0.2.0 o superior) sobre `ttnn 0.83.0`; desempaquetado a BF16 con `python -m tensix_bfp.packed unpack` de `tensix-bfp-gptq`.
- Rendimiento: 114,34 tok/s (`tg128 d=0`) con 1 chip, 148,35 tok/s con 2 chips y 153,60 tok/s con 4 chips; decodificacion sostenida de 120,48 a 158,71 tok/s.
- Eficiencia energetica: 0,629 J/tok con 1 chip, 0,796 J/tok con 2 chips y 1,278 J/tok con 4 chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4 | no disponible (base Phi-4-mini-instruct) | no disponible | `bfloat4_b` / `bfloat8_b` en tiles Tensix | MIT | Tenstorrent Tensix |
| microsoft/Phi-4-mini-instruct | no disponible en esta ficha | no disponible en esta ficha | BF16 original | MIT | GPU / CPU |
| Otras cuantizaciones de Phi-4-mini-instruct (GGUF, AWQ, GPTQ) | no disponible | no disponible | no disponible | MIT | GPU / CPU |

La informacion disponible no permite comparar rendimiento numerico con alternativas de la misma categoria; solo se dispone de la KL media frente a BF16 (0,050273) y de las metricas de decodificacion en Blackhole.

## Limitaciones y advertencias

- El modelo esta declarado solo para ingles (`en`); el rendimiento en otros idiomas no esta garantizado, aunque la evaluacion de KL incluya coreano.
- La cuantizacion a `bfloat4_b` en MLP y `bfloat8_b` en atencion introduce una divergencia medible frente a BF16 (KL media de 0,050273); no se documenta el impacto en tareas de razonamiento o codigo.
- Los pesos estan en formato de tiles Tensix y requieren `tensix-runner` y `ttnn`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- El recuento de parametros del repositorio figura sin verificar; no debe inferirse el tamano del modelo a partir de el.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Licencia MIT heredada del modelo base; se recomienda revisar `LICENSE`, `NOTICE` y `CODE_LICENSE` del repositorio antes de uso comercial.
- Riesgo de alucinacion y sesgos del modelo base no documentados en la informacion proporcionada.
- El modelo no documenta soporte de tool calling, agentes ni modo de razonamiento explicito.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/phi-4-mini-instruct-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio: BENCHMARKS.md (en el propio repositorio de Hugging Face)
