# Xylolabs/AREX-2-Tenstorrent-Tensix

## Resumen

AREX-2-Tenstorrent-Tensix es una cuantizacion de los pesos de BAAI/AREX-2 (a su vez un ajuste fino orientado a agentes de Qwen/Qwen3.8-27B) realizada por Xylolabs y empaquetada en tiles de Tensix para los NPU de Tenstorrent (Wormhole y Blackhole). El paquete usa formatos de punto flotante de bloque propietarios de block-floating-point (bfloat4_b y bfloat8_b) generados con tensix-bfp-gptq, con dos variantes: `bfp4-packed/` (18,572 GB empaquetados) y `bfp8-packed/` (31,927 GB empaquetados), cada una con un unico nivel de precision por carpeta.

El repositorio resuelve un problema concreto de despliegue: llevar un modelo de ~27 000 millones de parametros con capacidades de imagen y texto a un acelerador con memoria limitada por chip (32 GB en Blackhole), donde la version BFP4 cabe en un solo chip con cache para 32K de contexto y la BFP8 requiere al menos dos. Es relevante en el momento actual porque demuestra una via pragmatica de cuantizacion a 4 y 8 bits con bajo coste de divergencia respecto a BF16 (KL media de 0,03640 y 0,00082 respectivamente), medida sobre 16 240 posiciones de WikiText-2 y Wikipedia en coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (herencia de Qwen/Qwen3.8-27B, ajustado por BAAI); pesos empaquetados en tiles Tensix con block-floating-point |
| Parametros totales | ~27 000 millones (derivado del alias `arex-2:27b` y del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 000 tokens en la configuracion de cache documentada (2,1 GB de cache) |
| Tipos de cuantizacion | bfloat4_b (BFP4), bfloat8_b (BFP8), bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en carpetas `bfp4-packed/` y `bfp8-packed/`; unpack a BF16 mediante `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo base BAAI/AREX-2 es un ajuste fino orientado a agentes de Qwen/Qwen3.8-27B, segun declara la model card. Xylolabs no reentrena los pesos: aplica cuantizacion por GPTQ adaptada al esquema block-floating-point de Tenstorrent (tensix-bfp-gptq) y empaqueta las matrices en tiles que el runtime tt-metal/ttnn puede ejecutar directamente sobre Tensix. La model card menciona explicitamente modulos de atencion, DeltaNet y MLP como los que reciben bfloat4_b o bfloat8_b, mientras que el resto (incluida la LM head en BFP4) permanece en bf16 o bfloat8_b segun la variante.

La precision por modulo es distinta en cada carpeta: en BFP4, atencion, DeltaNet y MLP usan bfloat4_b, la LM head bfloat8_b y el resto bf16; en BFP8, atencion, DeltaNet y MLP usan bfloat8_b y el resto bf16. La evaluacion de la divergencia frente a BF16 reporta una KL media de 0,03640 para BFP4 y 0,00082 para BFP8 sobre 16 240 posiciones de WikiText-2 y Wikipedia en coreano, con y sin plantilla de chat. La model card indica que la decodificacion probada es traced y sin MTP (multi-token prediction), con coincidencia greedy-32 de 32/32 frente a transformers y un PCC por capa mayor o igual a 0,999972. No hay datos sobre datos de entrenamiento, RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base.
- Entrada de imagen y texto (pipeline `image-text-to-text`), soportada en Blackhole con `tensix-runner` v0.4.0 o posterior segun la model card.
- Orientacion a agentes y ajuste fino especifico para tareas de agente (segun la descripcion de BAAI/AREX-2).
- Ejecucion en hardware Tenstorrent Tensix mediante tt-metal, ttnn y tt-forge.
- Perfilado con trazas (`--trace`) y ejecucion con kernels personalizados (`--kernels`).
- Integracion en oTensix bajo el nombre corto `arex-2:27b`.
- Capacidades de tool calling, function calling, razonamiento matematico y multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un modelo de 27B en un unico chip Blackhole: con `bfp4-packed/` el modelo ocupa 20,7 GB incluyendo cache para 32K de contexto, por debajo de los 32 GB del chip, lo que permite servir un modelo de gran tamano sin cluster.
- Escalado a 4 chips para mayor throughput: la configuracion BFP4 en 4 chips alcanza 45,73 tok/s en tg128 y 52,70 tok/s en regimen estacionario, util para cargas de agente que combinan prompts largos con generacion.
- Servicio con maxima fidelidad numerica mediante `bfp8-packed/`: la KL media de 0,00082 frente a BF16 lo hace adecuado cuando la tarea exige poca deriva respecto al modelo original, en configuracion de 2 o 4 chips.
- Evaluacion comparativa de cuantizacion en hardware propio: las carpetas BFP4 y BFP8 permiten medir en un mismo modelo la relacion precision/latencia antes de fijar el despliegue en produccion.
- Flujos multimodales imagen-texto: la app `tensix-runner` con `--image` permite pasar imagenes junto con el texto para tareas de descripcion o razonamiento visual sobre el NPU.
- Integracion en pipelines de agentes sobre oTensix: el identificador `arex-2:27b` permite invocar el modelo desde una pila de orquestacion de agentes sin construir el empaquetado de pesos a mano.
- Ajuste de kernels y benchmarking de precision: `tensix-kernels` y la opcion de unpack a BF16 con tensix-bfp-gptq permiten comparar los pesos empaquetados contra BF16 en el mismo hardware antes de elegir variante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K ni equivalentes) en la informacion disponible. Si hay metricas de precision y de rendimiento del empaquetado, recogidas por el autor:

Fidelidad respecto a BF16 (KL media sobre 16 240 posiciones de WikiText-2 y Wikipedia en coreano):

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| Xylolabs BFP4 `bfp4-packed/` | Atencion, DeltaNet y MLP en bfloat4_b; LM head en bfloat8_b; resto bf16 | 18,572 | 0,03640 |
| Xylolabs BFP8 `bfp8-packed/` | Atencion, DeltaNet y MLP en bfloat8_b; resto bf16 | 31,927 | 0,00082 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de placa de 180 W, batch 1, decodificacion trazada sin MTP):

| Carpeta | Chips | pp512 | tg128 | d4096 | Estacionario | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.008,12 | 21,45 | 20,99 | 22,08 | 77,9 | 3,529 |
| `bfp4-packed/` | 2 | 1.599,82 | 31,85 | 31,36 | 33,58 | 143,4 | 4,270 |
| `bfp4-packed/` | 4 | 1.785,25 | 45,73 | 45,41 | 52,70 | 264,6 | 5,020 |
| `bfp8-packed/` | 2 | 1.348,05 | 23,17 | 22,89 | 24,03 | 148,3 | 6,171 |
| `bfp8-packed/` | 4 | 2.017,04 | 37,83 | 36,58 | 40,35 | 277,1 | 6,869 |

Las mediciones provienen de `tensix-runner` (fuentes del 15 al 18 de diciembre de 2026) con `tensix-kernels` sobre TT-NN 0.83.0. La coincidencia greedy-32 con transformers es 32/32 en todas las filas y el PCC por capa es mayor o igual a 0,999972.

## Requisitos de hardware

- NPU Tenstorrent Tensix: Wormhole y Blackhole. No es un paquete para GPU NVIDIA, AMD ni Apple.
- Presupuesto de memoria por carpeta: `bfp4-packed/` ocupa 20,7 GB con cache para 32K de contexto y cabe en un solo chip Blackhole (32 GB); `bfp8-packed/` ocupa 34,1 GB con la misma cache y necesita al menos dos chips.
- Configuraciones medidas en Blackhole TT-QuietBox 2: 1, 2 y 4 chips para BFP4; 2 y 4 chips para BFP8.
- Consumo medido por placa p300c (limite 180 W): 77,9 W con 1 chip BFP4, hasta 277,1 W con 4 chips BFP8.
- Eficiencia energetica reportada: 3,529 J/tok con 1 chip BFP4 frente a 6,171 J/tok con 2 chips BFP8.
- Despliegue: runtime `tensix-runner` (v0.4.0 o superior para entrada de imagen), kernels `tensix-kernels` (rama v0.4.0), pila TT-NN 0.83.0, y `tensix-bfp-gptq` para unpack a BF16. La integracion en oTensix usa el alias `arex-2:27b`.
- No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- La primera ejecucion compila los kernels y tarda mas que las posteriores.

## Comparativa con modelos similares

No hay datos de modelos comparables con cuantizacion equivalente para Tensix en la informacion disponible. La referencia interna del propio paquete es la comparacion entre sus dos variantes y el base BF16:

| Variante | Chips minimos (32K ctx) | Tamano (GB) | KL media a BF16 | tg128 (1 chip) | tg128 (4 chips) | J/tok (mejor caso) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 20,7 con cache | 0,03640 | 21,45 | 45,73 | 3,529 |
| `bfp8-packed/` | 2 | 34,1 con cache | 0,00082 | no disponible (no cabe) | 37,83 | 6,869 |
| BF16 de referencia | no disponible | no disponible | 0 (referencia) | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El paquete esta acoplado al hardware Tenstorrent (tiles Tensix, tt-metal, tt-forge): no es portable a GPU sin reconstruir los pesos desde el modelo base.
- La variante BFP4 introduce una divergencia no despreciable (KL media 0,03640), aproximadamente 44 veces mayor que la BFP8 (0,00082); en tareas sensibles conviene validar con evaluaciones propias.
- La BFP8 no cabe en un unico chip Blackhole con contexto de 32K: requiere al menos dos chips.
- El contexto documentado es de 32K; no hay datos sobre ventanas mayores ni sobre el comportamiento fuera de ese rango.
- No se declaran idiomas soportados en la metadata; la evaluacion de KL incluye coreano, pero no hay lista oficial de cobertura linguistica.
- No se han publicado benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K), solo metricas de divergencia frente a BF16.
- Las cifras de rendimiento se han obtenido con decodificacion trazada y sin MTP; activar MTP u otras optimizaciones puede cambiar las cifras.
- La primera ejecucion compila kernels y presenta una latencia inicial elevada; hay que tenerlo en cuenta en arranques en frio.
- El proyecto es independiente y no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Aunque la licencia es Apache 2.0 (coincidente con el modelo base), las modificaciones se documentan en `NOTICE`; conviene revisar ese fichero antes de redistribuir.
- El modelo base es un ajuste fino orientado a agentes: no hay informacion sobre sesgos, tasas de alucinacion ni datos de entrenamiento, por lo que no se pueden acotar esos riesgos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/AREX-2-Tenstorrent-Tensix
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/arex-2-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio oTensix: https://github.com/XylolabsInc/oTensix
- Benchmarks detallados del empaquetado: ./BENCHMARKS.md (en el repositorio del modelo)
- Modelo base BAAI/AREX-2: https://huggingface.co/BAAI/AREX-2
- Modelo de origen Qwen/Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
