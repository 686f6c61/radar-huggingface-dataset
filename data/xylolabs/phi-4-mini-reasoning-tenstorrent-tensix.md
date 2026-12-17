# Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix

## Resumen

Phi-4-mini-reasoning-Tenstorrent-Tensix es una exportación cuantizada del modelo microsoft/Phi-4-mini-reasoning, adaptada específicamente para su ejecución en aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). La desarrolla Xylolabs como proyecto comunitario independiente, no afiliado a Tenstorrent Inc., y su propósito es ofrecer una versión del modelo de razonamiento de Microsoft optimizada para hardware NPU mediante formatos de punto flotante en bloque (block-floating-point, BFP) empaquetados en tiles.

El modelo base, Phi-4-mini-reasoning, es un transformer denso de Microsoft orientado a razonamiento de un solo turno con ventana de contexto larga. Esta variante conserva la licencia MIT del original y se distribuye en formato safetensors con pesos cuantizados: las capas MLP en `bfloat4_b`, la atención en `bfloat8_b` y el resto en `bf16`, todo ello empaquetado en tiles Tensix. El repositorio ocupa 4,7 GB y la carpeta `bfp4-packed/` 4,689 GB.

Es relevante porque permite desplegar un modelo de razonamiento en hardware Tenstorrent con una calidad de reconstrucción medida (KL medio de 1,1629 sobre 16.192 posiciones en inglés y coreano) y unos rendimientos publicados en Blackhole p300c: 5.876 tok/s en prefill (pp512) con 1 chip y hasta 135,20 tok/s en generación (tg128) con 4 chips. La model card no detalla el número de parámetros ni la longitud de contexto del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Phi-4-mini-reasoning); exportación empaquetada en tiles Tensix con block-floating-point |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MLP en `bfloat4_b`, atención en `bfloat8_b`, resto en `bf16` (BFP empaquetado en tiles) |
| Idiomas soportados | inglés (etiqueta `en`); la evaluación KL incluye también coreano |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetado en tiles Tensix (`bfp4-packed/`) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de Microsoft perteneciente a la familia Phi-4-mini-reasoning, diseñado para tareas de razonamiento. Esta exportación no reentrena el modelo: aplica cuantización block-floating-point con empaquetado en tiles específico para los NPU Tensix, de modo que los pesos puedan consumirse directamente mediante `tt-metal`, `ttnn` y `tt-forge`. La cuantización diferencia por tipo de capa: las capas MLP usan `bfloat4_b` (4 bits en bloque), la atención usa `bfloat8_b` (8 bits en bloque) y el resto de parámetros permanece en `bf16`.

La model card no proporciona información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. Tampoco se detallan innovaciones de decodificación especulativa ni mecanismos de atención lineal. La métrica de calidad de la cuantización es un KL medio de 1,1629 medido sobre 16.192 posiciones en inglés y coreano (WikiText-2 y Wikipedia en coreano), con tablas completas en el archivo `BENCHMARKS.md` del repositorio.

## Capacidades

- Generación de texto en inglés con modo de razonamiento (el modelo base está orientado a reasoning).
- Razonamiento de un solo turno, según la naturaleza del modelo base Phi-4-mini-reasoning.
- Ejecución en NPU Tenstorrent Tensix mediante `tensix-runner` (requiere la revisión `e4361257` o posterior).
- Soporte de decodificación trazada con `--kernels` y paridad greedy verificada (32/32 en 1 chip; eager igual a trazado en 32/32 con PCC mínimo por capa de 0,999986 en 2 y 4 chips).
- Despliegue multi-chip con tensor parallelism TP2 y TP4 en Blackhole.
- Posibilidad de desempaquetar a `bf16` para su uso con Transformers mediante `python -m tensix_bfp.packed unpack`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Inferencia de razonamiento en NPU Tenstorrent: ejecutar el modelo directamente sobre chips Blackhole o Wormhole con `tensix-runner`, aprovechando el empaquetado en tiles para evitar conversiones en tiempo de ejecución.
- Servicio de generación de texto de baja latencia en un TT-QuietBox 2: con 1 chip se obtienen 117,64 tok/s en tg128 y 5.876 tok/s en pp512, adecuado para cargas interactivas de un solo usuario o batch 1.
- Escalado horizontal con tensor parallelism: desplegar en 2 o 4 chips Blackhole para alcanzar 123,62 y 135,20 tok/s en tg128 respectivamente, útil cuando se prioriza el throughput de generación sobre la eficiencia energética.
- Evaluación de cuantización BFP en producción: usar el modelo como referencia para medir el impacto de `bfloat4_b`/`bfloat8_b` frente a `bf16` con la métrica KL publicada (1,1629) antes de cuantizar otros modelos.
- Investigación en hardware alternativo: comparar el rendimiento y la eficiencia energética (0,653 J/tok con 1 chip) frente a GPU convencionales en tareas de razonamiento.
- Integración en pipelines de Transformers: desempaquetar la carpeta `bfp4-packed/` a `bf16` y cargar el modelo con la librería estándar para prototipado o validación fuera del NPU.
- Benchmarking de kernels Tensix: emplear las filas publicadas (pp512, tg128, potencia y energía) como línea base para validar nuevas versiones de `ttnn` o `tensix-runner`.

## Benchmarks y rendimiento

Rendimiento medido en chips Tenstorrent Blackhole p300c (TT-QuietBox 2, TDP de 180 W, batch 1, decodificación simple, kernels trazados, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.876 | 117,64 | 77,2 | 0,653 |
| `bfp4-packed/` | 2 | 2.732 | 123,62 | 130,7 | 0,736 |
| `bfp4-packed/` | 4 | 5.149 | 135,20 | 209,9 | 1,242 |

Calidad de la cuantización: KL medio de 1,1629 sobre 16.192 posiciones en inglés y coreano (WikiText-2 y Wikipedia en coreano). Paridad greedy 32/32 en 1 chip; eager igual a trazado en 32/32 con PCC mínimo por capa de 0,999986 en 2 y 4 chips. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole p300c y, por la mención de marcas, Wormhole). No está pensado para GPU convencionales en su formato empaquetado.
- Tamaño en disco: 4,7 GB el repositorio completo; 4,689 GB la carpeta `bfp4-packed/`.
- Memoria: no se especifica la VRAM o memoria de dispositivo necesaria; depende del número de chips Tensix utilizados (1, 2 o 4 en los benchmarks publicados).
- Despliegue: `tensix-runner` (revisión `e4361257` o posterior) para ejecución nativa en Tensix; `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq` para desempaquetar a `bf16` y usar con Transformers.
- Throughput y latencia: pp512 de 5.876 tok/s (1 chip), 2.732 tok/s (2 chips) y 5.149 tok/s (4 chips); tg128 de 117,64, 123,62 y 135,20 tok/s respectivamente.
- Eficiencia energética: 0,653 J/tok con 1 chip, 0,736 J/tok con 2 chips y 1,242 J/tok con 4 chips, con potencias de 77,2 W, 130,7 W y 209,9 W.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix | no disponible | no disponible | KL 1,1629; 117,64–135,20 tok/s tg128 en Blackhole | MIT | Hugging Face, requiere Tensix |
| microsoft/Phi-4-mini-reasoning | no disponible | no disponible | no disponible | MIT | Hugging Face, formato estándar |
| Otras exportaciones cuantizadas de Phi-4-mini-reasoning | no disponible | no disponible | no disponible | MIT (heredada) | no disponible |

No se dispone de datos de benchmarks de tareas para establecer una comparación cuantitativa con alternativas; la única comparación directa posible es frente al modelo base sin cuantizar, cuyo rendimiento no se incluye en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce pérdida de calidad: KL medio de 1,1629 frente al modelo base, lo que puede degradar la precisión en tareas sensibles.
- El modelo está etiquetado únicamente para inglés; aunque la evaluación KL incluye coreano, no se garantiza un rendimiento multilingüe.
- Requiere hardware Tenstorrent Tensix y la herramienta `tensix-runner` (revisión `e4361257` o posterior); no es ejecutable directamente en GPU convencionales sin desempaquetar a `bf16`.
- El proyecto es comunitario e independiente, sin afiliación, respaldo ni patrocinio de Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones específicas de contexto del modelo base en la información disponible.
- La licencia MIT permite uso comercial, pero se recomienda revisar el archivo `NOTICE` para conocer los cambios respecto al modelo base.
- Los benchmarks publicados corresponden a batch 1 y decodificación simple; el rendimiento en cargas concurrentes o con batch mayor no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas de benchmarks: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
