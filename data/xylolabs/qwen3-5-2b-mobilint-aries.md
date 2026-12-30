# Xylolabs/Qwen3.5-2B-Mobilint-ARIES

## Resumen

Qwen3.5-2B-Mobilint-ARIES es un paquete cuantizado y compilado (`.mxqpack`) del modelo Qwen/Qwen3.5-2B, generado por Xylolabs Inc. para ejecutarse en la NPU Mobilint ARIES (MLA100). No es un modelo nuevo: es una adaptación de despliegue que traduce los pesos del transformer de 2B parámetros al formato propietario `mxqpack` mediante el compilador `mblt-open-compiler` y el runtime `mblt-open-runtime`. El artefacto se publica bajo licencia Xylolabs Proprietary 1.0, mientras que el modelo base sigue bajo Apache 2.0.

La relevancia práctica de este paquete es que permite ejecutar un LLM de 2B parámetros íntegramente en una NPU PCIe de consumo energético reducido (23,79 W medidos), con un rendimiento de 26,68 tok/s y un TTFT de 342 ms a 128 tokens de contexto. La cuantización W8A16 con esquema Global8 conserva una fidelidad muy alta respecto al modelo FP32: KL de 0,0017 en WikiText-2 (95,70 % top-1) y 0,0015 en prompts de chat EN+KO (96,48 % top-1).

El modelo base Qwen3.5-2B emplea una arquitectura híbrida de Gated Delta Networks (GDN) con Mixture-of-Experts disperso, entrenamiento con fusión temprana multimodal y cobertura de 201 idiomas; el paquete ARIES solo expone la torre de texto en inglés, chino y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated Delta Networks (GDN) y Mixture-of-Experts disperso (modelo base Qwen3.5-2B); paquete compilado para NPU MLA100 |
| Parametros totales | 2B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16 con esquema Global8 (pesos INT8, activaciones INT16, salidas O16); archivo `qwen35_2b_w8a16o16_global8.mxqpack` |
| Idiomas soportados | en, zh, ko, multilingual (el modelo base declara 201 idiomas; el paquete ARIES documenta en, zh y ko, y advierte de problemas con hindi, bengalí y vietnamita/coreano descompuesto en versiones antiguas del runtime) |
| Licencia | Xylolabs Proprietary License 1.0 para los archivos compilados; el modelo base Qwen/Qwen3.5-2B permanece bajo Apache 2.0 |
| Formato de pesos | `.mxqpack` (bundle propietario para runtime `mblt-open-runtime` / `aries-rt`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B es un modelo causal de lenguaje con encoder de visión, entrenado en dos etapas (pre-entrenamiento y post-entrenamiento). Su arquitectura combina capas de Gated Delta Networks —un mecanismo de atención lineal/state-space con compuertas— con bloques de Mixture-of-Experts disperso, lo que permite alto rendimiento de inferencia con baja latencia. El entrenamiento incluye fusión temprana de tokens multimodales y un escalado de RL sobre entornos multi-agente de hasta millones de agentes. La dimensión oculta es 2048 y el vocabulario de embeddings tiene 248.320 tokens.

Este repositorio no reentrena ni ajusta nada: toma el checkpoint `15852e8c16` de Qwen/Qwen3.5-2B, lo cuantiza a W8A16 con el esquema Global8 y lo compila con `mblt-open-compiler` para el runtime `mblt-open-runtime` y el driver `aries-open-driver`. El bundle está optimizado para prefill batcheado `M=64` en los 8 núcleos del MLA100, y la model card reporta métricas de fidelidad frente a FP32 en WikiText-2 y en prompts de chat EN+KO. No se especifican el número de tokens de entrenamiento ni la composición del dataset en la información disponible.

## Capacidades

- Generación de texto en inglés, chino y coreano (y capacidades multilingües del modelo base).
- Razonamiento y generación de código heredados del modelo base Qwen3.5 (la model card del base menciona paridad con Qwen3 y mejora sobre Qwen3-VL en benchmarks de razonamiento, código, agentes y comprensión visual, aunque el paquete ARIES no expone la torre de visión).
- Soporte de modo chat mediante el flag `--chat` de `aries-rt pack-llm`.
- Ejecución en NPU Mobilint MLA100 vía PCIe 4.0 x8 con el runtime `aries-rt` v0.1.5 o superior.
- Prefill batcheado de 8 núcleos con `M=64` para reducir el TTFT en prompts largos.
- No documentado en la información disponible: tool calling/function calling, soporte de agentes, modo thinking, audio, visión en el paquete ARIES.

## Casos de uso

- Inferencia en hardware de bajo consumo: el paquete consume 23,79 W y 0,892 J/token en un MLA100, lo que lo hace adecuado para servidores edge o estaciones de trabajo sin GPU dedicada que necesiten generar texto en local.
- Chat y asistentes on-premise en inglés, chino o coreano: con `aries-rt pack-llm --chat` se obtiene un servidor de chat local sin dependencias de nube, útil en entornos con requisitos de soberanía de datos.
- Prototipado rápido de pipelines de texto: al ser un LLM de 2B parámetros con TTFT de 342 ms a 128 tokens, sirve para validar prompts y flujos conversacionales antes de escalar a modelos mayores.
- Investigación sobre cuantización W8A16 en NPU: las métricas KL reportadas (0,0017 en WikiText-2, 0,0015 en chat) permiten comparar el impacto de la cuantización frente al modelo FP32 de referencia.
- Integración en sistemas embebidos con NPU PCIe: el bundle `.mxqpack` y el runtime `aries-rt` están diseñados para desplegarse en máquinas como Ryzen 5 9600X con 64 GB DDR5 y Ubuntu 26.04.1 LTS, plataforma de referencia del benchmark.
- Evaluación comparativa de hardware (npu-benchmarks): el repositorio sirve como caso de prueba reproducible para medir tok/s, TTFT, potencia y fidelidad de cuantización en NPU frente a GPU o CPU.
- Generación de texto en producción con presupuesto de VRAM/DRAM reducido: el bundle ocupa 1,77 GiB en DRAM de NPU, muy por debajo de los requisitos de un modelo 2B en FP16.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Precisión | W8A16 (Global8) | Bundle `qwen35_2b_w8a16o16_global8.mxqpack` |
| Tamano del archivo | 2,94 GB | Repo 2,9 GB |
| DRAM de la NPU | 1,77 GiB | Medido en MLA100 |
| calidad WikiText-2 | KL 0,0017; 95,70 % top-1 | 256 tokens, frente a FP32 |
| calidad chat EN+KO | KL 0,0015; 96,48 % top-1 | 256 tokens, frente a FP32 |
| Throughput | 26,68 tok/s | Greedy decode, MLA100 |
| TTFT @128 | 342 ms | Prefill Global8, M=64 |
| Potencia | 23,79 W | Medido en MLA100 |
| Eficiencia | 0,89 J/tok | — |

Plataforma medida: Mobilint MLA100 (PCIe 4.0 x8, firmware 1.2.8), Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU Mobilint MLA100 en `/dev/aries0`, interfaz PCIe 4.0 x8, firmware 1.2.8.
- Runtime `mblt-open-runtime` con `aries-rt` v0.1.5 o superior y `aries-open-driver`.
- DRAM de NPU: 1,77 GiB para el bundle W8A16; el archivo en disco ocupa 2,94 GB.
- Host de referencia: Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS.
- No cabe en GPU de consumo: el formato `.mxqpack` es específico de la NPU MLA100 y no es compatible con llama.cpp, vLLM, Ollama ni TGI. Para esos motores habría que usar el checkpoint original Qwen/Qwen3.5-2B en Hugging Face Transformers.
- Latencia y throughput medidos: 26,68 tok/s y TTFT de 342 ms a 128 tokens de contexto en MLA100.
- Nota: `aries-rt` v0.1.5 o superior corrige el rechazo de texto en hindi, bengalí y vietnamita/coreano descompuesto presente en versiones anteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-Mobilint-ARIES | 2B (W8A16) | no disponible | 26,68 tok/s en MLA100; KL 0,0017 en WikiText-2 | Xylolabs Proprietary 1.0 (pesos compilados); base Apache 2.0 | Hugging Face; requiere runtime ARIES |
| Qwen/Qwen3.5-2B | 2B | no disponible | no disponible en la información | Apache 2.0 | Hugging Face Transformers, vLLM, SGLang, KTransformers |
| Qwen3-VL-2B (mencionado en la card del base) | 2B | no disponible | Qwen3.5-2B supera a Qwen3-VL en razonamiento, código, agentes y visión según la card del base | no disponible | Hugging Face |

No se dispone de datos de benchmark comparativos con otros modelos 2B cuantizados en NPU en la información proporcionada.

## Limitaciones y advertencias

- El paquete solo es ejecutable en la NPU Mobilint MLA100 con `mblt-open-runtime` v0.1.5 o superior; no es portable a GPU convencional ni a motores como vLLM, llama.cpp u Ollama.
- Si no se usa `aries-rt` v0.1.5 o posterior, el runtime rechaza texto en hindi, bengalí y vietnamita/coreano descompuesto.
- El paquete ARIES documenta únicamente inglés, chino y coreano; el modelo base declara 201 idiomas, pero la torre de visión y otras capacidades multimodales del base no están expuestas en este bundle.
- Licencia Xylolabs Proprietary 1.0 para los archivos compilados: revisar `LICENSE` antes de cualquier uso comercial, redistribución o integración en producto.
- El modelo base Qwen3.5-2B está pensado por el propio autor para prototipado, ajuste fino y usos de investigación/desarrollo, no como modelo de producción de alta criticidad.
- Riesgo de alucinación inherente a un modelo de 2B parámetros; no se reportan evaluaciones de alucinación en la información disponible.
- No se dispone de datos sobre sesgos, longitud máxima de contexto efectiva, ni evaluaciones de seguridad en la información proporcionada.
- La model card menciona un cambio el 2026-12-28 que reconstruyó el `.mxqpack` sin alterar pesos, tamaño ni resultados; descargas anteriores siguen funcionando.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Mobilint, Inc.; Mobilint y ARIES son marcas registradas de Mobilint, Inc.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-Mobilint-ARIES
- Modelo base Qwen/Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.5-2b-mobilint-aries/
- Repositorio mblt-open-suite: https://github.com/XylolabsInc/mblt-open-suite
- Repositorio mblt-open-compiler: https://github.com/XylolabsInc/mblt-open-compiler
- Repositorio mblt-open-runtime: https://github.com/XylolabsInc/mblt-open-runtime
- Repositorio aries-open-driver: https://github.com/XylolabsInc/aries-open-driver
- Repositorio npu-benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq (assets y lockup): https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Benchmark completo (BENCHMARKS.md en el repo): https://huggingface.co/Xylolabs/Qwen3.5-2B-Mobilint-ARIES/blob/main/BENCHMARKS.md
