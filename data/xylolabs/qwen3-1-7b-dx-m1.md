# Xylolabs/Qwen3-1.7B-DX-M1

## Resumen

Xylolabs/Qwen3-1.7B-DX-M1 es una conversión del modelo Qwen/Qwen3-1.7B a grafos DXNN compilados para la NPU DEEPX DX-M1, publicada por Xylolabs el 14 de diciembre de 2026. No se trata de un modelo entrenado desde cero, sino de una cuantización y empaquetado del Qwen3 de 1.700 millones de parámetros para ejecución en hardware de borde (edge NPU) mediante la librería `dxrt` y el runtime `dx-open-runtime`.

El pack principal combina grafos de decodificación en W6 (6 bits) con grafos de prompt de 64 filas en W8 (8 bits), lo que permite ejecutar prefill y decodificación sobre la NPU DX-M1 sin GPU dedicada. La longitud de contexto práctica está limitada a 1.024 tokens, según la propia model card, y el repositorio ocupa 7,0 GB.

Es relevante porque demuestra un flujo reproducible de despliegue de un LLM de 1,7B en NPU de bajo consumo con métricas publicadas: 415,2 ms hasta el primer token y 42,07 ms por token con 128 tokens de prompt y 128 de salida, usando 2,55 GiB de memoria de NPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-1.7B) compilado como grafos DXNN para NPU DEEPX DX-M1 |
| Parámetros totales | 1,7 mil millones (modelo base Qwen3-1.7B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens (límite práctico indicado en la model card) |
| Tipos de cuantización | W6 (decodificación) y W8 (grafos de prompt de 64 filas); variantes `t5/` y `t5.5/` en carpetas separadas |
| Idiomas soportados | No disponible (heredados del modelo base Qwen3, sin listado explícito en la ficha) |
| Licencia | Apache-2.0 |
| Formato de pesos | Grafos DXNN propietarios (librería `dxrt`), empaquetados en `pack/` y `graphs/`; tokenizer en `pack/tokenizer.json` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3-1.7B, un transformer denso de 1,7B parámetros. Esta ficha no modifica ni reentrena los pesos: aplica cuantización de precisión mixta (W6 para decode, W8 para prompt) y los compila a grafos DXNN estáticos ejecutables en la NPU DX-M1. El pack principal incluye grafos de prompt de 64 filas junto a los grafos de decodificación en `graphs/`; las subcarpetas `t5/` y `t5.5/` contienen sus propios directorios `pack` y `graphs`.

No se documentan en la información disponible datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) ni innovaciones técnicas del modelo base más allá de las derivadas del empaquetado: grafos de prompt de 64 filas para amortizar el prefill, ejecución en runtime `dx-open-runtime` v0.7.4 y modo `--fast` con `--spin-us` para reducir latencia. La model card menciona etiquetas think en el prompt de ejemplo (formato `think` del modelo base), pero no se detalla el entrenamiento del razonamiento.

## Capacidades

- Generación de texto autoregressiva en inglés y otros idiomas heredados de Qwen3 (sin listado explícito en la ficha).
- Razonamiento y respuesta en formato con etiquetas think (el ejemplo de la model card incluye el bloque `think` vacío en el prompt).
- Ejecución de prefill y decode sobre NPU DEEPX DX-M1 mediante `dx_open_llm`.
- Soporte de prompts con plantilla ChatML (`<|im_start|>`, `<|im_end|>`).
- Capacidad de ejecución en CPU x86-64 con AVX2/FMA como parte del entorno de instalación (Ubuntu 26.04), aunque el cálculo principal va a la NPU.
- No se documentan en la ficha: tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking explícito más allá del formato de prompt.

## Casos de uso

- Inferencia local en dispositivos de borde con NPU DX-M1: el pack permite ejecutar un LLM de 1,7B sin GPU, con 2,55 GiB de memoria de NPU y 42,07 ms/token, adecuado para asistentes embebidos en equipos de bajo consumo.
- Generación de respuestas cortas en tiempo casi interactivo: con 415,2 ms hasta el primer token y contexto de 1.024 tokens, es viable para consultas puntuales (preguntas factuales, resúmenes de fragmentos breves) en aplicaciones de kiosco o terminal.
- Clasificación y extracción de información en texto corto: el modelo puede procesar prompts de hasta 1.024 tokens para etiquetar, resumir o extraer campos de documentos breves en un pipeline local.
- Prototipado de aplicaciones de IA en hardware DEEPX: el repositorio `dx-open-suite` y el runtime `dx-open-runtime` permiten integrar el modelo en flujos de desarrollo con `uvx` y `hf download`, útil para validar cargas de trabajo antes de pasar a producción.
- Evaluación comparativa de cuantización W6/W8: las variantes `t5/` y `t5.5/` y las métricas de KL/top-1 permiten medir el impacto de la cuantización en tareas de continuación y chat.
- Automatización de pruebas de regresión de modelos: los grafos DXNN y el runtime versionado (v0.7.4) facilitan ejecuciones reproducibles con prompts fijos y comparación de salidas (30/33 con grafos de prompt frente a 29/33 token a token en la evaluación greedy citada).
- Despliegue en entornos con restricciones de licencia permisiva: al ser Apache-2.0, puede integrarse en productos comerciales sin obligación de compartir modificaciones, siempre que se respete la licencia del modelo base.

## Benchmarks y rendimiento

Métricas de ejecución publicadas en la model card (128 tokens de prompt y 128 de salida, `dx-open-runtime` v0.7.4, 28 de diciembre de 2026):

| Filas de prompt | Primer token (ms) | Decode (ms/token) | Memoria de NPU |
|---|---:|---:|---:|
| 64 | 415,2 | 42,07 | 2,55 GiB |

Precisión de la versión anterior de la ficha:

| Ruta de precisión | WikiText-2 KL / top-1 | Chat KL / top-1 |
|---|---:|---:|
| Token a token | 0,0444 / 90,75 % | 0,0333 / 94,95 % |
| Grafos de prompt (continuación) | 0,0304 / 92,55 % | 0,0114 / 97,37 % |

Resultados greedy citados: 30/33 con grafos de prompt, 29/33 token a token (BF16 también 29/33); `t5.5/` obtuvo 26/33 y `t5/` 25/33. DEEPX v0.4.3 alpha reporta 373 ms hasta el primer token en un PC con Intel Core Ultra 7 265K. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria de NPU: 2,55 GiB según la medición con 64 filas de prompt y 128 tokens de salida.
- Hardware objetivo: NPU DEEPX DX-M1; el entorno de instalación documentado es Ubuntu 26.04 x86-64 con AVX2/FMA.
- No se indica compatibilidad con GPU NVIDIA (A100, H100, RTX 4090) ni con GPU de consumo; el formato DXNN es específico de la NPU DX-M1.
- Opciones de despliegue: `dx-open-runtime` v0.7.4 (instalación vía script `install.sh --prebuilt`), `dx_open_llm` con `--pack` y `--graphs`, y descarga de pesos con `hf download`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 415,2 ms hasta el primer token y 42,07 ms/token en el pack principal; 373 ms hasta el primer token en la referencia de DEEPX v0.4.3 alpha. El throughput sostenido no se publica de forma explícita.
- No cabe en GPU de consumo en su formato actual, ya que los grafos están compilados para DX-M1; para ejecutarlo en GPU habría que usar el modelo base Qwen3-1.7B en otro formato.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Xylolabs/Qwen3-1.7B-DX-M1 | 1,7B | 1.024 tokens | Grafos DXNN para NPU DX-M1 | Apache-2.0 | Hugging Face (165 descargas) |
| Qwen/Qwen3-1.7B (base) | 1,7B | Mayor que 1.024 tokens (no detallado aquí) | Safetensors / transformers | Apache-2.0 | Hugging Face |
| Variantes `t5/` y `t5.5/` del mismo repo | 1,7B | 1.024 tokens | Grafos DXNN | Apache-2.0 | Incluidas en el repo |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Contexto limitado a 1.024 tokens: no apto para conversaciones largas ni documentos extensos sin troceado.
- Cuantización W6/W8: la precisión medida (KL 0,0304 en WikiText-2 con grafos de prompt) implica degradación frente a BF16; la evaluación greedy da 30/33 frente a 29/33 en BF16, sin garantía de equivalencia en todas las tareas.
- Riesgo de alucinación inherente al modelo base Qwen3-1.7B; no se documentan mitigaciones específicas.
- Dependencia de hardware propietario: los grafos DXNN solo se ejecutan en NPU DEEPX DX-M1 con `dx-open-runtime`; no hay portabilidad a GPU ni CPU estándar.
- El repositorio ocupa 7,0 GB, mayor que el tamaño nominal de los pesos de 1,7B, debido a los grafos y variantes incluidas.
- Licencia Apache-2.0 heredada de Qwen/Qwen3-1.7B; se debe consultar el archivo NOTICE y la licencia del modelo base para obligaciones de atribución.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- No se documentan sesgos conocidos ni idiomas soportados explícitamente en la ficha.
- El pipeline no está definido en Hugging Face y la librería `dxrt` es específica del ecosistema Xylolabs/DEEPX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-DX-M1
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-1.7b-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime v0.7.4: https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.4/scripts/install.sh
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark DEEPX: https://community.deepx.ai/t/88
- Notas de benchmarks del autor: BENCHMARKS.md#earlier-series (referenciado en la model card)
