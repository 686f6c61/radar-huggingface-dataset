# Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix

## Resumen

Qwen3.5-27B-Tenstorrent-Tensix es una cuantización de los pesos de Qwen/Qwen3.5-27B empaquetada específicamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El modelo lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y utiliza un esquema de cuantización de bloque en coma flotante (`bfloat4_b`) aplicado a las capas DeltaNet, de atención y MLP, manteniendo el resto de parámetros en `bf16`/`float32`. El repositorio ocupa 20,6 GB en formato empaquetado.

El modelo resuelve un problema muy concreto: ejecutar un LLM multimodal de 27.000 millones de parámetros sobre aceleradores Tensix con memoria limitada, mediante pesos preempaquetados en tiles Tensix y un runtime dedicado (`tensix-runner`). Es relevante para desarrolladores que trabajan con hardware de Tenstorrent y necesitan un modelo grande de calidad razonable sin reentrenar ni recalibrar la cuantización. La cuantización reporta una divergencia KL media de 0,0254 frente a BF16.

La ficha se centra en las características publicadas en la model card; los datos de arquitectura, entrenamiento y benchmarks del modelo base no están incluidos en la información disponible y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base Qwen3.5-27B; se mencionan capas DeltaNet, atencion y MLP) |
| Parametros totales | 27B (segun el nombre del modelo base Qwen3.5-27B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point `bfloat4_b` en capas DeltaNet, atencion y MLP; `bf16`/`float32` en el resto |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (`bfp4-packed/`); desembalable a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento (GPTQ con esquema de bloque en coma flotante) del modelo base Qwen/Qwen3.5-27B. La model card indica que las capas DeltaNet, de atención y MLP se almacenan en `bfloat4_b`, mientras que el resto de tensores permanecen en `bf16` o `float32`. Los pesos se empaquetan en tiles Tensix para su ejecución directa sobre NPU Wormhole y Blackhole mediante `tt-metal`/`ttnn` (TT-NN 0.83.0) y el runtime `tensix-runner`.

No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base utilizó RLHF o DPO. Tampoco se describen innovaciones de arquitectura más allá de la mención a capas DeltaNet, que sugiere un diseño híbrido con atención lineal o state-space, pero la model card no lo detalla.

## Capacidades

- Generación de texto y razonamiento (heredadas del modelo base Qwen3.5-27B).
- Procesamiento multimodal de imagen y texto (`pipeline_tag: image-text-to-text`); la model card indica que las ejecuciones con imagen (`--image`) funcionan en Blackhole con `tensix-runner` a partir del commit `75a66da`.
- Soporte multilingüe limitado a inglés y coreano según los metadatos.
- Ejecución en NPU Tensix de Tenstorrent (Wormhole y Blackhole) con pesos preempaquetados en tiles.
- Decodificación en modo greedy verificada: en 1 y 2 chips, la salida greedy-32 coincide con `transformers` (32/32) y el PCC por capa es ≥ 0,999988.
- No se indica soporte de tool calling, function calling, agentes o modo de razonamiento explícito en la información disponible.

## Casos de uso

- Inferencia local sobre TT-QuietBox 2 (Blackhole): el modelo está empaquetado para ejecutarse en 1, 2 o 4 chips Blackhole p300c con `tensix-runner`; con 4 chips alcanza 51,32 tok/s en decodificación (tg128) y 2.158 tok/s en prefill (pp512), lo que permite servir un LLM de 27B en hardware Tensix sin GPU.
- Despliegue de bajo consumo energético: la medición reportada es de 3,784 J/tok en 1 chip (82,9 W), útil en entornos donde el consumo por token es un criterio de diseño.
- Asistentes multimodales de imagen y texto en inglés: el pipeline image-text-to-text permite describir imágenes o responder preguntas sobre ellas en aplicaciones internas con hardware Tensix.
- Prototipado de aplicaciones en coreano e inglés: los idiomas declarados cubren casos de atención al cliente o generación de contenido en esos dos idiomas.
- Investigación sobre cuantización block floating point: el repositorio y las herramientas (`tensix-bfp-gptq`, `tensix-kernels`) sirven para estudiar el impacto de `bfloat4_b` en un modelo de 27B, con una KL media de 0,0254 frente a BF16.
- Conversión y validación de pesos: el comando de desempaquetado a BF16 permite comparar la salida cuantizada con la del modelo base en `transformers` para auditar calidad antes de producción.
- Integración en pipelines de evaluación de hardware: el runtime `tensix-runner` con kernels versionados facilita reproducir benchmarks (pp512, tg128, d4096) en configuraciones de 1, 2 y 4 chips.

## Benchmarks y rendimiento

Rendimiento de inferencia reportado en Tenstorrent Blackhole (TT-QuietBox 2, p300c con límite de 180 W por placa, batch 1, decodificación trazada sin MTP):

| Configuracion | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sustained tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.010,02 | 21,28 | 20,72 | 21,90 | 82,9 | 3,784 |
| `bfp4-packed/` | 2 | 1.472,38 | 30,60 | 30,05 | 33,08 | 142,2 | 4,299 |
| `bfp4-packed/` | 4 | 2.158,00 | 51,32 | 50,77 | 51,38 | 234,4 | 4,563 |

Fidelidad de la cuantización: KL media de 0,0254 frente a BF16. En 1 y 2 chips, la salida greedy-32 coincide con `transformers` (32/32) y el PCC por capa es ≥ 0,999988. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, concretamente Wormhole y Blackhole; el rendimiento medido corresponde a Blackhole p300c en TT-QuietBox 2.
- Tamaño de pesos empaquetados: 20,616 GB en `bfp4-packed/`, lo que condiciona la memoria disponible en la NPU.
- Configuraciones probadas: 1, 2 y 4 chips Blackhole (TP1, TP2 y TP4); el throughput escala de 21,28 a 51,32 tok/s en tg128.
- No cabe en GPU consumer: el formato de pesos es específico de Tensix (`bfp4-packed/`); para GPU sería necesario desempaquetar a BF16 con `tensix-bfp-gptq`, lo que requiere una GPU con memoria suficiente para un modelo de 27B en BF16 (no se indica el requisito exacto).
- Opciones de despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; el consumo medido va de 82,9 W (1 chip) a 234,4 W (4 chips).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix | 27B (cuantizado `bfloat4_b`) | No disponible | 51,32 tok/s tg128 en 4 chips Blackhole; KL 0,0254 vs BF16 | Apache 2.0 | Hugging Face, formato Tensix |
| Qwen/Qwen3.5-27B (modelo base) | 27B | No disponible | No disponible en esta informacion | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3.5-27B para GPU | 27B | No disponible | No disponible | Apache 2.0 (heredada) | No disponible en esta informacion |

No se dispone de datos de benchmarks de calidad ni de otros modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Los pesos están empaquetados en tiles Tensix y solo son ejecutables con `tensix-runner` sobre NPU Tenstorrent; no son directamente utilizables en GPU o CPU sin desempaquetar a BF16.
- La cuantización `bfloat4_b` introduce una divergencia media de KL de 0,0254 frente a BF16; puede degradar tareas sensibles a precisión numérica.
- Idiomas soportados limitados a inglés y coreano según los metadatos; el rendimiento en otros idiomas no está documentado.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K) que permitan evaluar la degradación frente al modelo base.
- Riesgo de alucinación inherente a modelos de 27B; no hay documentación específica sobre mitigaciones.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Licencia Apache 2.0 heredada del modelo base; las modificaciones se documentan en `NOTICE`, pero conviene revisar las obligaciones de atribución antes de uso comercial.
- El soporte de imagen requiere versiones concretas de `tensix-runner` (commit `75a66da` o posterior) y depende de los kernels publicados.
- No se indica longitud de contexto ni si el modelo base tiene modo de razonamiento; no asumir capacidades no documentadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Kernels `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantización/desempaquetado `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio de Hugging Face
