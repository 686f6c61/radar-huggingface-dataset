# Trecto/Qwen4-35B-A3B-Fable-5-Coding-Distilled-BCQ-M

## Resumen

Trecto/Qwen4-35B-A3B-Fable-5-Coding-Distilled-BCQ-M es una cuantización en formato BCQ-M (no GGUF) del modelo banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF, un fine-tune destilado para código sobre Qwen4-35B-A3B (arquitectura Mixture-of-Experts con aproximadamente 35 mil millones de parámetros totales y 3 mil millones activos por token). El autor de la quantización, Trecto, parte del profesor BF16 fusionado (no vuelve a cuantizar los GGUF) para preservar la calidad del modelo original, e incorpora un LoRA de rango 32 (alpha 32) propio del fine-tune destilado.

La relevancia del modelo radica en su orientación a entornos de recursos limitados: la cuantización BCQ-M mantiene 12,43 GiB de GPU RAM residentes y alcanza entre 98,6 y 117,3 tokens por segundo en una AMD BC-250 con Vulkan, mediante el runtime PreonStar (p36). El pack está diseñado para ejecutarse con contextos largos (hasta ~160K-214K tokens con SealKV K4V2/K2V2) y soporta también entrada multimodal de imagen y texto mediante un mmproj opcional.

Los idiomas declarados son ocho (en, zh, pt, es, ja, ko, ru, ar) más la etiqueta multilingual, bajo licencia Apache 2.0. El modelo está pensado para tareas de codificación agéntica, customización de herramientas y razonamiento matemático, con una evaluación (eval6) que muestra una pérdida KL global de 0,0381 y un top-1 del 94,33% frente al profesor BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (Qwen4-MoE) |
| Parametros totales | 20.480.458.752 (pesos según metadatos del Hub); el nombre del modelo indica 35B totales y 3B activos |
| Parametros activos | 3 mil millones (A3B, según nomenclatura) |
| Longitud de contexto | Hasta ~160K con SealKV K4V2; ~214K con K2V2; ~131K con cuantización Q4/Q4 (MTP apagado); contexto seguro en BC-250 de 16 GB |
| Tipos de cuantizacion | BCQ-M (nativo, no GGUF); también disponibles los packs BCQ-S y GGUF de referencia; opcional Q8_0 para PLE y q6r/q8r para visión |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | BCQ-M nativo (tur… no disponible en el nombre: safetensors por capas en experts/, trunk, head, mtp y ple/ple_ngram_q8_0.gguf opcional); también GGUF de referencia en el modelo base |

## Arquitectura y entrenamiento

La arquitectura base es un transformer Mixture-of-Experts Qwen4-MoE con 35B parámetros totales y 3B activos por token. El modelo procede de un fine-tune destilado para código (Fable-5) del modelo Qwen4-35B-A3B, construido con un LoRA de rango 32 y alpha 32 sobre el BF16 fusionado. Los datos concretos de entrenamiento (tokens totales, composición del dataset, métodos RLHF/DPO) no están disponibles en la información proporcionada.

La cuantización BCQ-M se aplica desde el BF16 tal cual, sin partir de los GGUF preexistentes, para mantener la fidelidad del profesor. Incluye una cabeza de salida (lm_head) con 72.700 filas "calientes" en q8r (99,5% de la masa evaluada y de un corpus de 20 idiomas de Wikipedia) y 175.620 filas "frías" en nf4b. Asimismo incorpora un MTP (multi-token prediction) de Qwen actualizado a 2026-12-07, que mejora el rendimiento en un 4% respecto a la versión original, aunque la métrica de aceptación de borradores (1,97 tokens aceptados por verificación) es inferior a la del modelo base (2,81), ya que la cabeza MTP no fue reentrenada para el LoRA. Para contexto largo emplea el esquema SealKV (K4V2, K2V2 o Q4/Q4) que comparte el runtime PreonStar.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto largo (hasta ~160K con SealKV K4V2).
- Programación y código agéntico (fine-tune destilado específico para coding).
- Razonamiento matemático y evaluación tipo math (dominio evaluado con KL 0,0400).
- Soporte de tool calling y function calling (dominio tools con top-1 97,90%).
- Capacidades de agente y razonamiento multi-paso (agentic):
  dominio agentic_code evaluado con top-1 94,12%.
- Multilingüe: en, zh, pt, es, ja, ko, ru, ar y categoría multilingual.
- Visión: pipeline image-text-to-text; mmproj BCQ nativo q6r (338 MiB) o q8r (444 MiB), también GGUF mmproj.
- Dominio de chat conversacional (evaluado con KL 0,0488).
- Modo MTP (multi-token prediction) opcional para acelerar decodificación (borrador 5, margen 1,0).
- PLE (Positional-encoded embedding) con opción Q8_0 (20,27 GiB mmap en host).

## Casos de uso

- Programación asistida en producción: el modelo está específicamente destilado para código y sus métricas en agentic_code (top-1 94,12%, KL 0,0288) permiten integrarlo en flujos de generación de código, revisión de parches y completado de funciones en IDE.
- Agentes autónomos de código: su soporte de tool calling (top-1 97,90% en tools) y razonamiento multi-paso lo hacen apto para agentes que consultan APIs, ejecutan comandos y encadenan acciones en pipelines de CI/CD.
- Razonamiento matemático y análisis: el dominio math (PPL 1,689, KL 0,0400) habilita usos de resolución de problemas matemáticos, verificación de cálculos y tutoría técnica en castellano o inglés.
- Procesamiento de contexto largo: con SealKV K4V2 y ~160K tokens de ventana segura en BC-250, se puede aplicar a análisis de documentación extensa, revisión de repositorios completos o auditoría de especificaciones.
- Asistencia de visión en entornos de bajo presupuesto: el mmproj q6r (338 MiB, 42% más pequeño que el GGUF equivalente, ~2x más rápido en codificación de imágenes) permite describir capturas de código, diagramas o datos tabulares en GPUs de gama baja.
- Chatbot multilingüe para equipos técnicos: soporta ocho idiomas y es apto para asistentes de atención técnica o documentación en español, portugués, chino, alemán… (no disponible) y árabe.
- Uso en equipos con GPU AMD BC-250: 12,43 GiB residentes y 98,6–117,3 t/s de decodificación lo permiten como servidor local en hardware de consumo de segunda mano con Vulkan y PreonStar.

## Benchmarks y rendimiento

| Dominio | Tokens | BF16 PPL | BCQ-M PPL | KL | Top-1 | Top-5 | BCQ-S KL |
|---|---:|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,362 | 1,358 | 0,0164 | 97,90% | 99,98% | 0,0200 |
| agentic_code | 10.013 | 2,221 | 2,221 | 0,0288 | 94,12% | 99,84% | 0,0345 |
| math | 14.916 | 1,699 | 1,689 | 0,0400 | 95,82% | 99,92% | 0,0442 |
| chat | 17.080 | 2,848 | 2,868 | 0,0488 | 92,04% | 99,88% | 0,0631 |
| All assistant tokens | 47.398 | 2,112 | 2,113 | 0,0381 | 94,33% | 99,89% | 0,0462 |

La comprobación con GPTQ arroja 0,0971 KLD y 89,7% top-1 (BCQ-S: 0,1062 y 88,8%). No se midió eval6 en el runtime p36 de este build (en el modelo base fue 0,0539 frente a 0,0531 en torch) ni la comprobación de cabeza multilingüe.

Velocidad en AMD BC-250 (p36-bench, 128 tokens, PreonStar b329f43, Q8_0 PLE, 2026-12-17):

| Decodificación | Qwen4-35B-A3B-BCQ-M | Fable BCQ-M |
|---|---:|---:|
| MTP apagado, 2K | 100,1 t/s (mediana de 3, sesión anterior) | 98,6–99,5 t/s |
| MTP encendido, 2K | 124,4–125,3 t/s | 113,9–117,3 t/s |
| MTP encendido, media 2K/4K/6K/8K | 130,1–130,2 t/s | 113,6–116,4 t/s |
| Borradores aceptados por verificación | 2,81 | 1,97 |

La v3.0 del card muestra 158,9–159,2 t/s con MTP a 2K, pero es un único contexto y un único prompt; no se midió en los cuatro contextos anteriores. El MTP head original daba 111,0 t/s de media y la actualización de Qwen a 2026-12-07 da 115,0 t/s (+4%).

## Requisitos de hardware

- VRAM estimada: 12,43 GiB residentes en GPU (BCQ-M) para ejecución con contextos seguros dentro de 16 GB.
- GPU recomendadas: AMD BC-250 (entorno de referencia); para GPUs NVIDIA/AMD de gama alta no hay datos de benchmarks en esta información, pero el modelo es compatible con Vulkan mediante PreonStar.
- Cabe en GPU de consumo: sí, en BC-250 con 16 GB; el uso en otras tarjetas de consumo (RTX 4090, etc.) no está cuantificado en la información disponible.
- Opciones de despliegue: PreonStar (p36-server, Vulkan; commit mínimo `4882b3d` para bucketed head y `9c7d94e` para Q8_0 PLE). No se menciona vLLM, llama.cpp, Ollama ni TGI para el formato BCQ-M; los GGUF del modelo base sí podrían usarse con runtimes GGUF, pero no hay datos de rendimiento en esta información.
- Latencia y throughput estimados: decodificación 98,6–117,3 t/s en BC-250 (MTP apagado/encendido), 113,6–116,4 t/s de media en cuatro contextos (2K–8K) con MTP.
- Memoria adicional: PLE Q8_0 opcional usa 20,27 GiB de mmap en host RAM; mmproj de visión q6r 338 MiB o q8r 444 MiB.
- Requisito de compilación: compilador con soporte `make -j$(nproc)` para PreonStar; Vulkan activado (`--vulkan`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Trecto/Qwen4-35B-A3B-Fable-5-Coding-Distilled-BCQ-M | 20,48B (pesos Hub); nomenclatura A3B (3B activos) | ~160K SealKV K4V2 / ~214K K2V2 | 94,33% top-1; KL 0,0381; PPL 2,113 (eval6 frente a BF16) | Apache 2.0 | Hugging Face |
| banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF | no disponible | no disponible | no disponible | no disponible en esta información | Hugging Face (modelo base, GGUF) |
| Trecto/Qwen4-35B-A3B-BCQ-M | 35B/A3B nominales (base) | hasta ~160K en BC-250 (según card) | 100,1 t/s MTP off; 124,4–125,3 t/s MTP on (2K); MTP aceptación 2,81 | Apache 2.0 | Hugging Face |
| Trecto/Qwen4-35B-A3B-BCQ-S v3.0 | 35B/A3B nominales (base) | no disponible | 158,9–159,2 t/s con MTP a 2K | Apache 2.0 | Hugging Face |

No se dispone de comparativas con modelos comerciales o de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- Formato propietario: BCQ-M solo se ejecuta en el runtime PreonStar (p36), no en vLLM, llama.cpp, Ollama ni similares. La portabilidad a otros ecosistemas es nula sin conversión.
- Dependencia de commits concretos: el bucketed head requiere PreonStar `4882b3d`+ y el Q8_0 PLE requiere `9c7d94e`+. Versiones anteriores darán errores o degradación.
- Sesgos: no se documentan sesgos específicos en la información proporcionada; los sesgos del modelo base Qwen4 y del fine-tune no están evaluados en este pack.
- Riesgo de alucinación: no se reportan métricas de fidelidad factual (no hay datos de TruthfulQA ni similares); la evaluación eval6 mide PPL/KL frente al profesor BF16, no la veracidad del contenido.
- Limitación multilingüe: aunque se declaran ocho idiomas y la etiqueta multilingual, el autor indica que la comprobación de cabeza multilingüe no se ha medido en este build. El head con filas "calientes" q8r se basó en un corpus de 20 idiomas de Wikipedia, pero la evaluación real en esos idiomas no está disponibles en la información.
- Rendimiento MTP reducido: la cabeza MTP no fue reentrenada para el LoRA, por lo que la tasa de aceptación de borradores baja de 2,81 a 1,97; el modelo es más lento con MTP que el base. Además, las cifras de 158,9–159,2 t/s de la v3.0 no son comparables: se midieron en un único contexto y prompt.
- Contexto largo: los valores ~160K/214K/131K son cotas de "contexto seguro" estimadas para 16 GB en BC-250, no verificadas en producción ni en todos los dominios.
- Restricciones comerciales: la licencia Apache 2.0 permite uso comercial, pero el uso de BCQ-M requiere el runtime PreonStar cuyo licenciamiento/estado no se detalla en esta información.
- Calidad de producción: no se evalúa seguridad, sesgos ni robustez adversarial; no hay garantías de rendimiento fuera de los dominios medidos (tools, agentic_code, math, chat).
- Tamaño de repo: 48,1 GB en el Hub; descargar sólo los ficheros necesarios (excluyendo `ple/*` o `vision/*`) con `--exclude` para no duplicar.

## Enlaces

- Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-Fable-5-Coding-Distilled-BCQ-M
- Modelo base (GGUF): https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Runtime PreonStar (p36): https://github.com/Trecto34/PreonStar
- Qwen4-35B-A3B-BCQ-M (cabeza byte-idéntica): https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ-M
- Otros enlaces (papers, blogs, demos): no disponibles en la información proporcionada.
