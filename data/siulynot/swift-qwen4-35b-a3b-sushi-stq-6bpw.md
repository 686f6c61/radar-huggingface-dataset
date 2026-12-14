# siulynot/Swift-Qwen4-35B-A3B-Sushi-STQ-6bpw

## Resumen

Swift-Qwen4-35B-A3B-Sushi-STQ-6bpw es una cuantización comunitaria no oficial de ukisai/Swift-Qwen4-35B-A3B, un ajuste fino orientado a razonamiento eficiente del modelo Qwen4-35B-A3B de Qwen. El pack está preparado específicamente para Sushi, el motor de inferencia para Apple Silicon, y combina cuantización STQ (Sushi Trellis Quant) a 6 bits por peso en los expertos enrutados con cuantización affine de 8 bits en el resto del modelo.

El modelo mantiene la arquitectura MoE del original (35B parámetros totales con 3B activos, según su denominación) y su pipeline image-text-to-text, por lo que conserva capacidades multimodales de visión. La relevancia de este pack radica en que permite ejecutar un modelo MoE de 35B en hardware Apple Silicon con un footprint reducido, a costa de requerir una compilación específica de Sushi y un Mac con suficiente memoria unificada.

Al tratarse de una cuantización de un modelo base de terceros, la ficha hereda las limitaciones e incertidumbres del modelo upstream, del que no se dispone de benchmarks ni especificaciones detalladas en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), con 256 expertos enrutados por capa, 40 capas más cabeza MTP, torre de visión y proyecciones GDN/PLE |
| Parametros totales | 35B (según denominación del modelo; no verificado) |
| Parametros activos | 3B (según denominación del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ SPEC1 a 6 bpw (expertos enrutados, K=6, ventana 15, tabla spec1-w15, LDLQ sobre base rotada); affine 8 bits grupo 64 con re-redondeo GPTQ (lineales del tronco y lm_head); BF16 (tabla n-gram PLE, torre de visión, cabeza MTP) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería sushi) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Qwen (familia Qwen4) con 40 capas más una cabeza MTP (multi-token prediction), 256 expertos enrutados por capa y módulos adicionales como GDN, expertos compartidos, proyecciones PLE y una tabla n-gram PLE de 160M filas × 128. Incluye torre de visión, lo que habilita el pipeline image-text-to-text. El modelo upstream es un ajuste fino de UkisAI orientado a razonamiento eficiente, con modo de razonamiento controlable mediante la etiqueta `/no_think` para respuestas directas.

La cuantización se realizó con Sushi `1.9.1-dev1` (commit `ec39752f`, 2026-12-04) el 2026-12-13 en un M4 Max de 128 GB, usando el calibrador integrado de Sushi de 65.536 tokens (mezcla de prosa y código, `calib_sha256 7f2a5b14…`) y el encoder `sushi convert exl3` (`sushi-encoder-1`). Los expertos enrutados pasan a STQ a 6 bpw con ventana 15 y LDLQ sobre base rotada; los lineales del tronco (atención, GDN, expertos compartidos, proyecciones PLE) y el embedding/lm_head pasan a affine 8 bits grupo 64 re-redondeado por GPTQ. La tabla n-gram PLE se mantiene en BF16 y se lee desde SSD en lugar de residir en RAM. La receta completa queda registrada en `config.json` bajo `expert_quant`.

## Capacidades

- Generación de texto y razonamiento en modo thinking, con control mediante `/no_think` para respuestas directas.
- Procesamiento multimodal image-text-to-text gracias a la torre de visión conservada en BF16.
- Generación de código y matemáticas (capacidades esperadas del modelo base Qwen4, no verificadas con benchmarks en la información disponible).
- Soporte de conversación multi-turno (pipeline conversational).
- Predicción multi-token mediante la cabeza MTP incluida.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y uso de agentes: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el pack está diseñado para Sushi y permite servir el modelo con API compatible con OpenAI (`sushi serve --model swift-qwen4-35b-a3b --serve --host 127.0.0.1 --port 8089`), útil para desarrolladores que quieren un MoE de 35B en un M4 Max de 128 GB sin depender de la nube.
- Asistente de razonamiento con respuestas directas: el modo `/no_think` permite alternar entre razonamiento extendido y respuestas rápidas, adecuado para asistentes de desarrollo que necesitan controlar el coste de tokens de razonamiento.
- Análisis de imágenes con descripción textual: al conservar la torre de visión en BF16, el modelo puede procesar entradas image-text para tareas de descripción, extracción de información o preguntas sobre imágenes.
- Prototipado de pipelines multimodales en local: la combinación de visión y texto en un único pack cuantizado facilita experimentar con pipelines image-text-to-text sin infraestructura GPU.
- Evaluación de cuantizaciones STQ frente a BF16: el pack documenta la receta exacta (`expert_quant` en `config.json`), lo que permite reproducir y comparar la degradación de calidad de la cuantización a 6 bpw en expertos.
- Despliegue de un MoE grande con memoria unificada limitada: al mantener la tabla n-gram PLE en SSD y cuantizar el resto, el pack reduce el uso de RAM frente al modelo original en BF16, adecuado para entornos con memoria unificada de 128 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: no disponible de forma exacta; el pack se construyó y midió en un M4 Max con 128 GB de memoria unificada.
- Disco: 65 GiB, de los cuales 38 GiB corresponden a la tabla n-gram (leída desde SSD).
- GPU: exclusivamente Apple Silicon (Metal); no está pensado para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en Mac con Apple Silicon y memoria unificada suficiente (referencia: M4 Max 128 GB).
- Despliegue: Sushi compilado desde `main` en el commit `ec39752f` (2026-12-04) o posterior; no hay release con soporte `qwen4_moe` en el momento de la publicación. API compatible con OpenAI mediante `sushi serve`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Sushi-STQ-6bpw | 35B totales / 3B activos (no verificado) | no disponible | STQ 6 bpw + affine 8 bits | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B totales / 3B activos (no verificado) | no disponible | BF16 | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos (no verificado) | no disponible | BF16 | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Cuantización comunitaria no oficial: no está revisada ni respaldada por UkisAI, el equipo de Qwen ni el autor de Sushi.
- Requiere Sushi compilado desde `main` en el commit `ec39752f` o posterior; hasta que exista un release con `qwen4_moe`, es necesario compilar desde fuente.
- Exclusivo para Apple Silicon; no es desplegable en GPU NVIDIA ni en entornos x86.
- La cuantización a 6 bpw en expertos y 8 bits en el tronco puede degradar la calidad frente al modelo en BF16; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- Riesgo de alucinación inherente a los modelos de lenguaje, no evaluado en la información disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: apache-2.0 según el pack, pero la licencia del modelo upstream debe verificarse en el repositorio original; el pack incluye el `LICENSE` y el `README` originales.
- El tamaño del repositorio (69,9 GB) y los 65 GiB de disco requeridos (38 GiB de tabla n-gram) implican un almacenamiento considerable.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/siulynot/Swift-Qwen4-35B-A3B-Sushi-STQ-6bpw
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de Sushi: https://github.com/beamivalice/sushi
