# Xylolabs/clef-flash-Tensix-BFP4

## Resumen

Clef-Flash para Tenstorrent Tensix es una version cuantizada del modelo Cloudflare/clef-flash, preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent (arquitectura Tensix). Los pesos de atencion, DeltaNet y MLP se han cuantizado a formato de bloque `bfloat4_b` (block-floating-point de 4 bits) y se almacenan como tiles nativos de Tensix en la carpeta `bfp4-packed/`, mientras que el resto de tensores permanece en BF16. El repositorio ocupa 9,14 GB empaquetados.

El modelo base esta etiquetado como `text-classification` en el pipeline de Hugging Face, con soporte para ingles y coreano, y se distribuye bajo licencia Apache 2.0. La relevancia de esta ficha radica en que demuestra un flujo completo de cuantizacion de bajo bit para hardware no-GPU (Tenstorrent Blackhole), con metricas de fidelidad (KL medio de 0,008462 frente a BF16) y de rendimiento medidas sobre TT-QuietBox 2.

La ficha se centra en el artefacto cuantizado y su ejecucion en Tensix mediante `tensix-runner`; no se dispone de informacion detallada sobre la arquitectura interna ni el entrenamiento del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base incluye capas de atencion, DeltaNet y MLP; el numero de capas observado en las pruebas es al menos 32, indices 0 a 31) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (las pruebas de KL cubren entradas de 152 a 16.384 tokens) |
| Tipos de cuantizacion | Block-floating-point `bfloat4_b` para atencion, DeltaNet y MLP; resto de tensores en BF16; empaquetado como tiles Tensix |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`), safetensors; desempacables a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion post-entrenamiento (GPTQ, segun el repositorio `tensix-bfp-gptq`) del modelo Cloudflare/clef-flash. Las capas de atencion, DeltaNet y MLP se convierten a `bfloat4_b`, un formato de bloque de punto flotante de 4 bits disenado para las unidades Tensix de Tenstorrent; el resto de tensores se mantiene en BF16. Los pesos resultantes se almacenan como tiles nativos de Tensix, lo que permite cargarlos directamente con `tensix-runner` sin conversion en tiempo de ejecucion.

La fidelidad de la cuantizacion se mide con la divergencia KL media entre las distribuciones de opciones permitidas de BF16 y de la version cuantizada: 0,008462 sobre 44 registros, 55 preguntas y 40 preguntas etiquetadas, con longitudes de 152 a 16.384 tokens. En las pruebas de ejecucion, las capas 0, 16 y 31 alcanzan un PCC (coeficiente de correlacion de Pearson) de al menos 0,999951, y la decodificacion greedy coincide con Transformers en 32/32 casos con 1 chip y en 31+1/32 con 2 y 4 chips. No se dispone de datos sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Clasificacion de texto (pipeline `text-classification` declarado en Hugging Face).
- Generacion de texto y decodificacion autoregresiva (las pruebas incluyen decodificacion greedy y prefill de 512 tokens).
- Razonamiento de opcion multiple: la evaluacion KL se realiza sobre distribuciones de opciones permitidas en preguntas etiquetadas.
- Soporte multilingue limitado a ingles y coreano.
- Ejecucion en hardware Tenstorrent Tensix (Blackhole p300c) mediante `ttnn` y `tensix-runner`, con escalado a 1, 2 y 4 chips (TP1, TP2, TP4).
- Compatibilidad con decodificacion especulativa MTP (desactivada en las mediciones publicadas).
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Clasificacion de texto en produccion sobre acceleradores Tenstorrent: el modelo puede desplegarse en TT-QuietBox 2 para tareas de clasificacion y decision con un consumo medido de 69,9 W a 1 chip, adecuado para entornos con restricciones energeticas.
- Evaluacion de opcion multiple y decision automatizada: las pruebas de KL sobre preguntas etiquetadas indican que el modelo conserva la distribucion de opciones del modelo base, util para sistemas de seleccion entre alternativas.
- Inferencia de bajo consumo en edge o centros de datos no-GPU: con 1,09 J/token a 1 chip y 64,13 tok/s sostenidos, es viable para cargas de generacion moderada donde el coste energetico es critico.
- Escalado horizontal con tensor parallelism: el soporte TP2 y TP4 permite aumentar el throughput hasta 131,99 tok/s sostenidos con 4 chips, util para servir varios usuarios concurrentes.
- Procesamiento de contexto largo: las pruebas cubren entradas de hasta 16.384 tokens, adecuado para clasificacion de documentos extensos o resumenes con contexto amplio.
- Investigacion en cuantizacion de bajo bit: el artefacto sirve como referencia reproducible para estudiar el impacto de `bfloat4_b` en capas de atencion y DeltaNet, con metricas KL y PCC publicadas.
- Integracion en pipelines de evaluacion de hardware: el repositorio `tensix-runner` y las instrucciones de carga permiten incorporar el modelo a benchmarks de rendimiento y energia en plataformas Tenstorrent.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificacion sostenida (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.032,29 | 60,01 | 59,52 | 64,13 | 69,9 | 1,090 |
| `bfp4-packed/` | 2 | 4.326,19 | 88,19 | 86,32 | 94,83 | 134,1 | 1,414 |
| `bfp4-packed/` | 4 | 5.112,71 | 118,95 | 109,09 | 131,99 | 236,9 | 1,794 |

Metricas de fidelidad: KL medio de 0,008462 frente a BF16 sobre 44 registros, 55 preguntas y 40 preguntas etiquetadas (152 a 16.384 tokens). PCC de al menos 0,999951 en las capas 0, 16 y 31. Coincidencia de decodificacion greedy con Transformers: 32/32 con 1 chip, 31+1/32 con 2 y 4 chips.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica directamente; el modelo esta disenado para ejecutarse en aceleradores Tenstorrent, no en GPU. El tamano empaquetado es de 9,14 GB.
- GPU recomendadas: no disponible; el artefacto esta orientado a Tenstorrent Blackhole p300c (TT-QuietBox 2) con `ttnn 0.83.0`.
- Cabe en GPU consumer: no disponible; no se documenta ejecucion en GPU. Los pesos pueden desempacarse a BF16 con `tensix_bfp.packed unpack`, pero no se especifican requisitos de memoria para ese caso.
- Opciones de despliegue: `tensix-runner` (v0.2.0 o posterior) sobre Tenstorrent; desempacado a BF16 mediante `tensix-bfp-gptq`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: segun la tabla de benchmarks, 64,13 tok/s sostenidos con 1 chip, 94,83 tok/s con 2 chips y 131,99 tok/s con 4 chips; prefill pp512 de 3.032,29 tok/s a 1 chip.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la misma categoria (cuantizaciones para Tenstorrent o versiones cuantizadas de Cloudflare/clef-flash).

## Limitaciones y advertencias

- El modelo base esta etiquetado como `text-classification`; no se documentan capacidades generativas generales ni de razonamiento complejo mas alla de las pruebas de opcion multiple.
- Idiomas limitados a ingles y coreano; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- La cuantizacion a `bfloat4_b` introduce una divergencia media de KL de 0,008462 frente a BF16; en tareas sensibles a la precision puede ser necesario validar el impacto.
- El artefacto depende de hardware Tenstorrent y de `tensix-runner`; no es portable a GPU sin desempacar a BF16, y no se especifican requisitos de memoria para ese flujo.
- Requiere codigo personalizado (`custom-code` en los tags); la carga con `transformers` estandar puede no funcionar directamente.
- La licencia Apache 2.0 permite uso comercial, pero se debe citar Cloudflare/clef-flash y respetar los avisos de `NOTICE` y `CODE_LICENSE`.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni datos de entrenamiento del modelo base.
- El recuento de parametros no esta verificado; no se debe inferir el tamano del modelo a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-flash-Tensix-BFP4
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/clef-flash-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: ./BENCHMARKS.md (referenciado en la model card)
