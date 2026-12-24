# Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix

## Resumen

`granite-3.0-8b-instruct-Tenstorrent-Tensix` es una version cuantizada del modelo instructivo `ibm-granite/granite-3.0-8b-instruct` de IBM, publicada por Xylolabs y adaptada especificamente para su ejecucion en aceleradores Tensix NPU de Tenstorrent (familias Wormhole y Blackhole). No es un modelo nuevo: es un derivado de pesos del modelo base de 8.000 millones de parametros, cuantizado con block floating point (BFP) para aprovechar los formatos nativos de la pila `tt-metal`/`ttnn`/`tt-forge` de Tenstorrent.

La relevancia de esta ficha es de despliegue: permite ejecutar un LLM instructivo de 8B en hardware no GPU (NPU de Tenstorrent) con formatos `bfloat8_b` y `bfloat4_b`, con paquetes de 9,277 GB (bfp8) y 5,292 GB (bfp4), y con metricas de calidad (KL media 0,00120 y 0,06716 respectivamente sobre 16.248 posiciones de texto en ingles y coreano). El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Tenstorrent Inc.

Al estar orientado a un runtime concreto (`tensix-runner` v0.2.0 o superior), no sustituye a los pesos originales en BF16 para entornos GPU convencionales; su valor esta en habilitar inferencia en Blackhole/Wormhole con precision validada frente a FP32 (32/32 pasos greedy coincidentes en TP4, PCC minimo por capa de 0,999976).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base granite-3.0-8b-instruct; pesos cuantizados en block floating point para Tensix (`bfloat8_b` / `bfloat4_b` en atencion y MLP, resto BF16) |
| Parametros totales | 8B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP8 (`bfloat8_b`) y BFP4 (`bfloat4_b`) en atencion y MLP, con el resto de capas en BF16; packing propio descomprimible a BF16 |
| Idiomas soportados | no disponible en la model card; la evaluacion KL cubre ingles y coreano |
| Licencia | Apache 2.0 (segun la licencia del modelo base; cambios listados en `NOTICE`) |
| Formato de pesos | safetensors empaquetado en carpetas `bfp8-packed/` (9,277 GB) y `bfp4-packed/` (5,292 GB), pensado para `tensix-runner` |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del `granite-3.0-8b-instruct` de IBM: un transformer denso de 8.000 millones de parametros ajustado para instrucciones. Lo diferencial de esta publicacion no es el entrenamiento, sino el proceso de cuantizacion: atencion y capas MLP se representan en block floating point (`bfloat8_b` o `bfloat4_b`), formatos nativos de la NPU Tensix, mientras que el resto del modelo permanece en BF16. El autor no aporta detalles sobre el proceso de calibracion ni sobre los datos empleados para la cuantizacion GPTQ/BFP, por lo que solo se dispone de las metricas de fidelidad.

La cuantizacion se evalua con KL divergence frente al modelo de referencia sobre 16.248 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia en coreano), tanto en texto plano como aplicando la plantilla de chat: KL media de 0,00120 para `bfp8-packed` y 0,06716 para `bfp4-packed`. Ademas, el autor reporta que en 4 chips Blackhole (`p300c`) la exactitud greedy coincide 32/32 pasos respecto a FP32, con un PCC minimo por capa de 0,999976. No se documenta el dataset de entrenamiento del modelo base, ni si hubo RLHF/DPO, en la informacion proporcionada.

## Capacidades

- Generacion de texto instructiva, heredada del modelo base `granite-3.0-8b-instruct`.
- Razonamiento, codigo y matematicas: por herencia del modelo de IBM, aunque esta ficha no incluye resultados de benchmarks propios.
- Soporte de plantilla de chat: la evaluacion KL se realizo tambien en modo chat.
- Ejecucion en NPU Tensix bajo `tensix-runner` v0.2.0+, con opcion de TP2 y TP4 (`FABRIC_1D_RING`) en Blackhole.
- Capacidades de tool calling, function calling, agentes o multimodalidad: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito o vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia on-premise sobre NPU Tenstorrent: equipos con placas Wormhole o Blackhole (por ejemplo, TT-QuietBox 2) pueden servir un modelo instructivo de 8B sin depender de GPUs NVIDIA o AMD, usando el runtime `tensix-runner` y los pesos empaquetados.
- Prototipado y evaluacion de hardware Tensix: este repositorio sirve como referencia de despliegue de un LLM instructivo en la pila `tt-metal`/`ttnn`/`tt-forge`, con metricas de fidelidad KL publicadas para comparar cuantizaciones.
- Servicio de chat con plantilla instructiva en ingles o coreano: la evaluacion KL cubre ambos idiomas en modo chat, por lo que es un candidato para aplicaciones bilingues en entornos de baja potencia (68 W medidos en 1 chip Blackhole `p300c`).
- Despliegue en configuraciones multi-chip para mayor throughput: el modelo escala a TP2 y TP4, alcanzando 5.310 tok/s en prefilling pp512 con 2 chips y 33,51 tok/s en generacion tg128 con 4 chips, util para entornos con requisitos de rendimiento.
- Automatizacion en entornos con restricciones de energia: la medicion de 2,372 J/token en 1 chip hace viable el uso en despliegues con presupuestos energeticos ajustados.
- Canalizacion de texto a escala media: su tamano de 8B y empaquetado de 9,277 GB (BFP8) o 5,292 GB (BFP4) permiten cargarlo en instalaciones con almacenamiento y memoria limitados en aspirantes a NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card aporta exclusivamente metricas de fidelidad de cuantizacion y de rendimiento en hardware Tensix Blackhole `p300c` (180 W TDP, relojes de stock, batch 1, decodificado trazado simple, MTP desactivado, `ttnn 0.83.0`, `tensix-runner` del 2026-12-19):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 1 | 4.314,45 | 28,62 | 26,77 | 28,65 | 68,0 | 2,372 |
| `bfp8-packed/` | 2 | 5.310,00 | 30,80 | 28,70 | 30,53 | 100,6 | 3,296 |
| `bfp8-packed/` | 4 | 5.206,97 | 33,51 | 31,05 | 33,23 | 182,5 | 5,492 |

Metricas de calidad por cuantizacion:

| Carpeta | Formato | Tamano empaquetado (GB) | KL media (16.248 posiciones) |
|---|---|---:|---:|
| `bfp4-packed/` | Atencion y MLP en `bfloat4_b`, resto BF16 | 5,292 | 0,06716 |
| `bfp8-packed/` | Atencion y MLP en `bfloat8_b`, resto BF16 | 9,277 | 0,00120 |

No hay resultados comparativos con rivales ni datos de benchmarks LLM (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Requisitos de hardware

- VRAM: no disponible. El modelo no esta disenado para GPU; se ejecuta en NPU Tensix (Wormhole y Blackhole).
- GPUs recomendadas: no aplica; se requiere hardware Tenstorrent con chips Tensix.
- Hardware de referencia: chips Blackhole `p300c` (180 W TDP, relojes de stock) en configuraciones de 1, 2 y 4 chips (TP4 usa `FABRIC_1D_RING`). La model card no documenta configuraciones Wormhole concretas, aunque las menciona como soportadas.
- Capacidad de almacenamiento: se debe descargar una carpeta completa, 9,277 GB (`bfp8-packed`) o 5,292 GB (`bfp4-packed`), y descomprimirla a BF16 con `python -m tensix_bfp.packed unpack`.
- Entorno de software: `tensix-runner` v0.2.0 o superior, `ttnn 0.83.0` en las mediciones reportadas.
- Latencia y throughput: medidos en Blackhole `p300c`: 28,62 tok/s tg128 d=0 con 1 chip, 30,80 tok/s con 2 chips y 33,51 tok/s con 4 chips. En pp512, 4.314,45 tok/s con 1 chip, 5.310,00 tok/s con 2 chips y 5.206,97 tok/s con 4 chips.
- Energia: 2,372 J/token con 1 chip, 3,296 J/token con 2 chips y 5,492 J/token con 4 chips.

## Comparativa con modelos similares

| Modelo | Parametros | Formato/plataforma | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `granite-3.0-8b-instruct-Tenstorrent-Tensix` (este) | 8B | BFP8/BFP4 empaquetado, NPU Tensix | no disponible | 33,51 tok/s tg128 en 4 chips Blackhole (sostenido) | Apache 2.0 | Hugging Face (25 descargas) |
| `ibm-granite/granite-3.0-8b-instruct` | 8B | BF16, GPU/CPU | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros derivados cuantizados de granite-3.0-8b | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rivales en la documentacion aportada (la model card apunta a un `BENCHMARKS.md` no incluido en la informacion proporcionada). La unica comparacion valida es con el modelo base: la cuantizacion BFP8 mantiene KL 0,00120, lo que la hace adecuada para produccion, mientras que BFP4 (KL 0,06716) supone una degradacion notable a tener en cuenta.

## Limitaciones y advertencias

- No es un modelo nuevo: hereda el comportamiento, sesgos y limitaciones del `granite-3.0-8b-instruct` de IBM; la cuantizacion BFP anade degradacion adicional (mayor en `bfp4-packed` con KL 0,06716 frente a 0,00120 en BFP8).
- Solo ejecutable en el runtime `tensix-runner` (v0.2.0 o superior); no es cargable directamente en vLLM, llama.cpp, Ollama, TGI ni en GPUs convencionales sin procedimientos de reconstruccion no documentados.
- La descarga requiere seleccionar carpetas concretas (`--include`); el repositorio completo ocupa 13,8 GB.
- Los pesos no estan en BF16 puro: hay que desempaquetar con `tensix-bfp-gptq` si se requiere BF16.
- La model card no detalla la calibracion de la cuantizacion, por lo que su robustez fuera de los dominios evaluados (WikiText-2 y Wikipedia coreana) es desconocida.
- No se documentan capacidades de tool calling ni de agentes en esta publicacion.
- Los idiomas soportados oficialmente no se declaran; la evaluacion solo cubre ingles y coreano.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion en la informacion proporcionada; se asume el comportamiento propio de un modelo instructivo de 8B.
- Licencia Apache 2.0: permite uso comercial, pero el proyecto es comunitario e independiente, no esta respaldado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole son trademarks de Tenstorrent Inc.
- La licencia del modelo base establece la del derivado; los cambios estan listados en `NOTICE`.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/granite-3.0-8b-instruct-tenstorrent-tensix/
- Runtime: https://github.com/XylolabsInc/tensix-runner
- Herramienta de desempaquetado/cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
