# Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix

## Resumen

Phi-4-reasoning-Tenstorrent-Tensix es una versión cuantizada de microsoft/Phi-4-reasoning, preparada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix. El modelo base es un transformer denso de la familia Phi-4 orientado a razonamiento, y esta versión redistribuye sus pesos en formatos de coma flotante por bloques (BFP4 y BFP8) compatibles con el stack tt-metal/ttnn, reduciendo el peso empaquetado a unos 11 GB frente a los aproximadamente 39,3 GB del repositorio completo.

La propuesta es puramente de despliegue: no se reentrena el modelo, sino que se aplica una cuantización post-entrenamiento (GPTQ sobre formatos block-floating-point) manteniendo la mayor parte de las capas en bf16, las proyecciones MLP en bfloat4_b y las de atención en bfloat8_b. La fidelidad se mide con divergencia KL respecto a BF16 sobre 14.528 posiciones de texto en inglés y coreano, con un valor medio de 0,015808.

Es relevante para quienes despliegan inferencia en hardware Tenstorrent (Grayskull, Wormhole) y necesitan un modelo de razonamiento con bloque de pensamiento previo a la respuesta, licencia MIT y artefactos ya empaquetados en tiles Tensix. La model card no proporciona el número de parámetros del modelo base ni la longitud de contexto, por lo que esos datos figuran como no disponibles en esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base microsoft/Phi-4-reasoning); pesos cuantizados para Tensix |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BFP4 (MLP bfloat4_b, atención bfloat8_b, resto bf16); BFP4 empaquetado en tiles Tensix |
| Idiomas soportados | en (inglés); la evaluación KL incluye también coreano |
| Licencia | MIT |
| Formato de pesos | safetensors (carpetas `bfp4/` y `bfp4-packed/`); packed en bytes de tile Tensix |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer denso de Phi-4-reasoning, con un modo de razonamiento que genera un bloque de pensamiento antes de la respuesta final. Esta distribución no introduce cambios arquitectónicos ni reentrenamiento: Xylolabs aplica cuantización post-entrenamiento con su herramienta tensix-bfp-gptq v0.1.0, asignando formatos block-floating-point por tipo de capa (bfloat4_b en MLP, bfloat8_b en atención, bf16 en el resto).

La evaluación de fidelidad se realiza mediante divergencia KL frente a la versión BF16 sobre 14.528 posiciones de WikiText-2 y Wikipedia en coreano, con un KL medio de 0,015808. La carpeta `bfp4-packed/` contiene exactamente los mismos valores que `bfp4/`, pero almacenados como tiles Tensix; se verificó tensor a tensor que son idénticos salvo por el signo del cero (-0.0 se carga como +0.0), por lo que las métricas de precisión de `bfp4/` son aplicables. El tamaño empaquetado es de 11,034 GB (`bfp4/`) y 11,042 GB (`bfp4-packed/`).

## Capacidades

- Generación de texto con razonamiento explícito: el modelo escribe un bloque de pensamiento antes de la respuesta.
- Razonamiento multi-paso y resolución de problemas, heredado de Phi-4-reasoning.
- Generación de código y matemáticas (capacidades del modelo base, no detalladas en la model card).
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Inferencia sobre CPU/GPU con transformers en bf16, y sobre NPU Tensix con ttnn.
- Empaquetado y verificación de matrices en formato Tensix mediante scripts incluidos (`pack_tensix.py`, `verify_grid.py`).
- No se documenta soporte de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Despliegue de razonamiento en hardware Tenstorrent: cargar `bfp4-packed/` con tensix-runner para ejecutar Phi-4-reasoning sobre NPU Tensix reduciendo el peso a ~11 GB.
- Evaluación de cuantización BFP4: usar los scripts de empaquetado y verificación para medir el impacto de bfloat4_b/bfloat8_b en tareas propias comparando contra BF16.
- Prototipado en GPU con transformers: cargar `bfp4/` en bfloat16 con `device_map="auto"` para validar prompts y plantillas antes de pasar a Tensix.
- Asistentes de razonamiento con traza de pensamiento: aprovechar el bloque de pensamiento para depurar cadenas de razonamiento en aplicaciones educativas o de análisis.
- Investigación en formatos block-floating-point: usar el par de carpetas (`bfp4/` y `bfp4-packed/`) como referencia reproducible de cuantización GPTQ sobre Tensix.
- Integración en pipelines de inferencia propios: emplear el índice safetensors y `quant4.json` para reconstruir el mapa de formatos por capa en despliegues personalizados.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| KL medio a BF16 (14.528 posiciones, inglés y coreano) | 0,015808 |
| Tamaño empaquetado `bfp4/` | 11,034 GB |
| Tamaño empaquetado `bfp4-packed/` | 11,042 GB |
| Tamaño del repositorio completo | 39,3 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card remite a BENCHMARKS.md para la comparación completa, que no forma parte de los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia en GPU: no disponible en la model card; el peso empaquetado es de ~11 GB, pero la carga en transformers se hace en bfloat16, por lo que el consumo real de memoria será mayor.
- GPU recomendadas: no especificadas; el ejemplo de uso emplea `device_map="auto"` con transformers.
- Hardware objetivo: NPUs Tenstorrent Tensix (stack tt-metal/ttnn), con tensix-runner 1cd8d64 o posterior para `bfp4-packed/`.
- Cabe en GPU de consumo: no confirmado; el tamaño empaquetado (~11 GB) sugiere que podría caber en GPUs de 16-24 GB, pero no hay datos oficiales.
- Opciones de despliegue: transformers (bf16), ttnn/tt-metal sobre Tensix, tensix-runner para pesos empaquetados. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix | no disponible | no disponible | safetensors BFP4/BFP8 para Tensix | MIT | Hugging Face |
| microsoft/Phi-4-reasoning (base) | no disponible | no disponible | safetensors bf16 | MIT | Hugging Face |
| Otras cuantizaciones de Phi-4-reasoning | no disponible | no disponible | GGUF/AWQ/etc. | según autor | no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce pérdida de fidelidad: KL medio de 0,015808 respecto a BF16, medido solo sobre inglés y coreano.
- La model card declara únicamente inglés como idioma soportado, aunque la evaluación KL incluya coreano.
- No se documentan sesgos, riesgos de alucinación ni evaluaciones de seguridad específicas para esta distribución.
- El modelo está pensado para Tensix; su uso en GPU requiere cargar `bfp4/` en bfloat16, lo que anula parte del ahorro de memoria.
- `bfp4-packed/` requiere tensix-runner 1cd8d64 o posterior; versiones anteriores pueden no cargarlo.
- Los scripts `pack_tensix.py` y `verify_grid.py` están bajo Apache-2.0, distinta de la licencia MIT de los pesos.
- Licencia MIT permite uso comercial, pero se recomienda revisar NOTICE y la licencia del modelo base.
- No hay datos publicados de latencia, throughput ni rendimiento en tareas estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Tensix runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks (referenciado, no incluido): BENCHMARKS.md en el repositorio del modelo
