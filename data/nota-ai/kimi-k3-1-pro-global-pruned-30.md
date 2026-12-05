# nota-ai/Kimi-K3.1-Pro-Global-Pruned-30

## Resumen

Kimi-K3.1-Pro-Global-Pruned-30 es una versión comprimida del modelo multimodal Kimi-K3.1-Pro de Moonshot AI, publicada por Nota Inc. (nota-ai). La intervención consiste en una poda no uniforme de expertos enrutados (expert pruning) que elimina el 30,4 % de los expertos del componente MoE, reduciendo el checkpoint de 1.454 GiB a 1.045 GiB. El objetivo es hacer viable el despliegue del modelo original en un nodo de 8 GPU NVIDIA B200 con paralelismo tensorial de 8 vías, algo imposible con los pesos MXFP4 originales, que requieren 8 B300.

El modelo conserva la arquitectura MoE multimodal del original (pipeline image-text-to-text, con codificador de visión activo) y un total de 1,95 billones de parámetros según los safetensors del repositorio. Tras la poda, los expertos enrutados pasan de 82.432 a 57.408, con entre 600 y 712 expertos por capa; las dos primeras y las dos últimas capas MoE mantienen los 896 expertos íntegros y la capa 0 es densa.

Es relevante porque demuestra que técnicas de poda estructurada permiten servir modelos frontera de escala billón-de-parámetros en hardware de una generación anterior, manteniendo métricas cercanas al original (GPQA-Diamond sube 0,24 puntos) y habilitando 512K de contexto con caché KV en FP8 y decodificación especulativa DSpark. La ficha se basa exclusivamente en la model card y los metadatos de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con poda no uniforme de expertos |
| Parámetros totales | 1.953.384.642.880 (≈1,95 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 524.288 tokens (512K) con `--max-model-len 524288` |
| Tipos de cuantización | Pesos del checkpoint base en MXFP4 (heredado del original); caché KV en FP8; tag `8-bit` en el repo |
| Idiomas soportados | no disponible en la model card (se reportan evaluaciones en inglés y coreano) |
| Licencia | `kimi-k3.1-pro` (license: other), con acceso restringido (gated) y compromiso de notificación a Nota |
| Formato de pesos | safetensors (carga con `fastsafetensors`), `compressed-tensors`, `custom_code` |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) de gran escala con codificador de visión, derivada de moonshotai/Kimi-K3.1-Pro. La capa 0 es densa; el resto de capas MoE contiene 896 expertos en el original, de los cuales Nota ha conservado entre 600 y 712 por capa tras la poda global, manteniendo intactas las dos primeras y las dos últimas capas MoE. Los identificadores de expertos conservados están en `pruning_info.json` y el número por capa en `text_config.num_experts_per_layer` del `config.json`. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; se trata de un modelo derivado por compresión, no de un reentrenamiento.

La innovación principal es la poda no uniforme de expertos guiada por importancia global, que reduce el checkpoint un 28 % (de 1.454 a 1.045 GiB) sin degradar el rendimiento medido. El despliegue recomendado usa decodificación especulativa DSpark con 5 tokens de borrador y muestreo probabilístico, parser de tool calling y de razonamiento `kimi_k3`, y caché KV en FP8. La model card advierte de que este checkpoint no soporta el balanceo de carga de expertos paralelos (EPLB) ni la ruta de decodificación `latency_specialized`.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de razonamiento configurable (reasoning effort máximo en las evaluaciones).
- Comprensión de imágenes (pipeline image-text-to-text con codificador de visión habilitado en el despliegue de referencia).
- Generación de código y resolución de problemas algorítmicos (LiveCodeBench v6, AIME 2026).
- Tool calling / function calling nativo, con `--enable-auto-tool-choice` y parser `kimi_k3`.
- Soporte de agentes y razonamiento multi-turno gracias a la ventana de 512K tokens.
- Capacidades multilingües: evaluado en inglés y coreano (IFEval, IFBench, BenchMAX IFEval-ko, KoBALT, CLIcK); el listado completo de idiomas no está disponible.
- Seguimiento de instrucciones estrictas (IFEval 97,31; IFBench 82,21).
- Decodificación especulativa DSpark para acelerar la generación.

## Casos de uso

- Análisis de documentos extensos y multiimagen: con 512K tokens de contexto y visión, el modelo puede ingerir informes completos, contratos o expedientes con figuras y responder preguntas cruzadas sin trocear el material.
- Agentes autónomos de larga duración: el soporte de tool calling y razonamiento multi-paso permite orquestar pipelines donde el modelo planifica, invoca APIs y verifica resultados dentro de una misma sesión de contexto largo.
- Generación y revisión de código en producción: los 92,37 de LiveCodeBench v6 y el parser de tool calling lo hacen adecuado para integrarse en CI/CD como revisor automático o generador de parches con acceso a herramientas.
- Asistencia técnica especializada en inglés y coreano: los resultados en KoBALT (73,72) y CLIcK (86,35) lo sitúan como opción para atención al cliente o soporte interno en mercados coreanohablantes.
- Razonamiento científico y matemático: GPQA-Diamond de 94,44 y AIME 2026 de 99,17 permiten usarlo en validación de hipótesis, tutoría avanzada o generación de problemas resueltos.
- Extracción de información estructurada a escala: el contexto de 512K y el cumplimiento de formato (IFEval 97,31) facilitan convertir corpus heterogéneos en registros normalizados.
- Evaluación comparativa de modelos: al caber en 8 B200, sirve como referencia de modelos frontera en entornos de investigación con hardware limitado.

## Benchmarks y rendimiento

| Benchmark | Original (model card) | Poda 30 % (B200 × 8) | Δ |
|---|---|---|---|
| IFEval (inglés) | no disponible | 97,31 | - |
| IFBench (inglés) | no disponible | 82,21 | - |
| GPQA-Diamond (inglés) | 94,20 | 94,44 | +0,24 |
| AIME 2026 (inglés) | no disponible | 99,17 | - |
| LiveCodeBench v6 (inglés) | no disponible | 92,37 | - |
| BenchMAX IFEval-ko (coreano) | no disponible | 93,56 | - |
| KoBALT (coreano) | no disponible | 73,72 | - |
| CLIcK (coreano) | no disponible | 86,35 | - |

Ajustes de evaluación: longitud máxima de generación de 65.536 tokens (incluido razonamiento), reasoning effort máximo, temperatura 1,0 y top-p 0,95. El original no cabe en 8 B200, por lo que la comparación directa solo existe para GPQA-Diamond.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 1.045 GiB; con caché KV FP8 y `--gpu-memory-utilization 0.98` se sirve en 8 × B200 (TP8) con 663.070 tokens de caché KV.
- GPU recomendadas: 8 × NVIDIA B200 (TP8) para 512K de contexto; el original MXFP4 requiere 8 × B300.
- Consumer GPU: no cabe en ninguna GPU de consumo; el tamaño del checkpoint excede con creces la memoria de una RTX 4090 (24 GB) o similar.
- Despliegue: vLLM con la imagen `vllm/vllm-openai:kimi-k31` (vLLM `0.1.dev24216+g266e88c05`) y parche aplicado mediante `patch/apply_patch.py`; carga con `--load-format fastsafetensors`; decodificación especulativa con `Inferact/Kimi-K3.1-Pro-DSpark-preview`.
- Limitaciones de despliegue: no soporta EPLB ni la ruta `latency_specialized`; requiere `--trust-remote-code` y `VLLM_ENGINE_READY_TIMEOUT_S=3600`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kimi-K3.1-Pro-Global-Pruned-30 | 1,95 B (57.408 expertos enrutados) | 512K | kimi-k3.1-pro (gated) | 8 × B200 |
| moonshotai/Kimi-K3.1-Pro (original) | 1,95 B (82.432 expertos enrutados) | 512K | kimi-k3.1-pro | 8 × B300 |
| Otros modelos de escala similar | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de benchmarks ni especificaciones de modelos alternativos de la misma categoría, por lo que la comparativa se limita al par original/podado.

## Limitaciones y advertencias

- La poda elimina el 30,4 % de los expertos enrutados; aunque GPQA-Diamond no se degrada, no se han publicado resultados del original en el resto de benchmarks para cuantificar la pérdida real.
- No soporta EPLB ni la ruta de decodificación `latency_specialized`, lo que limita el ajuste fino del rendimiento en producción.
- Requiere parchear manualmente vLLM sobre una imagen de desarrollo; no hay soporte en una release estable, lo que añade riesgo operativo.
- Licencia `kimi-k3.1-pro` con acceso restringido y compromiso de notificación a Nota para organizaciones con ingresos superiores a 100 M USD, fabricantes de semiconductores o quienes ofrezcan el modelo como producto de pago, SDK o servicio alojado.
- Riesgo de alucinación y sesgos: no documentados en la model card; deben evaluarse por caso de uso.
- Idiomas soportados no declarados formalmente; las evaluaciones se limitan a inglés y coreano.
- El tamaño del checkpoint (1.045 GiB) y la necesidad de 8 B200 excluyen el despliegue en infraestructura convencional.
- La model card original está truncada en la información disponible; pueden faltar advertencias adicionales del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nota-ai/Kimi-K3.1-Pro-Global-Pruned-30
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Receta de vLLM para Kimi-K3.1-Pro: https://recipes.vllm.ai/moonshotai/Kimi-K3.1-Pro
- Modelo borrador de decodificación especulativa: https://huggingface.co/Inferact/Kimi-K3.1-Pro-DSpark-preview
- Contacto de Nota: contact@nota.ai
