# ZefanCai/LastKV-Qwen4-Preview

## Resumen

LastKV-Qwen4-Preview es un retrofit de post-entrenamiento del modelo Qwen/Qwen4-35B-A3B (35.000 millones de parámetros totales, 3.000 millones activos, arquitectura MoE con 30 capas GDN y 10 capas QSA) que sustituye la caché KV global de 10 capas por una única capa compartida (la capa donante 27, con 9 capas consumidoras: 3, 7, 11, 15, 19, 23, 31, 35 y 39). Lo desarrolla ZefanCai y se publica con licencia Apache-2.0.

El modelo reduce la huella de caché KV global de 20 KiB/token a 2 KiB/token en BF16 (una compresión de 10,0x, es decir, -90,0%) para contextos de hasta 1.048.576 tokens (1M), lo que en H100 80GB permite hasta 6,5x más concurrencia a 1M de contexto y 2,25x más throughput de servicio a 256K.

Es relevante porque demuestra que un retrofit de caché compartida puede mantener la capacidad de recuperación en contextos largos (99,79% en RULER Core-5 a 32K-128K frente al 100% del modelo completo), la comprensión multimodal de imagen y vídeo y el razonamiento agéntico, con una pérdida de retención inferior al 3% en los benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre backbone Qwen4-35B-A3B: 30 capas GDN + 10 capas QSA; caché KV global compartida de 10 a 1 capa (donante L27, capas consumidoras 3, 7, 11, 15, 19, 23, 31, 35, 39); atención en modo `sliding_1c` con `chunk_size = 2048` y `sink_tokens = 1024` |
| Parametros totales | 56.823.261.843 (56,8B segun metadatos del Hub; el autor indica 35B en la arquitectura del backbone) |
| Parametros activos | 3B (3.000 millones, MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) |
| Tipos de cuantizacion | No especificados en la informacion disponible; pesos publicados en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (libreria vLLM); incluye `lastkv_alphas.safetensors` para los adaptadores de proyeccion y residual con rango 128 |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen/Qwen4-35B-A3B, un transformer MoE con 30 capas GDN (estado lineal) y 10 capas QSA (atención global), con 35B parámetros totales y 3B activos. El retrofit de LastKV substituye las 10 cachés KV globales por una única caché compartida de 2 KiB/token en BF16, que la capa donante L27 aporta y las 9 capas consumidoras reutilizan mediante adaptadores de proyección dual-subespacio por cabeza y un residual gated dinámico de rango 128 (`lastkv_alphas.safetensors`, 0 bytes extra de caché KV).

La atención usa un patrón `sliding_1c` con ventana deslizante de tamaño de chunk 2048 y 1024 tokens de sink, compatible con APC (automatic prefix caching). El modelo requiere el overlay opt-in de vLLM V1 (`lastkv-patch-vllm`) que instala y revierte byte a byte la extensión de atención QSA. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional y razonamiento en contextos extensos (hasta 1M de tokens).
- Comprensión multimodal de imagen y vídeo, con pipeline `image-text-to-text`; evaluado en Video-MME (vídeo de 64 y 256 frames).
- Recuperación en contextos largos (long-context retrieval) validada en RULER Core-5.
- Razonamiento agéntico y tareas de resolución de incidencias de software (evaluado en SWE-bench-Pro con contexto de 1M).
- Soporte de despliegue en vLLM V1 con el overlay LastKV y opción de revertir la instalación.
- Compatible con prefix caching (APC-safe sliding window).
- Capacidades multilingües: no disponibles en la información del repositorio.
- No se documentan tool calling/function calling ni un modo "thinking" explícito, aunque el modelo hereda las capacidades del backbone Qwen4-35B-A3B del que deriva.

## Casos de uso

- Servicio de chat con contexto de 1M de tokens: la caché KV global reducida a 2 KiB/token y 11,2x de concurrencia a 1M permiten atender muchas más sesiones simultáneas en un H100 80GB que la versión Full-KV (1,72x), reduciendo el coste por petición en conversaciones de contexto extremo.
- Atención al cliente automatizada: conversaciones multi-turno con historial muy largo (hasta 1M tokens) con recuperación del 99,8% en RULER 32K-128K y 99,4% en 256K-512K, apto para acumular miles de mensajes sin degradar la calidad.
- Análisis de vídeo de larga duración: con Video-MME Long (256 frames) reteniendo el 98,9% del rendimiento del Full-KV, se puede desplegar en servidores con memoria limitada para resumen y búsqueda sobre grabaciones de vigilancia o material audiovisual extenso.
- Razonamiento agéntico en repositorios grandes: SWE-bench-Pro con contexto de 1M retiene el 97,0% del Full-KV, lo que permite alimentar al agente con grandes bases de código e historial de builds sin reventar la memoria KV.
- Procesamiento de documentos largos (memorias jurídicas, informes financieros, expedientes): la reducción de 20 a 2 KiB/token hace viable procesar corpora de cientos de miles de tokens por GPU y escalar el batching.
- Inferencia de bajo coste en GPU únicas: con 35B/3B activos y la caché KV comprimida, es posible atender cargas de contexto medio (128K-256K) con throughput de 1,6-2,0 k tok/s en H100 (B=30/B=44), servicio viable en clústeres pequeños.
- Búsqueda y resumen en vídeo con integración en pipelines vLLM existentes: el overlay `lastkv-patch-vllm` permite aplicar y revertir la extensión sobre una instalación de vLLM V1 estándar sin migración compleja.

## Benchmarks y rendimiento

| Benchmark | Configuracion | LastKV-Qwen4-Preview (1-KV) | Full-KV Qwen4-35B-A3B | Retencion |
|---|---|---|---|---|
| RULER (Core-5) | 32K-128K | 99,79% | 100,00% | 99,8% |
| RULER (Core-5) | 256K-512K | 99,38% | 100,00% | 99,4% |
| Video-MME (sin subtitulos) | 64f Full (2.700 preguntas) | 67,48% | 68,63% | 98,3% |
| Video-MME Long (sin subtitulos) | 256f Long (900 preguntas) | 60,44% | 61,11% | 98,9% |
| SWE-bench-Pro | Contexto 1M (51 tareas) | 62,75% | 64,71% | 97,0% |

| Metrica de servicio (H100 80GB) | LastKV-Qwen4-Preview (1-KV L27) | Full-KV Qwen4-35B-A3B | Ganancia |
|---|---|---|---|
| Cache KV QSA global (BF16) | 2 KiB/token | 20 KiB/token | 10,0x (reduccion del 90,0%) |
| Concurrencia a 1M de contexto | 11,2x | 1,72x | 6,5x |
| Throughput a 256K | 1.646,3 tok/s (B=30) | 732,7 tok/s (B=6) | 2,25x |
| Throughput a 128K | 2.067,2 tok/s (B=44) | 1.136,0 tok/s (B=12) | 1,82x |

## Requisitos de hardware

- VRAM estimada para inferencia: no se publican cifras exactas de VRAM; los parametros del repositorio son 56,8B en safetensors (tamano del repo 113,8 GB, lo que corresponde a pesos en BF16). Con 3B activos y cuantizacion de 4 bits cabria en 24-48 GB, pero no esta confirmado.
- GPU recomendadas: H100 80GB, que es la plataforma donde se reportan las cifras de throughput y concurrencia. No se documentan pruebas en A100, RTX 4090 ni otras GPU.
- Si cabe en GPU de consumo: no disponible en la informacion proporcionada; el tamano de pesos (113,8 GB en BF16) y los 35B/3B activos hacen probable que requiera cuantizacion agresiva y offloading, pero no se aportan datos.
- Opciones de despliegue: vLLM V1 con el overlay opt-in `lastkv-patch-vllm` (instalacion via `pip install -e .` y `lastkv-patch-vllm --apply`, revertible con `--revert`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: en H100 80GB, 1.646,3 tok/s a 256K con B=30 (frente a 732,7 tok/s del Full-KV a B=6, ganancia 2,25x) y 2.067,2 tok/s a 128K con B=44 (frente a 1.136,0 tok/s a B=12, ganancia 1,82x). Concurrencia a 1M: 11,2x frente a 1,72x del Full-KV (6,5x).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Notas |
|---|---|---|---|---|---|
| LastKV-Qwen4-Preview | 35B/3B activos (56,8B en metadatos) | 1M | RULER Core-5 99,79%-99,38%; Video-MME 67,48%; SWE-bench-Pro 62,75% (1M) | Apache-2.0 | Retrofits de caché KV 10,0x; requiere overlay vLLM |
| Qwen/Qwen4-35B-A3B (Full-KV) | 35B/3B activos | 1M | RULER 100%; Video-MME 68,63%; SWE-bench-Pro 64,71% | Apache-2.0 (hereda base) | Referencia del modelo; 20 KiB/token de caché KV global |
| Otros modelos MoE de contexto largo | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativas con alternativas concretas en la informacion |

## Limitaciones y advertencias

- Es una retrofitura de una sola capa donante (L27); la retención en RULER cae del 100% al 99,79% (32K-128K) y al 99,38% (256K-512K), y del 100% al 97,0%-98,9% en tareas multimodales y de SWE-bench-Pro.
- Requiere instalar un overlay personalizado sobre vLLM V1 (`lastkv-patch-vllm`); no funciona con vLLM estandar sin ese parche y no hay soporte documentado para llama.cpp, Ollama o TGI.
- No hay informacion sobre los idiomas soportados; tampoco se detalla el dataset de entrenamiento ni si hubo RLHF/DPO, por lo que no puede evaluarse sesgo ni cobertura linguistica.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; se recomienda validacion en produccion igual que con Qwen4-35B-A3B.
- Licencia Apache-2.0 permitida para uso comercial, siempre que se respete la derivacion de Qwen/Qwen4-35B-A3B.
- Solo 0 descargas y 0 likes en el Hub en el momento de la consulta, y actualizacion en la misma fecha de creacion: es un checkpoint previo (Preview) sin validacion comunitaria.
- No se documentan capacidades de tool calling ni modo "thinking" explicitos; caracteristicas dependientes del backbone no verificadas.
- Los 56,8B parametros de metadatos del Hub no coinciden con los 35B de la model card del backbone; conviene verificar el tamano real de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZefanCai/LastKV-Qwen4-Preview
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog del proyecto: https://zefancai.com/LastKV.github.io/
- Coleccion en Hugging Face: https://huggingface.co/collections/ZefanCai/lastkv
- Licencia Apache-2.0: https://opensource.org/licenses/Apache-2.0
