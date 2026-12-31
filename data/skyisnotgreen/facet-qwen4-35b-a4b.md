# SkyIsNotGreen/Facet-Qwen4-35B-A4B

## Resumen

Facet-Qwen4-35B-A4B es una versión cuantizada con criterio de importancia del modelo MoE Qwen4-35B-A3B (en su checkpoint FP8) publicado por el usuario SkyIsNotGreen. No se trata de un modelo entrenado desde cero, sino de un paquete GGUF optimizado para ejecutarse en Strata (fork `strata-facet`) o, como alternativa, en llama.cpp/Loom. La receta "Facet" aplica cuantización IQ2/IQ3 por grupos a los expertos, mantiene el cuerpo principal en Q6_K y conserva la cabeza MTP oficial, la tabla PLE de n-gramas como shard separado (10,56 GB) y el torre de visión F16 como proyector independiente (0,90 GB).

El modelo conserva la arquitectura MoE del Qwen4-35B-A3B pero eleva los expertos activos por token de 8 a 12 (configuración A4B, aproximadamente 4B de parámetros activos, +0,503B respecto al top-8 original), según se detalla en los metadatos del GGUF. Se publica en dos puntos de calidad: un cuerpo "small" de 12,85 GB (paquete total de 24,31 GB) y un cuerpo "D3 quality" de 15,00 GB (paquete de 26,46 GB), ambos compartiendo la misma tabla PLE y proyector.

Su relevancia actual reside en demostrar que un MoE multimodal de 35,9B parámetros totales puede servirse con ventana de 1M tokens en una única tarjeta de consumo (perfil verificado de 10,40 GiB de VRAM en RX 7900 XT con caché de expertos limitada a 5376 slots), con rendimiento en razonamiento matemático y visión cercano al modelo base, a costa de una dependencia fuerte de un runtime específico (Strata) para obtener el máximo partido.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mezcla de Expertos) derivada de Qwen4, con cabeza MTP y tabla PLE de n-gramas; torre de visión multimodal |
| Parametros totales | 35.896.231.808 (35,9B) según metadatos del Hub |
| Parametros activos | ~4B (configuración A4B, 12 expertos/token; +0,503B sobre el top-8 base) |
| Longitud de contexto | 1M tokens (según la model card; perfil de 32K KV int8 en el perfil de 12 GB) |
| Tipos de cuantizacion | IQ2_S, IQ2_XS, IQ3_S, IQ3_XXS para expertos; Q6_K para cuerpo compartido y denso; Q8_0 para hyper-connections; Q4_K para cabeza MTP (Q8_0 en la variante small); Q4_0_G128 para la tabla PLE |
| Idiomas soportados | inglés y chino (en, zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible; el repositorio solo distribuye GGUF) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen/Qwen4-35B-A3B-FP8 y mantiene su arquitectura MoE con cabeza MTP (Multi-Token Prediction) y una tabla PLE (n-gramas) de 10,56 GB que se distribuye como shard independiente en el host. La innovación central de la receta Facet es la cuantización sensible a la importancia: los expertos gate/up se cuantizan en IQ2_S o IQ3_S según su profundidad, los down en IQ3_XXS, el cuerpo compartido y denso en Q6_K, las hyper-connections en Q8_0 y la cabeza MTP en Q4_K (o Q8_0 en el punto small). El paquete incluye además el adaptador de bucle opcional a T=2.

No hay entrenamiento nuevo documentado en la información disponible: se trata de un proceso de cuantización y reempaquetado del modelo base. El autor indica que los metadatos del GGUF fijan `expert_used_count` por capa a 12, y que la sobrescritura escalar `--override-kv qwen4exp.expert_used_count=int:8` no revierte esos archivos. El soporte de visión proviene del torre F16 del modelo base, servido como proyector separado.

## Capacidades

- Generación de texto conversacional multilingüe en inglés y chino.
- Razonamiento matemático avanzado: el punto D3 puntúa 23/30 en AIME-30 y 98/100 en MATH-500-100.
- Razonamiento científico de nivel doctoral: 176/198 en GPQA-198 con Strata.
- Seguimiento de instrucciones: 448/467 efectivos en IFEval.
- Capacidad multimodal: el paquete incluye torre de visión F16 y servidor de imágenes (lector CPU `strata-vision`); 137/150 en Vision150 en el punto D3.
- Decodificación especulativa mediante la cabeza MTP in-file (MTP spec 8 en las evaluaciones D3).
- Ventana de contexto extensa: 1M tokens en una sola tarjeta según la model card, con recuperación de largo contexto evaluada en el punto small.
- Compatibilidad con `endpoints_compatible` (tags del Hub) aunque el runtime recomendado es Strata.

## Casos de uso

- Inferencia local de razonamiento matemático en una única GPU de consumo: el perfil de 12 GB con `--expert-cache 5376` ocupa 10,40 GiB de VRAM y ofrece 1835 tok/s de prefill a 4K y 92,6 tok/s de decodificación en prompts largos, suficiente para resolvedores de problemas tipo AIME o MATH en estaciones de trabajo con RX 7900 XT.
- Asistente de código y documentación técnica en inglés/chino: el modelo conserva 86/100 en reasoning100 y 448/467 en IFEval, lo que permite integrarlo en un flujo de revisión de parches o generación de documentación en repos bilingües.
- Procesamiento de documentos de gran extensión: la ventana de 1M tokens y el perfil de KV int8 a 32K permiten resumir o extraer información de libros y expedientes completos sin troceado agresivo, con la recuperación de largo contexto verificada en el punto small.
- Análisis de imágenes con informes textuales: la torre de visión F16 y el proyector separado permiten clasificar o describir capturas, diagramas o documentos escaneados; Vision150 con 137/150 en D3 sitúa la fiabilidad en una franja útil para tareas de triaje visual.
- Despliegue en entornos con GPU AMD mediante ROCm/HIP: Strata gfx1100 está verificado en hardware real con `./strata-setup`, y el perfil de caché de expertos acotada limita el intercambio host-GPU con VmHWM de ~11,3 GiB usando `--mmap-experts`.
- Evaluación comparativa de métodos de cuantización: investigador que quiera reproducir la receta Facet frente a cuantizaciones convencionales del mismo base dispone de protocolo strong-gate y resultados crudos en el repositorio GitHub, lo que permite validar el compromiso calidad/tamaño en hardware de consumo.
- Servicio de chat en endpoints compatibles en plataformas x86 con CPU: el runtime de respaldo Loom (llama.cpp) incluye paquetes Linux y Windows CPU, lo que permite servir el modelo sin GPU para tareas de baja concurrencia o pruebas de integración.

## Benchmarks y rendimiento

| Prueba | Punto small | Punto D3 (quality, Strata) |
|---|---|---|
| AIME-30 | 20/30 | 23/30 |
| AIME-30, Strata pantalla 32K | 21/30 con 0 caps | no disponible |
| GPQA-198 | 160/198 | 176/198 |
| MATH-500-100 | no disponible | 98/100 |
| reasoning100 | no disponible | 86/100 |
| IFEval | no disponible | 448/467 efectivos |
| Vision150 | 143/150 | 137/150 |
| WikiText-2 test PPL (200×512) | 7,6044 | 7,3003 |
| HS1000 | 80,3% | 82,2% |
| Cuerpo / paquete en disco | 12,85 GB / 24,31 GB | 15,00 GB / 26,46 GB |

El resto de números de la model card (12,85/15,00 GB de cuerpo, 24,31/26,46 GB de paquete, 7,6044/7,3003 de PPL, 80,3/82,2% HS1000) corresponde a la misma presentación resumida. No se han publicado comparativas directas con otras cuantizaciones del mismo base en la información disponible.

## Requisitos de hardware

- VRAM estimada: cuerpo small 12,85 GB + PLE 10,56 GB + proyector 0,90 GB; con `--expert-cache 5376` y KV int8 a 32K el residente GPU es de 10.650 MiB (10,40 GiB), según el perfil verificado en RX 7900 XT.
- GPU recomendadas: RX 7900 XT (gfx1100, ROCm/HIP, verificado oficialmente); CUDA y macOS se compilan desde el tag de Loom, sin mediciones publicadas.
- Consumer GPU: cabe en tarjetas de 12 GB con el perfil de caché de expertos y `--mmap-experts` (VmHWM ~11,3 GiB en host); no se detallan cifras para tarjetas de 8 GB o menos.
- Despliegue: Strata `strata-facet` (runtime recomendado, `./strata-setup`), Loom v1.0.1 (respaldo basado en llama.cpp, paquetes Linux ROCm gfx1100, Linux CPU y Windows CPU) y llama.cpp con la variante Loom; vLLM/Ollama no aparecen en la documentación.
- Rendimiento: 1835 tok/s de prefill a 4K y 92,6 tok/s de decodificación en prompt largo (46 tokens) en el perfil de 12 GB; 176-192 tok/s en decodificación larga con el punto small en Strata sobre RX 7900 XT.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Facet-Qwen4-35B-A4B (small/D3) | 35,9B totales / ~4B activos | 1M | Apache-2.0 | GGUF en Hub; Strata y Loom | Cuantización Facet del Qwen4-35B-A3B-FP8; 12 expertos/token |
| Qwen4-35B-A3B-FP8 (base) | 35,9B / ~3,5B activos (top-8) | no disponible | Apache-2.0 | FP8 en Hub | Punto de partida; requiere FP8 y mayor memoria |
| Cuantizaciones GGUF estándar del mismo base | 35,9B / top-8 | según runtime | Apache-2.0 | GGUF | Sin tabla PLE separada ni escalado a 12 expertos; no se publican números comparativos en la información disponible |

No se han publicado resultados de benchmarks de terceros ni comparaciones con otros modelos de 35B MoE en la información disponible.

## Limitaciones y advertencias

- Idiomas: solo inglés y chino declarados; el uso en castellano u otras lenguas no está evaluado.
- Licencia Apache-2.0 en el modelo derivado; conviene verificar la licencia del modelo base Qwen4 antes de uso comercial en producción, ya que la información disponible no incluye el texto de la licencia del base más allá del tag.
- Dependencia de runtime: el comportamiento óptimo (tabla PLE `Q4_0_G128`, MTP in-file, perfil de caché de expertos) requiere Strata `strata-facet`; Loom/llama.cpp es respaldo y puede diferir en latencia y en la gestión de la tabla PLE.
- Metadatos fijados a 12 expertos/token: la sobrescritura escalar a 8 no surte efecto en estos GGUF; quien necesite top-8 debe reconstruir o usar el modelo base.
- Riesgo de alucinación estándar en modelos de 4B activos: los resultados de GPQA y AIME muestran errores sustanciales (por ejemplo, 23/30 en AIME-30), por lo que no son aptos como oráculo sin verificación en dominios matemáticos.
- El perfil de 12 GB implica intercambio de expertos entre host y GPU; con prompts muy largos o concurrencia alta la latencia puede degradarse respecto a las cifras de un solo hilo reportadas.
- Las evaluaciones D3 se han realizado con decodificación especulativa MTP (spec 8) y top-12; desactivar MTP o cambiar el número de expertos puede alterar los resultados.
- El paquete ocupa 24,31-26,46 GB en disco: el requisito de almacenamiento del host es notable incluso si la VRAM es de 12 GB.

## Enlaces

- Hugging Face: https://huggingface.co/SkyIsNotGreen/Facet-Qwen4-35B-A4B
- Discusiones: https://huggingface.co/SkyIsNotGreen/Facet-Qwen4-35B-A4B/discussions
- Repositorio Facet (método y resultados crudos): https://github.com/sky-is-green/Facet
- Método: https://github.com/sky-is-green/Facet/blob/main/docs/method.md
- Evaluaciones: https://github.com/sky-is-green/Facet/blob/main/docs/evals.md
- Protocolo strong-gate: https://github.com/sky-is-green/Facet/blob/main/docs/strong-gate.md
- Runtime de 12 GB: https://github.com/sky-is-green/Facet/blob/main/docs/runtime.md
- Strata runtime (recomendado): https://github.com/sky-is-green/Strata/tree/strata-facet
- Setup Strata Facet: https://github.com/sky-is-green/Strata/blob/strata-facet/docs/FACET.md
- Loom v1.0.1 (respaldo llama.cpp): https://github.com/sky-is-green/loom-llama.cpp/releases/tag/loom-v1.0.1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
