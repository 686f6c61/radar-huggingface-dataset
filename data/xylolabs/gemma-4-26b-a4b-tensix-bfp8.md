# Xylolabs/gemma-4-26B-A4B-Tensix-BFP8

## Resumen

Xylolabs/gemma-4-26B-A4B-Tensix-BFP8 es una version cuantizada en block floating point (BFP8) de google/gemma-4-26B-A4B, publicada por Xylolabs mediante su herramienta tensix-bfp-gptq. El modelo empaqueta los pesos en formato `bfloat8_b` para las capas de atencion, MLP y expertos enrutados, dejando el resto en `bf16`, y esta preparado para ejecutarse en los NPUs Tenstorrent Wormhole y Blackhole a traves de tensix-runner. La model card documenta ademas una variante BFP4 (`bfp4-packed/`) en el mismo repositorio.

Se trata de un modelo multimodal de imagen y texto (pipeline `image-text-to-text`) derivado del Gemma 4 26B-A4B, una arquitectura de mezcla de expertos con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos segun el sufijo A4B del nombre. El reprocesado de pesos en BFP8 reduce el tamanho empaquetado a 30,168 GB, frente a los 44,0 GB del repositorio completo, y permite ejecutar inferencia en NPUs de 32 GB de memoria por chip. La relevancia actual es que habilita el despliegue de un modelo MoE multimodal en hardware Tenstorrent, un ecosistema alternativo a las GPU convencionales, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivada de google/gemma-4-26B-A4B |
| Parametros totales | 26.000 millones (segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | No especificada; el benchmark de cache documenta un contexto de 32K |
| Tipos de cuantizacion | Block floating point: `bfloat8_b` (BFP8) y `bfloat4_b` (BFP4) |
| Idiomas soportados | no disponible (la evaluacion KL cubre WikiText-2 y Wikipedia coreana) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas empaquetadas `bfp8-packed/` y `bfp4-packed/`; unpack a BF16 disponible) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del base google/gemma-4-26B-A4B. Las capas de atencion, MLP y expertos enrutados se almacenan en `bfloat8_b` (block floating point de 8 bits con escala por bloque), mientras que el resto de tensores permanece en `bf16`. La variedad BFP4 aplica `bfloat4_b` a esas mismas capas. El proceso de cuantizacion emplea tensix-bfp-gptq y la inferencia se ejecuta en Tenstorrent Wormhole y Blackhole a traves de tensix-runner sobre TT-NN 0.83.0 y tensix-kernels v0.4.0.

No se dispone de detalles sobre los datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF o DPO). La fidelidad de la cuantizacion se mide con divergencia KL media sobre 8.184 posiciones de WikiText-2 test y Wikipedia coreana en texto plano: 0,00268 para BFP8 y 0,04541 para BFP4. La model card documenta una coincidencia greedy de 32/32 tokens frente a transformers en todos los modos de tensor parallel, con PCC de capa igual o superior a 0,999977. Se soporta decodificacion especulativa (MTP) como opcion, aunque las cifras de rendimiento publicadas se miden con MTP desactivado.

## Capacidades

- Generacion de texto y razonamiento, heredadas del modelo base.
- Comprension de imagen y texto: pipeline `image-text-to-text`; la model card indica que el modo `--image` funciona en Blackhole con tensix-runner v0.4.0 o superior.
- Procesamiento multimodal con prompts de imagen y texto combinados.
- Inferencia en hardware Tenstorrent (Wormhole y Blackhole) mediante tensix-runner, con soporte de tensor parallel (TP2, TP4).
- Modo de decodificacion especulativa (MTP) disponible y desactivable.
- Compatibilidad de carga con la libreria transformers en el espacio de pesos empaquetado.
- Capacidad de tool calling: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia multimodal en NPUs Tenstorrent: el modelo se ejecuta en Blackhole usando tensix-runner, con la opcion `--image` para entrada de imagen mas texto, lo que permite desplegar un MoE multimodal en hardware no NVIDIA.
- Servicio de inferencia con contexto largo en una sola chip: con el paquete BFP4 y la cache de un contexto de 32K (7,4 GB), el modelo ocupa 25,3 GB y cabe en una sola Blackhole de 32 GB.
- Clustering multi-chip para maximizar throughput: con BFP8 empaquetado (30,168 GB) se requieren al menos dos chips; un despliegue TP2 alcanza 2.639,21 tokens en prefill (pp512) y 87,51 tokens/s en decodificacion (tg128).
- Evaluacion de calidad de cuantizacion: la variante BFP8 con KL 0,00268 frente a BF16 permite servir respuestas cercanas al modelo original en tareas de generacion de texto cuando no se quiere depender de GPU.
- Prototipos de investigacion en arquitecturas MoE: el modelo conserva el grafo MoE de Gemma 4 con expertos enrutados cuantizados, util para estudiar el impacto de BFP en modelos con enrazamiento disperso.
- Pipeline de agentes con prompts de imagen: la coincidencia 32/32 en decodificacion greedy frente a transformers garantiza reproducibilidad entre entornos, util para depurar flujos con entrada de imagen y texto.
- Despliegue de bajo consumo energetico en el borde: en una chip Blackhole en modo BFP4 se miden 62,4 W y 0,612 J/token, lo que hace viable la inferencia en entornos con limite termico.

## Benchmarks y rendimiento

Datos reportados en la model card para Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de 180 W, batch 1, decodificacion trazada sin MTP):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.519,67 | 89,28 | 80,54 | 101,85 | 62,4 | 0,612 |
| `bfp4-packed/` | 2 (TP2) | 3.098,96 | 103,71 | 98,58 | 122,14 | 112,5 | 0,921 |
| `bfp4-packed/` | 4 (TP4) | 3.338,33 | 105,24 | 99,80 | 123,21 | 199,6 | 1,620 |
| `bfp8-packed/` | 2 (TP2) | 2.639,21 | 87,51 | 83,47 | 101,87 | 120,4 | 1,181 |

Calidad de cuantizacion (KL media sobre 8.184 posiciones de WikiText-2 test y Wikipedia coreana): 0,04541 para BFP4 y 0,00268 para BFP8.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria por chip: una Blackhole dispone de 32 GB.
- `bfp8-packed/`: 30,168 GB empaquetado; con cache de contexto 32K (7,4 GB) suma 37,5 GB, por lo que necesita al menos dos chips.
- `bfp4-packed/`: 17,926 GB empaquetado; con cache de 32K suma 25,3 GB y cabe en una sola chip.
- Hardware no objetivo: no esta preparado para GPU convencionales (A100, H100, RTX 4090); el formato de pesos y los kernels estan disenados para NPUs Tenstorrent Wormhole y Blackhole.
- Opciones de despliegue: tensix-runner (v0.4.0 o superior), tensix-kernels v0.4.0, TT-NN 0.83.0, oTensix con el nombre corto `gemma4:26b`, y unpack a BF16 con tensix-bfp-gptq para cargar en transformers.
- Rendimiento: entre 2.519,67 y 3.338,33 tokens/s en pp512 y 80,54-105,24 tokens/s en tg128 segun chips y cuantizacion; la primera ejecucion compila los kernels y tarda mas.
- Consumo: 62,4 W (1 chip BFP4) hasta 199,6 W (4 chips BFP4), con 0,612 J/tok como mejor eficiencia energetica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-Tensix-BFP8 | 26B (segun nombre) | 32K segun cache documentada | BFP8/BFP4 empaquetado (safetensors) | Apache 2.0 | Hugging Face, tensix-runner |
| google/gemma-4-26B-A4B | 26B (segun nombre) | no disponible | pesos originales | no disponible | Hugging Face |
| Xylolabs/gemma-4-26B-A4B-Tensix-BFP4 (carpeta del mismo repo) | 26B (segun nombre) | 32K segun cache documentada | BFP4 empaquetado | Apache 2.0 | Hugging Face, una chip Blackhole |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado; el tamanho del repositorio (44,0 GB) incluye multiples carpetas y no debe usarse para inferir VRAM.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,04541 frente a BFP8, que baja a 0,00268; para tareas sensibles a precision conviene BFP8 o el peso BF16 desempaquetado.
- El modelo esta restringido al ecosistema Tenstorrent; no se publican resultados en GPU ni en otros acceleradores.
- Las cifras de rendimiento corresponden a una revision concreta de software (tensix-runner 2026-12-15 a 2026-12-18, TT-NN 0.83.0, tensix-kernels v0.4.0); cambios de version pueden alterar los resultados.
- No se documentan idiomas soportados ni sesgos; la unica evaluacion multilingue es la KL sobre Wikipedia coreana.
- La licencia Apache 2.0 coincide con el modelo base, pero las modificaciones y obligaciones de atribucion deben revisarse en `NOTICE` y `LICENSE` del repositorio.
- El proyecto es comunitario e independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc., y las marcas mencionadas son propiedad de dicha empresa.
- No se han publicado datos de tool calling, agentes ni tendencia a la alucinacion para esta cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio oTensix: https://github.com/XylolabsInc/oTensix
- Benchmarks detallados: BENCHMARKS.md en el repositorio del modelo
