# V3sr/NemoChonk-Nano-95B-A7B-chonk-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-chonk-GGUF es un repositorio de pesos GGUF derivados de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo Mixture-of-Experts (MoE) de Mistral AI con 95.000 millones de parametros totales y 7.000 millones activos por token (arquitectura 95B-A7B). El repositorio, publicado por el usuario V3sr, no contiene el modelo completo sino una cabeza borrador MTP-2 (Multi-Token Prediction) cuantizada para decodificacion especulativa, disenada para funcionar con el motor `chonk.cpp` y con `llama.cpp`.

El problema que resuelve es el cuello de botella de memoria en GPUs de consumo: la cabeza MTP oficial en BF16 ocupa 4,76 GiB de VRAM, mientras que esta version cuantizada (`Q3_K` en la cabeza de salida y `Q2_K` en los expertos del borrador) ocupa 1,80 GiB, liberando 2,96 GiB para la cache de expertos calientes. Segun el autor, mantiene verificacion matematicamente sin perdidas sobre el modelo objetivo, con una tasa de aceptacion MTP-2 del 69,5%-78,5%.

Es relevante ahora porque demuestra que un MoE de 95B con expertos nativos MXFP4 puede ejecutarse a 107,9 tok/s (decode 4k/128) en una unica RTX 3090 de 24 GB con 64 GB de DDR5, un hito practico para inferencia de modelos de gran escala en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), modelo base Mistral 5 Nano; el repo contiene una cabeza borrador MTP-2 para decodificacion especulativa |
| Parametros totales | 95B (segun nombre del modelo base; alcance sin verificar) |
| Parametros activos | 7B (segun nombre del modelo base; alcance sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: `Q3_K` (cabeza de salida MTP), `Q2_K` (expertos del borrador); el modelo objetivo se distribuye como `Q8_0-MXFP4` |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | GGUF (compatible con llama.cpp y chonk.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts de Mistral AI con 95B de parametros totales y 7B activos, con 56 tensores de expertos enrutados en formato nativo MXFP4. El repositorio aporta una cabeza de prediccion multi-token (MTP-2) cuantizada que actua como modelo borrador para decodificacion especulativa: genera hasta dos tokens candidatos por paso que luego se verifican contra el modelo objetivo. La verificacion es matematicamente sin perdidas respecto al objetivo, segun el autor.

El modelo objetivo recomendado (`Q8_0-MXFP4`, 49,72 GiB) mantiene los 56 tensores de expertos MXFP4 byte a byte identicos al original y solo cuantiza el tronco denso a `Q8_0`, con un incremento de perplejidad WikiText-2 de +0,17% frente a BF16-MXFP4, KLD medio de 0,00211 y 98,125% de coincidencia en top-1. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Razonamiento y generacion de codigo (el autor reporta pruebas de edicion de codigo con 158,34 tok/s en caliente).
- Decodificacion especulativa MTP-2 integrada en llama.cpp (`--spec-type draft-mtp`), con aceptacion del 69,5%-78,5% y longitud media de 2,39-2,57 tokens.
- Soporte de multiples usuarios concurrentes: 209,08 tok/s agregados con 8 usuarios.
- Compatible con endpoints (tag `endpoints_compatible`).
- Capacidades multilingues: no disponible.
- Tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de un MoE de 95B en una RTX 3090 de 24 GB: combinando el modelo objetivo `Q8_0-MXFP4` con esta cabeza MTP cuantizada y cache de expertos en RAM del host, se obtienen 107,9 tok/s en decode 4k/128, viable para asistentes locales de uso personal.
- Edicion de codigo asistida en IDE: el autor reporta 158,34 tok/s en caliente con `ngram-mod,draft-mtp` en tareas de edicion de codigo, lo que permite completado y refactorizacion interactivos sin latencia perceptible.
- Servicio de chat multiusuario autoalojado: con 209,08 tok/s agregados para 8 usuarios concurrentes, es adecuado para equipos pequenos que quieran un endpoint compatible con la API de llama-server sin depender de la nube.
- Investigacion sobre decodificacion especulativa: el repositorio incluye la cabeza MTP cuantizada y recetas de cuantizacion, util para reproducir y comparar tasas de aceptacion y KLD frente a la cabeza BF16.
- Prototipado de pipelines de agentes: el modelo base es conversacional y compatible con endpoints; la cabeza MTP acelera iteraciones multi-paso donde la latencia de decode domina.
- Evaluacion de cuantizacion hibrida: el enfoque `Q8_0` en tronco denso + `MXFP4` en expertos permite estudiar el compromiso calidad/memoria con metricas publicadas (KLD 0,00211, +0,17% PPL), util para decidir despliegues en produccion.

## Benchmarks y rendimiento

Resultados verificados por el autor en 1x RTX 3090 24 GB + 64 GB DDR5:

| Metrica | Resultado |
|---|---|
| Decode 4k in / 128 out | 107,92 tok/s mediana |
| Prefill | 576 tok/s |
| Prompt corto (256 out) | 93,09 tok/s frio / 99,41 tok/s caliente (3,32x / 3,55x vs 28,00 tok/s con offload estatico) |
| Edicion de codigo (`ngram-mod,draft-mtp`) | 158,34 tok/s caliente |
| 8 usuarios concurrentes | 209,08 tok/s agregados |
| WikiText-2 KLD (32 x 512 tokens) | 0,00211 KLD medio, 98,15% mismo top-1 vs Q8 estandar; 98,125% vs BF16-MXFP4 oficial, +0,17% PPL |
| Aceptacion MTP-2 | 69,5%-78,5%, longitud media 2,39-2,57 |
| VRAM pico | 21,88 GiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 21,88 GiB pico en el escenario verificado (modelo objetivo `Q8_0-MXFP4` de 49,72 GiB con expertos en RAM del host + cabeza MTP cuantizada de 1,80 GiB).
- GPU recomendadas: RTX 3090 de 24 GB (verificado); el autor menciona un notebook Colab G4 con RTX PRO 6000 de 96 GB como acompanamiento.
- Cabe en GPU de consumo: si, en RTX 3090 de 24 GB con al menos 64 GB de DDR5 para los expertos en host RAM.
- Opciones de despliegue: llama.cpp (`llama-server` con `--spec-type draft-mtp --spec-draft-n-max 2 --spec-draft-n-ubatch 64 --moe-cache-mib 12447 --moe-cache-cpu-share 0.00`) y chonk.cpp (script `run_nemochonk_3090_108tps.ps1`).
- Latencia y throughput: 107,92 tok/s decode mediana, 576 tok/s prefill, 209,08 tok/s agregados con 8 usuarios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B (este repo, cabeza MTP) | 95B totales / 7B activos | no disponible | 107,9 tok/s en RTX 3090 | Mistral 5 Ecosystem Open-Weight | GGUF en HF, 0 descargas |
| Mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B activos | no disponible | no disponible | Mistral 5 Ecosystem Open-Weight | Modelo base oficial en HF |
| Modelo objetivo `Q8_0-MXFP4` (autocuantizado) | 95B / 7B activos | no disponible | 28,00 tok/s con offload estatico | Mistral 5 Ecosystem Open-Weight | Generable localmente con `llama-quantize` |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio contiene solo la cabeza borrador MTP cuantizada (1,80 GiB), no el modelo completo; requiere descargar o generar el modelo objetivo `Q8_0-MXFP4` (49,72 GiB) por separado.
- El modelo objetivo pre-cuantizado estaba pendiente de subida ("upload is queued next") en el momento de la publicacion, por lo que el usuario debe cuantizarlo localmente.
- El modelo base es una version "Preview"; puede cambiar sin aviso.
- Licencia "other" (Mistral 5 Ecosystem Open-Weight License): es necesario revisar los terminos de `LICENSE.md` antes de uso comercial; no es una licencia permisiva estandar.
- Los benchmarks son del autor y no han sido verificados de forma independiente; el repositorio tiene 0 descargas y 0 likes.
- El alcance de los parametros (95B/7B) esta sin verificar; no se deben inferir tamanos de pesos o VRAM a partir de el.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- El rendimiento verificado depende de 64 GB de DDR5 y de la cache de expertos en RAM del host; en configuraciones con menos RAM o ancho de banda menor el throughput caera.
- El despliegue requiere parches y scripts especificos de chonk.cpp o versiones concretas de llama.cpp con soporte MTP.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/V3sr/NemoChonk-Nano-95B-A7B-chonk-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Proyecto chonk.cpp (parches, PRs, benchmarks firmados, notebook Colab): https://github.com/V3sr/chonk.cpp
