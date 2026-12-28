# Xylolabs/Arete-27B-Tenstorrent-Tensix

## Resumen

Arete-27B-Tenstorrent-Tensix es una cuantizacion de NousResearch/Arete-27B (a su vez un ajuste supervisado de Qwen/Qwen3.8-27B) realizada por Xylolabs y empaquetada especificamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El objetivo no es mejorar el modelo base, sino hacerlo ejecutable en hardware de Tenstorrent mediante formatos de bloque en coma flotante (block floating point) propietarios de la familia Tensix, con un formato de pesos empaquetado en tiles.

La relevancia radica en que despliega un modelo de 27B parametros en una unica NPU Blackhole de 32 GB gracias a la cuantizacion `bfloat4_b` (paquete de 18,572 GB), manteniendo una divergencia KL media de 0,02909 frente a BF16. La variante `bfloat8_b` ocupa 31,927 GB con KL de 0,00071, y requiere como minimo dos chips al sumar la cache de contexto de 32K (2,1 GB). Se publica con licencia Apache 2.0 y ha recibido 20 descargas desde su creacion el 11 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet y MLP; pesos empaquetados como tiles Tensix (formato block floating point) |
| Parametros totales | 27B (segun el nombre del modelo base NousResearch/Arete-27B) |
| Parametros activos | No disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | 32K (mencionado en el calculo de cache de 2,1 GB) |
| Tipos de cuantizacion | `bfloat4_b` (bfp4-packed), `bfloat8_b` (bfp8-packed), BF16 para el resto de capas; unpack a BF16 disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (carpetas `bfp4-packed/` y `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo subyacente es NousResearch/Arete-27B, un ajuste supervisado (SFT) de Qwen/Qwen3.8-27B, que a su vez incorpora capas de tipo DeltaNet junto con capas de atencion y MLP convencionales. Xylolabs no reentrena el modelo: aplica una cuantizacion post-entrenamiento basada en block floating point con GPTQ, tal y como indica el repositorio `tensix-bfp-gptq`. Las capas de atencion, DeltaNet y MLP se almacenan en `bfloat4_b` o `bfloat8_b` segun la carpeta, la cabeza LM (LM head) permanece en `bfloat8_b` y el resto en BF16.

Las metricas publicadas de fidelidad de cuantizacion son KL media frente a BF16 sobre 16.240 posiciones de WikiText-2 test y Wikipedia en coreano, en modo plano y con plantilla de chat: 0,02909 para `bfp4-packed/` y 0,00071 para `bfp8-packed/`. En Blackhole con decodificacion trazada en modo greedy, el resultado de 32 tokens coincide 32/32 con transformers, con PCC por capa >= 0,999975 en todas las filas. No se detalla en la informacion disponible la composicion del dataset de entrenamiento del modelo base, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva con plantilla de chat (la evaluacion de cuantizacion cubre ambos modos: plano y con chat template).
- Razonamiento y generacion de codigo: heredados de Qwen/Qwen3.8-27B via NousResearch/Arete-27B, aunque la model card no desglosa capacidades concretas.
- Capacidades multilingues: la evaluacion incluye WikiText-2 en ingles y Wikipedia en coreano, lo que sugiere soporte multiidioma, pero no se publica la lista completa.
- Contexto de hasta 32K tokens (dato implicito en el calculo de cache).
- Ejecucion sobre NPU Tenstorrent via `tensix-runner`, `tt-metal`/`ttnn` y `tt-forge`.
- No se documentan tool calling, uso de agentes, vision, audio ni "thinking mode" en la informacion disponible.

## Casos de uso

- Despliegue en NPU Blackhole de un solo chip: gracias a `bfp4-packed/` (18,572 GB, + 2,1 GB de cache) el modelo cabe en una Blackhole de 32 GB, lo que permite servir un modelo de 27B sin GPU.
- Inferencia energetica en cluster Tenstorrent: con 4 chips Blackhole en `bfp4-packed/` se alcanzan 52,75 tok/s sostenidos con 262,2 W y 4,971 J/token, util para entornos con restricciones de consumo.
- Prototipos de agentes de codigo sobre NPU: la model card incluye un prompt "Quickstart with agents" para que un agente de codigo ejecute `tensix-runner` automaticamente.
- Evaluacion de fidelidad de cuantizacion: `tensix-bfp-gptq` permite hacer unpack a BF16 y comparar frente al modelo base, util para investigacion en tecnicas de compresion block floating point.
- Sustitucion local de NousResearch/Arete-27B en entornos ya equipados con TT-QuietBox 2 (4 chips), donde `bfp8-packed/` ofrece KL de 0,00071 con 40,00 tok/s sostenidos.
- Experimentacion con el stack software de Tenstorrent (`tt-metal`/`ttnn` 0.83.0, `tt-forge`, `tensix-kernels` v0.3.0) para validar kernels y modelos en Wormhole o Blackhole.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (p300c, limite de placa 180 W, batch 1, decodificacion trazada sin MTP):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sustained tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.019,00 | 21,09 | 20,58 | 21,91 | 84,9 | 3,877 |
| `bfp4-packed/` | 2 | 1.601,08 | 31,90 | 31,38 | 33,60 | 143,4 | 4,267 |
| `bfp4-packed/` | 4 | 2.176,26 | 49,41 | 48,67 | 52,75 | 262,2 | 4,971 |
| `bfp8-packed/` | 2 | 1.345,92 | 22,67 | 22,31 | 23,96 | 147,1 | 6,139 |
| `bfp8-packed/` | 4 | 1.530,87 | 36,57 | 36,53 | 40,00 | 281,6 | 7,040 |

No se han publicado resultados de benchmarks de calidad del modelo base (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas metricas de calidad son las de KL frente a BF16 (0,02909 y 0,00071).

## Requisitos de hardware

- NPU Tenstorrent Blackhole: 32 GB por chip. Con cache de 32K (2,1 GB), `bfp8-packed/` ocupa 34,1 GB y requiere al menos dos chips; `bfp4-packed/` ocupa 20,7 GB y cabe en un chip.
- Tambien soportado en Wormhole, segun la descripcion del repositorio.
- No hay soporte documentado para GPU convencionales; el empaquetado es especifico de tiles Tensix.
- Software necesario: `tensix-runner`, `tensix-kernels` (v0.3.0), `tt-metal`/`ttnn` 0.83.0 y `tensix-bfp-gptq` para unpack a BF16.
- Latencia y throughput: ver tabla de benchmarks (21,91 tok/s sostenidos en un chip Blackhole con BFP4; 52,75 tok/s con cuatro).
- Hardware de referencia probado: TT-QuietBox 2 (Blackhole) con `p300c` y limite de placa de 180 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Formatos |
|---|---|---|---|---|---|
| Arete-27B-Tenstorrent-Tensix (`bfp4-packed/`) | 27B | 32K | 1 chip Blackhole | Apache 2.0 | tiles Tensix, `bfloat4_b` optimizado |
| Arete-27B-Tenstorrent-Tensix (`bfp8-packed/`) | 27B | 32K | 2 chips Blackhole | Apache 2.0 | tiles Tensix, `bfloat8_b` optimizado |
| NousResearch/Arete-27B (modelo base) | 27B | No disponible | GPU generica (BF16) | No disponible en esta informacion | safetensors BF16 |
| Qwen/Qwen3.8-27B (modelo origen) | 27B | No disponible | GPU generica (BF16) | No disponible en esta informacion | safetensors BF16 |

No se han identificado en la informacion disponible otras alternativas cuantizadas para NPU Tenstorrent comparables en tamaÃ±o.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,02909 frente a BF16, significativamente mayor que la de BFP8 (0,00071); hay que medir el impacto en tareas concretas antes de usar `bfp4-packed/` en produccion.
- La evaluacion de fidelidad se limita a 16.240 posiciones de WikiText-2 test y Wikipedia en coreano; no cubre dominios tecnicos, codigo ni tareas de razonamiento largo.
- El empaquetado esta ligado al hardware y software de Tenstorrent (`hasta tensix-runner`, `tensix-kernels` v0.3.0 y TT-NN 0.83.0): las versiones y el source concreto estan fijados en la model card, y cambios de version pueden romper la reproducibilidad.
- La decodificacion medida es trazada y sin MTP (multi-token prediction), de modo que el rendimiento real con MTP activado puede diferir.
- Requisitos de espacio: `bfp8-packed/` no cabe en un solo chip Blackhole con la cache de 32K (34,1 GB frente a 32 GB), lo que limita el despliegue a configuraciones de dos o mas chips.
- No se dispone de informacion sobre sesgos, riesgos de alucinacion, restricciones en idiomas ni limitaciones del modelo base en esta ficha.
- La licencia Apache 2.0 se hereda del modelo base; las modificaciones se documentan en el archivo `NOTICE`.
- Proyecto comunitario independiente, no afiliado a Tenstorrent Inc.; las marcas "Tenstorrent", "Tensix", "Blackhole" y "Wormhole" son propiedad de esa compania.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Arete-27B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Modelo origen: https://huggingface.co/Qwen/Qwen3.8-27B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/arete-27b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Cuantizacion BFP/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Arete-27B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
