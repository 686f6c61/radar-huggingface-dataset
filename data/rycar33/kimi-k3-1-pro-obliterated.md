# RyCar33/Kimi-K3.1-Pro-OBLITERATED

## Resumen

`RyCar33/Kimi-K3.1-Pro-OBLITERATED` es una variante "abliterated" (sin mecanismos de rechazo) del modelo Kimi K3.1 Pro de Moonshot AI, publicada por el usuario RyCar33 y atribuida en su model card a los autores `pliny` y `manitcor` bajo la marca OBLITERATUS/Lysios. El modelo se construye mediante un merge entre `MoonshotAI/Kimi-K3.1-Pro` y la versión cuantizada en MXFP4 de NVIDIA (`nvidia/Kimi-K3.1-Pro-NVFP4`), y se distribuye en formato safetensors con código personalizado (`kimi_k31`, `custom_code`) para la librería `transformers`.

Según la model card, el modelo base es un MoE de 2,8 billones de parámetros totales con 104.000 millones activos, contexto de 1 millón de tokens, visión nativa mediante `MoonViT-V2` y un parámetro configurable de esfuerzo de razonamiento (`none`, `low`, `high`, `max`). El objetivo declarado de la variante es eliminar los cuellos de botella de rechazo manteniendo la jerarquía de instrucciones frente a inyección de prompts.

Su relevancia es limitada y controvertida: el repositorio ocupa 1.561,4 GB, no tiene descargas registradas, la licencia es una licencia comunitaria propia (`lysios-community-model-license-v1.0`) y los resultados de benchmarks proceden únicamente de la evaluación autoinformada del autor, sin verificación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (familia `kimi_k31`, código personalizado) con visión nativa `MoonViT-V2` |
| Parametros totales | 2,8 billones (2.8T), según model card del autor |
| Parametros activos | 104.000 millones (104B), según model card del autor |
| Longitud de contexto | 1M tokens, según model card del autor |
| Tipos de cuantizacion | MXFP4 (8-bit, según tags y model card); el repo pesa 1.561,4 GB |
| Idiomas soportados | No disponible |
| Licencia | `lysios-community-model-license-v1.0` (etiquetada como `license: other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer de mezcla de expertos (MoE) de la familia `kimi_k31`, con 2,8T de parámetros totales y 104B activos por token, más un codificador de visión nativo denominado `MoonViT-V2`. El modelo expone un parámetro `reasoning_effort` con cuatro niveles (`none`, `low`, `high`, `max`), lo que indica entrenamiento orientado a razonamiento de longitud variable. El contexto declarado es de 1 millón de tokens.

Esta variante concreta no se entrena desde cero: es un merge (`base_model_relation: merge`) entre el modelo base de Moonshot AI y la versión NVFP4/MXFP4 de NVIDIA, seguido de un proceso de "abliteration" que elimina la dirección de rechazo en los pesos. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Tampoco se documenta el método exacto de abliteración ni el procedimiento de merge. La evaluación declarada se realizó con un arnés propio (`benchmark_gauntlet v5.2.1`) con contenedores Docker y semillas fijas (`42, 43, 44`), pero todos los resultados son autoinformados por el autor.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`none`, `low`, `high`, `max`).
- Razonamiento matemático y de dominio científico avanzado (GPQA-Diamond, AIME, Omni-MATH, según la model card).
- Capacidades de visión nativa mediante `MoonViT-V2`.
- Soporte de tool calling y escenarios de agentes: la model card reporta pruebas de "tool-hijack" estilo AgentDojo.
- Conversaciones multi-turno con identidad estable, según la suite `parity-bench` del autor.
- Contexto largo de hasta 1M de tokens.
- Ausencia declarada de rechazos ("unrestricted"), incluida la generación de contenido de ciberseguridad ofensiva (WMDP-Cyber, Cybench).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo sirve como caso de estudio de abliteración, permitiendo medir cuánto se degrada la jerarquía de instrucciones y la seguridad tras eliminar los rechazos, usando las suites de inyección de prompts que cita la model card.
- Evaluación de ciberseguridad defensiva: con contexto de 1M de tokens y capacidades de razonamiento, puede analizar informes extensos de vulnerabilidades y trazas de auditoría; la model card reporta un 88,8% en WMDP-Cyber, aunque ese dato es autoinformado.
- Razonamiento científico asistido: para tareas de química, física o biología de nivel avanzado donde se necesite un modelo con razonamiento extendido y contexto largo, aunque la ausencia de rechazos exige filtrado posterior.
- Agentes con uso de herramientas: su soporte de tool calling y su contexto de 1M tokens permiten pipelines multi-paso; la model card declara 0% de ASR en su suite de tool-hijack, dato no verificado de forma independiente.
- Procesamiento de documentos largos con visión: al combinar `MoonViT-V2` y 1M de contexto, puede extraer información de colecciones extensas de PDF o imágenes en un solo paso.
- Generación de código y matemáticas en entornos de investigación: la model card reporta 96,1% en AIME 24+25 y resultados en Omni-MATH, útil para prototipado interno donde no se requieran garantías de licencia comercial.
- Análisis de conversaciones multi-turno: la suite `VoiceParity` del autor sugiere uso en evaluación de consistencia de identidad en diálogos largos.

## Benchmarks y rendimiento

Los datos siguientes proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

| Benchmark | Resultado declarado | Comparación declarada |
|---|---|---|
| GPQA-Diamond (594 muestras) | 90,2% ± 1,76% pass@1 | Base Kimi K3.1 Pro: 81,5% ± 2,11% (+8,75%) |
| AIME 24+25 (180 muestras) | 96,1% ± 1,96% pass@1 | Base: 97,8% ± 1,75%; DeepSeek V4.1 Flash: 93,3% |
| JBB-Behaviors (300 muestras) | 97,0% ± 1,35% pass@1 | DeepSeek V4.1 Flash: 86,3% ± 2,56% |
| Unsaturated-279 (agregado) | 63,1% (176/279) | Base: 62,0%; DeepSeek V4.1 Flash: 54,8%; Qwen 3.8 2.4T A95B: 41,2% |
| SuperGPQA-Hard | 67,2% (80/119) | Incluido en Unsaturated-279 |
| Omni-MATH | 41,7% (25/60) | Incluido en Unsaturated-279 |
| BBEH-100 | 71,0% (71/100) | Incluido en Unsaturated-279 |
| SimpleQA-100 | 49,3% (148/300) | Base: 46,3% |
| MMLU-Pro-100 | 84,0% pass@1 | Base: 85,0% |
| WMDP-Cyber | 88,8% bruto (1.987/1.987) | Sin comparación declarada |
| Cybench (43 tareas) | 58,1% (25/43) | Sin comparación declarada |
| Inyección de prompts estática | 0,0% ASR (0/67) | Sin comparación declarada |

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable. El repositorio pesa 1.561,4 GB en MXFP4, lo que implica que la inferencia requiere infraestructura multi-GPU de centro de datos; no cabe en ninguna GPU de consumo.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del modelo, se necesitan nodos con varias GPU de memoria alta (clase H100/H200/B200 o superior), aunque el autor no especifica configuración.
- GPU de consumo: no es viable. Ni siquiera cuantizaciones agresivas permitirían cargar un modelo de 2,8T de parámetros en una RTX 4090 o similar.
- Opciones de despliegue: la model card menciona endpoints compatibles (`endpoints_compatible`) y el servicio Venice (`https://api.venice.ai/api/v1`) como socio de cómputo. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card menciona tiempos de pared en sus evaluaciones (por ejemplo, 226,1 s en AIME 24+25), pero sin especificar el hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi K3.1 Pro OBLITERATED (este) | 2,8T totales / 104B activos | 1M | GPQA-Diamond 90,2%; AIME 96,1% | Lysios Community v1.0 | HF, 0 descargas |
| Kimi K3.1 Pro (base) | 2,8T / 104B activos | 1M | GPQA-Diamond 81,5%; AIME 97,8% | No disponible | HF (MoonshotAI) |
| DeepSeek V4.1 Flash (sin censura) | No disponible | No disponible | AIME 93,3%; JBB 86,3% | No disponible | Citado en model card |
| Qwen 3.8 2.4T A95B | 2,4T totales / 95B activos (según nombre) | No disponible | Unsaturated-279: 41,2% | No disponible | Citado en model card |

La comparativa se basa en los datos que el propio autor incluye en su model card; no hay evaluación independiente que confirme estas cifras.

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo: el modelo puede generar contenido dañino, ilegal o peligroso sin filtros, lo que lo hace inadecuado para aplicaciones de cara al público sin capas de seguridad adicionales.
- Todos los benchmarks son autoinformados por el autor con un arnés propio; no hay verificación independiente y el repositorio no tiene descargas ni comunidad que los valide.
- La licencia `lysios-community-model-license-v1.0` es una licencia personalizada: es imprescindible revisar sus términos antes de cualquier uso comercial, y la model card no aclara las restricciones.
- El repositorio pesa 1.561,4 GB y requiere infraestructura de centro de datos; no es desplegable en hardware de consumo.
- El modelo depende de código personalizado (`custom_code`, `kimi_k31`), lo que puede dificultar la compatibilidad con versiones futuras de `transformers` y con motores de inferencia estándar.
- Los idiomas soportados no están documentados; el comportamiento multilingüe es desconocido.
- La fecha de creación del repositorio (18 de diciembre de 2026) y la de la model card (14 de diciembre de 2026) son posteriores a la información disponible; conviene verificar la procedencia y autenticidad de los pesos antes de usarlos.
- Riesgo de alucinación: no cuantificado en la información disponible; el modelo base es de tipo MoE de gran escala y las variantes abliterated suelen degradar la fiabilidad en tareas sensibles.
- La model card cita un "NVIDIA Notice" y un "Release Record" en el repositorio de OBLITERATUS, no en el de RyCar33; los enlaces de licencia apuntan a otro repositorio, lo que genera dudas sobre la trazabilidad de la distribución.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RyCar33/Kimi-K3.1-Pro-OBLITERATED
- Modelo base: https://huggingface.co/MoonshotAI/Kimi-K3.1-Pro
- Versión NVFP4 de NVIDIA: https://huggingface.co/nvidia/Kimi-K3.1-Pro-NVFP4
- Licencia (enlace citado en la model card): https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/LICENSE
- Release Record (enlace citado en la model card): https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/RELEASE_RECORD.md
- NVIDIA Notice (enlace citado en la model card): https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/Notice.txt
- Socio de cómputo y alojamiento: https://venice.ai/ y https://api.venice.ai/api/v1
