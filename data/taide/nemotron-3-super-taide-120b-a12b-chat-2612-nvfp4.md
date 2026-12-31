# taide/Nemotron-3-Super-TAIDE-120B-A12B-Chat-2612-NVFP4

## Resumen

Nemotron-3-Super-TAIDE-120B-A12B-Chat-2612-NVFP4 es una cuantización en formato NVFP4 (FP4 de NVIDIA) del modelo de chat TAIDE Nemotron-3-Super-TAIDE-120B-A12B-Chat-2612-BF16, publicado por TAIDE (Trustworthy AI Dialogue Engine, iniciativa taiwanesa de modelos de lenguaje en mandarín) sobre la base Nemotron-3 Super de NVIDIA. El modelo combina una arquitectura de mezcla de expertos (MoE) de 120B parámetros totales con 12B parámetros activos por token, lo que permite ejecutar un modelo de gran capacidad con el coste computacional de un modelo de ~12B.

La versión NVFP4 reduce el peso en disco a 64,6 GB y está pensada para inferencia en hardware NVIDIA Blackwell (FP4 nativo) o mediante kernels compatibles, manteniendo el pipeline de text-generation y el ajuste conversacional (Chat) de la versión BF16 original. El modelo está bajo una licencia propia de TAIDE (nemotron-version-taide-models-license-agreement) y su acceso en Hugging Face está restringido (gated), por lo que requiere aceptar las condiciones del acuerdo antes de la descarga.

Su relevancia actual radica en que permite desplegar un MoE de 120B en un único nodo con GPUs Blackwell usando cuantización FP4, algo impracticable con la versión BF16 en el mismo presupuesto de VRAM, y en que es una de las primeras variantes cuantizadas publicadas de la familia Nemotron-3 Super adaptada por TAIDE para contextos en mandarín.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, según la familia Nemotron-3 Super; detalles finos no disponibles |
| Parametros totales | 120B (según el ID del modelo) |
| Parametros activos | 12B (según el ID del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 de NVIDIA); la versión base BF16 está disponible por separado |
| Idiomas soportados | no disponible (la adaptación TAIDE está orientada al mandarín tradicional, aunque no se detalla en la ficha) |
| Licencia | nemotron-version-taide-models-license-agreement (licencia propia de TAIDE con componentes de NVIDIA Nemotron) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es Nemotron-3-Super-TAIDE-120B-A12B-Chat-2612-BF16, un MoE con 120B parámetros totales y 12B activos por token, adaptado por TAIDE a partir de Nemotron-3 Super de NVIDIA. La arquitectura exacta (número de expertos, capas, atención lineal o estándar, uso de decodificación especulativa) no está detallada en la información disponible. La ficha referencia dos artículos de arXiv (2503.01996 y 2305.13860), pero no se ha podido verificar en la información proporcionada a qué componentes concretos corresponden.

La variante NVFP4 es una cuantización post-entrenamiento del checkpoint BF16 a formato FP4 de NVIDIA (NVFP4), que emplea escalas por bloque para preservar la precisión en pesos y activaciones. No se dispone de datos sobre el proceso de calibración, número de tokens de entrenamiento, composición del dataset ni métodos de alineación (RLHF/DPO). Tampoco se especifica si la cuantización se aplicó solo a pesos o también a la caché KV.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento y generación de código: capacidades esperables en la familia Nemotron-3 Super, aunque no se documentan benchmarks en la información disponible.
- Soporte de tool calling / function calling: no confirmado en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información proporcionada.
- Capacidades multilingües: no disponibles; la adaptación TAIDE está orientada al mandarín tradicional.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; el modelo es solo de texto según las etiquetas.
- Ejecución en FP4 nativo en GPUs NVIDIA Blackwell, con reducción aproximada del 50% de VRAM frente a BF16.

## Casos de uso

- Despliegue de un MoE de 120B en un único nodo Blackwell: la cuantización NVFP4 reduce el peso a 64,6 GB, lo que permite cargar el modelo en configuraciones de 1 o 2 GPUs B200/GB200 con memoria suficiente y FP4 nativo, algo inviable con la versión BF16.
- Atención al cliente en mandarín tradicional: TAIDE está orientada a este idioma y la variante Chat está ajustada para diálogo; se usaría un servidor de inferencia con el checkpointer NVFP4 y gestión de sesiones multi-turno. La longitud de contexto no está disponible y debe verificarse antes de producción.
- Asistente interno de documentación técnica: con tool calling no confirmado, se usaría como generador de respuestas con recuperación aumentada (RAG) por delante, aprovechando el bajo coste por token de los 12B parámetros activos.
- Evaluación de cuantización FP4: comparar la calidad de la versión NVFP4 frente a la BF16 en tareas de razonamiento y generación en mandarín, usando el mismo harness de evaluación.
- Generación de código en entornos con restricciones de memoria: el MoE de 12B activos ofrece más capacidad que un modelo denso de 12B a coste similar, aunque requiere hardware compatible con NVFP4.
- Investigación sobre adaptaciones regionales de modelos abiertos: comparar el ajuste de TAIDE sobre Nemotron-3 Super con otras adaptaciones de la misma base.
- Servicio de chat de baja latencia en producción: los 12B parámetros activos reducen el coste por token frente a un denso de 120B; latencia y throughput reales no están disponibles y deben medirse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 64,6 GB en FP4, por lo que se necesita al menos ~70-80 GB de VRAM para pesos más caché KV y activaciones; la cifra exacta depende del contexto y del backend.
- GPU recomendadas: NVIDIA Blackwell (B200, GB200) para FP4 nativo; GPUs Hopper (H100/H200) solo si el runtime soporta emulación o kernels NVFP4, no confirmado en la información disponible.
- ¿Cabe en GPU de consumo? No en RTX 4090 (24 GB); sería necesario hardware profesional o varios dispositivos, y NVFP4 no es nativo en Ada.
- Opciones de despliegue: vLLM o TensorRT-LLM con soporte NVFP4; llama.cpp/Ollama no soportan NVFP4 de forma estándar según la información disponible. TGI no confirmado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Formato | Licencia | Acceso |
|---|---|---|---|---|---|---|
| Nemotron-3-Super-TAIDE-120B-A12B-Chat-2612-NVFP4 | 120B | 12B | no disponible | NVFP4 | TAIDE/Nemotron | Gated |
| Nemotron-3-Super-TAIDE-120B-A12B-Chat-2612-BF16 | 120B | 12B | no disponible | BF16 | TAIDE/Nemotron | Gated |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar la licencia nemotron-version-taide-models-license-agreement en Hugging Face; el uso comercial puede estar sujeto a condiciones adicionales del acuerdo con TAIDE y NVIDIA.
- La cuantización FP4 puede degradar la calidad frente a la versión BF16, especialmente en matemáticas, código y razonamiento de largo alcance; no se han publicado evaluaciones comparativas.
- Riesgo de alucinación propio de los modelos de lenguaje; no hay datos de mitigación específicos.
- Idiomas y longitud de contexto no documentados en la ficha; no asumir cobertura multilingüe amplia.
- Compatibilidad de runtime limitada: NVFP4 requiere kernels específicos (Blackwell o backends con soporte FP4); verificar antes de integrar en producción.
- El repositorio no presenta descargas ni likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se dispone de información sobre sesgos, filtros de seguridad ni políticas de uso aceptable más allá del acuerdo de licencia.

## Enlaces

- Hugging Face: https://huggingface.co/taide/Nemotron-3-Super-TAIDE-120B-A12B-Chat-2612-NVFP4
- Modelo base: https://huggingface.co/taide/Nemotron-3-Super-TAIDE-120B-A12B-Chat-2612-BF16
- Artículo arXiv 2503.01996: https://arxiv.org/abs/2503.01996
- Artículo arXiv 2305.13860: https://arxiv.org/abs/2305.13860
