# Xylolabs/Qwen2.5-7B-Instruct-1M-Tensix-BFP4-MLP

## Resumen
Qwen2.5-7B-Instruct-1M-Tensix-BFP4-MLP es una versión cuantizada del modelo Qwen2.5-7B-Instruct-1M, publicada por Xylolabs y empaquetada específicamente para las NPU Tensix de Tenstorrent (bfloat4_b y bfloat8_b en tiles de 32x32). El objetivo no es ofrecer un checkpoint genérico de Hugging Face, sino pesos listos para ejecutarse en hardware Tenstorrent mediante el runtime tensix-runner, con una variante BFP4 que reduce el tamaño empaquetado a 6,269 GB y una variante BFP8 que ocupa 9,121 GB.

El modelo conserva la ventana de contexto de 1M tokens del Qwen2.5-7B-Instruct-1M original y el mismo uso previsto: generación de texto, instrucciones y conversaciones de contexto largo. Su interés actual reside en que permite evaluar modelos de 7B con contexto de un millón de tokens sobre aceleradores Tenstorrent (Blackhole p300c y, por extensión, Wormhole), un entorno poco cubierto por los checkpoints GGUF o AWQ habituales.

La ficha se centra en la información verificable de la model card y del repositorio: cuantización, formatos, rendimiento medido en Blackhole p300c y requisitos de despliegue con tensix-runner. No se dispone de resultados de benchmarks de calidad del modelo base en la información proporcionada.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), pesos cuantizados en block floating point para Tensix |
| Parametros totales | No disponible (recuento de parámetros sin verificar; no se infiere del tamaño del repo) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 1M tokens (heredada de Qwen/Qwen2.5-7B-Instruct-1M) |
| Tipos de cuantizacion | bfloat4_b (MLP) + bfloat8_b (atención) en BFP4; bfloat8_b (atención y MLP) en BFP8; resto en bf16 |
| Idiomas soportados | Inglés (según la model card; el modelo base de Qwen soporta más idiomas, pero no se declara aquí) |
| Licencia | Apache 2.0 |
| Formato de pesos | Packed 32x32 tiles Tensix (`tensix_pack.json`, `quant4.json`); safetensors en el repo; desempacable a BF16 con tensix-bfp-gptq |

## Arquitectura y entrenamiento
El modelo base es Qwen2.5-7B-Instruct-1M, un transformer decoder-only de la familia Qwen2.5 con instrucción y ventana de contexto extendida a 1M tokens. Xylolabs no reentrena el modelo: aplica cuantización de bloque (block floating point) con la herramienta tensix-bfp-gptq y empaqueta los pesos en tiles de 32x32 compatibles con las NPU Tensix. En la carpeta `bfp4-packed/` las capas MLP se almacenan en bfloat4_b y la atención en bfloat8_b; en `bfp8-packed/` tanto atención como MLP van en bfloat8_b, con el resto de pesos en bf16.

La model card reporta la degradación respecto al modelo en BF16 mediante KL divergencia sobre 16.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano): 0,03451 para BFP4 y 0,00154 para BFP8. La variante BFP4 se ejecuta con tensix-runner v0.4.0 o posterior, que introduce Dual-Chunk Attention. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO), por lo que no se pueden confirmar.

## Capacidades
- Generación de texto e instrucciones en inglés, heredadas de Qwen2.5-7B-Instruct-1M.
- Conversaciones multi-turno con contexto muy largo (hasta 1M tokens), adecuadas para documentos extensos.
- Ejecución en NPU Tensix mediante tensix-runner o unpack a BF16 con tensix-bfp-gptq.
- Inferencia en traza (traced) con coincidencia exacta greedy respecto al modo eager (32/32 en la medición reportada).
- Soporte de two-chip (2 chips Blackhole p300c) en la variante BFP4 con mayor throughput.
- Capacidades de tool calling, agentes, código, matemáticas o visión: no disponibles en la información proporcionada para esta cuantización.

## Casos de uso
- Análisis de documentos largos en entornos Tenstorrent: procesar manuales, contratos o informes de hasta 1M tokens aprovechando la ventana extendida del modelo base y ejecutando sobre una o dos Blackhole p300c.
- Evaluación de modelos cuantizados en NPU: comparar BFP4 frente a BFP8 midiendo la KL divergencia reportada (0,03451 frente a 0,00154) y el rendimiento en tokens por segundo antes de integrar en producción.
- Laboratorios de investigación con hardware Tenstorrent: reproducir experimentos de decodificación con tensix-runner y kernels tensix-kernels (v0.4.0) sin depender de CUDA.
- Despliegue en borde o en rack con presupuesto energético ajustado: la medición en Blackhole p300c reporta 75,9 W de consumo de placa y 1,273 J/token en BFP4, útil para dimensionar cargas de inferencia.
- Integración en pipelines de generación asistida dentro del ecosistema oTensix: la model card indica que el nombre corto es `qwen2.5-1m:7b`, lo que facilita su uso como componente de aplicaciones construidas sobre ese runtime.
- Benchmarking de kernels Tensix: usar el modelo como carga de trabajo de referencia para medir pp512 (4.309,19 tok/s con 1 chip, 7.087,96 tok/s con 2 chips) y tg128 (59,07 tok/s con 1 chip, 77,72 tok/s con 2 chips) al modificar kernels.

## Benchmarks y rendimiento
Mediciones de rendimiento en un chip Tenstorrent Blackhole p300c (QuietBox 2, tensix-runner del 2026-12-21, tensix-kernels del 2026-12-20 al 2026-12-21, decodificación traced de usuario único, mediana de 3 ejecuciones):

| Variante | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 (tok/s) | Consumo placa | Energía |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.309,19 | 59,07 | 54,72 | 59,61 | 75,9 W | 1,273 J/tok |
| `bfp4-packed/` | 2 | 7.087,96 | 77,72 | 70,91 | — | — | — |

Calidad respecto a BF16 (KL divergencia sobre 16.184 posiciones de inglés y coreano):

| Variante | Formato | Tamaño empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| BFP4 `bfp4-packed/` | MLP bfloat4_b; atención bfloat8_b; resto bf16 | 6,269 | 0,03451 |
| BFP8 `bfp8-packed/` | Atención y MLP bfloat8_b; resto bf16 | 9,121 | 0,00154 |

No se han publicado resultados de benchmarks de calidad del modelo base (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- Hardware objetivo: NPU Tensix de Tenstorrent (probado en Blackhole p300c; la model card menciona también Wormhole como marca registrada, sin cifras específicas).
- Configuración mínima reportada: 1 chip Blackhole p300c para la variante BFP4, con 4.309,19 tok/s en pp512 y 59,07 tok/s en tg128.
- Configuración escalada: 2 chips Blackhole p300c para BFP4, con 7.087,96 tok/s en pp512 y 77,72 tok/s en tg128.
- VRAM en GPU NVIDIA: no aplica; el formato packed Tensix no está pensado para CUDA y la model card no reporta requisitos de VRAM. No cabe en consumer GPU en este formato.
- Opciones de despliegue: tensix-runner (v0.4.0 o posterior, Dual-Chunk Attention), tensix-kernels (rama v0.4.0) y oTensix (nombre corto `qwen2.5-1m:7b`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta cuantización.
- Conversión: los pesos pueden desempaquetarse a BF16 con tensix-bfp-gptq, pero no se documentan requisitos de memoria para ese proceso.
- Latencia y throughput: ver la tabla de benchmarks; no se reportan cifras de latencia en milisegundos.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Formato / hardware | Calidad (KL a BF16) | Licencia |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-1M-Tensix-BFP4-MLP (este) | No disponible | 1M | Packed Tensix BFP4, Tenstorrent | 0,03451 | Apache 2.0 |
| Qwen2.5-7B-Instruct-1M-Tensix-BFP8 | No disponible | 1M | Packed Tensix BFP8, Tenstorrent | 0,00154 | Apache 2.0 |
| Qwen/Qwen2.5-7B-Instruct-1M (base) | 7B (según nombre) | 1M | BF16, GPU/NPU genérica | 0 (referencia) | Apache 2.0 |

No se dispone en la información proporcionada de comparativas con cuantizaciones GGUF, AWQ o GPTQ del mismo modelo, ni con otros modelos de 7B de contexto largo.

## Limitaciones y advertencias
- Modelo específico de hardware: los pesos packed Tensix y los ficheros `tensix_pack.json` / `quant4.json` requieren tensix-runner o un desempaquetado previo a BF16; no son directamente cargables en pipelines CUDA estándar.
- La variante BFP4 introduce una degradación medible (KL 0,03451 frente a 0,00154 en BFP8); en tareas sensibles a precisión conviene usar BFP8.
- Idioma declarado: inglés. El modelo base soporta más idiomas, pero esta cuantización solo anuncia inglés en la model card.
- Riesgo de alucinación: no se reporta evaluación específica; el modelo base Qwen2.5 tiene el riesgo habitual de los modelos de 7B.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 (compatible con uso comercial), pero condicionada a respetar el aviso de marcas registradas de Tenstorrent: el proyecto es independiente y no está afiliado a Tenstorrent Inc.
- El recuento de parámetros está sin verificar y no debe usarse para estimar el tamaño de los pesos ni la VRAM.
- La cuantización y el empaquetado pueden haber modificado los pesos originales; los cambios se listan en el archivo `NOTICE` del repositorio.
- La model card incluye una referencia a un `hf download` de un repositorio distinto (`Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix`) en el quickstart; conviene verificar el identificador antes de descargar.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Guía del Model Zoo (Xylolabs): https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-1m-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización / desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- oTensix: https://github.com/XylolabsInc/oTensix
- Benchmark auxiliar citado en la model card: `BENCHMARKS.md` dentro del repositorio Hugging Face.
