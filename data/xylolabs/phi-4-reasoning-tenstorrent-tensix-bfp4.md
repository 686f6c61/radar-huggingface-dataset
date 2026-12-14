# Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix-BFP4

## Resumen

Phi-4-reasoning-Tenstorrent-Tensix-BFP4 es una cuantización del modelo microsoft/Phi-4-reasoning, publicada por Xylolabs, orientada específicamente a las NPU Tensix de Tenstorrent. No se trata de un modelo nuevo, sino de una conversión de los pesos originales a formatos de coma flotante por bloques (block floating point, BFP) que el hardware Tensix puede ejecutar de forma nativa a través del stack tt-metal/ttnn. El objetivo es permitir que Phi-4-reasoning se ejecute en aceleradores Tenstorrent (como TT-QuietBox) en lugar de en GPU convencionales.

La cuantización emplea bfloat4_b para las capas MLP y bfloat8_b para la atención, manteniendo el resto de pesos en bf16. Según la model card, la divergencia media en KL respecto al modelo BF16 es de 0,015808 sobre 14.528 posiciones de texto en inglés y coreano. El repositorio ocupa 11,0 GB e incluye únicamente la carpeta `bfp4-packed/`, que almacena los pesos como tiles Tensix empaquetados.

El modelo base, Phi-4-reasoning, es un transformer denso de Microsoft especializado en razonamiento de varios pasos. Esta ficha se centra en la versión cuantizada para Tenstorrent, por lo que muchos datos del modelo original (número exacto de parámetros, contexto, benchmarks) no se detallan en la información disponible y se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (basado en microsoft/Phi-4-reasoning) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bfloat4_b (MLP), bfloat8_b (atención), bf16 (resto); block floating point Tensix |
| Idiomas soportados | inglés (según metadatos del repo) |
| Licencia | MIT |
| Formato de pesos | Tensix tile-packed (tensix_pack.json, quant4.json); safetensors en el repo; unpackable a bf16 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Phi-4-reasoning de Microsoft, un transformer denso entrenado para razonamiento de varios pasos. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. Tampoco se especifican innovaciones como decodificación especulativa o atención lineal.

La contribución específica de esta versión es la cuantización post-entrenamiento a formatos de coma flotante por bloques propios de Tenstorrent. Las capas MLP se cuantizan a bfloat4_b (4 bits por bloque con exponente compartido) y las capas de atención a bfloat8_b, mientras que el resto de pesos permanece en bf16. Los pesos se almacenan como bytes de tiles Tensix (TT-NN), lo que permite cargarlos directamente con tensix-runner o descomprimirlos a un checkpoint bf16 mediante la herramienta `tensix_bfp.packed` del repositorio tensix-bfp-gptq. La fidelidad de la cuantización se mide con una divergencia KL media de 0,015808 frente a BF16 sobre 14.528 posiciones de WikiText-2 (inglés) y Wikipedia en coreano.

## Capacidades

- Generación de texto y razonamiento de varios pasos, heredadas de Phi-4-reasoning.
- Razonamiento matemático y resolución de problemas (capacidad del modelo base, no verificada en esta versión cuantizada).
- Generación de código (capacidad del modelo base, no verificada en esta versión).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: el repo declara únicamente inglés, aunque la evaluación KL incluye texto en coreano.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: el caso principal es ejecutar Phi-4-reasoning en NPU Tensix (TT-QuietBox, Blackhole) usando tensix-runner, aprovechando los pesos empaquetados sin conversión adicional.
- Razonamiento matemático en entornos con hardware Tenstorrent: despliegue de tareas de resolución de problemas paso a paso en infraestructura que no dispone de GPU NVIDIA.
- Generación de texto asistida en inglés: el modelo está orientado a inglés y puede usarse para redacción, resumen y respuesta a preguntas en ese idioma.
- Evaluación de cuantización BFP4: sirve como referencia para medir el impacto de bfloat4_b/bfloat8_b en calidad (KL 0,015808) frente a BF16 en pipelines de investigación de cuantización.
- Prototipado en investigación con hardware abierto: útil para experimentar con el stack tt-metal/ttnn y tt-forge en cargas de trabajo de lenguaje.
- Descompresión a bf16 para Transformers: mediante `tensix_bfp.packed unpack` se obtiene un checkpoint bf16 utilizable en pipelines estándar de Hugging Face, lo que permite reutilizar los pesos en entornos GPU/CPU convencionales.

## Benchmarks y rendimiento

La model card proporciona únicamente la métrica de fidelidad de cuantización:

| Métrica | Valor |
|---|---|
| Divergencia KL media vs BF16 | 0,015808 |
| Posiciones evaluadas | 14.528 (WikiText-2 test + Wikipedia en coreano) |
| Tamaño empaquetado | 11,042 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card indica además que no hay resultados principales para Tenstorrent Blackhole (TT-QuietBox 2) todavía.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent (tt-metal, ttnn, tt-forge).
- VRAM estimada para GPU: no disponible; el formato está pensado para memoria de aceleradores Tensix, no para GPU.
- GPU recomendadas: no aplica para el formato empaquetado; para la versión descomprimida a bf16 se requeriría hardware capaz de alojar el modelo base Phi-4-reasoning (tamaño no disponible en la información).
- ¿Cabe en GPU de consumo? No disponible para el formato empaquetado; depende del tamaño del modelo base descomprimido.
- Opciones de despliegue: tensix-runner (versión e4361257 o posterior); descompresión a bf16 con `tensix_bfp.packed` para su uso en Transformers.
- Latencia y throughput: no disponibles en la información proporcionada.
- Requisito de software: tensix-runner e4361257 o posterior.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix-BFP4 | no disponible | no disponible | Tensix tile-packed (BFP4/BFP8) | MIT | NPU Tensix |
| microsoft/Phi-4-reasoning | no disponible | no disponible | safetensors (bf16) | MIT | GPU/CPU |
| Otras cuantizaciones de Phi-4-reasoning (GGUF/AWQ/GPTQ) | no disponible | no disponible | GGUF, AWQ, GPTQ | según autor | GPU/CPU |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce pérdida de calidad: la divergencia KL media de 0,015808 frente a BF16 implica una degradación medible, mayor en las capas MLP (bfloat4_b) que en atención (bfloat8_b).
- El modelo está orientado a inglés según los metadatos; el uso en otros idiomas no está garantizado, aunque la evaluación KL incluyó coreano.
- No hay resultados de benchmarks de tareas para esta versión cuantizada, por lo que el impacto real en razonamiento, matemáticas o código no está cuantificado.
- No hay resultados publicados para Tenstorrent Blackhole (TT-QuietBox 2).
- El formato empaquetado requiere tensix-runner e4361257 o posterior; no es cargable directamente en Transformers sin descomprimir.
- Riesgo de alucinación: inherente al modelo base; no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia MIT, lo que permite uso comercial, pero se recomienda revisar el archivo NOTICE para los cambios respecto al modelo base.
- El recuento de parámetros no está verificado; no debe inferirse el tamaño del modelo a partir del tamaño del repo (11,0 GB empaquetado).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repo: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
