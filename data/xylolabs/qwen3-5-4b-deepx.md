# Xylolabs/Qwen3.5-4B-DEEPX

## Resumen
Qwen3.5-4B-DEEPX es una compilación cuantizada a 6 bits del decodificador de texto de Qwen/Qwen3.5-4B, publicada por Xylolabs como grafos DXNN ejecutables sobre la NPU DEEPX DX-M1 mediante el runtime abierto dx-open-runtime. No es un modelo nuevo: es un artefacto de despliegue orientado a inferencia en el borde (edge), con 128 grafos de decodificación (incluidos 32 bloques feed-forward fusionados de dos planos) que ocupan 2,96 GiB de DRAM de la NPU.

El paquete está pensado para escenarios de baja latencia y bajo consumo en hardware dedicado, no para GPU convencional. La codificación de visión del modelo base no está incluida en esta build, por lo que el artefacto cubre únicamente generación de texto. La licencia Apache 2.0 se hereda del modelo base Qwen/Qwen3.5-4B (commit 851bf6e806ef).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3.5-4B) compilado a grafos DXNN para NPU DX-M1 |
| Parametros totales | 4B (modelo base); no se detalla el recuento tras cuantización |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 512 tokens en la configuración de ejemplo del runtime (ctx 512); no se especifica el máximo del modelo base en esta ficha |
| Tipos de cuantizacion | 6 bits (grafos DXNN); no se detallan esquemas adicionales |
| Idiomas soportados | no disponible (la evaluación incluye inglés y coreano: EN/KO) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (dxrt) + pack con tokenizer.json y ffn.txt; no safetensors ni GGUF |

## Arquitectura y entrenamiento
El artefacto deriva de Qwen/Qwen3.5-4B y conserva su arquitectura de transformer decoder. Xylolabs no entrena el modelo: cuantiza y compila el decodificador de texto a 6 bits en grafos DXNN para la NPU DX-M1, fusionando 32 bloques feed-forward de dos planos. El pack incluye 128 grafos de decodificación y un tokenizer.json para obtener los IDs de prompt.

No se documentan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) ni innovaciones de entrenamiento. La innovación técnica de este artefacto es de despliegue: compilación a grafos DXNN con runtime abierto (dx-open-runtime, commit 5b10eb5b o posterior) y driver dxm1-open, con opciones de ejecución como `--fast --spin-us 2000` y `--threads 6`.

## Capacidades
- Generación de texto autoregresiva en el borde sobre NPU DX-M1.
- Decodificación con 128 grafos compilados y bloques feed-forward fusionados.
- Ejecución con prompt de hasta 512 tokens en la configuración de ejemplo y 128 tokens nuevos.
- Evaluación reportada en inglés y coreano (answer check EN/KO: 30/33).
- No incluye codificación de visión en esta build.
- Soporte de tool calling, agentes, modo thinking o audio: no disponible en la información proporcionada.

## Casos de uso
- Asistentes locales en dispositivos con NPU DX-M1: el modelo puede atender chat de turnos cortos (8/8 en prompts cortos según el autor) con 512 tokens de contexto, adecuado para interfaces embebidas.
- Clasificación y respuesta a consultas en coreano e inglés: la evaluación EN/KO (30/33) respalda su uso en atención al usuario bilingüe en el borde.
- Generación de texto en kioscos o terminales industriales: el footprint de 2,96 GiB de DRAM de NPU permite integrarlo en equipos con recursos limitados.
- Prototipado de pipelines de inferencia edge: útil para validar flujos con dx-open-runtime antes de escalar a otras plataformas.
- Resumen y reescritura de documentos cortos: con 512 tokens de contexto y decodificación a ~10 tok/s, encaja en tareas de texto breve.
- Evaluación de cuantización 6 bits en NPU: el KL de 0,0103 y top-1 del 95,8% frente a FP32 permiten usarlo como referencia para medir degradación en despliegues propios.
- Integración en flujos con requisitos de temperatura y consumo: el benchmark se midió a ≤70 °C, relevante para entornos sin refrigeración activa.

## Benchmarks y rendimiento
Medidos por el autor en una tarjeta DX-M1 M.2 (PCIe 3.0 x4) con host Ryzen 5 9600X y dxm1-open 3.2.2, prompt WikiText-2 de 128 tokens y 128 tokens greedy (mediana de 5 ejecuciones a ≤70 °C). KL y top-1 frente a PyTorch FP32 sobre 6 ventanas de WikiText-2 (512 de prompt + 32 de continuación).

| Metrica | Valor |
|---|---:|
| Decode (`--fast --spin-us 2000`) | 10,15 tok/s (98,6 ms/tok) |
| Decode (spin por defecto) | 10,11 tok/s (98,9 ms/tok) |
| Huella en NPU | 2,96 GiB (128 grafos) |
| WikiText-2 KL / top-1 / top-5 | 0,0103 / 95,8% / 100,0% |
| Answer check (33 items, EN/KO) | 30/33 (FP32: 29/33) |
| Prompts de chat cortos | 8/8 |

## Requisitos de hardware
- NPU DEEPX DX-M1 (tarjeta M.2, PCIe 3.0 x4); no está pensado para GPU convencional.
- Huella en DRAM de la NPU: 2,96 GiB para los 128 grafos.
- Host de referencia: Ryzen 5 9600X; se recomienda Linux con driver dxm1-open.
- No cabe en GPU de consumo: el formato DXNN no es compatible con CUDA/ROCm.
- Despliegue: dx-open-runtime (Rust, binario dx_open_vlm) compilado con `cargo build --release`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput: ~10,15 tok/s en decodificación; latencia ~98,6 ms/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-DEEPX | 4B (base) | 512 en config. de ejemplo | 10,15 tok/s en DX-M1; top-1 95,8% vs FP32 | Apache 2.0 | HF (dxrt) |
| Qwen/Qwen3.5-4B | 4B | no disponible | referencia FP32 del benchmark | Apache 2.0 | HF |
| Otros builds edge DXNN | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- No incluye visión: solo decodificador de texto.
- Contexto limitado a 512 tokens en la configuración documentada; no se especifica el máximo del modelo base.
- Dependencia estricta de hardware DEEPX DX-M1 y del runtime dx-open-runtime (commit 5b10eb5b o posterior) con driver dxm1-open en Linux.
- Idiomas no declarados formalmente; solo se reportan evaluaciones EN/KO.
- Riesgo de alucinación inherente al modelo base; no hay datos específicos de mitigación en esta build.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el proyecto es comunitario y no está afiliado a DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario limitados.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: incluido en el repositorio del modelo (referenciado en la model card)
