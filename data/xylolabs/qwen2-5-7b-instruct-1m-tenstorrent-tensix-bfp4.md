# Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4

## Resumen
Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo Qwen/Qwen2.5-7B-Instruct-1M preparada por Xylolabs para ejecutarse en aceleradores Tenstorrent Tensix (arquitectura Wormhole/Blackhole). Los pesos se empaquetan en tiles de 32x32 con formato block-floating-point (bfloat4_b y bfloat8_b) junto a manifiestos `tensix_pack.json` y `quant4.json`, y se cargan con el runtime `tensix-runner` (v0.2.0 o superior) o se desempaquetan a BF16 mediante `tensix-bfp-gptq`.

El modelo base Qwen2.5-7B-Instruct-1M es un transformer denso de 7B parametros con ventana de contexto extendida a 1M tokens, orientado a generacion de texto e instrucciones en ingles. Esta variante no anade capacidades nuevas: su proposito es reducir el peso en disco (6,269 GB empaquetado en BFP4 frente a 9,121 GB en BFP8) y habilitar inferencia de bajo consumo en hardware Tenstorrent, con una perdida medida de KL de 0,03451 respecto a BF16 en BFP4 y 0,00154 en BFP8.

Es relevante porque demuestra un flujo de cuantizacion especifico para NPUs Tensix con metricas de fidelidad publicadas y cifras de rendimiento en un chip Blackhole p300c, lo que permite evaluar alternativas de despliegue fuera del ecosistema GPU habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen2.5-7B-Instruct-1M) |
| Parametros totales | 7B (modelo base Qwen2.5-7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens (1.048.576, segun el modelo base) |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16) y BFP8 (atencion y MLP bfloat8_b, resto bf16) |
| Idiomas soportados | Ingles (segun metadatos y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles 32x32 para Tensix (`tensix_pack.json`, `quant4.json`) |

## Arquitectura y entrenamiento
La arquitectura subyacente es un transformer decoder-only denso de 7B parametros, heredado sin cambios estructurales de Qwen2.5-7B-Instruct-1M. El trabajo de Xylolabs se limita a la cuantizacion post-entrenamiento: las capas MLP se almacenan en bfloat4_b y las de atencion en bfloat8_b (en la variante BFP4), mientras que el resto de pesos permanece en bf16. Los tensores se reorganizan en tiles de 32x32 para ajustarse al formato nativo de los nucleos Tensix.

No se documenta en la informacion disponible el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), ni innovaciones de inferencia como decodificacion especulativa. El runtime `tensix-runner` v0.2.0 introduce Dual-Chunk Attention para gestionar la ventana de 1M tokens, y la model card reporta coincidencia exacta 32/32 entre ejecucion eager y traced en modo greedy.

## Capacidades
- Generacion de texto e instrucciones en ingles, heredadas del modelo base Qwen2.5-7B-Instruct-1M.
- Razonamiento y matematicas basicas segun el comportamiento del modelo base (no se publican benchmarks especificos en la informacion disponible).
- Generacion de codigo (capacidad del modelo base, no verificada en esta cuantizacion).
- Contexto largo de hasta 1M tokens, habilitado por Dual-Chunk Attention en `tensix-runner`.
- Ejecucion en NPUs Tenstorrent Tensix (Wormhole/Blackhole) mediante `tensix-runner` o desempaquetado a BF16 con `tensix-bfp-gptq`.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso
- Despliegue en hardware Tenstorrent: cargar `bfp4-packed/` con `tensix-runner` en un chip Blackhole p300c para servir generacion de texto con 59,07 tok/s de decodificacion (tg128 d0) y 4.309,19 tok/s de prefill (pp512), con 75,9 W de consumo.
- Procesamiento de documentos extensos: aprovechar la ventana de 1M tokens para resumir o consultar contratos, informes o repositorios completos en una sola pasada, siempre que el runtime soporte la longitud completa.
- Evaluacion de cuantizacion: usar las dos variantes (BFP4 y BFP8) para medir el compromiso entre tamano en disco (6,269 GB frente a 9,121 GB) y fidelidad respecto a BF16 (KL 0,03451 frente a 0,00154).
- Escalado multi-chip: ejecutar en configuracion de 2 chips Blackhole para alcanzar 77,72 tok/s en tg128 d0 y 7.087,96 tok/s en pp512, adecuado para cargas de mayor concurrencia.
- Inferencia de bajo consumo: entornos con restricciones energeticas donde 1,273 J/tok y 75,9 W por chip resultan competitivos frente a GPU.
- Integracion en pipelines de investigacion: desempaquetar a BF16 con `tensix-bfp-gptq` para reutilizar los pesos en frameworks estandar cuando no se dispone de NPU Tensix.

## Benchmarks y rendimiento

Rendimiento en un chip Tenstorrent Blackhole p300c (QuietBox 2, `tensix-runner` 2026-12-21, decodificacion trazada de un usuario, mediana de 3 ejecuciones):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 (tok/s) | Potencia | Energia |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.309,19 | 59,07 | 54,72 | 59,61 | 75,9 W | 1,273 J/tok |
| `bfp4-packed/` | 2 | 7.087,96 | 77,72 | 70,91 | no disponible | no disponible | no disponible |

Fidelidad respecto a BF16 (KL medio sobre 16.184 posiciones de ingles y coreano; WikiText-2 test y Wikipedia en coreano):

| Variante | Formato | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---:|---:|
| Xylolabs BFP4 | MLP bfloat4_b, atencion bfloat8_b, resto bf16 | 6,269 | 0,03451 |
| Xylolabs BFP8 | Atencion y MLP bfloat8_b, resto bf16 | 9,121 | 0,00154 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole p300c, Wormhole). No esta pensado para GPU convencional en su formato empaquetado.
- VRAM/espacio de pesos: 6,269 GB en BFP4 y 9,121 GB en BFP8 empaquetados; el repo completo ocupa 13,2 GB.
- GPU recomendadas: no aplica en formato Tensix; para BF16 tras desempaquetar se requeriria hardware con al menos ~14-15 GB de memoria (no confirmado en la informacion disponible).
- Cabe en consumer GPU: no directamente; solo tras desempaquetar a BF16 en GPUs con memoria suficiente (dato no disponible).
- Opciones de despliegue: `tensix-runner` v0.2.0 o superior (Dual-Chunk Attention) para Tensix; `tensix-bfp-gptq` para desempaquetar a BF16. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 59,07 tok/s por chip en tg128 d0, 54,72 tok/s con contexto de 4096, 59,61 tok/s en tg512 y 4.309,19 tok/s en pp512; 77,72 tok/s en tg128 d0 con 2 chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-7B-Instruct-1M Tensix BFP4 (este) | 7B | 1M | Tensix BFP4/BFP8 empaquetado | Apache 2.0 | Tenstorrent Tensix |
| Qwen/Qwen2.5-7B-Instruct-1M (base) | 7B | 1M | safetensors BF16 | Apache 2.0 | GPU/CPU |
| Xylolabs Qwen2.5-7B-Instruct-1M Tensix BFP8 | 7B | 1M | Tensix BFP8 empaquetado | Apache 2.0 | Tenstorrent Tensix |

No se dispone en la informacion proporcionada de datos comparativos de rendimiento frente a otras cuantizaciones (GPTQ, AWQ, GGUF) ni frente a otros modelos de 7B.

## Limitaciones y advertencias
- La cuantizacion BFP4 introduce una perdida de fidelidad medible (KL 0,03451 frente a BF16), mayor que la de BFP8 (0,00154); puede degradar tareas sensibles a precision.
- El modelo base esta orientado principalmente al ingles; la model card solo declara `en` como idioma soportado, pese a que la evaluacion de KL incluya texto en coreano.
- Riesgo de alucinacion inherente al modelo base Qwen2.5-7B-Instruct-1M; no se documenta mitigacion especifica en esta variante.
- Los pesos estan empaquetados para Tensix y no son cargables directamente en frameworks estandar; requieren `tensix-runner` o desempaquetado previo a BF16.
- La ventana de 1M tokens depende del soporte de Dual-Chunk Attention en `tensix-runner` v0.2.0 o superior; versiones anteriores no la garantizan.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento; no asumir estas capacidades en produccion sin validacion.
- Las cifras de rendimiento proceden de una configuracion concreta (QuietBox 2, versiones especificas de runtime y kernels) y pueden variar en otros entornos.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-1m-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card del repositorio)
