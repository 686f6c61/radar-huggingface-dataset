# Z841973620/Nemotron-3.5-Bolt-74B-A9B-NVFP4

## Resumen

Nemotron-3.5-Bolt-74B-A9B-NVFP4 es una cuantización de pesos en NVFP4 del modelo multimodal NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16, publicada por el usuario Z841973620 (no por NVIDIA). El modelo base es un transformer híbrido de tipo Nemotron H con arquitectura MoE (mezcla de expertos) y capacidad de entrada imagen-texto, con 77.827 millones de parámetros totales y aproximadamente 9.000 millones de parámetros activos por token (de ahí el sufijo A9B). La cuantización reduce el peso del repositorio a unos 60,6 GB, con los pesos empaquetados en aproximadamente 56,42 GiB.

La innovación principal de esta ficha es la incorporación de una cabeza MTP (multi-token prediction) portada desde el modelo NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16, con corrección de la permutación de canales residuales entre ambos modelos. Esto permite decodificación especulativa nativa sin necesidad de un modelo borrador externo. La cuantización NVFP4 se aplica únicamente a los expertos enrutados del tronco (27.648 matrices up_proj/down_proj), manteniendo el resto de componentes en BF16.

Es relevante porque demuestra un flujo de trabajo de cuantización FP4 con preservación de precisión selectiva y portabilidad de cabezas especulativas entre modelos de la familia Nemotron, orientado a despliegue en hardware con soporte NVFP4 (por ejemplo, una DGX Spark). El contexto máximo configurado en el ejemplo de despliegue es de 262.144 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (transformer híbrido con MoE), multimodal image-text-to-text |
| Parametros totales | 77.827.406.344 |
| Parametros activos | ~9B (sufijo A9B; valor exacto no disponible) |
| Longitud de contexto | 262.144 tokens (según configuración de ejemplo en vLLM) |
| Tipos de cuantizacion | NVFP4 weight-only (W4A16) en expertos enrutados del tronco; BF16 en resto de componentes y cabeza MTP; serialización compressed-tensors / nvfp4-pack-quantized |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (otros términos; ver enlace de licencia) |
| Formato de pesos | safetensors con compressed-tensors (nvfp4-pack-quantized); requiere custom_code |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de la familia Nemotron H con mezcla de expertos. La cabeza MTP portada desde Super-VL conserva su estructura de atención y MoE con 512 expertos enrutados, top-22 routing y un espacio latente de 1024 dimensiones. La dimensión oculta es 4096, compartida entre Bolt y Super, lo que permitió la portabilidad de la cabeza. La cuantización NVFP4 se aplica solo a los expertos enrutados del tronco (27.648 matrices up_proj y down_proj), con formato FP4 E2M1, grupo de tamaño 16, escalas de grupo FP8 E4M3 y escala global FP32; las activaciones permanecen en BF16 (W4A16). El ajuste de escalas se realizó mediante `nvfp4_expanded_mse` sobre los pesos BF16 originales, sin datos de calibración de activaciones.

La innovación técnica destacable es el portado de la cabeza MTP con corrección de la permutación de canales residuales entre Super y Bolt. Se reordenaron 15 tensores MTP (5 pesos RMSNorm, 1 proyección de fusión embedding/hidden, 6 proyecciones de entrada y 3 de salida) para restaurar una correspondencia uno a uno de los 4096 canales; los otros 1.025 tensores MTP se mantuvieron intactos. La conversión reordena datos BF16 sin recuantizar ni entrenar. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de entrada imagen-texto (pipeline image-text-to-text): el modelo acepta imágenes junto con texto.
- Razonamiento extendido con modo thinking: el despliegue de ejemplo usa el parser `nemotron_v3` para etiquetas think.
- Tool calling / function calling: el ejemplo habilita `--enable-auto-tool-choice` con parser `qwen3_coder`.
- Decodificación especulativa nativa mediante cabeza MTP (4 tokens especulativos en el ejemplo), sin modelo borrador externo.
- Soporte de agentes y razonamiento multi-paso a través de tool calling y contexto largo.
- Capacidades multilingües: no disponible (los idiomas no están documentados en la información proporcionada).

## Casos de uso

- Asistente conversacional multimodal: el modelo puede recibir imágenes y texto en la misma petición, lo que permite responder preguntas sobre capturas, diagramas o documentos escaneados en un solo turno.
- Análisis de documentos largos con contexto de 262.144 tokens: útil para resumir contratos, informes o bases de código extensas sin truncar el contexto.
- Agente con tool calling en producción: el soporte de function calling y el parser qwen3_coder permiten integrarlo en orquestadores de agentes que invocan APIs, bases de datos o herramientas internas.
- Razonamiento multi-paso con modo thinking: adecuado para tareas de planificación, depuración lógica o resolución de problemas matemáticos donde se requiere cadena de razonamiento explícita.
- Generación de código asistida: combinado con tool calling, puede integrarse en pipelines de CI/CD para revisión automática, generación de tests o explicación de errores de compilación.
- Despliegue en hardware con soporte NVFP4 (por ejemplo, DGX Spark): la cuantización W4A16 y la decodificación especulativa MTP reducen el coste de memoria y mejoran el throughput en entornos con aceleradores compatibles con FP4.
- Servicio de atención al cliente con contexto largo: la ventana de 262.144 tokens permite mantener historiales de conversación extensos y documentos de referencia en el mismo contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan aproximadamente 56,42 GiB en NVFP4, más la cabeza MTP (5,48 GiB de los cuales forman parte del total). El repositorio completo pesa 60,6 GB. La KV cache en FP8 y el contexto de 262.144 tokens requieren memoria adicional significativa.
- GPU recomendadas: hardware con soporte NVFP4, como NVIDIA DGX Spark (el ejemplo de despliegue está validado en una DGX Spark). No se detallan otras GPU compatibles.
- ¿Cabe en GPU de consumo? No hay información que confirme compatibilidad con GPU de consumo; el ejemplo oficial usa una DGX Spark.
- Opciones de despliegue: vLLM 0.32.0 con CUDA 13.0 y Python 3.12 (imagen del ejemplo), con `--trust-remote-code`, `--kv-cache-dtype fp8`, `--enable-prefix-caching`, `--enable-chunked-prefill` y `--speculative-config '{"method": "mtp", "num_speculative_tokens": 4}'`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La configuración de ejemplo usa `--max-num-seqs 8`, `--max-num-queued-reqs 16` y `--max-num-batched-tokens 8192`, lo que sugiere un despliegue orientado a baja concurrencia.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nemotron-3.5-Bolt-74B-A9B-NVFP4 (este) | 77,8B | ~9B | 262.144 | NVFP4 W4A16 + BF16 MTP | openmdw-1.1 | Hugging Face |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16 | no disponible | ~9B | no disponible | BF16 | no disponible en la información | Hugging Face (modelo base) |
| NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 | ~120B | ~12B | no disponible | BF16 | no disponible en la información | Hugging Face (origen de la cabeza MTP) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 es weight-only y no usa calibración de activaciones; puede haber degradación de precisión respecto al modelo BF16 original, especialmente en tareas sensibles a la cuantización.
- La cabeza MTP se ha portado desde otro modelo (Super-VL) con una corrección de permutación de canales; aunque el autor documenta la verificación, no se aportan métricas de calidad de la decodificación especulativa.
- El modelo requiere `--trust-remote-code` y código personalizado (`custom_code`), lo que implica ejecutar código del repositorio; conviene auditar antes de usar en producción.
- Los idiomas soportados no están documentados; no se puede garantizar calidad multilingüe.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia openmdw-1.1: es una licencia "other" con términos específicos; es necesario revisar el enlace de licencia antes de uso comercial.
- El autor del repositorio es un usuario individual (Z841973620), no NVIDIA; la cuantización no está avalada oficialmente por el fabricante del modelo base.
- El despliegue de ejemplo está validado en una DGX Spark con una imagen Docker concreta; la portabilidad a otros entornos no está garantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Z841973620/Nemotron-3.5-Bolt-74B-A9B-NVFP4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
- Modelo de origen de la cabeza MTP: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
