# nihilityer/Qwen4-35B-A3B-int6

## Resumen

Qwen4-35B-A3B-int6 es una cuantización del modelo multimodal Qwen4-35B-A3B de Alibaba (Qwen), empaquetada por el usuario nihilityer para su motor de inferencia `niq`, orientado específicamente a GPUs Intel Arc de arquitectura DG2 (Arc A770, 16 GB de VRAM). El modelo base es un MoE de 35 000 millones de parámetros totales con 3 000 millones de parámetros activos, y esta versión comprime únicamente los tensores de expertos enrutados a INT6 (group-64) y las incrustaciones PLE a INT8, manteniendo el resto de la red y la torre de visión en BF16.

Es relevante porque demuestra una vía práctica de ejecutar modelos MoE multimodales de gran escala en hardware de consumo Intel, empleando la pila Level Zero y kernels XMX/ESIMD precompilados, con un volumen de pesos en disco de 52,5 GB y aproximadamente 25,17 GB de memoria USM en host para los expertos INT6. Se trata de un artefacto de nicho —23 descargas y 0 likes— cuyo interés principal es técnico y experimental, no de producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text), tag `qwen4_moe` |
| Parametros totales | 35 000 millones (denominación del modelo base; recuento no verificado por la plataforma) |
| Parametros activos | 3 000 millones (denominación del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT6 group-64 en expertos enrutados; INT8 por filas en incrustaciones PLE n-gram; BF16/I64 en el resto |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (motor `niq` bajo MIT) |
| Formato de pesos | safetensors (34 shards, con `model.safetensors.index.json`); sin GGUF ni contenedores personalizados |

Detalles adicionales del empaquetado: cada capa de expertos (40 capas × 256 expertos) se fusiona en un único tensor `U8` `int6_slab` de forma `[256, 2457600]`, con un error RMS relativo aproximado del 2,43 %; las incrustaciones PLE se almacenan como `U8` de forma `[rows, 130]` (128 pesos INT8 más escala BF16 de 2 bytes). La torre de visión (ViT de 27 capas más merger) se sitúa en el shard independiente `model-visual.safetensors`, en BF16.

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen4-35B-A3B: un transformer Mixture-of-Experts con 40 capas, 256 expertos enrutados por capa y 3 000 millones de parámetros activos sobre 35 000 millones totales. Además de la torre de visión (ViT de 27 capas con merger) para entrada imagen-texto, el modelo emplea incrustaciones tipo PLE (*probabilistic / positional language embeddings*) basadas en n-gramas, reconstruidas aquí en INT8 por filas. El backbone, la `lm_head` y las proyecciones, normalizaciones y convoluciones de PLE conservan la precisión original BF16 con los nombres de tensor oficiales.

Esta versión no reentrena ni hace fine-tuning: es una cuantización post-entrenamiento del checkpoint `Qwen/Qwen4-35B-A3B`, con un pipeline específico (INT6 group-64 para expertos, INT8 para PLE) y una disposición de bytes interna diseñada para el motor `niq`. La model card no aporta datos sobre composición del dataset, número de tokens de entrenamiento ni uso de RLHF/DPO; el proceso de cuantización declara un error RMS relativo de ~2,43 % en los expertos. Se incluye además un head lineal de decisión denominado SystemOne general, vinculado por huella al modelo principal y servido mediante los endpoints `POST /v1/systemone` y `POST /v1/systemone/reload`.

## Capacidades

- Generación de texto conversacional con etiquetas think, desactivables mediante `--no-think`.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`), procesada por la torre ViT en BF16.
- Razonamiento multi-paso y modo de pensamiento heredados del modelo base (sin benchmarks disponibles).
- Inferencia local en GPU Intel Arc DG2 con kernels XMX/ESIMD optimizados y runtime Level Zero.
- Servidor HTTP compatible con API tipo OpenAI (`niq serve`, puerto configurable, `--model-id`).
- Endpoint de decisión integrado: `POST /v1/systemone` para cabezas lineales SystemOne y recarga en caliente.
- Sin soporte documentado de tool calling, agentes o idiomas concretos en la información disponible.

## Casos de uso

- Inferencia local multimodal en estación de trabajo con Intel Arc A770: ejecutar conversaciones imagen-texto sin GPU NVIDIA, aprovechando los kernels XMX/ESIMD precompilados para DG2 y la pila Level Zero.
- Evaluación de cuantización INT6 de expertos MoE: comparar las respuestas de esta versión con el checkpoint BF16 original para medir el impacto de un error RMS del ~2,43 % en tareas concretas.
- Servicio de chat privado en red interna: desplegar `niq serve` con `--model-id qwen4-35b-a3b` detrás de un proxy corporativo, evitando enviar datos a APIs externas.
- Descarga y prueba de artefactos en entornos sin acceso a Hugging Face: usar `niq model download --source modelscope` o `--source hf-mirror`, opción pensada para redes restringidas o con proxy.
- Prototipado de routing/decisiones con SystemOne: exponer el head lineal integrado mediante `POST /v1/systemone` para clasificar o decidir sobre entradas de forma local y recargable en caliente.
- Investigación sobre despliegue de MoE en memoria host compartida: medir el comportamiento del modelo con ~25,17 GB de expertos INT6 residentes en USM temporalmente bloqueada y ≥ 32 GB de RAM de sistema.
- Benchmarking de modos razonamiento frente a no razonamiento: alternar entre `niq chat` con y sin `--no-think` para cuantificar latencia y calidad sobre el mismo conjunto de prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica cuantitativa de rendimiento del artefacto es el error de cuantización declarado por el autor: aproximadamente 2,43 % de RMS relativo en los tensores de expertos INT6.

## Requisitos de hardware

- VRAM: precompilado y probado para Intel Arc A770 de 16 GB (DG2); los kernels XMX/ESIMD solo cubren DG2 según la model card.
- Memoria de sistema: ≥ 32 GB de RAM recomendados, con aproximadamente 25,17 GB de expertos INT6 residentes en USM (memoria unificada compartida) bloqueada en host.
- Tamaño en disco: 52,5 GB de repositorio repartidos en 34 shards safetensors.
- GPU soportadas: Intel Arc DG2 (A770) como objetivo documentado. No hay datos sobre otras GPU, ni NVIDIA ni AMD, y no cabe completo en GPUs de consumo convencionales de 16-24 GB por su volumen de pesos.
- Despliegue: únicamente el motor `niq` (binarios desde GitHub Releases o compilación con `cargo build --release --workspace`), más descarga mediante `hf download` o la CLI de ModelScope. No consta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Sistemas operativos: Linux o Windows, con el flujo de Linux descrito como el más completo.
- Latencia y throughput: no disponibles. La model card no publica tokens por segundo ni tiempos de primera token en A770.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| nihilityer/Qwen4-35B-A3B-int6 | 35B totales / 3B activos | no disponible | INT6 group-64 + INT8 PLE + BF16 | Intel Arc DG2 (A770) + motor `niq` | Apache-2.0 | Hugging Face y ModelScope |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | BF16 original | GPU de datacenter o multi-GPU | Apache-2.0 | Hugging Face |
| Otras cuantizaciones INT4/GGUF de MoE de tamaño similar | no disponible | no disponible | INT4, GGUF | NVIDIA/CPU con llama.cpp | Apache-2.0 habitualmente | Hugging Face |

La comparación más directa es frente al modelo base: idéntica arquitectura y licencia, con menor huella de disco y de memoria a cambio de una pérdida de precisión no medida en benchmarks y de una dependencia estricta del motor `niq`. No hay datos en la información proporcionada que permitan comparar con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Dependencia fuerte del motor propietario de la familia `niq`: los patents de bytes de expertos y PLE son internos, de modo que los tensores INT6 no son consumibles por librerías estándar como `transformers`, llama.cpp o vLLM.
- Portabilidad muy limitada: los kernels precompilados XMX/ESIMD apuntan a DG2, por lo que otras GPU Intel Arc o de terceros no están garantizadas.
- Requisito de ~25,17 GB de memoria USM en host y ≥ 32 GB de RAM de sistema, además de 52,5 GB en disco.
- Pérdida de precisión de cuantización en expertos (~2,43 % RMS relativo) sin evaluación de impacto en la calidad generativa.
- Riesgo de alucinación y sesgos heredado del modelo base Qwen4-35B-A3B; no hay evaluación independiente publicada.
- Idiomas soportados y longitud de contexto no publicados: no se puede confirmar cobertura multilingüe ni el máximo de tokens por ventana.
- Licencia Apache-2.0 en los pesos (uso comercial permitido con atribución) y MIT para el código de inferencia; no obstante, la escasa difusión del artefacto (23 descargas, 0 likes, creado en diciembre de 2026) desaconseja su uso en producción sin validación propia.
- El recuento de parámetros no está verificado por la plataforma; el tamaño del repositorio no debe usarse para inferir el uso de memoria en tiempo de ejecución.
- La model card está redactada en chino y no incluye métricas de calidad, evaluaciones de seguridad ni guía de mitigación de fallos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nihilityer/Qwen4-35B-A3B-int6
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Mirror en ModelScope: https://www.modelscope.cn/models/nihilityers/Qwen4-35B-A3B-int6
- Motor de inferencia `niq`: https://github.com/nihilityer/niq
- Releases del binario `niq`: https://github.com/nihilityer/niq/releases
