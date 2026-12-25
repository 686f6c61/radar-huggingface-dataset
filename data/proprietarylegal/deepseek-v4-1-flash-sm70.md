# ProprietaryLegal/deepseek-v4.1-flash-sm70

## Resumen

DeepSeek-V4.1-Flash SM70 es un paquete de código publicado por PLI Labs (el brazo de investigación abierta de Proprietary Legal Intelligence) que porta el checkpoint oficial `deepseek-ai/DeepSeek-V4.1-Flash` a NVIDIA Volta (V100, compute capability 7.0). El repositorio no contiene pesos: sirve el checkpoint oficial sin modificar, con pesos densos FP8 E4M3 con escalas de bloque UE8M0 de 32 × 32, 384 expertos enrutados en MXFP4, tablas Engram y KV en FP16, sobre el fork de vLLM para Volta denominado 1Cat-vLLM (hoy 1CatRT).

La relevancia del port es de infraestructura: permite ejecutar un modelo DeepSeek de cuarta generación con contexto largo en hardware Volta, que no soporta FP8 nativo ni BF16 en hardware, mediante parches de geometría MoE MXFP4 para SM70, kernels split-K específicos y un stack de decodificación que evita el FP8 software en los gathers de atención. El modelo completo se ejecutó de extremo a extremo en 12 × V100-SXM2-32GB (PP3 × TP4) y en 8 × V100 (PP2 × TP4), con 256K de contexto verificado (261.465 tokens de prompt más 256 generados) y un servidor compatible con la API de OpenAI.

El paquete está marcado como reemplazado ("superseded") por ports posteriores de diciembre de 2026 (Volta 12X y 8X AmPLIfy con NVFP4 y EXL3) y su estado congelado corresponde al 7 de octubre de 2026. La decodificación medida fue lenta, en torno a 3 tokens/s por stream, limitada por el coste de lanzamiento de kernels en modo eager.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y capas Engram; port sobre vLLM/1Cat-vLLM para SM70 (Volta) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (top-6 sobre 384 expertos enrutados; intermedio 2304, 576 expertos por rango con TP4) |
| Longitud de contexto | 256K verificado (261.465 tokens de prompt + 256 generados) |
| Tipos de cuantizacion | Pesos densos FP8 E4M3 con escalas de bloque UE8M0 32 × 32 (decuantizados a FP16 al cargar); expertos enrutados en MXFP4; KV en FP16; residual HC en BF16 software con matemática FP32 |
| Idiomas soportados | no disponible |
| Licencia | Código: Apache-2.0. Checkpoint oficial: se rige por la licencia de DeepSeek |
| Formato de pesos | No contiene pesos; sirve el checkpoint oficial en la revisión `2cba9e42aa026125f3ed06c6d98c1db82f7ca027` |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash, un transformer con mezcla de expertos que combina pesos densos cuantizados en FP8 E4M3 con escalas de bloque UE8M0 de 32 × 32, 384 expertos enrutados en MXFP4 (top-6, dimensión intermedia 2304) y tablas Engram en las capas 1 y 14, que suman 188,8 GiB y no residen en memoria de GPU. El stream residual de hiperconexión se almacena en BF16 (tipo emulado por software en Volta) con toda la aritmética en FP32; las entradas de subcapa son FP16 y las salidas de subcapa (`wo_b`, MoE) permanecen en FP32. Los registros KV son filas FP16 que reproducen exactamente los valores QAT del modelo: 512 de ventana KV y KV comprimida, y 128 de index-K.

El port introduce un paquete nuevo en `vllm/models/deepseek_v41/` con el código SM70 en `sm70/`, sin modificar los ficheros de DeepSeek-V4 de 1Cat. Los expertos MXFP4 se ejecutan con los kernels skinny QPN de 1Cat, a los que se añaden casos split-K 4/6/9/12/18 para K = 576 y K = 288; el experto compartido se suma en la combinación FP32. La decuantización de los pesos densos FP8 a FP16 al cargar es exacta para este checkpoint porque los exponentes de escala densa están en el rango −13 a −6. No se dispone de datos de entrenamiento (tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto autoregresiva con contexto largo: 256K verificado con una prueba de aguja (261.465 tokens de prompt más 256 de generación).
- Razonamiento y modelado de lenguaje de propósito general, heredados del checkpoint DeepSeek-V4.1-Flash (no se detallan capacidades específicas en la información disponible).
- Atención con KV comprimida e index-K, con ventana de 512 posiciones en FP16.
- Memoria externa Engram en las capas 1 y 14 (tablas de 188,8 GiB residentes fuera de GPU).
- Servidor compatible con la API de OpenAI, con pipeline parallelism (PP) y tensor parallelism (TP).
- Evaluación teacher-forced y comparación de volcados de tensores frente a una referencia FP32 transcrita del código `inference/` de DeepSeek.
- Soporte de tool calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente con conversaciones multi-turno de contexto muy largo: los 256K tokens de ventana verificados permiten arrastrar historiales extensos y documentos de referencia sin truncado agresivo, aunque el throughput de ~3 tokens/s por stream limita la concurrencia.
- Procesado de documentos legales largos (contratos, expedientes): encaja con el enfoque de PLI en recuperación, flujos por etapas y revisión por abogado; el contexto de 256K permite analizar expedientes completos en una sola ventana.
- Reutilización de clústeres Volta existentes: organizaciones con V100-SXM2-32GB pueden servir un modelo DeepSeek de cuarta generación sin migrar a Ampere o Hopper, usando PP3 × TP4 en 12 GPU o PP2 × TP4 en 8 GPU.
- Investigación en cuantización y kernels: el paquete incluye la referencia FP32, gemelos QAT bit-exactos, captura de tensores dorados y herramientas de comparación, útiles para validar nuevos kernels MXFP4 o FP8 en SM70.
- Validación numérica de ports: las puertas de validación (`validation/VALIDATION.md`) y el análisis de brecha NLL (`docs/NLL_GAP.md`) sirven como metodología reproducible para portar modelos cuantizados a hardware sin soporte nativo.
- Servicio de completado por lotes no interactivo: con 3 tokens/s por stream, resulta más adecuado para generación diferida o evaluación offline que para chat en tiempo real.
- Base para integrar en pipelines de CI/CD de investigación: los parches propuestos upstream (PR #1030 y #1031 sobre 1CatRT) permiten revisar, aplicar y reproducir el árbol validado (git tree `51000a0f`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento medidos son del port: decodificación de aproximadamente 3 tokens/s por stream en 12 × V100-SXM2-32GB (PP3 × TP4), limitada por el coste de lanzamiento de kernels en modo eager; 256K de contexto alcanzado con 261.465 tokens de prompt más 256 generados; y superación de las puertas numéricas frente a una referencia FP32.

## Requisitos de hardware

- VRAM: el modelo completo se ejecutó en 12 × V100-SXM2-32GB (384 GB agregados, PP3 × TP4) y en 8 × V100 (PP2 × TP4, 256 GB agregados). No se especifica el consumo por GPU.
- Las tablas Engram suman 188,8 GiB y no residen en memoria de GPU, por lo que requieren almacenamiento host (memoria del sistema o disco) con la latencia asociada.
- GPU recomendadas para este port: NVIDIA V100-SXM2-32GB (SM70) exclusivamente; el código está dirigido a compute capability 7.0.
- Hardware no Volta (A100, H100, RTX 4090): no soportado por este port; para esos casos debe usarse el checkpoint oficial con vLLM estándar.
- Opciones de despliegue: 1Cat-vLLM (fork de vLLM para Volta) con los parches del repositorio; no se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~3 tokens/s por stream en decodificación, con overhead dominante de lanzamiento de kernels en modo eager (no se reportan cifras de prefill ni de throughput agregado).

## Comparativa con modelos similares

| Modelo | Tipo de artefacto | Hardware objetivo | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| ProprietaryLegal/deepseek-v4.1-flash-sm70 | Port de código (sin pesos), sobre 1Cat-vLLM | V100 SM70 | 256K verificado | Apache-2.0 (código); licencia de DeepSeek (checkpoint) | Congelado 2026-10-07, marcado como reemplazado |
| ProprietaryLegal/Volta-12X-AmPLIfy-DeepSeek-V4.1-Flash-1214-NVFP4-12xV100-SXM2-PP3xTP4 | Port posterior, NVFP4 | 12 × V100-SXM2 | no disponible | no disponible | Versión recomendada por el autor |
| ProprietaryLegal/Volta-8X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-8xV100-SXM2-PP2xTP4 | Port posterior, EXL3 | 8 × V100-SXM2 | no disponible | no disponible | Versión recomendada por el autor |
| deepseek-ai/DeepSeek-V4.1-Flash | Checkpoint oficial | Hardware con soporte FP8/MXFP4 | no disponible | Licencia de DeepSeek | Fuente |

Comparativa frente a modelos de otro tamaño o tarea: no disponible en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es un paquete de código, parches, scripts y herramientas. Las descargas y los likes no reflejan el uso real del modelo.
- El paquete está marcado como reemplazado (superseded) y su estado no se actualizó después del 7 de octubre de 2026; para nuevos despliegues el autor remite a los ports Volta 12X AmPLIfy y Volta 8X AmPLIfy.
- Los parches upstream propuestos a 1CatRT (PR #1031 y #1030) no estaban fusionados a fecha de 25 de diciembre de 2026; aplicar el stack exige gestionar ramas y bases concretas (`2d5078372`, `3d56d9910`).
- Decodificación lenta (~3 tokens/s por stream) por el overhead de lanzamiento de kernels en modo eager; poco adecuada para chat interactivo con concurrencia.
- Las tablas Engram (188,8 GiB) no caben en GPU y dependen de memoria host, con el coste de latencia correspondiente; la model card queda truncada en este punto en la información disponible.
- Licencia dual: el código es Apache-2.0, pero el checkpoint oficial se rige por la licencia de DeepSeek, cuyos términos no se detallan en la información proporcionada; no se puede asumir uso comercial libre del modelo.
- Idiomas soportados no disponibles: no se acredita cobertura multilingüe en la documentación del port.
- Los tensores dorados de validación no se incluyen en el repositorio, lo que limita la reproducción exacta de las puertas numéricas por parte de terceros.
- Sesgos, riesgo de alucinación y limitaciones de contexto o idioma propios del modelo base: no disponible en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ProprietaryLegal/deepseek-v4.1-flash-sm70
- Checkpoint oficial: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Port recomendado (12 × V100): https://github.com/ProprietaryLegal/Volta-12X-AmPLIfy-DeepSeek-V4.1-Flash-1214-NVFP4-12xV100-SXM2-PP3xTP4
- Port recomendado (8 × V100): https://github.com/ProprietaryLegal/Volta-8X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-8xV100-SXM2-PP2xTP4
- PLI Labs: https://proprietarylegal.ai/labs.html
- Proprietary Legal Intelligence: https://proprietarylegal.ai
- 1CatRT (1CatAI): https://github.com/1CatAI/1CatRT
- PR upstream #1031: https://github.com/1CatAI/1CatRT/pull/1031
- PR upstream #1030: https://github.com/1CatAI/1CatRT/pull/1030
- PR #1021 (kernels FP8 bloque 32): https://github.com/1CatAI/1CatRT/pull/1021
- Fork 1Cat-vLLM de PLI: https://github.com/ProprietaryLegal/1Cat-vLLM
- Fork 1Cat-vLLM de Mermiges: https://github.com/Mermiges/1Cat-vLLM
- Kernels SM70 FP8 bloque 32: https://huggingface.co/ProprietaryLegal/sm70-fp8-block32-kernels
