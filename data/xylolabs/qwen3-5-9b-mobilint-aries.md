# Xylolabs/Qwen3.5-9B-Mobilint-ARIES

## Resumen

Qwen3.5-9B-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` del modelo Qwen/Qwen3.5-9B, preparado por Xylolabs Inc. para ejecutarse sobre el acelerador NPU Mobilint MLA100 (plataforma ARIES) mediante el runtime `aries-rt`. No es un modelo nuevo: es una redistribución optimizada del checkpoint post-entrenado de Qwen3.5-9B, con pesos convertidos y empaquetados con el compilador `aries-open-compiler` para inferencia en hardware específico.

El modelo base Qwen3.5-9B emplea una arquitectura híbrida de 9.000 millones de parámetros y 32 capas, que combina Gated Delta Networks (atención lineal) con atención completa y capas FFN, junto con un codificador de visión fruto de un entrenamiento multimodal de fusión temprana. Su relevancia práctica reside en que permite desplegar un modelo de 9B en un dispositivo NPU de consumo con dos variantes de cuantización: W8A16 (10,07 GB) y W4A16 mixta con Hadamard+GPTQ (7,98 GB), manteniendo una fidelidad alta frente al modelo FP32 (KL de 0,0011 y 0,0299 respectivamente sobre WikiText-2).

La ficha describe tanto el paquete cuantizado para MLA100 como las características heredadas del modelo base, indicando explícitamente qué datos no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated Delta Networks (atención lineal) + atención completa y FFN; codificador de visión en el modelo base |
| Parametros totales | 9B |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE en los datos del checkpoint de 9B; la model card del base menciona MoE en su arquitectura general) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16 (Global8) y W4A16 mixed-W8 con Hadamard+GPTQ (Global8) |
| Idiomas soportados | en, zh, ko, multilingual (el base declara 201 idiomas y dialectos) |
| Licencia | apache-2.0 |
| Formato de pesos | `.mxqpack` (bundle para runtime `aries-rt`); modelo base en safetensors/Transformers |

## Arquitectura y entrenamiento

El paquete Xylolabs deriva del checkpoint Qwen/Qwen3.5-9B (revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a`). El modelo base tiene 9B parámetros, dimensión oculta 4096, 32 capas, embedding de 248.320 tokens (con padding) y un layout de capas de tipo `8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN))`. Las Gated DeltaNet emplean 32 cabezas de atención lineal para V y 16 para el resto (el dato queda truncado en la información disponible). Según la model card del base, Qwen3.5 combina Gated Delta Networks con Mixture-of-Experts disperso, .

El entrenamiento del modelo base incluye pre-entrenamiento y post-entrenamiento, con fusión temprana de tokens multimodales (visión-lenguaje), RL escalado a entornos multiagente y soporte de 201 idiomas. Los detalles concretos de número de tokens, composición del dataset y métodos de alineación (RLHF/DPO) no están disponibles en la información proporcionada. La cuantización de Xylolabs aplica, en la variante W4A16, rotación Hadamard más GPTQ con mezcla de pesos W8 en ciertas capas, y usa un esquema "Global8" de prefill por lotes en 8 núcleos de la NPU (M=64).

## Capacidades

- Generación de texto en inglés, chino, coreano y multilingüe (el base declara cobertura de 201 idiomas y dialectos).
- Razonamiento, código, matemáticas y comprensión visual heredados del modelo base multimodal.
- Capacidades de agentes y razonamiento multi-paso, según la model card del base (RL escalado en entornos multiagente).
- Modo chat: el runtime `aries-rt pack-llm` acepta flag `--chat`.
- Inferencia en NPU Mobilint MLA100 vía `/dev/aries0`, con prefill por lotes Global8 y decodificación greedy documentada.
- Soporte multilingüe con advertencia de versión: `aries-rt` anterior a v0.1.5 rechaza parte de texto en hindi, bengalí y vietnamita/coreano descompuesto.

## Casos de uso

- Asistente conversacional en inglés y coreano en dispositivos con NPU MLA100: el paquete soporta modo chat (`--chat`) y los benchmarks de chat reportan KL 0,0014 (99,22% top-1) en W8, suficiente para respuestas fiables en producción local.
- Despliegue en edge con presupuesto energético ajustado: la variante W4A16 consume 24,71 W y 2,589 J/tok en MLA100, adecuada para estaciones de trabajo o equipos embebidos con NPU PCIe.
- Procesamiento por lotes de documentos en inglés y coreano: el prefill Global8 con M=64 divide el coste de prefill entre 8 núcleos, útil para pipelines de resumen o extracción de información.
- Traducción y generación multilingüe: el modelo base cubre 201 idiomas, así que este paquete sirve para tareas de texto en chino, coreano e inglés con una única instancia.
- Evaluación de hardware AI: el empaquetado reproducible (MANIFEST con SHA-256) y los benchmarks comparativos lo hacen adecuado para validar despliegues con `aries-open-runtime` v0.1.5+ frente al modelo FP32.
- Prototipado en agentes de código locales: aunque el modelo no está orientado específicamente a código, hereda capacidades de razonamiento y agentes del base, permitiendo pruebas de prompts agenticos sin salir del host.
- Integración en línea de comandos y automatización: `aries-rt pack-llm` permite invocar el modelo desde scripts con `--prompt` y `--max-tokens`, apto para tareas de generación one-shot reproducibles.

## Benchmarks y rendimiento

| Metrica | W8A16 Global8 | W4A16 mixed-W8 Hadamard+GPTQ |
|---|---|---|
| Tamano del archivo | 10,07 GB | 7,98 GB |
| NPU DRAM | 7,43 GiB | 5,49 GiB |
| Wiki KL (256 tok, WikiText-2) | 0,0011 (96,88% top-1) | 0,0299 (92,58% top-1) |
| Chat KL (EN+KO) | 0,0014 (99,22% top-1) | 0,0397 (92,58% top-1) |
| Throughput MLA100 | 7,31 tok/s | 9,55 tok/s (+30,6% vs W8 en tg128) |
| TTFT | 442,7 ms (@12) | 807,1 ms (@128) |
| Consumo | no disponible | 24,71 W; 2,589 J/tok |

Medido en Mobilint MLA100 (PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificación greedy). No se han publicado resultados de benchmarks de MMLU, HumanEval o GSM8K en la información disponible; la model card del base menciona su figura comparativa, pero no aporta cifras numéricas.

## Requisitos de hardware

- NPU Mobilint MLA100 (plataforma ARIES) obligatoria; no se documenta ejecución en GPU convencional con este paquete.
- DRAM de NPU necesaria: 7,43 GiB (W8) o 5,49 GiB (W4).
- Almacenamiento: 10,07 GB (W8) o 7,98 GB (W4); repositorio completo 28,1 GB.
- Controladora de NPU: `aries-open-driver` en `/dev/aries0`, runtime `aries-rt` v0.1.5+, firmware 1.2.8.
- CPU/RAM del host de referencia: Ryzen 5 9600X y 64 GB DDR5; el hardware host mínimo no está disponible.
- Opciones de despliegue: `aries-rt pack-llm` con los archivos `.mxqpack`, prefill Global8 por 8 núcleos y decodificación greedy.
- Latencia y throughput: TTFT@12 de 442,7 ms y 7,31 tok/s en W8; TTFT@128 de 807,1 ms y 9,55 tok/s en W4.
- No cabe en GPU de consumo convencional porque los pesos están en formato `.mxqpack`, no en safetensors/GGUF; no se ha verificado conversión a vLLM, Ollama o llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Ejecucion | Estado |
|---|---|---|---|---|---|
| Qwen3.5-9B-Mobilint-ARIES (W8/W4) | 9B | no disponible | apache-2.0 | NPU MLA100 (.mxqpack) | Disponible, 0 descargas, 0 likes |
| Qwen/Qwen3.5-9B (FP32) | 9B | no disponible | apache-2.0 | Transformers, vLLM, SGLang, KTransformers | Disponible |
| Mobilint ARIES (MLA100) otros `.mxqpack` | no disponible | no disponible | no disponible | NPU MLA100 | no disponible en la información |

Comparativa con alternativas de 9B en GPU: no se dispone de datasets de benchmarks para establecer comparación numérica; la única referencia es contra el propio Qwen3.5-9B FP32, con las KL reportadas en la tabla de benchmarks.

## Limitaciones y advertencias

- Dependencia de software específico: requiere `aries-open-runtime` v0.1.5+ y `aries-open-driver` 13c3856; versiones anteriores rechazan parte de texto en hindi, bengalí y vietnamita/coreano descompuesto.
- Limitación de hardware: solo funciona en NPU MLA100; no hay soporte documentado en GPU o CPU convencionales.
- Riesgo de alucinación: inherente al modelo base; la cuantización introduce una deriva adicional (KL 0,0299 en WikiText-2 con W4, mayor que la variante W8).
- Calidad inferior en W4: la variante W4 reduce el top-1 de chat al 92,58% frente al 99,22% de W8.
- Idiomas: aunque el base declara 201 idiomas, el paquete etiqueta solo en, zh, ko y multilingual; no se documentan pruebas de calidad en otros idiomas.
- Licencia: Apache-2.0 para el uso del paquete, con NOTICE que atribuye la cuantización a Jiyong Youn y Xylolabs Inc.; el modelo base declara su propia licencia Apache-2.0.
- Proyecto no oficial: Xylolabs declara no tener afiliación ni respaldo de Mobilint, Inc.; "Mobilint" y "ARIES" son marcas registradas de tercero.
- Contexto y ventana de tokens no disponibles: no debe asumirse capacidad de contexto largo sin verificar con el modelo base.
- Repositorio recién creado (20-12-2026) y con 0 descargas: madurez de la conversión limitada a lo documentado en BENCHMARKS.md y MANIFEST.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Mobilint-ARIES
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Compilador: https://github.com/XylolabsInc/aries-open-compiler
- Runtime: https://github.com/XylolabsInc/aries-open-runtime
- Driver: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
