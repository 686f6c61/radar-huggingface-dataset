# Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix

## Resumen

Qwen3.6-35B-A3B-Tenstorrent-Tensix es una exportación cuantizada del modelo multimodal Qwen/Qwen3.6-35B-A3B, publicada por Xylolabs y optimizada específicamente para ejecutarse en aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole) mediante el runtime `tensix-runner`. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que lo sitúa en la categoría de modelos grandes con coste de inferencia reducido.

La contribución principal de esta ficha es el formato de pesos: un empaquetado en tiles de tipo `bfloat4_b` (block floating-point de 4 bits) aplicado a las capas de atención, DeltaNet y expertos enrutados y compartidos, mientras el resto de tensores permanece en `bf16`. El resultado ocupa 23,586 GB en disco y mantiene una divergencia KL media de 0,05013 frente al modelo original sobre 8.188 posiciones de texto en inglés y coreano (WikiText-2 y Wikipedia en coreano).

Es relevante ahora porque demuestra que un modelo MoE multimodal de 35B puede ejecutarse en hardware no-GPU (NPU de Tenstorrent) con decodificación de hasta 97,86 tokens/s en configuraciones de 2 y 4 chips, con un consumo de 54,8 W en un solo chip. La licencia Apache 2.0, heredada del modelo base, permite uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con capas DeltaNet; modelo base Qwen/Qwen3.6-35B-A3B |
| Parámetros totales | 35B (35.000 millones) |
| Parámetros activos | 3B (3.000 millones, según la nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible (no se especifica en la información proporcionada) |
| Tipos de cuantización | `bfloat4_b` (block floating-point 4 bits) en atención, DeltaNet, expertos enrutados y compartidos; `bf16` en el resto; empaquetado en tiles Tensix |
| Idiomas soportados | no disponible (los benchmarks KL cubren inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`); se pueden desempaquetar a `bf16` para Transformers |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.6-35B-A3B emplea una arquitectura Mixture-of-Experts con 35B parámetros totales y 3B activos por token, combinando mecanismos de atención con capas DeltaNet (atención lineal de estado recurrente). Esta combinación busca reducir el coste de atención en contextos largos sin sacrificar capacidad de modelado. El pipeline declarado es `image-text-to-text`, por lo que el modelo base soporta entrada multimodal de imagen y texto.

Sobre el entrenamiento del modelo base no se proporciona información en la documentación disponible: no se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Respecto a la cuantización, Xylolabs aplica un esquema de block floating-point de 4 bits (`bfloat4_b`) mediante su herramienta `tensix-bfp-gptq`, empaquetando los tensores en tiles nativos de Tensix para su ejecución directa en `tt-metal`/`ttnn`. La divergencia KL de 0,05013 sobre 8.188 posiciones indica una degradación controlada respecto al modelo en precisión completa.

## Capacidades

- Generación de texto en modo decodificación autoregresiva, con benchmarks medidos de prefill (pp512) y generación (tg128) en Blackhole p300c.
- Entrada multimodal de imagen y texto (`image-text-to-text`), con ejecución de `--image` soportada en Blackhole a partir de `tensix-runner` `75a66da`.
- Razonamiento y generación de código heredados del modelo base Qwen3.6-35B-A3B (no se detallan capacidades específicas en la información proporcionada).
- Soporte de cuantización block floating-point de 4 bits con desempaquetado a `bf16` para uso en Transformers.
- Ejecución en configuraciones multi-chip con paralelismo de tensor (TP2 y TP4) en Tenstorrent Blackhole p300c.
- Capacidades multilingües: los benchmarks KL cubren inglés y coreano; no se confirma el conjunto completo de idiomas.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Inferencia en hardware Tenstorrent sin GPU: el modelo está empaquetado en tiles Tensix y se ejecuta con `tensix-runner run ... --chips 4`, lo que permite desplegar un MoE de 35B en TT-QuietBox 2 (Blackhole p300c) con 167,2 W en configuración de 4 chips y 97,86 tok/s en generación.
- Servicio de chat multimodal en entornos de bajo consumo: con 54,8 W y 80,31 tok/s en un solo chip Blackhole p300c, es adecuado para aplicaciones de atención al cliente o asistentes con entrada de imagen y texto donde la eficiencia energética (0,606 J/tok) es crítica.
- Prototipado de modelos MoE en arquitecturas no-GPU: investigadores que evalúan el rendimiento de MoE con DeltaNet en NPUs pueden usar esta exportación como referencia reproducible con métricas KL y benchmarks publicados.
- Evaluación de cuantización block floating-point: el formato `bfloat4_b` con KL de 0,05013 sirve como caso de estudio para medir el impacto de cuantización de 4 bits en modelos MoE multimodales.
- Despliegue en clústeres Tenstorrent con paralelismo de tensor: la configuración TP4 alcanza 2.947 tok/s en prefill (pp512), útil para cargas de trabajo con prompts largos en entornos con múltiples chips.
- Conversión y reutilización en Transformers: el desempaquetado a `bf16` con `python -m tensix_bfp.packed unpack` permite usar los pesos en pipelines estándar de Hugging Face para validación o fine-tuning posterior.
- Investigación en eficiencia energética de inferencia: las métricas de J/tok por configuración de chips (0,606 J/tok en 1 chip frente a 1,712 J/tok en 4 chips) permiten analizar el compromiso entre throughput y consumo.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, kernels trazados, batch 1, decodificación simple, `ttnn 0.83.0`):

| Configuración | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.958 | 80,31 | 81,43 | 54,8 | 0,606 |
| `bfp4-packed/` | 2 (TP2) | 2.521 | 97,85 | 95,80 | 103,1 | 0,952 |
| `bfp4-packed/` | 4 (TP4) | 2.947 | 97,86 | 96,02 | 167,2 | 1,712 |

Calidad de cuantización:

| Carpeta | Precisión | Tamaño (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | `bfloat4_b` en atención, DeltaNet y expertos; `bf16` en el resto | 23,586 | 0,05013 |

La KL media se calcula sobre 8.188 posiciones de texto plano en inglés y coreano (WikiText-2 y Wikipedia en coreano). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole p300c y, presumiblemente, Wormhole; solo se documentan mediciones en Blackhole).
- Tamaño en disco: 23,586 GB para la carpeta `bfp4-packed/`.
- Configuraciones validadas: 1 chip, 2 chips (TP2) y 4 chips (TP4) en Blackhole p300c; las tres coinciden con ejecución eager 32/32.
- Consumo: 54,8 W (1 chip), 103,1 W (2 chips), 167,2 W (4 chips).
- No se documenta ejecución en GPU consumer (RTX 4090, etc.) ni en A100/H100; el formato está empaquetado para Tensix y requiere desempaquetado a `bf16` para Transformers.
- Runtime: `tensix-runner` (commit `e4361257` o posterior); soporte de imagen requiere `75a66da` o posterior.
- Despliegue: `tensix-runner run <ruta>/bfp4-packed --chips N "prompt"`; descarga con `hf download ... --include "bfp4-packed/*"`.
- Latencia y throughput: 80,31 tok/s (1 chip), 97,85 tok/s (2 chips), 97,86 tok/s (4 chips) en tg128 d0; prefill de 1.958 a 2.947 tok/s según número de chips.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Rendimiento documentado |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Tenstorrent-Tensix (esta ficha) | 35B totales / 3B activos | no disponible | Apache 2.0 | Tenstorrent Tensix (Blackhole p300c) | 80,31–97,86 tok/s tg128; KL 0,05013 |
| Qwen/Qwen3.6-35B-A3B (modelo base) | 35B totales / 3B activos | no disponible | Apache 2.0 | GPU (bf16) | no disponible en la información proporcionada |
| Alternativas MoE de ~35B con ~3B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada; la única comparación cuantitativa es la divergencia KL de 0,05013 frente al modelo base Qwen/Qwen3.6-35B-A3B.

## Limitaciones y advertencias

- La cuantización `bfloat4_b` introduce una divergencia KL media de 0,05013 frente al modelo base; puede degradar tareas sensibles a precisión numérica (matemáticas, código) más que la media de texto plano.
- El formato está empaquetado en tiles Tensix y no es directamente cargable en Transformers sin desempaquetar a `bf16`, lo que aumenta el requisito de almacenamiento.
- Solo se documentan mediciones en Tenstorrent Blackhole p300c; el rendimiento en Wormhole u otros aceleradores no está verificado en la información disponible.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Tenstorrent Inc.; el soporte y la estabilidad del runtime dependen de Xylolabs.
- No se especifican sesgos conocidos, riesgo de alucinación ni limitaciones de idioma del modelo base en la documentación disponible.
- La longitud de contexto no está documentada en esta ficha; debe consultarse la model card del modelo base Qwen/Qwen3.6-35B-A3B.
- El uso comercial está permitido por la licencia Apache 2.0, pero las modificaciones deben reflejarse en el archivo `NOTICE` incluido en el repositorio.
- Los benchmarks de generación se midieron con batch 1 y decodificación simple; el throughput en producción con batching dinámico no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas de benchmarks completas: BENCHMARKS.md en el repositorio de Hugging Face
