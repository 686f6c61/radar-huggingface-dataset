# OlegGulyaev/GigaChat3.1-10B-A1.8B

## Resumen
GigaChat 3.1 Lightning (`GigaChat3.1-10B-A1.8B`) es un modelo instructivo compacto de tipo Mixture-of-Experts (MoE) con 10.000 millones de parámetros totales y 1.800 millones activos en inferencia, desarrollado por el equipo de GigaChat (Sberbank/AI-Sage) y distribuido en este repositorio por el usuario `OlegGulyaev`. Está pensado para cargas de asistente multilingüe (ruso e inglés), razonamiento, generación de código, function calling y despliegue de producto con baja latencia.

La arquitectura emplea Multi-head Latent Attention (MLA) para comprimir la caché KV y Multi-Token Prediction (MTP) para decodificación especulativa, lo que le permite rendimientos de salida comparables a modelos densos bastante más pequeños. La versión publicada en este repositorio está cuantizada en FP8 de forma nativa, y existen variantes BF16 y GGUF en el espacio de `ai-sage`. La licencia es MIT, lo que facilita su uso comercial e integración en pipelines propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Multi-head Latent Attention (MLA) y Multi-Token Prediction (MTP); etiqueta `deepseek_v3` en transformers |
| Parametros totales | 10.000 millones (10B) |
| Parametros activos | 1.800 millones (1.8B) |
| Longitud de contexto | No disponible en la información proporcionada (etiqueta `long-context`) |
| Tipos de cuantizacion | FP8 nativo; BF16 disponible en repo separado; GGUF disponible en repo separado |
| Idiomas soportados | Ruso (`ru`) e inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (repo de 12,3 GB) |

## Arquitectura y entrenamiento
El modelo sigue un esquema MoE con 10B parámetros totales y 1,8B activos por token, lo que reduce el coste computacional frente a un denso equivalente. Sustituye la atención multi-cabeza estándar por Multi-head Latent Attention (MLA), que comprime la caché KV en una representación latente y mejora el throughput en contextos largos. Además incorpora Multi-Token Prediction (MTP), entrenado de forma conjunta, que permite decodificación especulativa o paralela en producción.

El corpus de entrenamiento de la familia GigaChat 3 abarca 10 idiomas e incluye libros, material académico, código y matemáticas, con deduplicación, filtrado de idioma y controles automáticos de calidad. Se emplearon aproximadamente 5,5 billones de tokens sintéticos, incluyendo pares pregunta-respuesta, cadenas de prompts inversos, tareas matemáticas y de programación olímpica, y tests sintéticos de código y razonamiento. La versión 3.1 amplía la cobertura en dominios duros (matemáticas, finanzas, física, ingeniería, biología, química y medicina), refuerza la validación con un pipeline interno `Revisor` (Markdown, LaTeX, formato de respuesta) y aplica validación con LLM-judge sobre datos de SFT y DPO.

El post-entrenamiento incluye una etapa completa de DPO entrenada en FP8 nativo (no cuantizada a posteriori), con cabezas MTP entrenadas durante el DPO, decaimiento exponencial de gamma en secuencias largas y ajuste del batch size y del peso de DPO. El pipeline de SFT se optimizó con sequence packing y paralelismo dinámico de secuencias.

## Capacidades
- Generación de texto conversacional en ruso e inglés.
- Razonamiento multi-paso y resolución de problemas (MMLU, BBH, SuperGPQA evaluados).
- Generación de código (HumanEval Plus evaluado).
- Matemáticas y tareas de dominio científico y técnico.
- Tool calling y function calling (etiqueta `tool-use`).
- Diálogos agénticos con llamadas a herramientas ejecutables.
- Escenarios de búsqueda y citación, interpretación de código con ficheros y personalización.
- Contexto largo (etiqueta `long-context`; longitud exacta no disponible).
- Modo MTP para decodificación especulativa y mayor throughput.
- No se declara soporte de visión ni audio.

## Casos de uso
- Asistente conversacional multilingüe ruso/inglés: el modelo está optimizado para diálogos multi-turno con calidad medida en MMLU RU (0,6803) y RUBQ (0,6646), adecuado para atención al cliente y asistentes de producto en mercados rusohablantes.
- Generación de código en producción: HumanEval Plus de 0,7317 y soporte de tool calling permiten integrarlo en pipelines de CI/CD para autocompletado, revisión de parches y generación de tests.
- Agentes con llamadas a herramientas: la etiqueta `tool-use` y los datos de entrenamiento con diálogos agénticos y llamadas ejecutables lo hacen apto para orquestadores que consultan APIs, bases de datos o buscadores.
- Búsqueda y citación documental: los datos de post-entrenamiento incluyen escenarios de search-and-citation, útil en asistentes de conocimiento corporativo que deben citar fuentes.
- Interpretación de código con ficheros: útil en herramientas de análisis estático o asistentes de IDE que deben leer varios ficheros del repositorio.
- Razonamiento matemático y científico: cobertura ampliada en matemáticas, física, química, biología y medicina, adecuada para tutores o asistentes técnicos de dominio.
- Despliegue de baja latencia en GPU única: con 1,8B activos y MTP, el modelo alcanza 3.958 tokens/s de salida en una H100 (FP8 + MTP), apto para servicios con SLA estrictos.
- Clasificación y extracción estructurada: los datos sintéticos de QA y reverse-prompt chains favorecen tareas de extracción de información y generación de JSON estructurado.

## Benchmarks y rendimiento

| Dominio | Métrica | GigaChat-3-Lightning | GigaChat-3.1-Lightning | Qwen3-1.7B-Instruct | Qwen3-4B-Instruct | SmolLM3 | gemma-3-4b-it |
|---|---|---:|---:|---:|---:|---:|---:|
| General | MMLU RU | 0,683 | 0,6803 | - | 0,597 | 0,500 | 0,519 |
| General | RUBQ | 0,652 | 0,6646 | - | 0,317 | 0,636 | 0,382 |
| General | MMLU PRO | 0,606 | 0,6176 | 0,410 | 0,685 | 0,501 | 0,410 |
| General | MMLU EN | 0,740 | 0,7298 | 0,600 | 0,708 | 0,599 | 0,594 |
| General | BBH | 0,453 | 0,5758 | 0,3317 | 0,717 | 0,416 | 0,131 |
| General | SuperGPQA | 0,273 | 0,2939 | 0,209 | 0,375 | 0,246 | 0,201 |
| Código | HumanEval Plus | 0,695 | 0,7317 | 0,628 | 0,878 | 0,701 | (no disponible) |

Rendimiento de inferencia (vLLM 0.17.1rc1.dev158+g600a039f5, concurrencia 32, 1x H100 80 GB SXM5):

| Modelo | Output tps | Total tps | TPOT | Diff vs Lightning BF16 |
|---|---:|---:|---:|---:|
| GigaChat-3.1-Lightning BF16 | 2.866 | 5.832 | 9,52 | +0,0% |
| GigaChat-3.1-Lightning BF16 + MTP | 3.346 | 6.810 | 8,25 | +16,7% |
| GigaChat-3.1-Lightning FP8 | 3.382 | 6.883 | 7,63 | +18,0% |
| GigaChat-3.1-Lightning FP8 + MTP | 3.958 | 8.054 | 6,92 | +38,1% |
| YandexGPT-5-Lite-8B | 3.081 | 6.281 | 7,62 | +7,5% |

## Requisitos de hardware
- VRAM estimada: el repositorio FP8 ocupa 12,3 GB, por lo que la inferencia en FP8 requiere en torno a 13-16 GB de VRAM incluyendo caché KV y overhead. La variante BF16 (10B parámetros) requiere del orden de 20-24 GB.
- GPU recomendadas: H100 80 GB SXM5 es la configuración medida por el autor (vLLM, concurrencia 32). A100 40/80 GB y L40S son adecuadas para FP8.
- Consumer GPU: en FP8 cabe en RTX 4090 (24 GB) con margen; en BF16 también cabe en 24 GB pero con menor margen para contexto largo. La variante GGUF permite cuantizaciones adicionales para GPUs de 12-16 GB.
- Opciones de despliegue: vLLM (medido por el autor), Text Generation Inference (etiqueta `text-generation-inference`), transformers; GGUF para llama.cpp y Ollama.
- Latencia y throughput medidos: hasta 3.958 tokens/s de salida y TPOT de 6,92 ms en H100 con FP8 + MTP a concurrencia 32.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU EN | HumanEval Plus | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GigaChat-3.1-Lightning (10B-A1.8B) | 10B totales / 1,8B activos (MoE) | no disponible (long-context) | 0,7298 | 0,7317 | MIT | HF (FP8, BF16, GGUF) |
| Qwen3-4B-Instruct | 4B densos | no disponible en la información | 0,708 | 0,878 | no disponible en la información | HF |
| SmolLM3 | no disponible en la información | no disponible en la información | 0,599 | 0,701 | no disponible en la información | HF |
| gemma-3-4b-it | 4B densos | no disponible en la información | 0,594 | no disponible | no disponible en la información | HF |

Frente a Qwen3-4B-Instruct, GigaChat 3.1 Lightning gana en MMLU RU (0,6803 vs 0,597), RUBQ (0,6646 vs 0,317), MMLU EN (0,7298 vs 0,708) y SuperGPQA (0,2939 vs 0,375 en contra); pierde claramente en HumanEval Plus (0,7317 vs 0,878) y BBH (0,5758 vs 0,717). Frente a SmolLM3 y gemma-3-4b-it, supera en todas las métricas comunes excepto RUBQ frente a SmolLM3 (0,6646 vs 0,636, donde gana ligeramente) y MMLU EN frente a gemma-3-4b-it (0,7298 vs 0,594).

## Limitaciones y advertencias
- Idiomas soportados únicamente ruso e inglés; el rendimiento en otros idiomas no está garantizado.
- La longitud exacta de contexto no se declara en la información disponible; aunque la etiqueta indica `long-context`, conviene validar el comportamiento real en ventanas muy largas.
- Riesgo de alucinación inherente a modelos de este tamaño, especialmente en dominios especializados y en tareas de citación; los datos de entrenamiento incluyen escenarios de búsqueda y citación, pero no eliminan el riesgo.
- El modelo es una versión cuantizada en FP8 publicada por un usuario tercero (`OlegGulyaev`) a partir del modelo base `ai-sage/GigaChat3-10B-A1.8B-base`; para producción conviene contrastar con los repositorios oficiales de `ai-sage` (BF16 y GGUF).
- El rendimiento medido con MTP requiere soporte específico en el motor de inferencia (vLLM con MTP habilitado); sin MTP el throughput baja aproximadamente un 17-38 % según la comparativa.
- Licencia MIT: permite uso comercial, pero conviene revisar los términos del modelo base y de los datos de entrenamiento subyacentes.
- El modelo no declara capacidades de visión ni audio; no debe usarse en tareas multimodales.
- Los benchmarks publicados son del autor del modelo; no hay validación independiente en la información disponible.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/OlegGulyaev/GigaChat3.1-10B-A1.8B
- Modelo base: https://huggingface.co/ai-sage/GigaChat3-10B-A1.8B-base
- Versión BF16: https://huggingface.co/ai-sage/GigaChat3.1-10B-A1.8B-bf16
- Versión GGUF: https://huggingface.co/ai-sage/GigaChat3.1-10B-A1.8B-GGUF
- Artículo en Habr: https://habr.com/en/companies/sberbank/articles/1014146/
- Código de benchmarks de inferencia: https://gist.github.com/chameleon-lizard/07c5fdc658da63b0fdf105ae5a752344
