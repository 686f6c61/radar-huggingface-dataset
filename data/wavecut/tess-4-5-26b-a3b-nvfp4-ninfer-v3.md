# WaveCut/Tess-4.5-26B-A3B-NVFP4-NInfer-v3

## Resumen

Tess-4.5-26B-A3B-NVFP4-NInfer-v3 es un artefacto cuantizado en formato `.ninfer` (v3) del modelo Tess-4.5-26B-A3B, un fine-tune orientado a agentes y programación desarrollado por Migel Tissera sobre Inkling 2 Mini de Thinking Machines (26,4B parámetros totales, 3,4B activos por token). Lo publica WaveCut y empaqueta en un único archivo el modelo base, su torre de visión, el drafter DSpark y el drafter DFlash2 de incoai, todo ello derivado del GGUF NVFP4 del autor.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino un artefacto de despliegue muy específico: requiere NInfer-all (fork de NInfer mantenido por WaveCut) y no funciona con NInfer upstream. Incluye decodificación especulativa (drafting) con dos drafters alternativos y soporte multimodal imagen-texto, lo que lo hace interesante para evaluar despliegues locales de modelos MoE cuantizados con visión y razonamiento agéntico.

La arquitectura es un transformer con mezcla de expertos (MoE) y mecanismo de *looped transformer*: 24 capas almacenadas que se ejecutan como 48 visitas, con las capas centrales (6-17) recorridas tres veces. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con looped transformer (24 capas almacenadas, 48 visitas; capas 6-17 ejecutadas 3 veces) |
| Parametros totales | 26,4B (modelo base Tess-4.5-26B-A3B) |
| Parametros activos | 3,4B por token |
| Longitud de contexto | 65.536 tokens (configurado con `--max-context 65536` en el ejemplo de ejecución) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados capas 0-19), Q8_0 (atención, head, token table, expertos capas 20-23, torre de visión), FP32 (router, convoluciones, controladores de loop, normas), BF16 (proyección de parches, tablas Markov), IQ4_NL (drafter DSpark), Q8_G32 (drafter DFlash2) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v3 (archivo único de 17,7 GiB); derivado de GGUF NVFP4 |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de Inkling 2 Mini de Thinking Machines, con 26,4B parámetros totales y 3,4B activos por token. La arquitectura combina MoE con *looped transformer*: el modelo almacena 24 capas pero ejecuta 48 visitas, repitiendo tres veces las capas centrales 6-17. Este diseño de reutilización de capas reduce el número de parámetros almacenados manteniendo profundidad efectiva.

La cuantización del artefacto es heterogénea por componente: los expertos enrutados de las capas 0-19 están en NVFP4; la atención, el head, la tabla de tokens y los expertos de las capas 20-23 en Q8_0; el router, las convoluciones, los controladores de loop y las normas en FP32. La torre de visión es Q8_0 (346 MB frente a 642 MB en BF16) y proviene de `mmproj-Inkling-2-Mini-Q8_0.gguf` de ggml-org, siendo idéntica tensor a tensor a la del modelo base. Incluye dos drafters para decodificación especulativa: DSpark (re-cuantizado a IQ4_NL, 373 MB frente a 749 MB en BF16) y DFlash2 de incoai (Q8_G32, BF16 en convoluciones y codebooks).

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO. El archivo `.ninfer` resultante ocupa 18.995.885.056 bytes (17,7 GiB) y contiene 1.246 objetos: 856 FP32, 246 Q8_0, 48 BF16, 40 NVFP4, 36 Q8_G32 y 15 IQ4_NL.

## Capacidades

- Generación de texto y razonamiento (etiquetas think para modo de pensamiento).
- Generación de código y tareas de programación agéntica (el modelo base es un fine-tune de *agentic-coding*).
- Capacidad multimodal imagen-texto: torre de visión Q8_0 integrada en el mismo archivo.
- Soporte de tool calling / function calling (tag explícito en el modelo).
- Soporte de agentes y razonamiento multi-paso.
- Decodificación especulativa con dos drafters seleccionables (DSpark por defecto, DFlash2 con `--spec dflash2 --draft-min-p 0.5`, o desactivada con `--spec none`).
- Capacidades multilingües limitadas: solo inglés declarado.

## Casos de uso

- Asistente de programación en local: el modelo está afinado para *agentic-coding* y soporta tool calling, por lo que puede integrarse en flujos de edición de código con acceso a herramientas y ejecución multi-paso, con 65.536 tokens de contexto para manejar repositorios medianos.
- Automatización de tareas con visión: al incluir torre de visión en el mismo archivo, puede procesar capturas de pantalla, diagramas o imágenes de documentación junto a texto, útil para agentes que interpretan interfaces o documentos escaneados.
- Razonamiento agéntico multi-paso con decodificación especulativa: los drafters DSpark y DFlash2 aceleran la generación en cargas de un solo request, adecuado para pipelines donde la latencia por token importa y hay poca concurrencia.
- Servidor compatible con OpenAI y Anthropic: el binario `ninfer-serve` expone ambos protocolos en el puerto 8080, lo que permite sustituir endpoints de API en aplicaciones existentes sin reescribir el cliente.
- Evaluación de cuantización NVFP4 en GPUs NVIDIA: el artefacto permite medir el impacto de NVFP4 en expertos enrutados frente a Q8_0 en atención, útil para investigar compromisos de calidad y memoria en MoE.
- Despliegue en contenedor reproducible: la imagen Docker `ghcr.io/iamwavecut/ninfer-all` (cuda13.4 o cuda12.9 para Tesla V100) facilita entornos reproducibles para pruebas de integración.
- Investigación sobre looped transformers: la arquitectura de 24 capas ejecutadas como 48 visitas permite estudiar el efecto de la reutilización de capas en tareas de razonamiento y código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 17,7 GiB; con overhead de contexto y KV cache a 65.536 tokens se requiere previsiblemente más de 20 GB de VRAM, aunque no se proporciona una cifra exacta en la información disponible.
- GPU recomendadas: NVIDIA con soporte CUDA; la imagen Docker ofrece variantes `cuda13.4` y `cuda12.9` (esta última para Tesla V100). No se especifican modelos concretos como A100, H100 o RTX 4090 en la información disponible.
- Cabe en GPU consumer: no disponible (no se confirma ni descarta en la documentación).
- Opciones de despliegue: exclusivamente NInfer-all (fork `iamwavecut/ninfer-all`, release `2026-11-27.5` o posterior), mediante binario `ninfer-serve` o imagen Docker `ghcr.io/iamwavecut/ninfer-all`. NInfer upstream rechaza el archivo.
- Latencia y throughput estimados: no disponibles. Se menciona que DSpark hace drafting mientras se ejecuta un único request, lo que sugiere optimización para baja concurrencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tess-4.5-26B-A3B-NVFP4-NInfer-v3 | 26,4B totales / 3,4B activos | 65.536 | Apache 2.0 | Solo NInfer-all |
| Inkling 2 Mini (base) | 26,4B totales / 3,4B activos (según el modelo derivado) | no disponible | no disponible | Hugging Face (thinkingmachines/Inkling-2-Mini) |
| Tess-4.5-26B-A3B (base de este artefacto) | 26,4B totales / 3,4B activos | no disponible | Apache 2.0 | Hugging Face (migtissera/Tess-4.5-26B-A3B) |
| Tess-4.5-26B-A3B-GGUF | 26,4B totales / 3,4B activos | no disponible | Apache 2.0 | Hugging Face (migtissera/Tess-4.5-26B-A3B-GGUF) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Dependencia fuerte de un fork: el artefacto solo funciona con NInfer-all; NInfer upstream lo rechaza. Esto implica riesgo de mantenimiento si el fork deja de actualizarse (el autor declara que paga las GPU de su bolsillo y busca patrocinadores).
- Idioma: solo inglés declarado; el rendimiento en castellano u otros idiomas no está garantizado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente al modelo base en BF16 ni frente a otras cuantizaciones.
- Cuantización agresiva: los expertos enrutados están en NVFP4, lo que puede degradar la calidad en tareas sensibles respecto al modelo original; no se documenta la pérdida.
- Riesgo de alucinación: no se documenta evaluación de factualidad ni tasas de alucinación.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia de NInfer-all y de sus releases puede condicionar el soporte en producción.
- Compatibilidad de hardware: requiere GPU NVIDIA; no se menciona soporte para ROCm, Apple Silicon ni CPU.
- El modelo base es un fine-tune de terceros (Inkling 2 Mini de Thinking Machines) y la torre de visión proviene de un artefacto de ggml-org; las condiciones de esos componentes deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-NVFP4-NInfer-v3
- Modelo base: https://huggingface.co/migtissera/Tess-4.5-26B-A3B
- GGUF del autor: https://huggingface.co/migtissera/Tess-4.5-26B-A3B-GGUF
- Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- DFlash2 de incoai: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Release compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Release mínima: https://github.com/iamwavecut/ninfer-all/tree/2026-11-27.5
- Contacto del autor: https://selit.ski/#contact
