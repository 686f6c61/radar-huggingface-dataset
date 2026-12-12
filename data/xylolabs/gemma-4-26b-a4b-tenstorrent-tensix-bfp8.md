# Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix-BFP8

## Resumen

Gemma 4 26B-A4B es un modelo multimodal de Google (familia Gemma 4) publicado en 2026, con arquitectura de mezcla de expertos (MoE) y 26.544 millones de parametros totales. Esta ficha concreta no es el modelo original, sino una cuantizacion realizada por Xylolabs para aceleradores Tenstorrent Tensix (Wormhole y Blackhole), usando un esquema de coma flotante por bloques (BFP4/BFP8) en lugar de la cuantizacion entera habitual. El objetivo es ejecutar el modelo en hardware NPU de Tenstorrent, no en GPU convencionales.

La relevancia de esta publicacion radica en que demuestra la viabilidad de servir un MoE multimodal de 26B en un chip de inferencia de bajo consumo: los datos del autor reportan 19 tok/s de decodificacion con un consumo de 45,6 W en una sola Blackhole. El repositorio incluye dos carpetas empaquetadas (`bfp4-packed/` y `bfp8-packed/`) con los pesos ya convertidos a tiles de Tensix, listos para cargarse con `tensix-runner`.

Es importante subrayar que estos pesos no son un checkpoint de Transformers al uso: requieren el runtime propietario de Xylolabs y no funcionan directamente en vLLM, llama.cpp ni Ollama. La torre de vision del modelo base aun no se ejecuta en el dispositivo, por lo que de momento solo se puede usar la parte de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, base google/gemma-4-26B-A4B |
| Parametros totales | 26.544.133.710 |
| Parametros activos | no disponible (el nombre A4B sugiere ~4B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) en atencion, MLP y expertos enrutados; resto en bf16; empaquetado en tiles Tensix |
| Idiomas soportados | no disponible (la evaluacion KL usa texto en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensix tiles (`tensix_pack.json`, `quant4.json`); conversion a bf16 via `tensix_bfp.packed` |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE), segun la nomenclatura `26B-A4B` (26B totales, aproximadamente 4B activos por token). La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esa informacion corresponderia al informe tecnico de Gemma 4 (arXiv:2607.02770), que no se incluye en los datos proporcionados.

La innovacion de esta publicacion es el metodo de cuantizacion: en lugar de escalas enteras, se usa coma flotante por bloques (block floating point) con formatos `bfloat4_b` y `bfloat8_b`, que se mapean directamente a las operaciones nativas de los Tensix cores. El autor reporta una divergencia media de KL frente a BF16 de 0,00268 para BFP8 y 0,04541 para BFP4, medidas sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). Los pesos se almacenan como bytes de tile TT-NN y se cargan con `tensix-runner` (version e4361257 o posterior).

## Capacidades

- Generacion de texto y razonamiento: el modelo base es de proposito general; en el dispositivo se ha validado la generacion de texto con decodificacion greedy.
- Modalidad imagen-texto declarada en el pipeline (`image-text-to-text`), pero la torre de vision no se ejecuta aun en Tenstorrent; solo hay soporte de texto en el dispositivo.
- Cuantizacion con preservacion de calidad: la tabla de KL permite elegir entre BFP4 (mayor compresion, 17,9 GB) y BFP8 (mayor fidelidad, 30,2 GB).
- Ejecucion en NPU: prefill y decodificacion por lotes de 1 con `tensix-runner`.
- Validacion de fidelidad: 32 tokens greedy coinciden con Transformers sobre los mismos pesos, y las capas 0, 15 y 29 alcanzan PCC de al menos 0,99997.
- Tool calling, agentes, capacidades multilingues o modo thinking: no confirmadas en la informacion disponible para esta version cuantizada.

## Casos de uso

- Inferencia de bajo consumo en el borde: desplegar un MoE de 26B en una Blackhole con 45,6 W de consumo de decodificacion permite servir generacion de texto en entornos con restricciones energeticas, como estaciones remotas o equipos embebidos.
- Laboratorios de investigacion en hardware alternativo: comparar el comportamiento de BFP4 frente a BFP8 con la metrica de KL publicada para estudiar el impacto de la cuantizacion por bloques en modelos MoE.
- Prototipado de asistentes de texto en NPU: usar `tensix-runner` para validar pipelines de generacion antes de portar cargas mayores al mismo acelerador.
- Evaluacion de fidelidad numerica: el repo aporta comprobaciones de PCC por capas y coincidencia de tokens, utiles para auditar la reproducibilidad de la cuantizacion en produccion.
- Servicio de texto en ingles y coreano: la evaluacion KL cubre ambos idiomas, por lo que es un punto de partida razonable para cargas en esos idiomas, aunque no hay garantias formales de calidad.
- Despliegue en clústeres Tenstorrent: al estar empaquetado como tiles TT-NN, se integra en flujos existentes de TT-Forge y TT-Metal para servir modelos en tarjetas Wormhole o Blackhole.
- Conversion y reempaquetado: usar `tensix_bfp.packed` para descomprimir a bf16 y ejecutar el modelo en Transformers para comparaciones o fine-tuning posterior.

## Benchmarks y rendimiento

Datos publicados por el autor en Blackhole (TT-QuietBox 2, un chip de una placa p300c, lote 1, decodificacion eager sin MTP, relojes de fabrica, media de 3 ejecuciones, TT-NN 0.83.0):

| Metrica | BFP4 |
|---|---|
| Prefill pp512 (tok/s) | 1.719 |
| Primer token con prompt de 512 tokens (ms) | 297,9 |
| Decodificacion tg128 (tok/s) | 19,0 |
| Decodificacion a profundidad 4096 (tok/s) | 17,7 |
| Consumo en decodificacion (W) | 45,6 |

Calidad de cuantizacion (KL medio frente a BF16 sobre 8.184 posiciones):

| Formato | Tamano empaquetado (GB) | KL medio |
|---|---|---|
| BFP4 | 17,926 | 0,04541 |
| BFP8 | 30,168 | 0,00268 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: NPU Tenstorrent Tensix (Wormhole o Blackhole). No se ejecuta en GPU NVIDIA ni AMD con este formato.
- VRAM: no aplica; el modelo reside en la memoria del acelerador. Tamano empaquetado de 17,9 GB (BFP4) o 30,2 GB (BFP8).
- GPU recomendadas: no disponible; el modelo no esta pensado para GPU.
- Cabe en GPU de consumo: no, en el formato publicado. Solo via descompresion a bf16 para Transformers, que requeriria memoria muy superior a la de una GPU consumer.
- Despliegue: `tensix-runner` (e4361257 o posterior) sobre TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 297,9 ms hasta el primer token con prompt de 512 tokens y 19 tok/s de decodificacion en una Blackhole, con 45,6 W.
- Almacenamiento: el repositorio completo ocupa 44,0 GB; conviene descargar solo la carpeta del formato deseado con `hf download --include`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs gemma-4-26B-A4B BFP8 (esta ficha) | 26,5B totales | no disponible | Tensix tiles, NPU Tenstorrent | Apache 2.0 | Hugging Face, 240 descargas |
| google/gemma-4-26B-A4B (base) | 26,5B totales | no disponible | safetensors/Transformers, GPU | Apache 2.0 | Hugging Face |
| Cuantizaciones GGUF/AWQ del mismo base | 26,5B totales | no disponible | GGUF / int4, GPU y CPU | Apache 2.0 | no disponible en la informacion |

La comparacion directa con alternativas cuantizadas para GPU no puede completarse con los datos aportados; no se dispone de cifras de rendimiento de esas variantes en esta busqueda.

## Limitaciones y advertencias

- Dependencia de hardware propietario: los pesos solo cargan con `tensix-runner`; no son portables a otros runtimes sin descomprimir a bf16.
- Vision no operativa en dispositivo: la torre de vision del modelo base no se ejecuta aun en Tenstorrent; solo hay soporte de texto.
- Idiomas: la evaluacion KL cubre ingles y coreano; no hay datos de calidad para castellano ni otros idiomas.
- Perdida de calidad en BFP4: el KL medio es 0,04541, aproximadamente 17 veces mayor que en BFP8; para tareas sensibles conviene BFP8.
- Sin benchmarks de tareas: no hay resultados de MMLU, HumanEval u otros, por lo que la calidad funcional no esta cuantificada.
- Riesgo de alucinacion: inherente al modelo base; no hay evaluaciones especificas en esta version cuantizada.
- Sesgos: no documentados en la informacion disponible; heredables del modelo base.
- Licencia: Apache 2.0 segun la model card, pero conviene revisar `NOTICE` y la licencia del modelo base para uso comercial.
- Madurez: repositorio reciente (noviembre-diciembre de 2026), 240 descargas y 1 like; ecosistema y tooling jovenes.
- Requiere versiones concretas de firmware y KMD; actualizaciones del stack pueden romper la compatibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Repositorio de codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runtime de inferencia: https://github.com/XylolabsInc/tensix-runner
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Informe tecnico de Gemma 4: https://arxiv.org/abs/2607.02770
- Benchmarks completos: BENCHMARKS.md en el repositorio de Hugging Face
