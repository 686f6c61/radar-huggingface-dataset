# Xylolabs/granite-4.2-8b-Tenstorrent-Tensix-BFP8

## Resumen

`Xylolabs/granite-4.2-8b-Tenstorrent-Tensix-BFP8` es una cuantizacion en bloque de punto flotante (block floating point, BFP8) del modelo base `ibm-granite/granite-4.2-8b` de IBM, empaquetada especificamente para las NPU Tensix de Tenstorrent (arquitectura Blackhole y Wormhole). El trabajo lo publica Xylolabs como proyecto comunitario independiente, sin afiliacion con Tenstorrent Inc., y distribuye los pesos en formato de tiles Tensix (`tensix_pack.json`, `quant4.json`) en lugar de safetensors convencionales, aunque el repo se etiqueta como `safetensors` y `transformers`.

El modelo resuelve un problema de despliegue: ejecutar un LLM de 8.000 millones de parametros sobre hardware de inferencia no-GPU con memoria y ancho de banda limitados. La cuantizacion BFP8 aplica `bfloat8_b` a las capas de atencion y MLP y mantiene el resto en BF16, reduciendo el peso empaquetado a 10,119 GB con una divergencia media de KL frente a BF16 de 0,00487 sobre 16.216 posiciones de texto en ingles y coreano. Existe tambien una variante BFP4 de 6,135 GB con KL de 0,13995.

Es relevante ahora porque demuestra que un modelo de la familia Granite 4.2 puede correr en un TT-QuietBox 2 (Blackhole p300c) a 4.080 tok/s de prefill y 25,8 tok/s de decode, con 70,1 W de consumo en decode, lo que lo posiciona como alternativa de bajo consumo frente a GPU consumer o de centro de datos para inferencia en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de `ibm-granite/granite-4.2-8b`); pesos cuantizados en tiles Tensix con BFP8 en atencion y MLP |
| Parametros totales | 8B (segun el nombre del modelo base; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | `bfloat8_b` (BFP8) en atencion y MLP; resto en BF16. Variante alternativa `bfloat4_b` (BFP4) en carpeta `bfp4-packed/` |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh (12 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); se desempaquetan a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base `ibm-granite/granite-4.2-8b` de IBM, un transformer denso de 8.000 millones de parametros. Sobre ese modelo, Xylolabs aplica una cuantizacion post-entrenamiento en formato block floating point (`bfloat8_b`), que agrupa valores en bloques con un exponente compartido y mantiene una mantisa reducida. Las capas de atencion y MLP se cuantizan a BFP8; el resto de los tensores permanece en BF16. Los pesos resultantes se almacenan como tiles Tensix, el formato nativo de las NPU de Tenstorrent, y se cargan mediante `tensix-runner` o se desempaquetan a BF16 con `tensix-bfp-gptq`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base paso por RLHF o DPO; esos datos corresponden a la model card de `ibm-granite/granite-4.2-8b`, que no se incluye en la informacion proporcionada. La innovacion tecnica destacable es la propia cuantizacion BFP8 para Tensix: la divergencia media de KL frente a BF16 es de 0,00487, medida sobre 16.216 posiciones de WikiText-2 en ingles y Wikipedia en coreano, tanto en texto plano como dentro de la plantilla de chat. La variante BFP4 reduce el peso a 6,135 GB pero eleva el KL a 0,13995.

## Capacidades

- Generacion de texto en 12 idiomas: ingles, aleman, espanol, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino.
- Razonamiento y generacion de codigo heredados del modelo base Granite 4.2 (no se detallan capacidades especificas en la informacion proporcionada).
- Inferencia en hardware Tenstorrent Tensix (Blackhole p300c, TT-QuietBox 2) mediante `tensix-runner`.
- Decodificacion trazada en modo plano (MTP desactivado en las mediciones publicadas).
- Compatibilidad de salida greedy-32 verificada frente a `transformers`.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion proporcionada.

## Casos de uso

- Inferencia de bajo consumo en edge y servidores compactos: el modelo corre en un TT-QuietBox 2 con 70,1 W en decode y 25,8 tok/s, lo que lo hace adecuado para despliegues donde la eficiencia energetica prima sobre el throughput maximo.
- Servicio de chat multilingue en 12 idiomas: la cobertura de en, de, es, fr, ja, pt, ar, cs, it, ko, nl y zh permite atender usuarios internacionales con un unico checkpoint cuantizado.
- Prefill de prompts largos en lote 1: con 4.080 tok/s de prefill pp512 y 125,5 ms hasta el primer token para un prompt de 512 tokens, es viable para asistentes interactivos con latencia percibida baja.
- Despliegue en pipelines de evaluacion y benchmarking: la verificacion greedy-32 frente a `transformers` facilita validar la fidelidad de la cuantizacion antes de pasar a produccion.
- Prototipado en hardware no-GPU: permite a equipos que ya tienen NPU Tenstorrent evaluar modelos de la familia Granite sin reescribir la pila de inferencia, usando `tensix-runner`.
- Generacion de texto en entornos con memoria restringida: la variante BFP4 de 6,135 GB (KL 0,13995) sirve para escenarios donde el presupuesto de memoria es critico y se tolera mayor deriva respecto a BF16.
- Investigacion en cuantizacion block floating point: el repo incluye `BENCHMARKS.md` con condiciones completas, util para reproducir y comparar tecnicas de cuantizacion BFP4/BFP8.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c, batch 1, decode trazado plano con MTP desactivado, `tensix-runner` `f46e7e1` sobre TT-NN 0.83.0):

| Carpeta | Prefill pp512 (tok/s) | Primer token, prompt 512 tokens (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia en decode (W) | KL medio vs BF16 |
|---|---:|---:|---:|---:|---:|---:|
| BFP4 `bfp4-packed/` | 4.176 | 122,6 | 31,8 | 29,2 | 67,1 | 0,13995 |
| BFP8 `bfp8-packed/` | 4.080 | 125,5 | 25,8 | 26,1 | 70,1 | 0,00487 |

El KL se midio sobre 16.216 posiciones de WikiText-2 (test) y Wikipedia en coreano, en texto plano y dentro de la plantilla de chat. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no aplica en el sentido habitual; el modelo esta pensado para NPU Tensix. El peso empaquetado ocupa 10,119 GB en BFP8 y 6,135 GB en BFP4.
- GPU recomendadas: no disponibles; el checkpoint esta empaquetado para Tensix, no para GPU. Para ejecutarlo en GPU habria que desempaquetar a BF16 con `tensix-bfp-gptq`, lo que multiplicaria el tamano.
- Hardware objetivo: Tenstorrent Blackhole p300c (TT-QuietBox 2); los tags incluyen tambien Wormhole.
- Cabe en consumer GPU: no directamente, al estar en formato de tiles Tensix; tras desempaquetar a BF16 un modelo de 8B requiere del orden de 16 GB, pero ese dato no se confirma en la informacion proporcionada.
- Opciones de despliegue: `tensix-runner` (version `e4361257` o superior) para ejecucion directa; `tensix-bfp-gptq` para desempaquetar a BF16. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 4.080 tok/s de prefill pp512, 125,5 ms hasta el primer token y 25,8 tok/s de decode en BFP8; 4.176 tok/s, 122,6 ms y 31,8 tok/s en BFP4, sobre Blackhole p300c en lote 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/granite-4.2-8b-Tenstorrent-Tensix-BFP8` | 8B | No disponible | Tiles Tensix BFP8, NPU Tenstorrent | Apache 2.0 | Hugging Face (113 descargas) |
| `ibm-granite/granite-4.2-8b` (base) | 8B | No disponible | BF16, GPU/CPU | Apache 2.0 | Hugging Face |
| Variante BFP4 del mismo repo | 8B | No disponible | Tiles Tensix BFP4, 6,135 GB | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de calidad ni de contexto para comparar con alternativas de la misma categoria (por ejemplo, otros 8B cuantizados para NPU); esos datos no estan en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP8 introduce una divergencia media de KL de 0,00487 frente a BF16; la variante BFP4 eleva esa divergencia a 0,13995, con mayor riesgo de degradacion en tareas sensibles.
- El checkpoint esta empaquetado en tiles Tensix y requiere `tensix-runner` `e4361257` o superior; no es cargable directamente con `transformers` pese a la etiqueta de la libreria.
- El repo ocupa 14,6 GB porque incluye ambas variantes (BFP4 y BFP8); hay que descargar selectivamente la carpeta deseada.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma especificas en la informacion proporcionada; habria que consultar la model card del modelo base `ibm-granite/granite-4.2-8b`.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben reflejarse en el fichero `NOTICE` segun indica el autor.
- Las mediciones de rendimiento son en lote 1 y con MTP desactivado; el throughput en lote mayor y con MTP activo no esta documentado.
- El recuento de parametros del repo no esta verificado; el tamano de 8B procede del nombre del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: `BENCHMARKS.md` dentro del repositorio de Hugging Face
