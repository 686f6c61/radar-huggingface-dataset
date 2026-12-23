# Xylolabs/Nanbeige4.3-33B-Tensix-BFP4

## Resumen

Nanbeige4.3-33B-Tensix-BFP4 es una version cuantizada del modelo base Nanbeige/Nanbeige4.3-33B, publicada por Xylolabs y empaquetada especificamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). No es un modelo nuevo: es una reempaquetado de pesos en formato block floating point de 4 bits (`bfloat4_b`) para las capas de atencion y MLP, con el resto de pesos en `bf16`, lo que reduce el repositorio a 22,1 GB.

El modelo resuelve un problema de despliegue concreto: ejecutar un transformer de 33.000 millones de parametros sobre aceleradores de Tenstorrent usando el stack `tt-metal`/`ttnn` y el runtime `tensix-runner`, con tiles Tensix empaquetados en `bfp4-packed/`. La cuantizacion reporta una divergencia media de KL de 0,0702 frente a BF16 sobre 16.220 posiciones (WikiText-2 y Wikipedia en coreano), con coincidencia greedy de 30-31 de 32 tokens frente a `transformers`.

Es relevante ahora porque documenta metricas de rendimiento y energia reales sobre Blackhole (TT-QuietBox 2), un nicho donde escasean datos publicados, y porque permite levantar un modelo de 33B en hardware no-GPU con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (tag `llama`), segun la model card del repositorio; detalles internos no disponibles |
| Parametros totales | 33B (segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point 4 bits (`bfloat4_b`, BFP4) en atencion y MLP; resto en `bf16` |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados en `bfp4-packed/` (safetensors en el repo); desempaquetable a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo base es Nanbeige4.3-33B, un transformer de 33.000 millones de parametros etiquetado como `llama` en los tags del repositorio. Xylolabs no entrena el modelo: aplica una cuantizacion post-entrenamiento de tipo GPTQ con block floating point de 4 bits (`bfloat4_b`) sobre las matrices de atencion y MLP, manteniendo el resto de tensores en `bf16`, y reempaqueta los pesos como tiles Tensix para su ejecucion en NPU Wormhole y Blackhole mediante `tt-metal`/`ttnn`.

La innovacion tecnica destacable no esta en el entrenamiento sino en el formato de compresion y el empaquetado: el formato BFP4 con tiles nativos reduce el peso a 22,092 GB empaquetados con una perdida medida de KL 0,0702 frente a BF16, y el runtime `tensix-runner` consigue coincidencia greedy de 30+2/32 (1 chip y 4 chips), 31+1/32 (2 chips) y PCC por capa >= 0,999987. No hay informacion disponible sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y codigo: capacidades heredadas del modelo base Nanbeige4.3-33B, sin detalle especifico en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a en y zh segun los metadatos.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.
- Ejecucion en NPU Tenstorrent Tensix (Wormhole y Blackhole) con decodificacion trazada (MTP desactivado en las mediciones publicadas).

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal. El modelo se ejecuta con `tensix-runner` sobre Blackhole p300c o TT-QuietBox 2, con 22,62 tok/s en decode (1 chip), 37,48 tok/s (2 chips) y 46,05 tok/s (4 chips) a batch 1, lo que permite servir un 33B en entornos sin GPU.
- Inferencia de bajo consumo energetico: las mediciones reportan 3,976 J/token con 1 chip a 91,1 W y 4,350 J/token con 2 chips a 167,5 W, adecuado para despliegues con restricciones de potencia o refrigeracion.
- Evaluacion de cuantizacion BFP4: util como referencia para medir el impacto de `bfloat4_b` frente a BF16 (KL 0,0702 sobre 16.220 posiciones), por ejemplo al comparar esquemas de cuantizacion en pipelines propios.
- Investigacion en aceleradores no-GPU: permite reproducir resultados de `tt-metal`/`ttnn` y validar kernels (`tensix-kernels`) frente a `transformers` con coincidencia greedy de 30-31 de 32 tokens.
- Generacion de texto bilingue en y zh: atencion al cliente o resumen de documentos en esos dos idiomas, aprovechando el soporte declarado en los metadatos.
- Prototipado en preproduccion sobre TT-QuietBox 2: con 4 chips se alcanzan 627 tok/s de prefill (pp512) y 42,48 tok/s en decode a d4096, suficiente para pruebas de carga y validacion funcional antes de migrar a GPU.
- Flujos de trabajo con requisitos de licencia permisiva: al ser Apache 2.0, puede integrarse en productos comerciales sin restricciones de licencia del modelo base.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de placa de 180 W, batch 1, decode trazado sin MTP):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 711,76 | 22,62 | 21,18 | 22,92 | 91,1 | 3,976 |
| `bfp4-packed/` | 2 | 702,24 | 37,48 | 34,59 | 38,51 | 167,5 | 4,350 |
| `bfp4-packed/` | 4 | 627,00 | 46,05 | 42,48 | 48,29 | 285,8 | 5,918 |

Metricas de fidelidad de la cuantizacion:

| Metrica | Valor |
|---|---|
| Tamano empaquetado | 22,092 GB |
| KL media frente a BF16 | 0,0702 (16.220 posiciones, WikiText-2 test y Wikipedia en coreano) |
| Coincidencia greedy | 30+2/32 (1 y 4 chips), 31+1/32 (2 chips) |
| PCC por capa | >= 0,999987 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el modelo esta disenado para NPU Tenstorrent, no para GPU. El repositorio empaquetado ocupa 22,1 GB.
- GPU recomendadas: no disponible. El formato `bfp4-packed/` es especifico de Tensix; para GPU habria que desempaquetar a BF16 con `tensix-bfp-gptq`, lo que implicaria un modelo de 33B en BF16 (del orden de 66 GB de pesos, estimacion no confirmada en la informacion).
- Cabe en consumer GPU: no disponible para el formato empaquetado; no hay datos de ejecucion en GPU.
- Opciones de despliegue: `tensix-runner` (runtime propio de Xylolabs) sobre `tt-metal`/`ttnn` 0.83.0 con `tensix-kernels`; desempaquetado a BF16 mediante `tensix-bfp-gptq`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill pp512 de 711,76 tok/s (1 chip) y decode de 22,62 tok/s (1 chip), 37,48 tok/s (2 chips) y 46,05 tok/s (4 chips) a batch 1; sostenido de 48,29 tok/s con 4 chips.
- Hardware validado: Blackhole p300c y TT-QuietBox 2 (1, 2 y 4 chips); se menciona compatibilidad con Wormhole en la descripcion del repositorio, sin mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-33B-Tensix-BFP4 | 33B (sin verificar) | No disponible | BFP4 empaquetado, NPU Tensix | Apache 2.0 | Hugging Face, 69 descargas |
| Nanbeige/Nanbeige4.3-33B (base) | 33B | No disponible | Pesos originales del modelo base | No disponible en esta ficha | Hugging Face |
| Alternativas de 33B en GPU | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de calidad ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia media de KL de 0,0702 frente a BF16; no es una copia exacta y puede degradar tareas sensibles a precision.
- El formato `bfp4-packed/` solo es ejecutable con el stack de Tenstorrent (`tensix-runner`, `tt-metal`/`ttnn`, `tensix-kernels`); no es portable a GPU sin desempaquetar a BF16.
- Las mediciones publicadas son a batch 1 con decodificacion trazada y MTP desactivado; el throughput en produccion con batching y MTP activado no esta documentado.
- El soporte linguistico declarado se limita a ingles y chino; no hay evaluacion en castellano.
- Riesgo de alucinacion y sesgos: no hay informacion disponible sobre evaluaciones de seguridad, sesgos o tasas de alucinacion del modelo base ni de la version cuantizada.
- Longitud de contexto no disponible, lo que impide valorar casos de uso con ventanas largas.
- El recuento de parametros de 33B proviene del nombre del modelo base y no esta verificado.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- La licencia Apache 2.0 se hereda del modelo base; las modificaciones se documentan en `NOTICE`, pero no se detalla el alcance de las mismas.
- El comando de descarga de la model card referencia `Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix`, mientras que el ID del repositorio es `Xylolabs/Nanbeige4.3-33B-Tensix-BFP4`; conviene verificar la ruta antes de usarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-Tensix-BFP4
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/nanbeige4.3-33b-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Kernels tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantizacion/desempaquetado tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks: `BENCHMARKS.md` en el repositorio del modelo
