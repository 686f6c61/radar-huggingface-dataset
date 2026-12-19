# Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix

## Resumen

Nanbeige4.3-33B-Tenstorrent-Tensix es una cuantización del modelo base Nanbeige/Nanbeige4.3-33B, un transformer de 33.000 millones de parámetros orientado a generación de texto en inglés y chino, publicada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El paquete empaqueta los pesos en el formato propietario de tiles Tensix (`bfp4-packed/`), con las capas de atención y MLP en `bfloat4_b` (block floating point de 4 bits) y el resto en `bf16`, reduciendo el repositorio a 22,1 GB.

El interés de esta ficha radica en que es un ejemplo poco común de cuantización de 4 bits con formato block-floating-point aplicada a un LLM de 33B y validada sobre NPUs no-GPU, con métricas de degradación (KL media de 0,0702 frente a BF16 sobre 16.220 posiciones) y de rendimiento energético publicadas. No es un modelo nuevo: es un artefacto de despliegue derivado del checkpoint Apache 2.0 de Nanbeige, con licencia heredada y sin datos de entrenamiento propios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia llama según tags del repo; detalles internos del base no disponibles) |
| Parámetros totales | 33B (según nombre del modelo base) |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | `bfloat4_b` (block floating point 4 bits) en atención y MLP; `bf16` en el resto |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 (heredada del modelo base; modificaciones en `NOTICE`) |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (`bfp4-packed/`); desempaquetables a BF16 |

## Arquitectura y entrenamiento

El artefacto no entrena ningún modelo: es una cuantización post-entrenamiento del checkpoint Nanbeige4.3-33B. La técnica aplicada es GPTQ con block floating point de 4 bits (`bfloat4_b`) sobre las matrices de atención y MLP, manteniendo `bf16` en el resto de tensores, y el resultado se reorganiza en tiles Tensix empaquetados para su carga directa por el runtime `tt-metal`/`ttnn`/`tt-forge`. El repositorio incluye una herramienta (`tensix-bfp-gptq`) para desempaquetar a BF16 si se necesita inferencia en GPU convencional.

La validación publicada mide la divergencia respecto al modelo en BF16: una KL media de 0,0702 sobre 16.220 posiciones de WikiText-2 test y Wikipedia en coreano. Además, la coincidencia greedy-32 frente a `transformers` es de 30+2/32 en 1 chip, 31+1/32 en 2 chips y 30+2/32 en 4 chips, con PCC por capa ≥ 0,999987. No se dispone de información sobre el entrenamiento original del modelo base (tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y respuesta a instrucciones heredados del modelo base (sin evaluación propia publicada).
- Inferencia sobre NPUs Tenstorrent Wormhole y Blackhole mediante `tensix-runner` y kernels `tensix-kernels` sobre TT-NN 0.83.0.
- Decodificación trazada (traced decode) con MTP desactivado en las mediciones publicadas.
- Soporte de tensor paralelo (TP2 y TP4) para escalar a 2 y 4 chips.
- Desempaquetado a BF16 para uso fuera de Tenstorrent.
- No consta soporte de tool calling, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar `bfp4-packed/` directamente con `tensix-runner` en un Blackhole p300c o en TT-QuietBox 2 para servir generación de texto sin GPU, con un consumo medido de 91,1 W a 1 chip.
- Evaluación de cuantización de 4 bits en producción: usar la KL media (0,0702) y la coincidencia greedy-32 como criterios de aceptación antes de sustituir un checkpoint BF16 por el empaquetado.
- Servicio bilingüe inglés-chino de baja latencia en el borde: con 22,62 tok/s de decode en 1 chip y 46,05 tok/s en 4 chips, es adecuado para asistentes internos o resúmenes por lotes en entornos con restricciones energéticas.
- Investigación en formatos block-floating-point: el par `bfp4-packed`/`bfp4-bf16` y el código de `tensix-bfp-gptq` permiten reproducir y comparar la degradación de BFP4 frente a otras cuantizaciones de 4 bits.
- Escalado multi-chip para prefill largo: 627-711 tok/s de pp512 según número de chips permiten procesar prompts extensos en clústeres pequeños de NPUs.
- Integración en pipelines de CI para validación numérica: el script de desempaquetado y la comparación con `transformers` sirven para pruebas de regresión de kernels y de runtime TT-NN.
- Prototipado de inferencia energéticamente eficiente: con 3,976 J/token a 1 chip, es un banco de pruebas para medir coste energético por token frente a GPUs.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole (TT-QuietBox 2, p300c con límite de 180 W por placa, batch 1, decode trazado sin MTP, `tensix-runner` `ce67aea`/`f80b900` y `tensix-kernels` `02d7470` sobre TT-NN 0.83.0):

| Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 711,76 | 22,62 | 21,18 | 22,92 | 91,1 | 3,976 |
| 2 | 702,24 | 37,48 | 34,59 | 38,51 | 167,5 | 4,350 |
| 4 | 627,00 | 46,05 | 42,48 | 48,29 | 285,8 | 5,918 |

Calidad de la cuantización:

| Métrica | Valor |
|---|---|
| KL media a BF16 (16.220 posiciones, WikiText-2 test + Wikipedia coreano) | 0,0702 |
| Coincidencia greedy-32 (1 chip / 2 chips / 4 chips) | 30+2/32, 31+1/32, 30+2/32 |
| PCC mínimo por capa | ≥ 0,999987 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole y Blackhole); no está pensado para GPU convencional en su formato empaquetado.
- Tamaño en disco: 22,092 GB para `bfp4-packed/`; el desempaquetado a BF16 ocupa aproximadamente el doble (no se indica cifra exacta).
- Configuraciones validadas: 1 chip Blackhole p300c (límite 180 W), 2 chips (TP2) y 4 chips (TP4) en TT-QuietBox 2.
- VRAM en GPU: no aplica al paquete empaquetado; para uso en GPU sería necesario desempaquetar a BF16 y cuantizar de nuevo, sin datos publicados de requisitos.
- Despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; `hf download` para obtener los pesos; `tensix-bfp-gptq` para desempaquetar.
- Latencia y throughput: ver tabla de benchmarks (22,62-48,29 tok/s de decode según chips; 627-711 tok/s de prefill).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-33B-Tenstorrent-Tensix (este) | 33B | no disponible | BFP4 empaquetado Tensix + BF16 | Apache 2.0 | Hugging Face, 117 descargas |
| Nanbeige/Nanbeige4.3-33B (base) | 33B | no disponible | BF16 safetensors | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de 4 bits del mismo base | 33B | no disponible | no disponible | Apache 2.0 | no disponible |

La comparativa se limita al modelo base porque no se han encontrado en la información proporcionada alternativas de cuantización BFP4 para Tensix ni modelos de 33B directamente comparables con resultados publicados.

## Limitaciones y advertencias

- Es un artefacto de cuantización: la degradación de 4 bits (KL 0,0702) puede afectar a tareas sensibles a precisión numérica o a generaciones largas.
- Solo soporta inglés y chino; no hay evaluación multilingüe adicional.
- El formato `bfp4-packed/` es específico de Tenstorrent: requiere `tensix-runner` y kernels compatibles; para GPU u otros backends hay que desempaquetar a BF16.
- Las mediciones de rendimiento son de batch 1 y decode trazado sin MTP; el throughput en batch mayor o con MTP no está documentado.
- No se han publicado benchmarks de tareas (razonamiento, código, matemáticas) del modelo base ni de la versión cuantizada, por lo que no hay evidencia de calidad más allá de la fidelidad numérica frente a BF16.
- Riesgo de alucinación y sesgos del modelo base no evaluados en esta ficha; no hay información disponible.
- Licencia Apache 2.0 heredada: uso comercial permitido, pero debe mantenerse el aviso de modificaciones (`NOTICE`) y las marcas de Tenstorrent no implican respaldo del proyecto.
- El proyecto es independiente y no está afiliado ni patrocinado por Tenstorrent Inc.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks detallados: `BENCHMARKS.md` en el repositorio de Hugging Face del modelo
