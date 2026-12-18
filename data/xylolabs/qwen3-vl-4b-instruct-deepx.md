# Xylolabs/Qwen3-VL-4B-Instruct-DEEPX

## Resumen

Qwen3-VL-4B-Instruct-DEEPX es una compilación de grafos DXNN en cuantización de 6 bits del decodificador de texto del modelo Qwen/Qwen3-VL-4B-Instruct, publicada por Xylolabs para ejecutarse sobre la NPU DEEPX DX-M1 mediante el runtime abierto dx-open-runtime. No es un modelo nuevo entrenado desde cero, sino un artefacto de despliegue: los 176 grafos de decodificación caben en el presupuesto de memoria de un solo banco de la NPU (3,5 GiB), con una huella medida de 2,83 GiB.

El paquete está orientado a inferencia edge en aceleradores NPU de bajo consumo, con un rendimiento medido de 9,78 tok/s en una tarjeta DX-M1 M.2 conectada por PCIe 3.0 x4 y un host Ryzen 5 9600X. La codificación de visión no está incluida en esta build, por lo que el artefacto se limita a la generación de texto del modelo base multimodal.

Su relevancia radica en que demuestra la viabilidad de ejecutar un modelo de 4B parámetros con cuantización de 6 bits sobre hardware NPU específico con un runtime de código abierto en Rust, manteniendo una fidelidad alta frente a PyTorch FP32 (KL de 0,0259 y top-1 del 96,4% sobre WikiText-2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (derivado de Qwen3-VL-4B-Instruct), compilado a grafos DXNN |
| Parametros totales | 4B (modelo base Qwen3-VL-4B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en la configuracion de ejemplo del runtime |
| Tipos de cuantizacion | 6 bits (DXNN graphs); canales outlier en bf16 por capa para down projection |
| Idiomas soportados | no disponible (los benchmarks incluyen EN y KO) |
| Licencia | Apache 2.0 (heredada de Qwen3-VL-4B-Instruct) |
| Formato de pesos | Grafos DXNN (dxrt) + tokenizer.json + outliers_wt.bf16 |

## Arquitectura y entrenamiento

El artefacto no incluye entrenamiento propio: es una cuantización y compilación del decodificador de texto de Qwen3-VL-4B-Instruct (revision `ebb281ec70b0`) a 176 grafos DXNN de 6 bits para la NPU DX-M1. La cuantización emplea un esquema con 8 canales outlier por capa cargados desde `pack/outliers_wt.bf16` para las proyecciones down, lo que permite mantener la fidelidad numérica pese a la reducción a 6 bits. Todos los grafos de decodificación caben en el presupuesto de 3,5 GiB de un banco único de memoria de la NPU.

La build excluye explícitamente la codificación de visión del modelo base, de modo que el pipeline útil es text-generation sobre tokens de prompt pre-tokenizados con `pack/tokenizer.json`. El runtime dx-open-runtime (Rust, commit `5b10eb5b` o posterior) gestiona la ejecución con opciones de decodificación rápida (`--fast --spin-us 2000`) y control de hilos.

## Capacidades

- Generación de texto autoregresiva en inglés y coreano (según los benchmarks publicados).
- Decodificación greedy con control de contexto (512 tokens en el ejemplo) y longitud máxima de generación configurable.
- Ejecución sobre NPU DEEPX DX-M1 con el driver dxm1-open 3.2.2 y el runtime dx-open-runtime.
- Soporte de canales outlier en bf16 para preservar precisión en proyecciones down.
- No incluye codificación de visión en esta build, pese a derivar de un modelo VL.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking en la información disponible.

## Casos de uso

- Inferencia edge en dispositivos con NPU DX-M1: el modelo cabe en 2,83 GiB de memoria NPU y ofrece ~9,8 tok/s, adecuado para asistentes locales de bajo consumo en hardware embebido.
- Procesamiento de texto en kioscos o terminales industriales: generación de respuestas en inglés y coreano con contexto de 512 tokens para consultas cortas y resúmenes.
- Chat de soporte de baja latencia en local: los benchmarks reportan 8/8 en prompts cortos de chat, lo que lo hace viable para diálogos breves sin depender de la nube.
- Evaluación de cuantización de 6 bits en NPU: útil como referencia para investigadores que comparan fidelidad (KL 0,0259, top-1 96,4%) frente a FP32 en hardware edge.
- Pipelines de generación de texto en CI/CD de hardware: permite validar el runtime dx-open-runtime y los grafos DXNN en entornos Linux reproducibles.
- Prototipado de asistentes multilingües EN/KO en dispositivos con presupuesto de memoria estricto (menos de 3,5 GiB en NPU).
- Sustitución de modelos más grandes en escenarios donde el throughput de ~10 tok/s es suficiente y el consumo energético de la NPU es la restricción principal.

## Benchmarks y rendimiento

Medidos en una tarjeta DX-M1 M.2 (PCIe 3.0 x4) con host Ryzen 5 9600X y `dxm1-open 3.2.2`, prompt de 128 tokens de WikiText-2 y 128 tokens greedy (mediana de 5 ejecuciones a ≤70 °C). KL y top-1 frente a PyTorch FP32 sobre 6 ventanas de WikiText-2 (512 de prompt + 32 de continuación).

| Metrica | Valor |
|---|---:|
| Decode (`--fast --spin-us 2000`) | 9,78 tok/s (102,3 ms/tok) |
| Decode (spin por defecto) | 9,73 tok/s (102,8 ms/tok) |
| Huella en NPU | 2,83 GiB (176 grafos) |
| WikiText-2 KL / top-1 / top-5 | 0,0259 / 96,4% / 100,0% |
| Answer check (33 items, EN/KO) | 31/33 (FP32: 30/33, ninguno perdido) |
| Prompts cortos de chat | 8/8 |

## Requisitos de hardware

- NPU DEEPX DX-M1 (tarjeta M.2, PCIe 3.0 x4) con driver dxm1-open 3.2.2 o posterior.
- Huella de memoria NPU: 2,83 GiB para los 176 grafos (presupuesto de banco único de 3,5 GiB).
- Host Linux con Rust para compilar dx-open-runtime (binario `dx_open_vlm`).
- Host de referencia en benchmarks: AMD Ryzen 5 9600X con `--threads 6`.
- No es ejecutable en GPU consumer (RTX 4090, etc.) ni en CPU genérica: los grafos DXNN son específicos de la NPU DX-M1.
- Opciones de despliegue: dx-open-runtime (Rust) con el binario `dx_open_vlm`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput estimado: ~9,8 tok/s en decodificación; latencia ~102 ms/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-4B-Instruct-DEEPX | 4B (6 bits DXNN) | 512 tokens (ejemplo) | NPU DEEPX DX-M1 | Apache 2.0 | Hugging Face, runtime dx-open-runtime |
| Qwen/Qwen3-VL-4B-Instruct (base) | 4B | no disponible en esta ficha | GPU/CPU estándar | Apache 2.0 | Hugging Face |
| Otras cuantizaciones GGUF del mismo base (p. ej. Q4_K_M) | 4B | según runtime | CPU/GPU consumer | Apache 2.0 | Hugging Face (no verificado en esta búsqueda) |

La comparativa se limita al modelo base y a cuantizaciones genéricas del mismo; no se dispone de datos de benchmarks de alternativas en la información proporcionada.

## Limitaciones y advertencias

- No incluye codificación de visión: pese a derivar de Qwen3-VL, esta build solo ejecuta el decodificador de texto.
- Contexto limitado a 512 tokens en la configuración de referencia; no se documenta soporte para ventanas mayores.
- Hardware restringido a la NPU DEEPX DX-M1; no hay soporte documentado para GPU o CPU.
- Licencia Apache 2.0 heredada del modelo base; el proyecto es comunitario e independiente, sin afiliación con DEEPX Co., Ltd.
- Riesgo de alucinación inherente al modelo base y a la cuantización de 6 bits (KL 0,0259 frente a FP32).
- Idiomas documentados en benchmarks: inglés y coreano; el resto no está verificado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez de producción no acreditada.
- Dependencia de una revisión concreta del runtime (commit `5b10eb5b` o posterior) y del driver dxm1-open 3.2.2.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct/tree/ebb281ec70b05090aa6165b016eac8ec08e71b17
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dx-open-driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card, dentro del repo de Hugging Face)
- LICENSE y NOTICE (dentro del repo de Hugging Face)
