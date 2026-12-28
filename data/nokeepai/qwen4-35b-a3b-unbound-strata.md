# nokeepai/Qwen4-35B-A3B-Unbound-Strata

## Resumen

Qwen4-35B-A3B-Unbound-Strata es una conversión cuantizada en formato propio Strata del modelo Qwen4-35B-A3B-Unbound v2.0, publicado por nokeep labs (repositorio `nokeepai`). Se trata de un modelo MoE multimodal (pipeline `image-text-to-text`) derivado del checkpoint BF16 verificado de la misma familia, con pesos en tres niveles de precisión (Compact de 10,70 GiB, Balanced de 21,08 GiB y Ultra de 26,15 GiB) más una cabeza de decodificación especulativa MTP de 0,35 GiB.

El modelo resuelve el problema de desplegar un MoE de ~35B de parámetros totales con ~3B activos en hardware limitado, manteniendo intactas las tablas PLE (embeddings posicionales), el encoder de visión y el tokenizador originales en una distribución autocontenida que no depende del repositorio BF16. La variant Unbound se caracteriza por un ajuste de alineación orientado a bajo rechazo, con advertencia explícita del autor de que responde a instrucciones sensibles o dañinas.

Es relevante ahora por su despliegue masivo (más de 300.000 descargas y 85 likes en menos de tres semanas desde su publicación el 7 de diciembre de 2026), su licencia Apache 2.0 con NOTICE y su velocidad verificada de 63,6 tokens/s en el runtime Strata.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) multimodal; "35B-A3B" indica ~35B totales y ~3B activos segun la nomenclatura; sin detalle del transformer subyacente en la informacion disponible |
| Parametros totales | 20.480.395.008 (~20,5B) segun metadatos del Hub; la nomenclatura del modelo indica 35B |
| Parametros activos | ~3B (indicado por el sufijo "A3B"; cifra exacta no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Tiers propietarios Strata: Compact (10,70 GiB), Balanced (21,08 GiB), Ultra (26,15 GiB); tablas PLE en Q4 y Q8_0; version GGUF hermana en el rango 23,8-55,9 GiB |
| Idiomas soportados | Ingles, chino y multilingue (verificacion en vivo en ingles, aleman y japones); lista completa no disponible |
| Licencia | Apache 2.0 con NOTICE adicional (seccion 4(d) de Apache 2.0) |
| Formato de pesos | Strata (formato propietario de nokeep labs) + GGUF para PLE, Vision y tokenizer; repositorio hermano en BF16 y GGUF |

## Arquitectura y entrenamiento

La model card describe una arquitectura de mezcla de expertos (MoE) con capacidades multimodales (pipeline `image-text-to-text`), con el identificador "35B-A3B" que indica 35.000 millones de parámetros totales y 3.000 millones activos por token. Los metadatos del Hub, sin embargo, registran 20.480.395.008 parámetros en los pesos completos, una discrepancia que no se explica en la información disponible. El modelo mantiene componentes específicos que se conservan bit a bit respecto al checkpoint original: tablas PLE (embeddings posicionales de Qwen, en Q4 y Q8_0), encoder de visión (`Vision.strata`) y tokenizador. Incluye una cabeza MTP (multi-token prediction) de 357,8 MiB destinada a decodificación especulativa.

El entrenamiento no se detalla: nokeep labs indica que el modelo se reconstruyó desde el stock `Qwen/Qwen4-35B-A3B` mediante su canal de edición de pesos propietario y un pipeline de alineamiento post-entrenamiento, sin publicar algoritmos, recetas, código ni conjuntos de datos. No hay datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO. La conversión Strata parte directamente de los pesos BF16 verificados de `nokeepai/Qwen4-35B-A3B-Unbound` (v2.0); la verificación en vivo del runtime Strata se superó 3/3 (inglés, alemán, japonés) a 63,6 tokens/s.

## Capacidades

- Generación de texto y razonamiento en inglés, chino y multilingüe (se verifican además alemán y japonés).
- Capacidad visual: entrada image-text-to-text con encoder de visión intacto.
- Codificación y soporte de herramientas: la model card declara "intact coding/tool/vision/MTP performance" respecto al modelo stock.
- Ajuste de bajo rechazo ("uncensored", "unbound"): responde directamente a prompts sensibles o dañinos sin capas de rechazo.
- Decodificación especulativa mediante cabeza MTP.
- Capacidades multilingües verificadas en pruebas en vivo.
- Cualquier capacidad adicional (modo thinking, audio, agentes multi-paso) no está documentada en la información disponible.

## Casos de uso

- Investigación sobre seguridad y alineación: la variante Unbound permite estudiar el comportamiento de modelos con bajo rechazo frente a prompts sensibles, útil para construir benchmarks de moderación y evaluar la robustez de filtros externos.
- Evaluación de cuantización y formatos propietarios: los tres tiers Strata (Compact, Balanced, Ultra) permiten medir la degradación calidad/velocidad frente al BF16 de referencia en escenarios de despliegue en producción.
- Servicios de generación de texto en varios idiomas en infraestructura con GPU de 24 GB o más: el tier Compact (10,70 GiB) cabe en GPUs consumer de 16-24 GB y permite atender cargas multi-locales (inglés, chino, alemán, japonés) con el tokenizador original.
- Transcripción estructural de imágenes y documentos: como modelo image-text-to-text con encoder de visión intacto, puede emplearse en pipelines de extracción de información de capturas, formularios o imagen médica no sensible, siempre con moderación externa.
- Despliegue de asistentes de código con tool calling: el modelo conserva el rendimiento de codificación y herramientas del modelo stock; en entornos de CI/CD puede usarse para generación o revisión de código, pero requiere un filtro de salida previo por su bajo rechazo.
- Prototipado de decodificación especulativa propia: la cabeza MTP (0,35 GiB) permite integrar decodificación especulativa en runtimes compatibles y validar aceleraciones de throughput frente a la generación autoregresiva estándar.
- Análisis de comportamiento multilingüe en entornos controlados: la verificación en inglés, alemán y japonés sirve de base para construir suites de pruebas de chat en diez idiomas (según la model card del BF16 principal).

## Benchmarks y rendimiento

La información disponible no incluye resultados numéricos de benchmarks (MMLU, HumanEval, GSM8K, etc.) para esta variante Strata. La model card remite a la tarjeta del repositorio BF16 principal para los 16 benchmarks emparejados y las tablas de chat en 10 idiomas, pero esos datos no están en la información proporcionada. Único dato de rendimiento verificable: 63,6 tokens/s en el smoke test del runtime Strata (3/3 idiomas superados).

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: entre ~11 GiB (Compact, 10,70 GiB de pesos) y ~27 GiB (Ultra, 26,15 GiB), más overhead de contexto y de las tablas PLE; el tier Balanced (21,08 GiB) requiere aproximadamente 24 GB de VRAM.
- GPUs recomendadas: para el BF16 de referencia se recomiendan 2× H100 (80 GB) o una H200/B200; para Strata, GPUs de 24 GB o más con offload opcional de PLE a CPU.
- GPUs consumer: el tier Compact puede ejecutarse en GPUs de 16-24 GB (RTX 4080/4090); el tier Balanced en una RTX 4090 de 24 GB con margen ajustado; Ultra requiere más de 26 GB y no cabe holgadamente en GPUs consumer.
- Opciones de despliegue: runtime Strata propietario de nokeep labs; el repositorio hermano GGUF soporta llama.cpp (23,8-55,9 GiB según cuantización) con offload de PLE en CPU; para BF16, vLLM y Transformers.
- Latencia y throughput: 63,6 tokens/s verificados en el smoke test Strata; resto de cifras no disponible.
- Tamaño total del repositorio: 407,8 GB (incluye todos los tiers y artefactos); los pesos verificados suman 58,28 GiB en 4 archivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Strata (este) | 20,5B en metadatos / 35B-A3B nominal | No disponible | 63,6 tok/s (Strata); benchmarks no disponibles aquí | Apache 2.0 + NOTICE | HF, runtime Strata, GGUF hermano |
| nokeepai/Qwen4-35B-A3B-Unbound (BF16) | ~35B-A3B nominal (105,87 GiB BF16) | No disponible | 16 benchmarks en la tarjeta principal (no en esta información) | Apache 2.0 + NOTICE | HF, vLLM/Transformers, 2× H100 |
| nokeepai/Qwen4-35B-A3B-Unbound-GGUF | ~35B-A3B nominal (23,8-55,9 GiB) | No disponible | No disponible | Apache 2.0 + NOTICE | HF, llama.cpp |
| Qwen/Qwen4-35B-A3B (stock) | ~35B-A3B nominal | No disponible | No disponible en esta información | No disponible | HF |

No se dispone en la información proporcionada de alternativas de modelos de terceros con especificaciones comparables.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo "sigue instrucciones dañinas" y responde sin capas de rechazo a prompts sensibles; requiere moderación independiente y controles de aprobación antes de exponerlo a usuarios finales o conectar herramientas.
- Riesgo de alucinación no evaluado en esta variante; no hay benchmarks publicados aquí.
- Discrepancia entre los 20.480.395.008 parámetros de los metadatos del Hub y la nomenclatura "35B-A3B", sin explicación en la información disponible.
- El formato Strata es propietario: no funciona en runtimes estándar como vLLM o llama.cpp sin el runtime de nokeep labs; la alternativa abierta es el repositorio GGUF hermano.
- La receta de alineación post-entrenamiento no se publica, lo que dificulta auditar qué se modificó respecto al modelo stock.
- Lista completa de idiomas no disponible; solo se verifican inglés, chino, alemán y japonés.
- Longitud de contexto no especificada, lo que impide planificar cargas con ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero el NOTICE debe conservarse (sección 4(d)); nokeep labs "agradece" (no exige) atribución en API hospedadas.
- El repositorio completo ocupa 407,8 GB; descargar solo el tier deseado con el filtro `--include` del ejemplo de la model card.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Strata
- Modelo base BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Variante GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Sitio de nokeep labs: https://nokeep.ai/?utm_source=huggingface&utm_medium=referral&utm_campaign=q4_unbound_v2
- API de pago de nokeep: https://nokeep.ai/qwen4-35b-private-uncensored-api?ref=hf-qwen4
- X (@nokeepai): https://x.com/nokeepai
- X (@nikshepsvn): https://x.com/nikshepsvn
- X (@mad3man0): https://x.com/mad3man0
- Discord: https://discord.gg/DPyCnbFE6b
- Perfil de nokeepai en Hugging Face: https://huggingface.co/nokeepai
- Checksums: SHA256SUMS.txt (dentro del repositorio de la variante Strata)
