# Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix

## Resumen

Qwen3.8-27B-Tenstorrent-Tensix es un paquete de pesos cuantizados y empaquetados por Xylolabs para ejecutar el modelo multimodal Qwen/Qwen3.8-27B sobre aceleradores Tenstorrent (arquitecturas Wormhole y Blackhole, núcleos Tensix). El modelo base es un transformer denso de 27.000 millones de parámetros con codificador de visión nativo, 64 capas, dimensión oculta de 5120 y un layout híbrido que alterna capas Gated DeltaNet con capas Gated Attention. Este repositorio no contiene el modelo original en formato Transformers, sino dos variantes en block-floating-point (BFP4 y BFP8) listas para el runtime `tensix-runner`.

La relevancia de esta ficha radica en que demuestra una vía de despliegue de un modelo de 27B en hardware no-GPU con cuantización de bloques propia (bfloat4_b/bfloat8_b), manteniendo fidelidad verificada frente a Transformers (KL media de 0,02894 en BFP4 y 0,00074 en BFP8). El paquete ocupa 19,4 GB en BFP4 y 32,8 GB en BFP8, lo que permite servir el modelo en configuraciones de 1 a 4 chips Blackhole con throughput medido de hasta 51,56 tokens/s en generación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) con codificador de visión |
| Parámetros totales | 27B |
| Parámetros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | Block-floating-point: `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8); resto en `bf16` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados para Tensix (`bfp4-packed/`, `bfp8-packed/`); desempaquetables a BF16 |

Datos adicionales del modelo base: dimensión oculta 5120, 64 capas, embedding de tokens de 248.320 (padded).

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un modelo de lenguaje causal con codificador de visión, entrenado en dos fases (pre-entrenamiento y post-entrenamiento). Su layout híbrido combina capas Gated DeltaNet (atención lineal/recurrente) con capas Gated Attention clásicas en una proporción 3:1, lo que reduce el coste de atención en secuencias largas manteniendo capacidad expresiva. El modelo soporta control flexible de razonamiento mediante etiquetas think, con modo activado por defecto, desactivación por petición, ajuste de profundidad con `reasoning_effort` y retención de contexto de razonamiento histórico con `preserve_thinking`.

La contribución específica de este repositorio es la cuantización BFP aplicada por Xylolabs: en BFP4 se cuantizan a `bfloat4_b` las capas de atención, DeltaNet y MLP, mientras que la LM head queda en `bfloat8_b` y el resto en `bf16`; en BFP8 se cuantizan a `bfloat8_b` atención, DeltaNet y MLP. La fidelidad se mide con KL media frente al modelo en BF16 (0,02894 en BFP4 y 0,00074 en BFP8) y con coincidencia greedy-32 de 32/32 y PCC por capa ≥ 0,999978 en configuraciones de 1 y 2 chips. No se dispone de datos sobre número de tokens de entrenamiento ni composición del dataset.

## Capacidades

- Generación de texto y razonamiento con control de profundidad mediante etiquetas think y `reasoning_effort`.
- Comprensión nativa de imagen y vídeo (pipeline `image-text-to-text`), incluyendo diagramas STEM, documentos y vídeos de hasta una hora.
- Programación y tareas profesionales: el modelo base declara mejoras en coding, trabajo profesional e investigación.
- Ejecución agéntica autónoma: planificación y manejo de retroalimentación del entorno para tareas de largo horizonte.
- Compatibilidad con harnesses y herramientas de desarrollo populares del ecosistema Qwen.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.

## Casos de uso

- Inferencia de visión-lenguaje en hardware Tenstorrent: despliegue del modelo con `tensix-runner run ... --image` en Blackhole (versión 0.2.0 o superior) para tareas de descripción de imágenes, extracción de información de documentos y análisis de diagramas STEM sin GPU.
- Servicio de chat con razonamiento controlable: usar `reasoning_effort` para ajustar la profundidad de razonamiento por petición y `preserve_thinking` para mantener contexto de razonamiento entre turnos en asistentes técnicos.
- Agentes autónomos de largo horizonte: el modelo base está optimizado para planificación autónoma y manejo de feedback del entorno, adecuado para pipelines multi-paso con herramientas.
- Generación y revisión de código en entornos de desarrollo: integración en harnesses de programación compatibles con Qwen3.8 para asistencia de código con razonamiento ajustable.
- Despliegue en clústeres de bajo consumo: con 4 chips Blackhole en BFP4 se obtienen 51,56 tokens/s de generación con 231,6 W, útil para servir el modelo en infraestructura no-GPU con restricciones energéticas.
- Evaluación y benchmarking de cuantización: los pesos empaquetados permiten comparar BFP4 frente a BFP8 en fidelidad (KL) y rendimiento, y desempaquetar a BF16 con `tensix-bfp-gptq` para validación contra Transformers.
- Investigación en modelos híbridos DeltaNet/Attention: el layout 3:1 permite estudiar el comportamiento de atención lineal frente a atención gated en tareas de contexto largo.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole (TT-QuietBox 2, p300c con límite de placa de 180 W, batch 1, decodificación trazada sin MTP):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.007,73 | 21,26 | 18,08 | 21,93 | 77,8 | 3,550 |
| `bfp4-packed/` | 2 | 1.600,89 | 31,92 | 31,42 | 33,60 | 142,9 | 4,251 |
| `bfp4-packed/` | 4 | 2.231,02 | 51,56 | 48,89 | 48,45 | 231,6 | 4,781 |
| `bfp8-packed/` | 4 | 2.054,60 | 38,72 | 38,07 | 38,53 | 252,9 | 6,564 |

Fidelidad de cuantización:

| Carpeta | Tamaño empaquetado (GB) | KL media |
|---|---:|---:|
| BFP4 (`bfp4-packed/`) | 19,414 | 0,02894 |
| BFP8 (`bfp8-packed/`) | 32,770 | 0,00074 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM equivalente: no aplica; el modelo está empaquetado para NPU Tenstorrent (Wormhole y Blackhole), no para GPU.
- Tamaño en disco: 19,4 GB (BFP4) o 32,8 GB (BFP8); el repositorio completo ocupa 47,9 GB.
- Hardware soportado: Tenstorrent Wormhole y Blackhole (TT-QuietBox 2); configuraciones validadas de 1, 2 y 4 chips Blackhole.
- No cabe en GPU consumer: los pesos están en formato Tensix empaquetado y requieren `tensix-runner`; no son cargables directamente en llama.cpp, vLLM u Ollama.
- Despliegue: `tensix-runner` (v0.2.0 o superior para entrada de imagen) con `tensix-kernels` y TT-NN 0.83.0; desempaquetado a BF16 con `tensix-bfp-gptq` para uso con Transformers.
- Throughput: 21,26 tokens/s (1 chip BFP4), 31,92 (2 chips), 51,56 (4 chips); 38,72 tokens/s en 4 chips BFP8. Prefill pp512 de 1.007,73 a 2.231,02 según chips.
- Consumo: 77,8 W (1 chip), 142,9 W (2 chips), 231,6 W (4 chips BFP4) y 252,9 W (4 chips BFP8); eficiencia de 3,550 a 6,564 J/token.
- Latencia: d4096 de 18,08 a 48,89 tokens/s según configuración.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Tenstorrent-Tensix (BFP4/BFP8) | 27B | no disponible | Apache 2.0 | Tenstorrent Wormhole/Blackhole | Hugging Face, 58 descargas |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible (1M en Qwen Cloud) | Apache 2.0 | GPU (Transformers, vLLM, SGLang, TokenSpeed) | Hugging Face |
| Qwen3.5 / Qwen3.6 (generaciones previas) | no disponible | no disponible | Apache 2.0 | GPU | Hugging Face |

El paquete de Xylolabs se diferencia del base por su formato Tensix empaquetado y su cuantización BFP propia; el modelo base ofrece el mismo rendimiento en GPU con formatos estándar. No se dispone de datos de benchmarks comparativos entre Qwen3.8-27B y generaciones anteriores en la información proporcionada.

## Limitaciones y advertencias

- Los pesos solo son ejecutables en hardware Tenstorrent mediante `tensix-runner`; no hay soporte para vLLM, llama.cpp, Ollama ni TGI sin desempaquetar a BF16.
- La cuantización BFP4 introduce una KL media de 0,02894 frente a BF16, mayor que la de BFP8 (0,00074); para tareas sensibles a fidelidad conviene BFP8 o BF16.
- El contexto máximo no está especificado en la información disponible; el modelo base menciona 1M de contexto solo para la versión hospedada en Qwen Cloud.
- Idiomas soportados no disponibles; no se puede confirmar cobertura multilingüe más allá de lo que declare el modelo base.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones de seguridad o sesgo en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero las modificaciones de Xylolabs están documentadas en `NOTICE` y deben respetarse.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El rendimiento medido corresponde a batch 1 y decodificación trazada sin MTP; cargas concurrentes o con MTP pueden variar.
- La entrada de imagen requiere `tensix-runner` v0.2.0 o superior.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- README upstream: https://huggingface.co/Qwen/Qwen3.8-27B/blob/37561816e66b5b9153b1b64c10968c18c1e6f4a0/README.md
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.8-27b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Qwen Cloud (servicio hospedado): https://www.qwencloud.com/models/qwen3.8-27b
