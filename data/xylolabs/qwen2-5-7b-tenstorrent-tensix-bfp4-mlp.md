# Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Qwen2.5-7B-Tenstorrent-Tensix-BFP4-MLP es una cuantizacion del modelo Qwen2.5-7B de Alibaba, publicada por Xylolabs, empaquetada especificamente para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). No es un modelo nuevo: es una conversion de pesos del transformer Qwen2.5-7B de 7.600 millones de parametros a formatos de bloque de coma flotante (BFP) con tiles Tensix preempaquetados, de modo que la inferencia pueda ejecutarse directamente sobre NPUs de Tenstorrent mediante la pila tt-metal/ttnn.

La variante BFP4 reduce el MLP a `bfloat4_b`, mantiene la atencion en `bfloat8_b` y el resto en BF16, con un tamano empaquetado de 6,269 GB y una divergencia media de KL frente a BF16 de 0,05152 medida sobre 8.184 posiciones de WikiText-2 y Wikipedia en coreano. La variante BFP8 usa `bfloat8_b` en atencion y MLP, ocupa 9,121 GB y reduce la KL a 0,00133. El interes actual reside en que permite servir un modelo de 7B en una unica placa Blackhole p300c con 180 W de limite y velocidades de decodificacion de 57,8 tok/s en BFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B base), pesos empaquetados en tiles Tensix |
| Parametros totales | 7.600 millones (heredados de Qwen/Qwen2.5-7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base, no declarada aqui) |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (MLP en BFP4), `bfloat8_b` (atencion y MLP en BFP8), `bf16` para el resto |
| Idiomas soportados | Ingles (declarado); el modelo base soporta mas idiomas, pero la ficha solo declara `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`), con utilidad de desempaquetado a BF16 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA), normalizacion RMSNorm y MLP con activacion SwiGLU. Sobre esa base, Xylolabs aplica una cuantizacion post-entrenamiento de tipo GPTQ con formatos de bloque de coma flotante propios de Tensix: `bfloat4_b` para las capas MLP en la variante BFP4 y `bfloat8_b` para atencion y MLP en la variante BFP8, dejando el resto de tensores en BF16. Los pesos se reorganizan en tiles Tensix preempaquetados para evitar conversion en tiempo de ejecucion.

No se documenta en la informacion disponible el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO), ya que esta ficha se limita a la conversion. La innovacion tecnica destacable es el empaquetado de precision mixta por bloque con tiles nativos de Tensix y la disponibilidad de una ruta de desempaquetado a BF16 mediante `tensix-bfp-gptq`, que permite auditar o reutilizar los pesos fuera de la NPU. La validacion de fidelidad se hace con KL frente a BF16 y con coincidencia greedy (32/32) contra transformers, con PCC por capa >= 0,999813.

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada de Qwen2.5-7B.
- Razonamiento, codigo y matematicas segun las capacidades del modelo base (no re-evaluadas en esta cuantizacion).
- Inferencia optimizada para NPUs Tenstorrent Tensix (Wormhole y Blackhole) mediante tt-metal/ttnn y tensix-runner.
- Dos niveles de precision seleccionables por carpeta: BFP4 (menor huella, mayor velocidad) y BFP8 (mayor fidelidad numerica).
- Desempaquetado a BF16 para ejecucion en otras pilas (transformers) mediante `tensix-bfp-gptq`.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada para esta conversion.

## Casos de uso

- Servicio de generacion de texto en una unica placa Blackhole p300c: con BFP4 se obtienen 57,82 tok/s en decodificacion tg128 y 4.296 tok/s en prefill pp512 dentro de un limite de 180 W, adecuado para despliegues de borde con restriccion termica.
- Prototipado y evaluacion de modelos de 7B sobre hardware Tenstorrent: la carpeta BFP8 (KL 0,00133) sirve para validar pipelines tt-metal/ttnn antes de pasar a BFP4.
- Inferencia de bajo consumo energetico: 1,206 J/tok en BFP4 frente a 1,686 J/tok en BFP8, util en entornos con presupuesto energetico medido.
- Comparacion de fidelidad de cuantizacion: las metricas KL sobre WikiText-2 y Wikipedia en coreano permiten decidir entre BFP4 y BFP8 segun la tolerancia a degradacion.
- Integracion en pipelines de investigacion sobre NPUs: el empaquetado en tiles Tensix y la coincidencia greedy 32/32 con transformers facilitan la reproducibilidad de resultados.
- Reutilizacion fuera de Tenstorrent: el desempaquetado a BF16 con `tensix-bfp-gptq` permite cargar los pesos en transformers para tareas de evaluacion o fine-tuning ligero.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c, limite 180 W, batch 1, decodificacion trazada sin MTP):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.296,26 | 57,82 | 53,67 | 58,27 | 70,3 | 1,206 |
| `bfp8-packed/` | 1 | 3.811,71 | 43,33 | 41,24 | 44,02 | 74,2 | 1,686 |

Fidelidad frente a BF16:

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| BFP4 | MLP `bfloat4_b`; atencion `bfloat8_b`; resto `bf16` | 6,269 | 0,05152 |
| BFP8 | Atencion y MLP `bfloat8_b`; resto `bf16` | 9,121 | 0,00133 |

La KL se calcula sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para NPUs Tenstorrent Tensix, no para GPU. El tamano empaquetado es 6,269 GB (BFP4) y 9,121 GB (BFP8).
- Hardware objetivo: Tenstorrent Wormhole y Blackhole; los datos de rendimiento se midieron en una Blackhole p300c con limite de 180 W.
- GPU consumer: no soportado de forma nativa; seria necesario desempaquetar a BF16 y ejecutar con transformers, lo que requiere aproximadamente 15 GB en BF16 mas overhead.
- Despliegue: tensix-runner con tensix-kernels sobre TT-NN 0.83.0; descarga con `hf download`; desempaquetado a BF16 con `tensix-bfp-gptq`.
- Latencia y throughput: 57,82 tok/s en tg128 y 4.296,26 tok/s en pp512 para BFP4 en una Blackhole p300c; 43,33 tok/s y 3.811,71 tok/s respectivamente para BFP8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Tenstorrent-Tensix-BFP4-MLP (este) | 7,6B | No disponible | BFP4/BFP8 empaquetado Tensix | Apache 2.0 | Hugging Face, 119 descargas |
| Qwen/Qwen2.5-7B (base) | 7,6B | No disponible en esta ficha | BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen2.5-7B (GPTQ/AWQ/GGUF) | 7,6B | No disponible en esta ficha | 4-8 bits enteros | Apache 2.0 (heredada) | Hugging Face |

La diferencia clave frente al modelo base y a cuantizaciones genericas es el formato: tiles Tensix preempaquetados con BFP por bloque, orientados a NPUs Tenstorrent y no a GPU. No se dispone de datos comparativos de rendimiento con otras cuantizaciones en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el modelo base es multilingue, pero esta ficha no lo garantiza.
- La variante BFP4 introduce una divergencia KL media de 0,05152 frente a BF16, notablemente mayor que la de BFP8 (0,00133); puede degradar tareas sensibles a precision numerica.
- Requiere el stack de Tenstorrent (tt-metal, ttnn, tensix-runner, tensix-kernels) y versiones concretas (TT-NN 0.83.0, commits especificos); no es un checkpoint generico de transformers sin desempaquetar.
- El modelo es una conversion de terceros (Xylolabs), no oficial de Tenstorrent ni de Alibaba; no esta afiliado ni respaldado por Tenstorrent Inc.
- Riesgo de alucinacion heredado del modelo base; no se han publicado evaluaciones de seguridad o sesgo especificas de esta cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero deben conservarse los avisos de modificacion (`NOTICE`) y las marcas registradas de Tenstorrent.
- No se dispone de datos de contexto maximo, tool calling ni modo thinking verificados para esta conversion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
