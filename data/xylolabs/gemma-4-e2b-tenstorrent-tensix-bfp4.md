# Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4

## Resumen

`Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4` es una exportación cuantizada en formato block floating point de `google/gemma-4-E2B`, empaquetada en tiles para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y requiere el runtime `tensix-runner` (commit `e4361257` o posterior) junto con las herramientas de `tensix-bfp-gptq` para desempaquetar los pesos.

El repositorio contiene dos variantes: `bfp4-packed/` (8,585 GB), que usa `bfloat4_b` en las capas MLP, `bfloat8_b` en atención y `bf16` en el resto; y `bfp8-packed/` (9,364 GB), que aplica `bfloat8_b` a atención y MLP manteniendo `bf16` en el resto. La variante BFP4 reduce el peso en disco aproximadamente un 8 % frente a BFP8 a costa de una divergencia de 0,03708 de KL media frente a BF16, mientras que BFP8 se queda en 0,00151 de KL media.

Su relevancia es específica: permite ejecutar un modelo Gemma 4 de la familia E2B directamente sobre silicio Tenstorrent con `tt-metal`/`ttnn`, sin pasar por GPU, con métricas publicadas de throughput, consumo y energía por token en un chip Blackhole p300c. Es, por tanto, una pieza de infraestructura para despliegue en hardware de inferencia alternativo más que un modelo nuevo con capacidades propias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de `google/gemma-4-E2B`; el repositorio solo documenta el empaquetado Tensix y la cuantización) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks evalúan hasta 4.096 tokens de prompt) |
| Tipos de cuantización | `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8) en block floating point, con capas residuales en `bf16` |
| Idiomas soportados | no disponible en la model card; la evaluación KL cubre inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo base ni su proceso de entrenamiento; esa información corresponde a `google/gemma-4-E2B` y no se reproduce aquí. Lo que sí documenta Xylolabs es la transformación aplicada: cuantización block floating point con GPTQ (`tensix-bfp-gptq`) y empaquetado en tiles compatibles con `ttnn` y `tt-metal`, de modo que los pesos se cargan directamente en la memoria de la NPU Tensix sin reformateo en tiempo de ejecución.

La asignación de precisión es selectiva por bloque: en `bfp4-packed/` las capas MLP van en `bfloat4_b`, la atención en `bfloat8_b` y el resto en `bf16`; en `bfp8-packed/` tanto atención como MLP van en `bfloat8_b`. La métrica de fidelidad publicada es la divergencia KL media frente a BF16 sobre 8.176 posiciones de texto plano en inglés y coreano (WikiText-2 test y Wikipedia en coreano): 0,03708 para BFP4 y 0,00151 para BFP8. El autor indica que las filas de benchmark coinciden con `transformers` en 32 de 32 tokens greedy, lo que sugiere que la cuantización no altera la decodificación greedy en las pruebas realizadas. Existe un comando de desempaquetado a `bf16` (`python -m tensix_bfp.packed unpack`).

## Capacidades

- Generación de texto y decodificación autoregresiva, con soporte de prefill y decode trazados en `ttnn`.
- El pipeline declarado en Hugging Face es `any-to-any`, pero la torre de visión **no se ejecuta en dispositivo todavía**, según la propia model card; las pruebas publicadas usan únicamente prompts de texto.
- Capacidad multilingüe no documentada de forma explícita; la evaluación de fidelidad de cuantización incluye inglés y coreano.
- No se documentan tool calling, function calling, modo de razonamiento con etiquetas think ni soporte de agentes en la información disponible.
- Ejecución en NPU Tensix (Wormhole y Blackhole) mediante `tensix-runner`, con kernels opcionales (`--kernels`) que mejoran el throughput de decode.

## Casos de uso

- **Inferencia de texto en NPU Tenstorrent**: desplegar Gemma 4 E2B sobre un chip Blackhole p300c o un TT-QuietBox 2 usando `tensix-runner run <carpeta> "<prompt>"`, evitando GPU y aprovechando el consumo medido de 48,6-60,8 W según configuración.
- **Servicio de chat o completado de baja latencia en edge**: con 85-88 tok/s de generación en modo trazado con kernels y 3.572-5.122 tok/s de prefill (pp512), el modelo es adecuado para asistentes conversacionales con prompts de hasta 512 tokens en entornos con restricción energética (0,556-0,566 J/token).
- **Procesamiento por lotes de documentos en inglés y coreano**: la fidelidad de cuantización está validada específicamente sobre WikiText-2 y Wikipedia en coreano, por lo que tareas de resumen, clasificación o extracción sobre esos idiomas son el escenario con menor riesgo de degradación.
- **Investigación en cuantización block floating point**: el par BFP4/BFP8 con métricas KL publicadas sirve para estudiar el compromiso entre tamaño (8,585 GB frente a 9,364 GB), calidad y velocidad en silicio Tensix.
- **Prototipado de pipelines any-to-any con salida a producción en GPU**: el modelo se puede desempaquetar a `bf16` con `tensix_bfp.packed unpack` y validar en `transformers` antes de portar la lógica a la NPU.
- **Evaluación comparativa de hardware de inferencia**: los datos de energía por token (0,556 J/token en BFP8 con kernels frente a 1,27 J/token en stock) permiten comparar coste energético de Tenstorrent frente a GPU en cargas de decode de 128 tokens.
- **Integración en pipelines de CI con verificación de paridad**: la comprobación de coincidencia 32/32 con `transformers` en tokens greedy puede automatizarse como test de regresión tras actualizar `tt-metal` o `tensix-runner`.

## Benchmarks y rendimiento

Medidos en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, batch 1, decode plano, trazado, `ttnn 0.83.0`). Todas las filas coinciden con `transformers` en 32/32 tokens greedy. Solo prompts de texto.

| Carpeta | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1c traced (`--kernels`, `fc5416c`) | 3.572 | 86,74 | 88,40 | 60,8 | 0,566 |
| `bfp8-packed/` | 1c traced (`--kernels`, `fc5416c`) | 5.122 | 85,16 | 82,19 | 55,6 | 0,556 |
| `bfp4-packed/` | 1c traced (stock, `5fd3503`) | 8.024 | 45,1 | 43,9 | 48,6 | 1,08 |
| `bfp8-packed/` | 1c traced (stock, `5fd3503`) | 7.747 | 42,4 | 41,4 | 54,0 | 1,27 |

Fidelidad de cuantización frente a BF16 (KL media sobre 8.176 posiciones de inglés y coreano):

| Carpeta | Formatos | Tamaño (GB) | KL media a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | MLP `bfloat4_b`; atención `bfloat8_b`; resto `bf16` | 8,585 | 0,03708 |
| `bfp8-packed/` | Atención y MLP `bfloat8_b`; resto `bf16` | 9,364 | 0,00151 |

No se han publicado resultados de benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- **Hardware objetivo**: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole; los benchmarks se tomaron en un único chip Blackhole p300c dentro de un TT-QuietBox 2.
- **VRAM**: no aplica; el modelo se ejecuta en la memoria de la NPU Tensix, no en GPU. No se especifica el requisito exacto de memoria de dispositivo, aunque el tamaño de las carpetas empaquetadas es de 8,585 GB (BFP4) y 9,364 GB (BFP8).
- **GPU recomendadas**: no disponible; no es un modelo pensado para GPU. Para inspección o desempaquetado a `bf16` se necesita memoria de sistema suficiente para el repositorio completo (10,6 GB de tamaño de repo).
- **Consumer GPU**: no disponible; no hay ruta documentada de ejecución en GPU para estos pesos empaquetados.
- **Software necesario**: `tensix-runner` (commit `e4361257` o posterior), `tt-metal`/`ttnn` 0.83.0 para los números publicados, y `tensix-bfp-gptq` para desempaquetar.
- **Despliegue**: `hf download Xylolabs/gemma-4-E2B-Tenstorrent-Tensix --include "bfp4-packed/*"` seguido de `tensix-runner run <carpeta> "<prompt>"`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- **Rendimiento y latencia**: prefill de 3.572-8.024 tok/s y decode de 42,4-88,40 tok/s según variante y modo (con o sin kernels), con consumo de 48,6-60,8 W y 0,556-1,27 J por token.

## Comparativa con modelos similares

| Modelo | Formato / destino | Tamaño | Licencia | Notas |
|---|---|---:|---|---|
| `Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4` (este) | Tiles Tensix BFP4/BFP8 | 8,585 / 9,364 GB | Apache 2.0 | Solo NPU Tenstorrent; visión no operativa en dispositivo |
| `google/gemma-4-E2B` | Pesos originales para `transformers` | no disponible | no disponible en esta ficha | Modelo base; referencia de calidad y de paridad greedy |
| Otras cuantizaciones de Gemma 4 E2B (GGUF, AWQ, GPTQ para GPU) | no disponible | no disponible | no disponible | No se han encontrado en la información proporcionada |

No hay datos suficientes para comparar rendimiento frente a alternativas en la misma categoría; la comparativa relevante es frente al modelo base sin cuantizar, con las métricas KL ya indicadas.

## Limitaciones y advertencias

- **Dependencia de hardware y software muy específicos**: requiere NPU Tenstorrent y una versión concreta de `tensix-runner` (`e4361257`+); no hay ruta documentada para GPU ni CPU.
- **Visión no funcional en dispositivo**: aunque el pipeline declarado es `any-to-any`, la torre de visión no se ejecuta en la NPU, por lo que las capacidades multimodal no están disponibles en este despliegue.
- **Pérdida de calidad en BFP4**: la KL media de 0,03708 frente a BF16 es unas 24 veces mayor que la de BFP8 (0,00151); para tareas sensibles a la fidelidad conviene usar `bfp8-packed/`.
- **Idiomas no declarados**: la model card no lista idiomas soportados; la validación de cuantización se limita a inglés y coreano, así que el comportamiento en castellano no está verificado.
- **Riesgo de alucinación**: no evaluado en la información disponible; es una propiedad heredada del modelo base.
- **Licencia**: Apache 2.0 para este repositorio, con cambios listados en `NOTICE`; deben revisarse también los términos del modelo base `google/gemma-4-E2B` antes de uso comercial.
- **Métricas de benchmark limitadas**: solo hay throughput, potencia y energía en un único chip Blackhole p300c con batch 1; no hay datos de escalado multi-chip, batch mayor ni cargas de trabajo reales.
- **Proyecto comunitario**: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Herramientas de cuantización y desempaquetado `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks (referenciadas en la model card): `BENCHMARKS.md` en el repositorio del modelo
- Licencia y cambios: `LICENSE` y `NOTICE` en el repositorio del modelo
