# Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4

## Resumen

Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4 es una exportación cuantizada del modelo de razonamiento Phi-4-mini-reasoning de Microsoft, preparada por Xylolabs para su ejecución en aceleradores NPU Tensix de Tenstorrent (arquitecturas Blackhole y Wormhole). El modelo empaqueta los pesos en formato block-floating-point con tiles específicos de Tensix: `bfloat4_b` para las capas MLP, `bfloat8_b` para la atención y `bf16` para el resto de componentes.

El objetivo del proyecto es habilitar la inferencia de un modelo de razonamiento en hardware no-GPU de Tenstorrent mediante el runtime `tensix-runner` (v0.2.0 o posterior) y la librería `ttnn`, con un tamaño de repositorio de 4,7 GB. Por sus características (modelo base orientado a razonamiento, cuantización agresiva a 4 bits en block-floating-point y requisitos específicos de hardware), está dirigido a desarrolladores e investigadores que experimentan con despliegue de LLM en NPUs de Tenstorrent más que a entornos de producción convencionales sobre GPU.

La relevancia actual reside en la combinación de un modelo de la familia Phi-4-mini con una ruta de ejecución alternativa a CUDA, útil para evaluar eficiencia energética (0,653 J/token en una sola Blackhole p300c) y portabilidad de formatos cuantizados propietarios frente a GGUF o AWQ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Phi-4-mini-reasoning de Microsoft); pesos empaquetados en tiles Tensix |
| Parametros totales | no disponible (el recuento del repositorio no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | Block-floating-point BFP4: MLP en `bfloat4_b`, atención en `bfloat8_b`, resto en `bf16` |
| Idiomas soportados | en (inglés; la evaluación KL incluye también coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`); se pueden desempaquetar a `bf16` para Transformers |

## Arquitectura y entrenamiento

El modelo es una exportación cuantizada del modelo base `microsoft/Phi-4-mini-reasoning`. No se ha vuelto a entrenar: Xylolabs aplica un pipeline de cuantización block-floating-point con empaquetado en tiles Tensix, produciendo el directorio `bfp4-packed/` de 4,689 GB. Las capas MLP se almacenan en `bfloat4_b`, la atención en `bfloat8_b` y el resto de parámetros en `bf16`. La cuantización introduce una divergencia media medida en KL de 1,1629 sobre 16.192 posiciones de inglés y coreano (WikiText-2 y Wikipedia en coreano).

El runtime de ejecución es `tensix-runner` (v0.2.0 o posterior) sobre `ttnn` 0.83.0, con kernels trazados. Los benchmarks publicados verifican paridad greedy 32/32 en un chip y consistencia entre modo eager y trazado 32/32 en 2 y 4 chips, con un PCC mínimo por capa de 0,999986. Para usar el modelo con Transformers es necesario desempaquetar a `bf16` mediante `python -m tensix_bfp.packed unpack` del repositorio `tensix-bfp-gptq`.

## Capacidades

- Generación de texto con modo de razonamiento (el modelo base Phi-4-mini-reasoning está orientado a cadenas de razonamiento; la model card menciona etiquetas think en el modelo base).
- Razonamiento matemático y resolución de problemas de varios pasos, heredado del modelo base.
- Generación de código y tareas de programación, según las capacidades del modelo base.
- Ejecución en NPUs Tensix (Blackhole p300c y Wormhole) mediante `tensix-runner`.
- Soporte multilingüe limitado: la model card declara únicamente inglés, aunque la evaluación KL incluye coreano.
- Compatibilidad con Transformers tras desempaquetar a `bf16`.
- No se documentan en la información disponible soporte de tool calling, agentes, visión ni audio.

## Casos de uso

- Evaluación de eficiencia energética en NPU: medir consumo y energía por token (0,653 J/token en 1 Blackhole p300c) para comparar con GPU en cargas de razonamiento.
- Investigación en cuantización block-floating-point: usar el modelo como referencia para estudiar el impacto de BFP4 en la calidad (KL de 1,1629) frente a otras técnicas como GPTQ o AWQ.
- Despliegue en clústeres Tenstorrent: ejecutar el modelo en TT-QuietBox 2 (hasta 4 chips) para obtener 135,20 tok/s en generación con 4 chips.
- Prototipado de razonamiento matemático en entornos sin GPU: aprovechar el modelo base Phi-4-mini-reasoning para resolver problemas de varios pasos en hardware Tensix.
- Integración en pipelines de agentes de código: el prompt de "Quickstart with agents" de la model card permite que un agente de programación ejecute el modelo end-to-end en `tensix-runner`.
- Benchmarking de kernels: emplear la paridad greedy 32/32 y la consistencia eager/trazado como test de regresión para nuevos kernels de `ttnn`.
- Experimentación con formatos de pesos alternativos: desempaquetar a `bf16` para comparar contra la versión original de Microsoft en Transformers.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, kernels trazados, `ttnn` 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.876 | 117,64 | 77,2 | 0,653 |
| `bfp4-packed/` | 2 | 2.732 | 123,62 | 130,7 | 0,736 |
| `bfp4-packed/` | 4 | 5.149 | 135,20 | 209,9 | 1,242 |

Métricas de calidad:

| Metrica | Valor |
|---|---|
| Mean KL (16.192 posiciones, WikiText-2 + Wikipedia coreano) | 1,1629 |
| Paridad greedy | 32/32 (1 chip) |
| Consistencia eager == traced | 32/32 (2 y 4 chips) |
| PCC mínimo por capa | 0,999986 (2 y 4 chips) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole p300c y Wormhole). No está diseñado para GPU NVIDIA, AMD ni CPU convencionales.
- VRAM: no disponible; el modelo ocupa 4,689 GB en disco en formato empaquetado `bfp4-packed/`.
- Configuración medida: TT-QuietBox 2 con 1, 2 o 4 chips Blackhole p300c, TDP de 180 W.
- Runtime requerido: `tensix-runner` v0.2.0 o posterior; `ttnn` 0.83.0 para los benchmarks publicados.
- Despliegue alternativo en GPU/CPU: únicamente tras desempaquetar a `bf16` con `tensix_bfp.packed unpack` y cargar en Transformers; en ese caso el requisito de VRAM depende del modelo base (no disponible en esta ficha).
- Throughput: 117,64 tok/s (1 chip), 123,62 tok/s (2 chips), 135,20 tok/s (4 chips) en tg128; prefill de 5.876 tok/s (1 chip) y 5.149 tok/s (4 chips).
- Eficiencia energética: 0,653 J/token en configuración de 1 chip, la mejor de las tres medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4 (este) | no disponible | no disponible | BFP4 empaquetado Tensix | Tenstorrent NPU | MIT |
| microsoft/Phi-4-mini-reasoning | no disponible en esta ficha | no disponible | safetensors / Transformers | GPU/CPU genéricos | MIT |
| Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix | no disponible | no disponible | Tensix (versión BF16/BFP8, referenciada en la model card) | Tenstorrent NPU | MIT |

La información disponible no permite comparar con alternativas cuantizadas (GGUF, AWQ, GPTQ) de la misma familia, ya que no se aportan datos de esos modelos.

## Limitaciones y advertencias

- El idioma declarado es exclusivamente inglés; aunque la evaluación KL incluye coreano, no hay garantía de calidad multilingüe.
- La cuantización a BFP4 introduce una divergencia media de KL de 1,1629, considerablemente superior a lo habitual en cuantizaciones de 8 bits; hay que validar tareas críticas antes de usar en producción.
- Requiere hardware Tenstorrent Tensix y el runtime `tensix-runner` v0.2.0+; no es portable a CUDA sin desempaquetar a `bf16`.
- El proyecto es una iniciativa comunitaria independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc. "Tenstorrent", "Tensix", "Blackhole" y "Wormhole" son marcas de Tenstorrent Inc.
- Los benchmarks publicados son de batch 1 con decodificación simple y kernels trazados; el rendimiento puede degradarse con batch mayor o sin trazado.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño del repositorio.
- Al ser un modelo de razonamiento, puede emitir cadenas de pensamiento largas que consumen contexto y aumentan la latencia; el contexto máximo no está documentado en la información disponible.
- Licencia MIT, sin restricciones comerciales conocidas, pero se debe citar a Microsoft y consultar `NOTICE` para los cambios de Xylolabs.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-mini-reasoning-tenstorrent-tensix/
- Tabla completa de benchmarks (`BENCHMARKS.md`): disponible en el propio repositorio de Hugging Face del modelo
