# Xylolabs/Arete-27B-Tensix-BFP4

## Resumen

Arete-27B-Tensix-BFP4 es una cuantizacion en punto flotante por bloques (block floating point) de NousResearch/Arete-27B, un ajuste fino supervisado de Qwen/Qwen3.8-27B, empaquetada en tiles Tensix para aceleradores NPU de Tenstorrent (Wormhole y Blackhole). El trabajo lo publica Xylolabs y no tiene relacion oficial con Tenstorrent Inc., segun los propios terminos de la model card.

El modelo resuelve un problema muy concreto: ejecutar un LLM de 27.000 millones de parametros sobre hardware Tensix, donde los formatos habituales de cuantizacion (GPTQ, AWQ, GGUF) no son directamente utiles. Para ello emplea formatos nativos del acelerador, `bfloat4_b` y `bfloat8_b`, aplicados de forma selectiva a las capas de atencion, DeltaNet y MLP, manteniendo el resto en `bf16`. El resultado son dos carpetas empaquetadas: BFP4 (18,572 GB) y BFP8 (31,927 GB).

La relevancia actual es doble: por un lado, demuestra que un modelo de 27B puede servirse en un TT-QuietBox 2 (Blackhole) con hasta 4 chips a 2.176 tok/s de prefill y 52,75 tok/s de decodificacion sostenida; por otro, publica metricas de degradacion (KL medio frente a BF16) que permiten evaluar el coste real de bajar a 4 bits por bloque. La licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet (hibrida, segun el modelo base Qwen3.8-27B); empaquetado en tiles Tensix |
| Parametros totales | 27B (segun el nombre del modelo base NousResearch/Arete-27B); recuento sin verificar |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (BFP4), `bfloat8_b` (BFP8), `bf16`; block floating point nativo de Tensix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); desempaquetables a BF16 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.8-27B, descrita en la model card como un transformer con capas DeltaNet, y sobre el que NousResearch aplico un ajuste fino supervisado para producir Arete-27B. Xylolabs no reentrena el modelo: aplica una cuantizacion post-entrenamiento en punto flotante por bloques (block floating point, BFP) y reempaqueta los pesos en tiles Tensix, un formato que el hardware de Tenstorrent procesa de forma nativa.

La cuantizacion es selectiva por modulo. En la variante BFP4, las capas de atencion, DeltaNet y MLP usan `bfloat4_b`, la LM head usa `bfloat8_b` y el resto de tensores permanece en `bf16`. En la variante BFP8, atencion, DeltaNet y MLP usan `bfloat8_b` y el resto sigue en `bf16`. El repositorio incluye utilidades (`tensix-bfp-gptq`) para desempaquetar los tiles a BF16, lo que permite inspeccionar o reutilizar los pesos fuera del acelerador. No se publican datos sobre el dataset de entrenamiento del modelo base, numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en el pipeline `text-generation`.
- Razonamiento, codigo y matematicas heredados del modelo base Qwen3.8-27B (capacidades no verificadas en la model card).
- Ejecucion en NPU Tensix mediante `tensix-runner` y los kernels `tensix-kernels` sobre TT-NN 0.83.0.
- Decodificacion greedy verificada: 32/32 coincidencias con `transformers` en la comparativa publicada, con PCC por capa >= 0,999975.
- Soporte de dos niveles de precision intercambiables (BFP4 y BFP8) con distintos compromisos de tamano, calidad y velocidad.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia en hardware Tenstorrent: desplegar un LLM de 27B en un TT-QuietBox 2 con 1, 2 o 4 chips Blackhole, usando `tensix-runner` y los kernels publicados. Es el escenario para el que el modelo esta empaquetado.
- Prototipado de modelos grandes con presupuesto de memoria ajustado: la variante BFP4 ocupa 18,572 GB empaquetados, menos de la mitad que BFP8 (31,927 GB), lo que permite cargar el modelo en configuraciones de un solo chip.
- Evaluacion de calidad de cuantizacion: las metricas de KL medio frente a BF16 (0,02909 para BFP4 y 0,00071 para BFP8) permiten decidir que variante usar segun la tolerancia de degradacion del caso de uso.
- Investigacion sobre formatos block floating point: el repositorio y las herramientas de desempaquetado sirven para estudiar el impacto de `bfloat4_b` y `bfloat8_b` en capas concretas (atencion, DeltaNet, MLP) frente a un baseline BF16.
- Generacion de texto en entornos con restriccion energetica: con 4 chips Blackhole y la variante BFP4 se miden 4,971 J/token a 52,75 tok/s sostenidos, datos utiles para dimensionar despliegues con limite de potencia.
- Integracion en pipelines de evaluacion comparativa: la coincidencia 32/32 con `transformers` en decodificacion greedy facilita usar el modelo como referencia reproducible en pruebas de regresion de kernels.
- Desempaquetado a BF16 para reutilizacion: con `tensix-bfp-gptq` se pueden recuperar los pesos en BF16 y emplearlos en otros runtimes, aunque se pierde la ventaja de tamano del formato empaquetado.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de placa de 180 W, batch 1, decodificacion trazada sin MTP):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.019,00 | 21,09 | 20,58 | 21,91 | 84,9 | 3,877 |
| `bfp4-packed/` | 2 | 1.601,08 | 31,90 | 31,38 | 33,60 | 143,4 | 4,267 |
| `bfp4-packed/` | 4 | 2.176,26 | 49,41 | 48,67 | 52,75 | 262,2 | 4,971 |
| `bfp8-packed/` | 2 | 1.345,92 | 22,67 | 22,31 | 23,96 | 147,1 | 6,139 |
| `bfp8-packed/` | 4 | 1.530,87 | 36,57 | 36,53 | 40,00 | 281,6 | 7,040 |

Calidad de cuantizacion (KL medio frente a BF16, sobre 16.240 posiciones de WikiText-2 test y Wikipedia en coreano, en modo plano y con plantilla de chat):

| Carpeta | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---:|---:|
| `bfp4-packed/` | 18,572 | 0,02909 |
| `bfp8-packed/` | 31,927 | 0,00071 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: no aplica directamente; el modelo esta empaquetado para NPU Tensix, no para GPU. Como referencia de tamano, BFP4 ocupa 18,572 GB y BFP8 31,927 GB empaquetados.
- Hardware objetivo: aceleradores Tenstorrent Wormhole y Blackhole; las mediciones publicadas corresponden a Blackhole p300c en TT-QuietBox 2 con 1, 2 y 4 chips.
- GPU consumer: no disponible; no se documenta ejecucion en CUDA ni en GPUs de consumo.
- Opciones de despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; desempaquetado a BF16 con `tensix-bfp-gptq` para otros runtimes. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill pp512 de 1.019 a 2.176 tok/s y decodificacion sostenida de 21,91 a 52,75 tok/s segun numero de chips y precision, con consumo de 84,9 a 281,6 W.
- Compatibilidad: decodificacion greedy verificada con 32/32 coincidencias frente a `transformers` y PCC por capa >= 0,999975.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Arete-27B-Tensix-BFP4 | 27B (sin verificar) | no disponible | Tiles Tensix, `bfloat4_b`/`bfloat8_b`/`bf16` | Apache 2.0 | Hugging Face (102 descargas) |
| Xylolabs/Arete-27B-Tensix-BFP8 | 27B (sin verificar) | no disponible | Tiles Tensix, `bfloat8_b`/`bf16` | Apache 2.0 | Misma familia, carpeta `bfp8-packed/` |
| NousResearch/Arete-27B | 27B | no disponible | BF16 (formato estandar) | no disponible en esta ficha | Hugging Face (modelo base) |
| Qwen/Qwen3.8-27B | 27B | no disponible | BF16 (formato estandar) | no disponible en esta ficha | Hugging Face (modelo origen) |

La comparativa se limita a la familia del propio modelo porque la informacion disponible no incluye datos de modelos alternativos de otros autores. No se dispone de cifras de rendimiento de Arete-27B ni de Qwen3.8-27B en el material proporcionado.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una degradacion medible: KL medio de 0,02909 frente a BF16, unas 41 veces mayor que la de BFP8 (0,00071). Para tareas sensibles a la precision conviene evaluar BFP8 o BF16.
- El modelo esta empaquetado para hardware Tensix; no es ejecutable directamente en GPU o CPU sin desempaquetar a BF16, lo que elimina la ventaja de tamano.
- El recuento de parametros de 27B procede del nombre del modelo base y no esta verificado en el repositorio.
- No se documentan idiomas soportados, longitud de contexto ni capacidades de tool calling, agentes o vision.
- No se publican benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que la calidad en tareas concretas no es verificable con los datos disponibles.
- El proyecto es independiente y no cuenta con respaldo de Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a esa empresa.
- La model card muestra un comando de descarga con el identificador `Xylolabs/Arete-27B-Tenstorrent-Tensix`, distinto del ID del repositorio (`Xylolabs/Arete-27B-Tensix-BFP4`); conviene verificar el identificador antes de automatizar descargas.
- El repositorio tiene 47,0 GB y solo 102 descargas, lo que sugiere un proyecto reciente y con poca validacion externa.
- Licencia Apache 2.0 con modificaciones anotadas en `NOTICE`; no se indican restricciones adicionales para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Arete-27B-Tensix-BFP4
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Modelo origen: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de cuantizacion y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Kernels Tensix: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks detallados (referenciado en la model card): https://huggingface.co/Xylolabs/Arete-27B-Tensix-BFP4/blob/main/BENCHMARKS.md
