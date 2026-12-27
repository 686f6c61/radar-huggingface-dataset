# Xylolabs/kanana-2-3b-instruct-DEEPX

## Resumen

kanana-2-3b-instruct-DEEPX es una compilación cuantizada a 8 bits (W8) del modelo kakaocorp/kanana-2-3b-instruct de Kakao, preparada por Xylolabs como grafos DXNN ejecutables sobre la NPU de borde DEEPX DX-M1 mediante dx-open-runtime. No es un modelo nuevo, sino un artefacto de despliegue: 49 grafos que permanecen residentes en 2,98 GiB de DRAM de la NPU y se ejecutan a través de la librería dxrt.

El modelo base, Kanana-2-3B-Instruct, forma parte de la segunda generación de Small Language Models de Kakao (serie que también incluye variantes de 1,3B y 0,9B). Es un transformer de 3B parámetros preentrenado desde cero en clústeres de TPU y ajustado con supervisión y refuerzo para seguir instrucciones y razonar. Su relevancia aquí es de despliegue: permite ejecutar generación de texto en hardware NPU dedicado de bajo consumo con una latencia de decodificación de unos 89 ms por token.

La publicación es reciente (20 de diciembre de 2026) y presenta un rendimiento medido frente a PyTorch FP32 con una fidelidad alta: KL de 0,0011 y top-1 del 98,0% en WikiText-2. La licencia del modelo base es la Kanana Open License, con restricciones comerciales relevantes para servicios en la nube o dispositivos de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Kanana-2; detalle interno no disponible en la ficha) |
| Parametros totales | 3B (modelo base); artefacto cuantizado a 8 bits (W8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32K tokens en la familia Kanana-2 según la model card del base (la ficha de este artefacto cita ejemplos con `--ctx 512`; no se especifica límite operativo en DX-M1) |
| Tipos de cuantizacion | W8 (8-bit weight) en grafos DXNN; KV-cache FP32, `--async-reap` e int8 (opcional) |
| Idiomas soportados | Inglés y coreano (verificado en la evaluación de 33 prompts EN+KO); lista oficial no disponible |
| Licencia | Kanana Open License Agreement (con restricciones comerciales; ver sección de limitaciones) |
| Formato de pesos | Grafos DXNN + pack de tokenizer (repo de 3,9 GB); no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

El origen es Kanana-2-3B, preentrenado desde cero sobre clústeres de TPU y posteriormente refinado con supervisión fina (SFT) y aprendizaje por refuerzo (RL), lo que le otorga capacidades sólidas de seguimiento de instrucciones y razonamiento. La familia emplea Sliding Window Attention (SWA) en las variantes comprimidas para reducir la memoria del KV-cache en inferencia de contexto largo; la ficha de Kanana-2-3B no detalla si la variante 3B incorpora la misma configuración de ventana deslizante. No se emplearon datos de usuarios de Kakao en el preentrenamiento ni en el post-entrenamiento.

Sobre ese base, Xylolabs genera el artefacto DEEPX mediante cuantización de pesos a 8 bits (W8) y compilación a 49 grafos DXNN organizados en un "pack" con tokenizer. El runtime dx-open-runtime (versión de referencia v0.7.2 en la guía de inicio) permite ejecutar la inferencia en una tarjeta DX-M1 M.2. Se documentan opciones como `--async-reap` (procesamiento asíncrono) y KV-cache int8, y se ofrecen mediciones de fidelidad frente a PyTorch FP32.

## Capacidades

- Generación de texto en inglés y coreano en el contexto de conversación e instrucciones (evaluación de 33 prompts EN+KO).
- Seguimiento de instrucciones y razonamiento derivados del ajuste SFT + RL del modelo base.
- Ejecución en NPU de borde (DEEPX DX-M1) con grafos residentes en memoria (2,98 GiB).
- Inferencia con KV-cache en FP32, modo asíncrono (`--async-reap`) y KV int8 opcional.
- Compatibilidad con tooling de Hugging Face (descarga vía huggingface-hub) y tokenizer `tokenizers<1` para preprocesado local.
- No se documentan capacidades de visión, audio, tool calling ni agente explícitas en la ficha; cualquier soporte debería consultarse en la model card del modelo base.

## Casos de uso

- Despliegue en dispositivos de borde con NPU DEEPX DX-M1: el artefacto está compilado específicamente para DX-M1 y mantiene los grafos residentes, lo que permite ejecutar generación de texto sin GPU, con 89 ms/token de decodificación.
- Asistentes conversacionales en inglés y coreano: la fidelidad frente al modelo base se validó en 33 prompts en ambos idiomas, adecuada para asistentes multilingües limitados a esos idiomas.
- Integración en sistemas embebidos o appliances: la resolución en bajo consumo y la residente de grafos reducen el overhead de almacenamiento; sería útil en controladores locales o kioskos con prompts acotados.
- Prototipado de cadenas de razonamiento cortas: la opción `--ctx 512` y `--max-new 160` sugerida permite probar generación de respuestas cortas en un entorno reproducible.
- Evaluación y benchmarking de compilaciones cuantizadas: el repositorio publica métricas KL y top-1 frente a FP32, útil para equipos que comparan cuantización W8 en NPU.
- Servicios internos de bajo volumen con licencia Kanana Open: siempre que se respete la restricción de no ofrecer la capacidad "vía API/cloud, integración o dispositivos de terceros" sin licencia comercial adicional.
- Investigación en cuantización de pesos para NPU: el artefacto y su runtime son una referencia practica para reproducir pipelines W8 + DXNN.

## Benchmarks y rendimiento

Medidos en una tarjeta DX-M1 M.2 (PCIe 3.0 x4, firmware 2.7.6) con CPU Ryzen 5 9600X, `dxm1-open 3.2.2`, batch 1, prompt de 128 tokens y 128 tokens de salida greedy (`--fast --spin-us 2000`, mediana de 3 ejecuciones en frío a 56-62 °C). La fidelidad se mide frente a PyTorch FP32.

| Métrica | Valor |
|---|---|
| Decodificación (`--fast --spin-us 2000`, KV FP32) | 11,23 tok/s (89,1 ms/tok) |
| Decodificación (`--async-reap`) | 11,00 tok/s (90,9 ms/tok) |
| Decodificación (KV int8; 9/128 tokens coinciden con FP32) | 11,14 tok/s (89,8 ms/tok) |
| TTFT (prompt de 128 tokens, KV FP32 serial) | 9,76 s |
| Huella NPU | 2,98 GiB (49 grafos; carga 1,95-2,01 s) |
| Acierto (33 prompts EN+KO) | 27/33 (igual que FP32) |
| WikiText-2 KL / top-1 (4.088 filas) | 0,0011 / 98,0% |
| Chat KL / top-1 (285 filas) | 0,0036 / 97,9% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 (tarjeta M.2; PCIe 3.0 x4, 8 GT/s) es el destino principal, con 2,98 GiB de huella del modelo residente.
- Host x86-64 con Ubuntu 26.04, AVX2/FMA y curl (según la guía de inicio rápido); el ejemplo usa Ryzen 5 9600X, 2x32 GB DDR5-5200 y NVMe.
- No requiere GPU en el host; el cómputo se delega a la NPU.
- Entorno de despliegue: dx-open-runtime (v0.7.2 en la guía; ejemplos de benchmarks con dx_open_llm v0.1.2 y v0.5.0) y dxm1-open 3.2.2 en las mediciones.
- Latencia y throughput documentados: 11,23 tok/s de decodificación y 9,76 s de TTFT con prompt de 128 tokens.
- También existe la vía estándar de Hugging Face para descargar el pack y el tokenizer; no se documenta compatibilidad con vLLM, llama.cpp ni Ollama para este artefacto DXNN.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-3b-instruct-DEEPX (este) | 3B (W8 DXNN) | Hasta 32K en la familia base; ejemplos operativos a 512 | 11,23 tok/s; 27/33 respuestas; KL 0,0011 (WikiText-2) frente a FP32 | Kanana Open License (con restricciones comerciales) | HF, ejecución en NPU DX-M1 vía dx-open-runtime |
| kakaocorp/kanana-2-3b-instruct | 3B | Hasta 32K (según model card de la familia) | No disponible en esta ficha | Kanana Open License | HF |
| kakaocorp/kanana-2-1.3b-instruct | 1,3B (derivado por pruning/distilación, SWA) | Hasta 32K | No disponible en esta ficha | Kanana Open License | HF |
| Alternativas de 3B de otros proveedores | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación con datos concretos en la información disponible es frente al propio base en FP32, con la fidelidad citada (KL/top-1). No se aportan comparativas con modelos de terceros.

## Limitaciones y advertencias

- Licencia restrictiva: la Kanana Open License permite desarrollo y servicios propios, pero ofrecer o revender vía API/cloud, soluciones de integración/on-premise o embebido en dispositivos de terceros requiere licencia comercial de Kakao Corp.; además debe cumplirse la Guía de IA Responsable de Kakao.
- El artefacto depende por completo de la NPU DEEPX DX-M1 y del runtime dx-open-runtime; no es portable a GPUs convencionales ni a formatos como GGUF o safetensors.
- Contexto operativo acotado en los ejemplos del autor (`--ctx 512`); el límite real en DX-M1 no está documentado.
- Idiomas: solo se verifican inglés y coreano; no hay lista completa de idiomas soportados.
- Fidelidad aproximada: la cuantización W8 introduce desviaciones menores (KL 0,0011 en WikiText-2 y 0,0036 en chat, top-1 ~98%), y con KV int8 solo 9 de 128 tokens coinciden con FP32.
- Riesgo de alucinación y sesgos propios de un SLM de 3B no están evaluados en la ficha.
- Proyecto comunitario independiente: no está afiliado ni respaldado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- El hardware y firmware medidos son concretos (firmware 2.7.6 y 2.8.1, dxm1-open 3.2.2, Ryzen 5 9600X); otras combinaciones podrían variar el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-DEEPX
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Colección Kanana-2 SLM en Hugging Face: https://huggingface.co/collections/kakaocorp/kanana-2-slm
- Blog de Kakao sobre Kanana-2 SLM: https://tech.kakao.com/posts/826
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Script de instalación citado: https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.2/scripts/install.sh
- Herramienta uv (instalación): https://astral.sh/uv/0.14.0/install.sh
- Repositorio y assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Logos de Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup-dark.svg y https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
