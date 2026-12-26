# Xylolabs/Qwen3.6-27B-Tensix-BFP4

## Resumen

Qwen3.6-27B-Tensix-BFP4 es un empaquetado de pesos cuantizados del modelo multimodal Qwen/Qwen3.6-27B, desarrollado por Xylolabs, optimizado para ejecutarse en aceleradores NPU Tensix de Tenstorrent (generaciones Wormhole y Blackhole). No es un modelo entrenado desde cero: se trata de una cuantizacion post-entrenamiento en formato block floating point (`bfloat4_b`/`bfloat8_b`) mediante GPTQ, con pesos empaquetados listos para el runtime `tensix-runner` y las librerias `tt-metal`, `ttnn` y `tt-forge`.

El modelo conserva la arquitectura y el pipeline `image-text-to-text` del base, es decir, acepta entradas de imagen y texto. Su relevancia practica reside en que permite ejecutar un modelo de 27.000 millones de parametros sobre hardware alternativo a las GPU convencionales, con huellas de memoria reducidas (20,6 GB en BFP4 empaquetado y 32,7 GB en BFP8) y con perdida de fidelidad medida y baja: KL media de 0,03097 (BFP4) y 0,00081 (BFP8) sobre 16.240 posiciones evaluadas.

La distribucion incluye dos variantes de cuantizacion, metricas de rendimiento en configuraciones de 1, 2 y 4 chips Blackhole con tensor parallelism, y una licencia Apache 2.0 heredada del modelo base. A fecha de la informacion disponible el repositorio registra 20 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Qwen/Qwen3.6-27B, con bloques de atencion, DeltaNet y MLP cuantizados (arquitectura del base no detallada en la model card) |
| Parametros totales | 27B (segun nombre del modelo y base_model; recuento no verificado, no inferir de tamanos de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card |
| Tipos de cuantizacion | Block floating point `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8), mediante GPTQ; resto de capas en `bf16` |
| Idiomas soportados | no disponible (evaluacion de KL sobre WikiText-2 y Wikipedia en coreano sugiere cobertura multilingue, no confirmada) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados (`bfp4-packed/`, `bfp8-packed/`), descomprimibles a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-27B y aplica una cuantizacion post-entrenamiento con GPTQ adaptada a formatos block floating point de Tenstorrent (`bfloat4_b` y `bfloat8_b`). Segun la model card, las capas de atencion, DeltaNet y MLP se almacenan en formato block floating point, mientras que el resto de pesos permanecen en `bf16`. Los tensores se empaquetan en directorios `bfp4-packed/` y `bfp8-packed/` para ser consumidos directamente por `tensix-runner` sobre NPU Wormhole y Blackhole.

No se detalla en la informacion disponible el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de RLHF/DPO o decodificacion especulativa), por lo que no puede confirmarse ningun dato al respecto. La evaluacion de la cuantizacion se realiza mediante divergencia KL sobre 16.240 posiciones de WikiText-2 test y Wikipedia en coreano, con plantillas planas y de chat: KL media de 0,03097 para BFP4 y 0,00081 para BFP8. La model card tambien reporta coincidencia de decodificacion greedy-32 con la implementacion de referencia en `transformers` (`31+1/32` en 1 chip y BFP4 TP2; `32/32` exacta en BFP4 TP4 y BFP8 TP2/TP4, con PCC por capa >= 0,999976). Se menciona soporte de MTP (multi-token prediction) desactivado en las pruebas, sin detallar su implementacion.

## Capacidades

- Generacion de texto con el pipeline `image-text-to-text`, es decir, entrada combinada de imagen y texto.
- Razonamiento, codigo y matematicas heredados del modelo base Qwen3.6-27B (capacidades no detalladas explicitamente en la model card).
- Procesamiento de imagenes junto con texto, confirmado por el pipeline declarado y por el flag `--image` de `tensix-runner` (`v0.2.0` o posterior en Blackhole).
- Ejecucion sobre aceleradores Tenstorrent Wormhole y Blackhole mediante `tensix-runner`, `tt-metal`, `ttnn` y `tt-forge`.
- Decodificacion trazada simple (plain traced decode) con MTP desactivado en los benchmarks publicados.
- Desempeno reproducible con `tensix-runner` y kernels de `tensix-kernels` sobre TT-NN 0.83.0.
- Soporte multilingue probable (evaluado con Wikipedia en coreano), aunque no se enumeran idiomas oficiales.
- No hay informacion disponible sobre tool calling, function calling, agentes o modo thinking en la model card.

## Casos de uso

- Inferencia de un modelo multimodal de 27B sobre NPUs Tenstorrent: aprovechar el empaquetado BFP4 (20,6 GB) para desplegar el modelo en configuraciones de 1, 2 o 4 chips Blackhole, evitando GPU convencionales y con control de consumo (78 W a 264 W segun configuracion).
- Investigacion en hardware alternativo: replicar las metricas publicadas (pp512, tg128, d4096, J/tok) en TT-QuietBox 2 para estudios comparativos entre NPU y GPU.
- Servicio de chat multimodal en produccion con restricciones de energia: usar `bfp4-packed/` en configuracion TP2 o TP4 cuando el presupuesto electrico o el coste por token (3,561 a 5,019 J/tok) sea la variable critica.
- Evaluacion de cuantizacion block floating point: emplear la variante BFP8 (KL 0,00081) como referencia casi sin perdida y comparar contra BFP4 (KL 0,03097) para fijar politicas de cuantizacion en pipeline propios.
- Integracion en agentes de codigo automatizados: la model card propone explicitamente un flujo con agentes para descargar y arrancar el modelo en `tensix-runner`, util para entornos de CI y pruebas recurrentes.
- Validacion de decodificacion: usar los comandos de unpack a BF16 (`tensix_bfp.packed unpack`) para comparar salidas del modelo cuantizado frente a `transformers` en BF16 y verificar PCC por capa >= 0,999976.
- Despliegue con escalado horizontal por tensor parallelism: comparar 1, 2 y 4 chips para elegir throughput (de 21,10 a 49,29 tg128) frente a eficiencia energetica (de 3,561 a 5,019 J/tok).

## Benchmarks y rendimiento

Se publican mediciones de inferencia en Tenstorrent Blackhole (p300c, limite de placa 180 W), batch 1, decodificacion trazada simple con MTP desactivado, usando `tensix-runner` (fuente del 15 al 19 de diciembre de 2026) y `tensix-kernels` (14 a 17 de diciembre de 2026) sobre TT-NN 0.83.0:

| Folder | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.005,91 | 21,10 | 20,71 | 21,91 | 78,0 | 3,561 |
| `bfp4-packed/` | 2 (TP2) | 1.166,74 | 31,32 | 30,68 | 33,15 | 143,0 | 4,314 |
| `bfp4-packed/` | 4 (TP4) | 2.155,57 | 49,29 | 48,28 | 52,60 | 264,0 | 5,019 |
| `bfp8-packed/` | 2 (TP2) | 1.351,39 | 23,15 | 22,85 | 24,02 | 146,9 | 6,116 |
| `bfp8-packed/` | 4 (TP4) | 2.017,48 | 38,44 | 38,00 | 40,36 | 275,6 | 6,829 |

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible; la model card remite a `BENCHMARKS.md` del repositorio donde se dan detalles y rivales.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole; las mediciones publicadas son sobre Blackhole p300c con limite de placa de 180 W y configuraciones de 1, 2 y 4 chips (TT-QuietBox 2).
- Huella de memoria empaquetada: 20,606 GB para `bfp4-packed/` (repo total 46,5 GB incluyendo todas las variantes) y 32,770 GB para `bfp8-packed/`.
- El modelo no esta disenado para GPU convencionales: no hay datos publicados de VRAM en A100, H100 ni RTX 4090, ni de despliegue con vLLM, llama.cpp, Ollama o TGI.
- Opciones de despliegue: `tensix-runner` (v0.2.0 o posterior para entradas de imagen en Blackhole) con `tensix-kernels`, sobre TT-NN 0.83.0; `tensix-bfp-gptq` para desempaquetar a BF16 mediante `python -m tensix_bfp.packed unpack`.
- Consumo medido: 78 W (1 chip TF), 143 W (TP2), 264 W (TP4) en BFP4; 146,9 W (TP2) y 275,6 W (TP4) en BFP8.
- Eficiencia energetica medida: de 3,561 a 5,019 J/tok en BFP4 y de 6,116 a 6,829 J/tok en BFP8.
- Throughput medido: de 21,10 a 49,29 tg128 en BFP4 y de 23,15 a 38,44 tg128 en BFP8, con pp512 entre 1.005,91 y 2.155,57 segun configuracion.
- Precision de salida: coincidencia greedy-32 con `transformers` de `31+1/32` en 1 chip y BFP4 TP2, y `32/32` exacta en BFP4 TP4 y BFP8 TP2/TP4, con PCC por capa >= 0,999976.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-27B-Tensix-BFP4 (BFP4) | 27B | `bfloat4_b` empaquetado, 20,606 GB | no disponible | Apache 2.0 | NPU Tenstorrent Wormhole/Blackhole |
| Xylolabs/Qwen3.6-27B-Tensix-BFP4 (BFP8) | 27B | `bfloat8_b` empaquetado, 32,770 GB | no disponible | Apache 2.0 | NPU Tenstorrent Wormhole/Blackhole |
| Qwen/Qwen3.6-27B (base) | 27B | BF16 original | no disponible | Apache 2.0 | GPU/NPU dentro del soporte de `transformers` |
| Otras cuantizaciones de Qwen3.6-27B | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona que `BENCHMARKS.md` incluye rivales, pero no se han facilitado sus identidades ni cifras en la informacion disponible, por lo que no se comparan aqui mas alternativas.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una perdida medible de fidelidad: KL media de 0,03097 frente a 0,00081 en BFP8; en tareas sensibles a precision puede ser preferible BFP8.
- Las mediciones se realizan con batch 1 y decodificacion trazada simple (MTP desactivado); el rendimiento con batching mayor, MTP activado o prompts mas largos no esta publicado.
- Dependencia estricta del ecosistema Tenstorrent (`tt-metal`, `ttnn`, `tensix-runner`, `tensix-kernels`, TT-NN 0.83.0); no es desplegable en GPU convencionales con los formatos incluidos.
- Las versiones de las fuentes de `tensix-runner` y `tensix-kernels` usadas en los benchmarks estan acotadas a diciembre de 2026; los resultados pueden variar con revisiones posteriores.
- No se detalla la longitud de contexto soportada; los resultados d4096 cubren hasta 4.096 tokens, sin datos para ventanas mayores.
- No se enumeran idiomas soportados; la evaluacion con Wikipedia en coreano sugiere cobertura multilingue pero no garantiza calidad homogenea.
- El recuento de parametros de 27B no esta verificado; no debe inferirse el tamano a partir del repo (46,5 GB incluye varias variantes empaquetadas).
- Proyecto comunitario independiente no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a dicha compania.
- Licencia Apache 2.0 heredada del base, con modificaciones anotadas en `NOTICE`; no constan restricciones adicionales para uso comercial.
- No hay datos publicados sobre sesgos, tendencia a la alucinacion, tool calling ni capacidad de agentes del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3.6-27b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantizacion/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Referencia en la model card a un ID alternativo: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix
