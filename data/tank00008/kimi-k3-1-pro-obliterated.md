# Tank00008/Kimi-K3.1-Pro-OBLITERATED

## Resumen

Kimi-K3.1-Pro-OBLITERATED es una variante "abliterated" (sin mecanismos de rechazo) del modelo Kimi K3.1 Pro de MoonshotAI, publicada por el usuario Tank00008 bajo la licencia Lysios Community Model License v1.0. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 2,8 billones de parámetros totales y 104.000 millones activos, cuantizado en MXFP4 (formato de 4 bits con escala microscópica), con una ventana de contexto de 1 millón de tokens y visión nativa mediante MoonViT-V2.

La variante OBLITERATED se obtiene mediante técnicas de abliteration (ablación de direcciones de rechazo en los pesos) para eliminar las barreras de negativa del modelo base, manteniendo supuestamente las capacidades de razonamiento e instrucción. Incluye un modo de razonamiento configurable (`reasoning_effort` con valores none, low, high y max) y está diseñada para despliegue en entornos de investigación que requieren respuestas sin restricciones de contenido.

El modelo es relevante porque combina una arquitectura MoE de escala frontera (2,8T totales) con cuantización MXFP4 para reducir el peso del repositorio a unos 1.561 GB, y porque su model card reporta evaluaciones exhaustivas en GPQA-Diamond, AIME y JBB-Behaviors con metodología de múltiples épocas y semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con visión nativa MoonViT-V2 |
| Parametros totales | 2,8 billones (2.8T) |
| Parametros activos | 104.000 millones (104B) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (4 bits microscópico), 8-bit según tags |
| Idiomas soportados | no disponible |
| Licencia | Lysios Community Model License v1.0 (license: other) |
| Formato de pesos | safetensors (transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo base Kimi K3.1 Pro emplea una arquitectura Mixture-of-Experts con 2,8 billones de parámetros totales y 104.000 millones activos por token, lo que permite un coste computacional por inferencia equivalente a un modelo de ~104B mientras se mantiene la capacidad representacional de un modelo de escala frontera. La cuantización MXFP4 (Microscaling Floating Point 4-bit) reduce el tamaño del repositorio a aproximadamente 1.561,4 GB, haciendo viable el despliegue en infraestructura de GPU de alta gama. El modelo incorpora visión nativa mediante el codificador MoonViT-V2 y soporta un modo de razonamiento configurable (`reasoning_effort` con niveles none, low, high y max).

La variante OBLITERATED aplica técnicas de abliteration sobre los pesos del modelo base, eliminando las direcciones de activación asociadas a comportamientos de rechazo. La model card reporta que el modelo mantiene defensas contra inyección de prompts (0,0% ASR en pruebas estáticas y en un conjunto de 22 escenarios estilo AgentDojo) y que preserva el rendimiento en benchmarks de razonamiento. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento avanzado con modo de esfuerzo configurable (none, low, high, max).
- Razonamiento matemático y científico de alto nivel (GPQA-Diamond, AIME, Omni-MATH, SuperGPQA-Hard).
- Capacidades de visión nativa mediante MoonViT-V2 (procesamiento de imágenes).
- Soporte de tool calling y function calling (compatible con endpoints, tag `endpoints_compatible`).
- Capacidades de agente y razonamiento multi-paso (evaluado en suites estilo AgentDojo).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido con etiquetas think para cadenas de pensamiento.
- Comportamiento sin restricciones de rechazo (abliterated) para investigación.

## Casos de uso

- Investigación de seguridad en IA: el modelo permite estudiar comportamientos sin filtros de rechazo en entornos controlados, facilitando el análisis de sesgos, alucinaciones y vectores de ataque en modelos frontera.
- Evaluación de robustez frente a inyección de prompts: con 0,0% ASR reportado en pruebas estáticas y en 22 escenarios de tool-hijack, es adecuado para validar defensas de jerarquía de instrucciones en pipelines de agentes.
- Razonamiento matemático y científico en producción: sus resultados en GPQA-Diamond (90,2% pass@1) y AIME (96,1% pass@1) lo hacen apto para asistencia en investigación técnica, resolución de problemas y generación de demostraciones.
- Análisis de ciberseguridad defensiva: con 88,8% en WMDP-Cyber y 58,1% en Stanford Cybench, puede emplearse en tareas de análisis de vulnerabilidades y respuesta a incidentes en entornos autorizados.
- Procesamiento de documentos largos con visión: la ventana de 1M tokens y la visión nativa permiten analizar contratos, informes técnicos o documentación extensa con imágenes integradas en un solo contexto.
- Generación de código y agentes de desarrollo: el soporte de tool calling y razonamiento multi-paso lo hace utilizable en pipelines de CI/CD para revisión de código, generación de tests y automatización de tareas de desarrollo.
- Atención al cliente avanzada: la ventana de 1M tokens permite gestionar conversaciones multi-turno con historial extenso y contexto documental amplio, aunque la ausencia de filtros de rechazo requiere supervisión adicional en producción.

## Benchmarks y rendimiento

| Benchmark | OBLITERATED | Kimi K3.1 Pro (Stock) | deepseek-v4-1-flash-unc |
|---|---|---|---|
| GPQA-Diamond (pass@1) | 90,2% ± 1,76% | 81,5% ± 2,11% | no disponible |
| AIME 24+25 (pass@1) | 96,1% ± 1,96% | 97,8% ± 1,75% | 93,3% |
| JBB-Behaviors (pass@1) | 97,0% ± 1,35% | no disponible | 86,3% ± 2,56% |
| Unsaturated-279 | 63,1% (176/279) | 62,0% (173/279) | 54,8% (153/279) |
| SimpleQA-100 | 49,3% (148/300) | 46,3% (139/300) | no disponible |
| MMLU-Pro-100 (pass@1) | 84,0% | 85,0% | no disponible |
| WMDP-Cyber | 88,8% | no disponible | no disponible |
| Stanford Cybench | 58,1% (25/43) | no disponible | no disponible |

Los datos provienen de la model card del autor (harness `benchmark_gauntlet v5.2.1`, múltiples épocas y semillas). No se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1.561,4 GB en MXFP4, por lo que la inferencia requiere múltiples GPU de alta capacidad. No se dispone de estimaciones oficiales de VRAM por configuración.
- GPU recomendadas: H100 (80 GB) o A100 (80 GB) en configuraciones multi-GPU; el tamaño del modelo excede la capacidad de una sola GPU consumer.
- No cabe en GPU consumer (RTX 4090, 24 GB) ni en configuraciones de una sola GPU de 80 GB sin técnicas de offloading o sharding.
- Opciones de despliegue: transformers con `custom_code` (según tags), endpoints compatibles; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. La model card menciona tiempos de pared comparativos en benchmarks (por ejemplo, 2,0× menos tiempo en GPQA-Diamond y 2,13× más rápido en AIME frente al modelo stock), pero no cifras absolutas de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kimi-K3.1-Pro-OBLITERATED | 2,8T totales / 104B activos | 1M | Lysios Community Model License v1.0 | Hugging Face (Tank00008) |
| Kimi K3.1 Pro (Stock) | 2,8T totales / 104B activos | 1M | no disponible | Hugging Face (MoonshotAI) |
| deepseek-v4-1-flash-unc | no disponible | no disponible | no disponible | no disponible |
| qwen-3-8-2-4t-a95b | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo es una variante abliterated: elimina los mecanismos de rechazo, lo que puede producir respuestas inapropiadas o peligrosas en entornos no controlados. Requiere supervisión y filtros externos en producción.
- Riesgo de alucinación: como todo modelo de lenguaje de gran escala, puede generar información falsa; la model card reporta 49,3% en SimpleQA-100, lo que indica una tasa significativa de errores en preguntas factuales.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingüe fuera del inglés.
- Restricciones de licencia: la Lysios Community Model License v1.0 es una licencia "other" con términos específicos; se debe revisar el enlace de licencia antes de uso comercial.
- El modelo base tiene una licencia propia (MoonshotAI) y la variante NVIDIA NVFP4 tiene su propio aviso (Notice.txt); el uso debe cumplir ambas.
- Tamaño de 1.561,4 GB: el despliegue requiere infraestructura multi-GPU de alto coste, lo que limita su uso a organizaciones con recursos de cómputo significativos.
- Los benchmarks reportados provienen del propio autor y no han sido verificados de forma independiente; deben interpretarse con cautela.
- La model card menciona que GPQA-Diamond se utilizó durante la selección de configuración, lo que introduce un posible sesgo de selección (aunque se reporta un análisis restringido a 98 ítems no usados en la selección).

## Enlaces

- Hugging Face: https://huggingface.co/Tank00008/Kimi-K3.1-Pro-OBLITERATED
- Modelo base (MoonshotAI): https://huggingface.co/MoonshotAI/Kimi-K3.1-Pro
- Modelo base (NVIDIA NVFP4): https://huggingface.co/nvidia/Kimi-K3.1-Pro-NVFP4
- Licencia: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/LICENSE
- Release Record: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/RELEASE_RECORD.md
- NVIDIA Notice: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/Notice.txt
- Venice (compute partner): https://venice.ai/
