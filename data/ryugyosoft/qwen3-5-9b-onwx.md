# ryugyosoft/Qwen3.5-9B-onwx

## Resumen

Qwen3.5-9B-onwx es una conversión del modelo Qwen3.5-9B de Alibaba, publicada por ryugyosoft, empaquetada para ejecutarse íntegramente en la NPU XDNA2 de los procesadores AMD Ryzen AI mediante la aplicación onwx. El repositorio contiene los pesos cuantizados a int4 en un formato propio orientado a NPU, junto con los programas precompilados (xclbin e instrucciones) que permiten ejecutar la inferencia sin compilación en el equipo del usuario. El modelo base es multimodal (image-text-to-text) y conserva las capacidades de visión, razonamiento y tool calling de Qwen3.5.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un modelo de 9B parámetros, con contexto de hasta 262.144 tokens y entrada de imagen, exclusivamente en la NPU de un PC de consumo con AMD Ryzen AI (Strix Point o Strix Halo), sin GPU dedicada. La arquitectura del modelo base combina capas de atención con DeltaNet (Gated DeltaNet), y la conversión aprovecha la capa MTP de Qwen3.5 para decodificación especulativa.

El paquete ocupa 11,9 GB en el repositorio (7,6 GB de descarga) y requiere unos 5,8 GB de memoria más aproximadamente 15 MB por cada 1.000 tokens de contexto. La licencia es Apache-2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated DeltaNet y atención, más ViT de 27 capas para visión (modelo base Qwen3.5-9B) |
| Parametros totales | 9B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (límite del modelo base) |
| Tipos de cuantizacion | int4 con escala y mínimo cada 128 elementos (GPTQ + rotación Hadamard); activaciones int8 en prefill y caché KV int8; embeddings y ViT en bf16 |
| Idiomas soportados | ja, en (según la model card del paquete) |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato propietario onwx: blobs `L*.wgt` (int4), `embed.bf16`, `vision.npz`, planes NPU en `plans/`; no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura híbrida que combina capas de atención con capas Gated DeltaNet (un mecanismo de estado recurrente lineal), lo que reduce el coste de contexto largo. La conversión a onwx mantiene esta estructura y distribuye el trabajo en la NPU: 16 motores de IA calculan las matrices de las capas lineales, 8 se encargan de DeltaNet y 4 de la atención. El ViT de 27 capas se ejecuta en CPU con numpy y proyecta cada bloque de 2×2 parches como un token con posición MRoPE.

El proceso de cuantización aplica una rotación Hadamard con signos aleatorios (W·D·H/32) antes de cuantizar, lo que dispersa los valores atípicos, seguida de GPTQ con datos de calibración. Según la model card, la divergencia KL entre la salida de la NPU y la distribución bf16 original baja de 0,058 (redondeo simple) a 0,013 (GPTQ). En prefill, los pesos int4 se expanden a bfp16 en la propia NPU justo antes de cada capa, sin mantenerlos en memoria. La caché KV se rota con Hadamard y se almacena en int8 (KL 0,0003). No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto y conversación multi-turno en japonés e inglés.
- Razonamiento con modo de pensamiento (thinking mode) activable.
- Comprensión de imágenes: entrada image-text-to-text con ViT de 27 capas, hasta 512×512 píxeles equivalentes (256 tokens), manteniendo relación de aspecto.
- Tool calling / function calling.
- Decodificación especulativa mediante la capa MTP del modelo base (solo con temperatura 0; se puede desactivar con `ONWX_MTP=0`).
- Contexto largo de hasta 262.144 tokens.
- API compatible con OpenAI en `http://127.0.0.1:8100/v1`, con soporte de `image_url` como data URL.
- No admite vídeo.

## Casos de uso

- Asistente local de escritorio en Windows: el modelo se ejecuta en la NPU del Ryzen AI y deja la CPU y la GPU libres para otras tareas, con una interfaz de chat y API local para integrarse en aplicaciones existentes.
- Procesamiento de documentos largos: con 262.144 tokens de contexto y prefill de aproximadamente 380-520 tok/s, se pueden resumir o consultar manuales, contratos o bases de código extensas en una sola pasada.
- Análisis de imágenes en local: descripción de capturas, extracción de texto de imágenes o interpretación de gráficos, con codificación de imagen en CPU de unos 7 segundos por imagen de hasta 512×512.
- Automatización de agentes con tool calling: el modelo puede invocar funciones y encadenar pasos en flujos de trabajo locales, usando la API compatible con OpenAI desde scripts o frameworks de agentes.
- Atención al cliente o asistentes conversacionales en japonés e inglés: conversaciones multi-turno con contexto largo y sin enviar datos a la nube, útil por privacidad.
- Prototipado y evaluación de modelos en hardware sin GPU: investigadores que dispongan de un portátil con Ryzen AI 300 o Ryzen AI Max pueden probar un 9B multimodal sin infraestructura de GPU.
- Generación de código asistida en local: el modelo soporta tool calling y contexto largo, adecuado para integrarse en editores o pipelines de revisión que requieran ejecución offline.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para el modelo base ni para la conversión. Sí incluye mediciones de rendimiento de inferencia en Ryzen AI Max+ 395 (Windows, modo performance de NPU, onwx 0.6.0):

| Métrica | Valor |
|---|---|
| Prefill (1.000 tokens) | ~2,5 s (~380-520 tok/s); ~2,1 s usando CPU |
| Prefill (4.000 tokens) | ~7,7 s; ~6,6 s usando CPU |
| Prefill (32.000 tokens) | ~82 s; ~74 s usando CPU |
| Generación | ~12 tok/s (contexto 32K: ~9 tok/s) |
| Generación con MTP (temperatura 0) | ~15 tok/s |
| Codificación de imagen | ~7 s (CPU, hasta 512×512; primera vez ~3 s de carga) |
| Descarga | 7,6 GB |
| Memoria en uso | ~5,8 GB + ~15 MB por 1.000 tokens de contexto (+~1,7 GB con imagen) |

Comparado con FastFlowLM 1.0.8 en el mismo equipo, la model card indica que onwx es más rápido en velocidad efectiva de respuesta de 512 tokens en todos los rangos de 128 a 32K, más rápido en prefill entre 2K y 8K (y hasta 16K usando CPU) y entre un 30 % y un 40 % más rápido en generación. No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- NPU XDNA2 de AMD Ryzen AI: Ryzen AI 300 (Strix Point, p. ej. Ryzen AI 9 HX 370) y Ryzen AI Max (Strix Halo).
- Sistema operativo: Windows 11 con driver NPU de AMD (verificado desde 32.0.203); Ubuntu es experimental (requiere driver amdxdna y XRT).
- Memoria RAM: 16 GB mínimo; ~5,8 GB de uso del modelo más ~15 MB por 1.000 tokens de contexto y ~1,7 GB adicionales si se usan imágenes.
- No requiere GPU dedicada; toda la inferencia del LLM va a la NPU y el ViT a la CPU.
- Modo de energía de la NPU en performance para el rendimiento indicado (en modo estándar, aproximadamente un 20 % más lento); se configura con `xrt-smi.exe configure --pmode performance`.
- Despliegue mediante la aplicación onwx (instalación con `install.ps1` en Windows o script `curl | bash` en Ubuntu), que expone una API compatible con OpenAI; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: ver tabla de benchmarks (prefill ~380-520 tok/s, generación ~12 tok/s, ~15 tok/s con MTP).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-onwx | 9B | 262.144 | NPU AMD XDNA2 (Ryzen AI) | Apache-2.0 | Hugging Face, app onwx |
| Qwen3.5-9B (base) | 9B | 262.144 | GPU (formato original) | Apache-2.0 | Hugging Face |
| FastFlowLM con Qwen3.5 | 9B | no disponible | NPU AMD XDNA2 | según modelo | GitHub / app FLM |

La comparación de rendimiento con FastFlowLM se limita a velocidad de inferencia en el mismo hardware; no hay datos de calidad comparada. Para alternativas fuera del ecosistema NPU de AMD, la información disponible no permite establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Solo funciona en NPU AMD XDNA2 con los drivers y la aplicación onwx; no es portable a GPU NVIDIA, Apple Silicon ni CPU genérica en este formato.
- Idiomas declarados: japonés e inglés; el rendimiento en castellano no está documentado y puede ser inferior.
- El modo de pensamiento y el tool calling están soportados, pero no se detallan métricas de fiabilidad.
- No admite entrada de vídeo.
- La decodificación MTP solo se activa con temperatura 0; con muestreo (temperatura 0,7 por defecto en el chat) se genera token a token.
- La cuantización int4 introduce pérdida respecto a bf16 (KL 0,013 en la salida), aceptable según el autor pero no idéntica al modelo original.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de sesgo ni de seguridad en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base Qwen3.5-9B y las condiciones de la aplicación onwx.
- Ubuntu está en estado experimental; en producción se recomienda Windows 11 con el driver verificado.
- El uso concurrente de la NPU por funciones de Copilot+ puede degradar el rendimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ryugyosoft/Qwen3.5-9B-onwx
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Aplicación onwx: https://huggingface.co/ryugyosoft/onwx
- FastFlowLM (comparativa): https://github.com/FastFlowLM/FastFlowLM
