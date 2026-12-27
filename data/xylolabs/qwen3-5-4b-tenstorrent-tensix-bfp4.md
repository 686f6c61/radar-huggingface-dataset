# Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix-BFP4

## Resumen
Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix-BFP4 es un empaquetado cuantizado de Qwen/Qwen3.5-4B en formatos de bloque (block floating point) `bfloat4_b` y `bfloat8_b`, almacenado como mosaicos (*tiles*) del formato nativo Tensix de Tenstorrent. Lo publica Xylolabs, autor independiente de la comunidad que no tiene relacion comercial con Tenstorrent Inc., y su objetivo es ejecutar el modelo base sobre aceleradores Tenstorrent (Blackhole, p. ej. la TT-QuietBox 2) mediante el runtime `tensix-runner` y utilidades propias de desempaquetado (`tensix-bfp-gptq`).

El modelo base es un Qwen3.5-4B de aproximadamente 4.000 millones de parametros y pipeline declarado `image-text-to-text`, por lo que conserva capacidad de entrada imagen mas texto. El repo proporciona dos directorios: `bfp4-packed/` (5,474 GB empaquetado, KL media 0,04447 frente al modelo en precision original) y `bfp8-packed/` (7,258 GB, KL media 0,00084), medidos sobre 16.312 posiciones en ingles y coreano, tanto en texto plano como con plantilla de chat.

Es relevante ahora porque permite ejecutar un modelo de 4B en hardware Tenstorrent en lugar de GPU NVIDIA, con cifras publicadas de throughput (hasta 178,04 tokens/s en modo *steady* con 4 chips en `bfp4-packed/`) y eficiencia energetica (0,752 J/token con 1 chip). Ademas, los pesos no son GGUF ni safetensors estandar: requieren un flujo especifico de descarga, desempaquetado a BF16 y ejecucion con `tensix-runner` >= v0.2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido del modelo base Qwen3.5-4B (incluye componentes Attention, DeltaNet y MLP segun la model card); pesos empaquetados como mosaicos Tensix `bfloat4_b`/`bfloat8_b` |
| Parametros totales | No disponible de forma verificada (el modelo base se denomina 4B; el recuento del repo figura como no verificado y no debe usarse para inferir tamano de pesos ni VRAM) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible (en los benchmarks se prueban contextos de hasta 4.096 tokens, d4096) |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` y `bfloat8_b` en Attention, DeltaNet y MLP; el resto en BF16/FP32; desempaquetado a BF16 posible con `tensix_bfp.packed unpack` |
| Idiomas soportados | No disponible en los metadatos; los benchmarks de KL cubren ingles y coreano |
| Licencia | Apache 2.0 (segun la declaracion del modelo base; cambios documentados en `NOTICE`) |
| Formato de pesos | Mosaicos Tensix (`bfloat4_b`/`bfloat8_b`); repo con safetensors como tag de libreria; no compatible directamente con GGUF ni con safetensors estandar de transformers; requiere `tensix-runner` y `tensix-bfp-gptq` |

## Arquitectura y entrenamiento
Se trata de una conversion cuantizada del modelo Qwen3.5-4B, no de un entrenamiento nuevo. La model card indica que se cuantizan con block floating point en `bfloat4_b` o `bfloat8_b` las secciones de Attention, DeltaNet y MLP, manteniendo el resto de tensores en BF16/FP32 y almacenando todo como mosaicos Tensix propios de la pila `tt-metal`/`ttnn`/`tt-forge`. El proceso se apoya en un repositorio de cuantizacion GPTQ para BFP de Xylolabs (`tensix-bfp-gptq`), aunque no se detallan datos de entrenamiento, calibracion ni numero de tokens del modelo base.

La innovacion tecnica esta en el formato de bloque y en la integracion con el hardware Tensix: los pesos se empaquetan en el layout nativo de los aceleradores Tenstorrent para reducirlos de tamano y ejecutarse sin reformateo. La fidelidad de la cuantizacion se mide con divergencia KL: 0,04447 para `bfp4-packed/` y 0,00084 para `bfp8-packed/`, sobre 16.312 posiciones en ingles y coreano, con y sin plantilla de chat. No se menciona RLHF, DPO ni otros metodos de alineamiento en la informacion disponible.

## Capacidades
- Generacion de texto y conversacion multi-turno (pipeline declarado `image-text-to-text`, heredado del modelo base Qwen3.5-4B).
- Procesamiento de entradas imagen mas texto, con salida textual.
- Componentes hibridos Attention, DeltaNet y MLP presentes en el modelo base.
- Ejecucion de decodificacion trazada (*traced decode*) en hardware Tenstorrent con `tensix-runner` y `ttnn`.
- Soporte de plantilla de chat (los benchmarks KL evalúan posiciones con plantilla de chat).
- Soporte multilingue: los benchmarks evalúan ingles y coreano; no se documenta la lista completa de idiomas.
- Multiplicacion especulativa en el decoding (*MTP off* en los benchmarks): existe en el runtime, pero no hay datos de rendimiento con MTP activado.
- Tool calling, uso de agentes y modo *thinking*: no disponible en la informacion proporcionada.

## Casos de uso
- Inferencia on-device en Tenstorrent Blackhole: desplegar un modelo de 4B en una TT-QuietBox 2 (p300c, 180 W TDP) sin GPU NVIDIA, con 92,52 tokens/s en *steady* con 1 chip en `bfp4-packed/`.
- Servicios de generacion a bajo consumo energetico: utilizar la variante `bfp4-packed/` para reducir el consumo a 0,752 J/token con 1 chip y 0,907 J/token con 2 chips, con potencia medida de 69,6 W y 119,4 W respectivamente.
- Escenarios multi-chip para throughput: repartir la inferencia en 4 chips y alcanzar 178,04 tokens/s en *steady* con `bfp4-packed/`, o 152,71 tokens/s con `bfp8-packed/`.
- Evaluacion de fidelidad de cuantizacion: comparar `bfp4` (KL 0,04447) frente a `bfp8` (KL 0,00084) sobre 16.312 posiciones en ingles y coreano para decidir entre consumo y calidad.
- Prototipado con entrada de imagen y texto: aprovechar el pipeline `image-text-to-text` del modelo base para tareas de descripcion o razonamiento sobre imagenes con salida textual.
- Recuperacion de pesos en precision completa: usar `tensix_bfp.packed unpack` para desempaquetar a BF16 y trabajar con el modelo en un formato compatible con la pila `transformers` o con otros kernels de `ttnn`.
- Integracion en pipelines automatizados: descargar solo los ficheros necesarios con `hf download ... --include "bfp4-packed/*"` y lanzar inferencia via `tensix-runner run`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card publica unicamente medidas de fidelidad de cuantizacion y de rendimiento del runtime en Tenstorrent Blackhole p300c (180 W TDP, relojes de fabrica, batch 1, *traced decode*, MTP off, `ttnn 0.83.0`).

Fidelidad de cuantizacion:

| Carpeta | Tamano empaquetado (GB) | KL media |
|---|---:|---:|
| `bfp4-packed/` | 5,474 | 0,04447 |
| `bfp8-packed/` | 7,258 | 0,00084 |

Rendimiento en Blackhole (pp512 = prompt processing a 512 tokens; tg128 d0/d4096 = generacion a 128 tokens con contexto inicial 0 y 4096):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | Vatios | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.759,64 | 87,10 | 83,13 | 92,52 | 69,6 | 0,752 |
| `bfp4-packed/` | 2 | 5.591,09 | 118,94 | 116,12 | 131,61 | 119,4 | 0,907 |
| `bfp4-packed/` | 4 | 5.188,80 | 160,00 | 156,02 | 178,04 | 207,0 | 1,163 |
| `bfp8-packed/` | 1 | 2.408,79 | 62,07 | 62,98 | 73,94 | 68,9 | 0,933 |
| `bfp8-packed/` | 2 | 4.652,04 | 97,05 | 96,27 | 109,86 | 124,3 | 1,131 |
| `bfp8-packed/` | 4 | 3.520,26 | 132,74 | 134,11 | 152,71 | 227,6 | 1,490 |

## Requisitos de hardware
- VRAM: no aplicable en el sentido de GPU NVIDIA; el modelo esta disenado para aceleradores Tenstorrent. El repo ocupa 9,3 GB en total y las carpetas empaquetadas miden 5,474 GB (`bfp4-packed/`) y 7,258 GB (`bfp8-packed/`).
- Hardware objetivo documentado: Tenstorrent Blackhole p300c (TT-QuietBox 2), con configuraciones de 1, 2 y 4 chips.
- Cuantizacion: `bfloat4_b` y `bfloat8_b` en mosaicos Tensix; desempaquetado a BF16 con `tensix_bfp.packed unpack` si se necesita el modelo en precision completa.
- Software necesario: `tensix-runner` v0.2.0 o superior, `ttnn 0.83.0` segun los benchmarks, y `tensix-bfp-gptq` para desempaquetar.
- GPU consumer compatible: no disponible; la model card no documenta ejecucion en GPU NVIDIA o AMD.
- Opciones de despliegue: `tensix-runner run <carpeta> "prompt"`; descarga con `hf download Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix --include "bfp4-packed/*" --local-dir Qwen3.5-4B-Tenstorrent-Tensix`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: hasta 178,04 tokens/s en *steady* (4 chips, `bfp4-packed/`), 92,52 tokens/s en un chip, y 3.759,64 tokens/s de *prompt processing* (pp512) en un chip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y hardware | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix-BFP4 (`bfp4-packed/`) | Nominal 4B del modelo base; recuento no verificado | No disponible | Mosaicos Tensix BFP4/BFP8; Tenstorrent Blackhole | Apache 2.0 | 92,52 tok/s en 1 chip; 178,04 tok/s en 4 chips; KL 0,04447 |
| Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix-BFP4 (`bfp8-packed/`) | Nominal 4B del modelo base; recuento no verificado | No disponible | Mosaicos Tensix BFP8; Tenstorrent Blackhole | Apache 2.0 | 73,94 tok/s en 1 chip; 152,71 tok/s en 4 chips; KL 0,00084 |
| Qwen/Qwen3.5-4B (modelo base) | Nominal 4B | No disponible en la informacion proporcionada | Pesos del modelo base original; no detallado | Apache 2.0 | No disponible; sirve de referencia para la KL |

No se dispone de datos de otros modelos de la misma categoria que ejecuten en hardware Tenstorrent para una comparacion directa; los modelos comparables en GPU no se documentan en la informacion proporcionada.

## Limitaciones y advertencias
- **Compatibilidad muy restringida**: los pesos son mosaicos Tensix y no se pueden cargar directamente con `transformers`, llama.cpp, vLLM u Ollama sin el proceso de desempaquetado y el runtime especifico.
- **Dependencia de versiones concretas**: los benchmarks se obtuvieron con `ttnn 0.83.0` y revisiones concretas de `tensix-runner` y kernels; cambios de version pueden alterar el rendimiento y la correctitud.
- **Perdida de fidelidad en BFP4**: la KL media de 0,04447 en `bfp4-packed/` es aproximadamente 53 veces mayor que la de `bfp8-packed/` (0,00084); en tareas sensibles podria ser preferible usar `bfp8-packed/`.
- **Cobertura limitada de idiomas en la evaluacion**: la KL solo se mide sobre ingles y coreano, por lo que no hay evidencia cuantitativa para otros idiomas, incluido el espanol.
- **Contexto no documentado**: no se indica la longitud maxima de contexto soportada; las pruebas de rendimiento llegan a 4.096 tokens.
- **Sin soporte documentado de agentes o tool calling**: no se mencionan estas capacidades.
- **Proyecto comunitario no oficial**: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- **Sin metricas de calidad del modelo**: no hay benchmarks de precision (MMLU, HumanEval, etc.) en la informacion proporcionada.
- **Licencia**: Apache 2.0 heredada del modelo base; los cambios deben documentarse en `NOTICE` y se debe citar Qwen/Qwen3.5-4B.
- **Riesgo de alucinacion y sesgos**: no se documenta un analisis especifico; se heredan los riesgos del modelo base Qwen3.5-4B.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Guia de ejecucion del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3.5-4b-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion BFP/GPTQ para Tensix: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (detalles de paridad y KL): disponible en el propio repositorio de Hugging Face del modelo
