# rockmatrix-ai/EdgeRock

## Resumen

EdgeRock-4B es el primer modelo de pesos abiertos de la familia EdgeRock, desarrollada por Rock Matrix (rockmatrix-ai). Se trata de un modelo multimodal texto-imagen con arquitectura híbrida de estado recurrente y atención local, diseñado para mantener una huella de memoria constante independientemente de la longitud del contexto. Con 4.578.061.568 parámetros totales, resuelve el problema del crecimiento del KV cache en generaciones de contexto largo, permitiendo atender más peticiones concurrentes en la misma GPU.

Su propuesta técnica se apoya en tres componentes: un estado recurrente que resume el contexto, atención local para la información reciente y los Rock Memory Anchors (RMA), que preservan detalles lejanos seleccionados. Según la model card, el modelo alcanza un 82,9 % de pass@1 medio en AIME 2024-2026 frente al 18,8 % del mejor baseline de estado acotado evaluado (RWKV-7 G1j en la clase 14B), y sostiene 233,7 tokens de decodificación por segundo en una GPU Hopper de 80 GB con 128K de entrada y 128K de salida.

Es relevante ahora porque combina razonamiento fuerte, capacidades visuales y una memoria de historial fija de 97,76 MiB por secuencia en el runtime por lotes, con un KV de atención BF16 un 99,1 % menor que el de Qwen3.5-4B a 256K de contexto. Se publica bajo licencia propia `edgerock-model-license-1.0` con uso comercial permitido según los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: estado recurrente + atención local + Rock Memory Anchors (RMA); soporte multimodal imagen-texto |
| Parametros totales | 4.578.061.568 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 256K (se menciona 256K en las comparativas de memoria) |
| Tipos de cuantizacion | No disponible (el runtime evaluado usa pesos y KV en BF16; GDN en FP32 o FP16 según batch) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | edgerock-model-license-1.0 (tag `license:other`, con uso comercial permitido) |
| Formato de pesos | safetensors (requiere código personalizado, `transformers 5.7.0.dev0` incluido en el repo) |

## Arquitectura y entrenamiento

EdgeRock-4B emplea una arquitectura híbrida en la que el historial persistente se mantiene a capacidad fija. Un estado recurrente resume el contexto acumulado, la atención local se encarga de la información reciente y los Rock Memory Anchors (RMA) conservan detalles distantes seleccionados. El resultado es un KV de atención de 72 MiB por secuencia y un historial persistente total de 97,76 MiB en el runtime por lotes, incluidas las matrices recurrentes en FP16 y el estado auxiliar. Los metadatos del Hub indican `custom-code`, por lo que la inferencia requiere el paquete de Transformers incluido en el repositorio (`wheels/transformers-5.7.0.dev0-py3-none-any.whl`).

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La model card referencia un artículo en arXiv (2610.10118) y un whitepaper de Rock Matrix donde se describe la familia completa, que también incluye DiffusionRock (generación paralela por difusión) y SiliconRock (implementación en silicio), aunque esta release solo cubre EdgeRock-4B.

## Capacidades

- Generación de texto con razonamiento explícito y decodificación paso a paso.
- Razonamiento matemático: 82,9 % de pass@1 medio en AIME 2024-2026 según la model card.
- Generación de código y flujos de trabajo con agentes.
- Comprensión de imágenes y razonamiento visual: 84,9 % de precisión media a nivel de respuesta en seis benchmarks visuales, reteniendo el 95,3 % de la precisión media de Qwen3.5-4B.
- Contexto largo de hasta 256K tokens con memoria persistente de capacidad fija.
- Soporte multilingüe limitado a inglés y chino.
- No se documenta soporte explícito de tool calling, function calling ni modo de pensamiento con etiquetas think en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno extensas con un historial persistente fijo de 97,76 MiB por secuencia, lo que permite mantener muchas sesiones concurrentes en una sola GPU sin que el KV cache crezca con cada turno.
- Razonamiento matemático y tutoría: el 82,9 % de pass@1 en AIME 2024-2026 lo hace adecuado para resolución paso a paso de problemas compuestos y explicación del razonamiento.
- Análisis de documentos largos con imágenes: combinando el contexto de 256K y la entrada imagen-texto, puede procesar informes con figuras, tablas escaneadas y texto extenso en una sola pasada.
- Generación de código en pipelines de CI/CD: su orientación a flujos agénticos y su throughput sostenido (233,7 tokens/s con 128K de entrada y 128K de salida en Hopper 80 GB) permiten integrarlo en tareas de revisión y generación de parches.
- Asistentes de investigación con historial prolongado: la memoria de capacidad fija evita el coste creciente de reenviar contexto en sesiones de larga duración, útil para agentes que mantienen estado entre pasos.
- Despliegue en entornos con VRAM limitada: al reducir el KV de atención un 99,1 % frente a Qwen3.5-4B a 256K, encaja en escenarios de servicio con muchas peticiones simultáneas o en GPUs de gama media.
- Procesamiento de imágenes y texto en edge: el nombre de la familia y su huella de memoria constante apuntan a despliegues con presupuesto de memoria acotado, aunque no se publican requisitos específicos para hardware de borde.

## Benchmarks y rendimiento

| Benchmark | EdgeRock-4B | Referencia |
|---|---|---|
| AIME 2024-2026 (pass@1 medio) | 82,9 % | RWKV-7 G1j (clase 14B): 18,8 % |
| Precisión media visual (6 benchmarks, a nivel de respuesta) | 84,9 % | Qwen3.5-4B: retención del 95,3 % |
| KV de atención BF16 a 256K | 72 MiB por secuencia | Qwen3.5-4B: 99,1 % mayor |
| Throughput de decodificación (Hopper 80 GB, batch 1, 128K in / 128K out) | 233,7 tokens/s | No disponible |
| Throughput extremo a extremo (32K in / 32K out) | 6,42× el de Qwen3.5-4B | Qwen3.5-4B (mejor batch medido) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 18,6 GB, lo que sugiere pesos en BF16 de aproximadamente 9,2 GB más artefactos y datos de evaluación.
- Estado persistente: 97,76 MiB por secuencia en el runtime por lotes, incluido el estado recurrente en FP16 y auxiliares; 72 MiB de KV de atención por secuencia.
- GPU recomendadas: Hopper 80 GB (H100) es la plataforma de referencia para las cifras de throughput publicadas. No se documentan resultados en A100, RTX 4090 ni otras consumer GPU.
- Encaje en consumer GPU: no disponible; con ~9,2 GB en BF16 cabría teóricamente en GPUs de 16-24 GB, pero no hay validación publicada.
- Opciones de despliegue: requiere código personalizado con `transformers 5.7.0.dev0` incluido en el repo; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 233,7 tokens/s de decodificación en Hopper 80 GB con batch 1 y 128K/128K; 6,42× el throughput extremo a extremo de Qwen3.5-4B a 32K/32K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Memoria KV | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EdgeRock-4B | 4,58B | 256K | 72 MiB/seq (BF16) | edgerock-model-license-1.0 | Hugging Face, ModelScope |
| Qwen3.5-4B | ~4B (clase) | 256K (comparado) | 99,1 % mayor a 256K | No disponible | No disponible |
| RWKV-7 G1j | clase 14B | No disponible | Estado acotado | No disponible | No disponible |

La comparativa se limita a las referencias citadas en la model card. Qwen3.5-4B sirve como línea base de rendimiento y memoria; RWKV-7 G1j como baseline de la clase de estado acotado.

## Limitaciones y advertencias

- Idiomas: solo inglés y chino; no hay soporte documentado de castellano ni de otros idiomas.
- Licencia: `edgerock-model-license-1.0` no es una licencia estándar de código abierto; aunque los tags indican uso comercial permitido, las condiciones exactas deben revisarse en el archivo LICENSE antes de producción.
- Código personalizado: la inferencia depende de un paquete `transformers` específico (`5.7.0.dev0`) incluido en el repositorio; esto puede complicar la integración con herramientas estándar y la actualización de dependencias.
- Riesgo de alucinación: no se publican evaluaciones de fidelidad ni de tasas de alucinación; el razonamiento largo en matemáticas y la comprensión visual deben validarse en el dominio propio.
- Sesgos: no se documentan análisis de sesgo ni de seguridad.
- Compatibilidad de despliegue: no hay soporte confirmado en vLLM, llama.cpp, Ollama o TGI, lo que limita las opciones de servicio en producción.
- Precisión numérica: el estado GDN se almacena en FP32 a batch 1 y en FP16 para batches mayores, lo que puede introducir diferencias de precisión según la carga.
- Uso de imagen: el repositorio excluye el directorio `vision/*` en la descarga recomendada, por lo que las capacidades visuales requieren pasos adicionales de instalación no detallados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rockmatrix-ai/EdgeRock
- README en chino simplificado: https://huggingface.co/rockmatrix-ai/EdgeRock/blob/main/README_zh-CN.md
- Artículo arXiv: https://arxiv.org/abs/2610.10118
- Whitepaper de Rock Matrix: https://rockmatrix.ai/documents/rock-matrix-whitepaper-en.pdf
- Repositorio GitHub: https://github.com/rockmatrix-ai/EdgeRock
- ModelScope: https://modelscope.cn/models/rockmatrix/EdgeRock
- Web de Rock Matrix: https://rockmatrix.ai
- Página de investigación: https://rockmatrix.ai/research/#whitepaper
