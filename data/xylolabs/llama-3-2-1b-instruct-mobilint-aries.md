# Xylolabs/Llama-3.2-1B-Instruct-Mobilint-ARIES

## Resumen

Llama-3.2-1B-Instruct-Mobilint-ARIES es un paquete de pesos cuantizados del modelo meta-llama/Llama-3.2-1B-Instruct empaquetados en formato `.mxqpack` para su ejecución sobre el NPU Mobilint ARIES (MLA100). Lo publica Xylolabs (Jiyong Youn, hletrd) como proyecto comunitario independiente, sin afiliación ni patrocinio de Mobilint, Inc. El objetivo es permitir la inferencia en hardware NPU de borde mediante el runtime `mblt-open-runtime` y el compilador `mblt-open-compiler`, en lugar de GPU convencionales.

El repositorio agrupa cinco variantes de cuantización (W8A16 y W8A8, con configuraciones Global8, head de 6 bits, Hadamard y 4-core) que ocupan entre 1,72 GB y 1,79 GB en disco y entre 1.131 MiB y 1.213 MiB de DRAM del NPU. Todos los paquetes derivan del checkpoint `9213176726` del modelo base de Meta, de aproximadamente 1.240 millones de parámetros y 128.000 tokens de contexto.

Su relevancia es acotada pero específica: permite desplegar un modelo instructivo multilingüe (inglés, coreano y multilingüe) sobre aceleradores ARIES con consumo energético medido de entre 22,99 W y 24,53 W y tasas de generación de entre 35,09 y 46,03 tokens por segundo, con métricas de degradación explícitas (KL, top-1, MMLU) publicadas para cada variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), empaquetado para NPU ARIES en formato propietario `mxqpack` |
| Parametros totales | Aproximadamente 1.240 millones (modelo base Llama-3.2-1B-Instruct); no se indica el recuento exacto en la información disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del base Llama-3.2-1B-Instruct; no se especifica si el runtime la soporta completa) |
| Tipos de cuantizacion | W8A16 (pesos INT8, activaciones FP16) y W8A8; variantes Global8, head de 6 bits, Hadamard y 4-core |
| Idiomas soportados | Inglés, coreano y multilingüe |
| Licencia | Llama 3.2 Community License Agreement (con Acceptable Use Policy) |
| Formato de pesos | `.mxqpack` (formato propietario de Mobilint/Xylolabs), cinco ficheros en el repositorio |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento del checkpoint oficial `meta-llama/Llama-3.2-1B-Instruct` (revisión `9213176726`). La arquitectura subyacente es la de Llama 3.2 1B: transformer decoder-only denso con Grouped Query Attention y RoPE. No se ha reentrenado ni ajustado el modelo; no hay datos de pretraining, RLHF o DPO propios en la información disponible.

La innovación técnica está en el proceso de empaquetado y cuantización: los `.mxqpack` se generaron con builds de desarrollo de `mblt-open-compiler` anteriores a `v0.1.2` (Global8 W8A16), `v0.1.1` (Global8 W8A8) y `v0.1.0` (resto). Se publican cinco configuraciones: `w8a16o16_w6head_global8` (W8A16 con head de salida de 6 bits), `w8a16o16_global8_m64_h4` (W8A16 Global8 con bloque 64 y 4 cabezas), `w8a16o16_hadamard_s8` (W8A16 con transformación Hadamard y escala 8), `w8a8_global8` y `w8a8_4core`. Las métricas de calidad se calculan frente a BF16 con 2.048 tokens de WikiText-2, firmaware MLA100 `1.2.8` y decodificación greedy `tg128`.

## Capacidades

- Generación de texto instructiva con decodificación greedy (también soporta `--chat` en el runtime).
- Razonamiento básico y respuesta a preguntas (QA) en inglés y coreano; en los benchmarks internos se reportan 6/8 y 7/8 aciertos de QA para las variantes Hadamard y 4-core.
- Generación de código y matemáticas: capacidades heredadas del modelo base, aunque no se publican resultados específicos de HumanEval o GSM8K para los paquetes cuantizados.
- Multilingüismo heredado del modelo base de Meta (inglés, coreano y otros idiomas declarados como "multilingual"), con advertencia de que la cuantización puede degradar idiomas distintos del inglés.
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think); el modelo base Llama 3.2 1B tampoco los incorpora de serie.
- Inferencia en NPU con perfiles medidos (prefill ms por 128 tokens, throughput `tg128` en tokens por segundo, potencia en vatios y energía por token).

## Casos de uso

- Asistentes conversacionales en dispositivos de borde: el modelo corre en NPU ARIES con 1.131 MiB de DRAM y 24 W, adecuado para dispositivos con poca memoria y presupuesto térmico limitado, gestionando conversaciones multi-turno con `--chat`.
- Generación de texto en inglés y coreano en aplicaciones locales: la inclusión explícita del coreano en la metadata permite soportar productos bilingües en mercados de Asia oriental sin salida a la nube.
- Clasificación y respuesta a preguntas (QA) de dominio acotado: los paquetes reportan 6/8 y 7/8 aciertos en QA con transparencia sobre la degradación, útil para tareas de baja cardinalidad y con verificación humana.
- Prototipado de pipelines de inferencia sobre NPU: los `.mxqpack` y los scripts `aries-rt pack-llm` permiten validar latencia (por ejemplo, `pp128 94 ms`, 46,03 tok/s) y consumo energético antes de llevar una aplicación a producción.
- Evaluación de cuantización en hardware real: la disponibilidad de cinco variantes con KL, top-1 y MMLU permite medir la relación calidad/tamaño/energía con datos publicados (`BENCHMARKS.md`, CSV, MANIFEST).
- Despliegue embebido en entornos con restricciones de conectividad: el modelo es autosuficiente en un único NPU y no requiere GPU, lo que facilita instalaciones aisladas.
- Prototipado con agentes de código: el quickstart mediante prompt para agentes (`Run ... in aries-rt`) permite automatizar el arranque del modelo dentro de flujos de CI o entornos de desarrollo.

## Benchmarks y rendimiento

Se reportan métricas de calidad y rendimiento en la model card, medidas sobre WikiText-2 (2.048 tokens), firmware MLA100 `1.2.8` y decodificación greedy `tg128`:

| Paquete | Precisión | Tamaño | DRAM NPU | KL | Top-1 | MMLU | Prefill / `tg128` | Potencia | Energía |
|---|---|---:|---:|---:|---:|---:|---|---:|---:|
| `w8a16o16_w6head_global8` | W8A16, head 6 bits, Global8 | 1,72 GB | 1.131 MiB | 0,0011 (0,0014 live) | 97,66 % | 48,8 % | `pp128` 94 ms / 46,03 tok/s | 24,53 W | 0,533 J/tok |
| `w8a16o16_global8_m64_h4` | W8A16, Global8 | 1,79 GB | 1.194 MiB | 0,0005 (0,0008 live) | 98,34 % | 48,6 % | `pp128` 94 ms / 43,58 tok/s | 24,42 W | 0,560 J/tok |
| `w8a16o16_hadamard_s8` | W8A16 | 1,79 GB | 1.213 MiB | 0,0014 (0,0019 live) | 97,85 % | 6/8 QA | `pp74` 1.637 ms / 35,09 tok/s | 22,99 W | 0,655 J/tok |
| `w8a8_global8` | W8A8, Global8 | 1,79 GB | 1.192 MiB | 0,0105 (0,0134 live) | 92,29 % | — | `pp128` 74 ms / 42,72 tok/s | 24,27 W | 0,568 J/tok |
| `w8a8_4core` | W8A8, 4-core | 1,78 GB | 1.196 MiB | 0,0132 | 92,58 % | 7/8 QA | `pp74` 1.570 ms / 36,88 tok/s | — | — |

No se publican resultados de HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/DRAM de NPU: 1.131 a 1.213 MiB según la variante (frente a 1,72–1,79 GB de tamaño en disco).
- Acelerador requerido: NPU Mobilint ARIES (MLA100), accesible como `/dev/aries0`. No es un modelo desplegable en GPU CUDA sin reconversión al peso original.
- Software: `aries-open-driver` y `aries-rt` del repositorio `mblt-open-runtime` (v0.1.5 o superior; el fichero 4-core requiere v0.5.0 o xyloNPU v0.2.3).
- GPU recomendadas: no aplica; el formato `.mxqpack` no es ejecutable en A100, H100, RTX 4090 u otras GPU convencionales según la información disponible.
- Cabida en GPU de consumo: no; el modelo está orientado exclusivamente a NPU.
- Despliegue: `aries-rt pack-llm` con el runtime oficial; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput medidos: `pp128` de 94 ms y 73–46,03 tok/s en `tg128` para las variantes W8A16; `pp128` 74 ms y 42,72 tok/s para W8A8 Global8; 35,09–36,88 tok/s para las variantes Hadamard y 4-core con `pp74`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Formato |
|---|---|---|---|---|---|
| Llama-3.2-1B-Instruct-Mobilint-ARIES (este) | ~1,24 B | 128.000 tokens | Llama 3.2 Community | NPU ARIES (MLA100) | `.mxqpack` |
| meta-llama/Llama-3.2-1B-Instruct | ~1,24 B | 128.000 tokens | Llama 3.2 Community | GPU/CPU genéricas | safetensors |
| Variantes GGUF de Llama-3.2-1B-Instruct | ~1,24 B | 128.000 tokens | Llama 3.2 Community | CPU, GPU consumer | GGUF |

No se dispone de modelos directamente comparables en formato NPU ARIES publicados en la información proporcionada; la comparativa se limita al modelo base y a sus formatos alternativos, de los que este paquete se diferencia por el soporte de hardware y el runtime.

## Limitaciones y advertencias

- Dependencia exclusiva de hardware y software: requiere NPU ARIES (MLA100) y las versiones concretas de `mblt-open-runtime`; no se garantiza soporte fuera de ese entorno.
- Degradación por cuantización: en W8A8 el KL sube hasta 0,0132 y el top-1 baja al 92,29 %, una pérdida notable frente a W8A16 (KL 0,0005–0,0014, top-1 97,66–98,34 %).
- Riesgo de alucinación y sesgos heredados del modelo base Llama 3.2 1B, sin ajustes de seguridad adicionales documentados.
- Idiomas: capacidades multilingües declaradas, pero el coreano y el inglés son los idiomas con evidencia explícita; otros idiomas pueden degradarse más con la cuantización.
- Licencia: Llama 3.2 Community License con Acceptable Use Policy; existen restricciones para uso comercial (por ejemplo, umbrales de usuarios activos mensuales) que deben revisarse antes de producción.
- Proyecto comunitario independiente: no está afiliado, patrocinado ni respaldado por Mobilint, Inc.; las marcas Mobilint y ARIES son de Mobilint, Inc.
- Los builds de `mblt-open-compiler` empleados son versiones de desarrollo anteriores a v0.1.2, lo que puede afectar a la reproducibilidad futura de los paquetes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia pública de despliegue en producción.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento, por lo que no deben asumirse en aplicaciones que dependan de ellas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-1B-Instruct-Mobilint-ARIES
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct/tree/9213176726f574b556790deb65791e0c5aa438b6
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.2-1b-instruct-mobilint-aries/
- Runtime `mblt-open-runtime`: https://github.com/XylolabsInc/mblt-open-runtime
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Llama 3.2 Community: `LICENSE.txt` en el repositorio
- Política de uso aceptable: `USE_POLICY.md` en el repositorio
