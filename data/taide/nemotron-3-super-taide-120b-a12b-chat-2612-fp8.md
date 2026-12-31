# taide/Nemotron-3-Super-TAIDE-120B-A12B-Chat-2612-FP8

## Resumen

TAIDE Nemotron-3 Super Chat 2612 FP8 es una versión cuantizada en punto flotante de 8 bits del modelo conversacional TAIDE Nemotron-3 Super, publicado en Hugging Face por el equipo de TAIDE (Taiwan AI Developments and Research in Open Models) en diciembre de 2026. Se trata de un modelo de lenguaje de gran escala con arquitectura Mixture of Experts (MoE) y 120.000 millones de parámetros totales, de los cuales aproximadamente 12.000 millones permanecen activos por token, según la nomenclatura `120B-A12B` del propio identificador.

El modelo parte del checkpoint base en BF16 (`taide/Nemotron-3-Super-TAIDE-120B-A12B-Chat-2612-BF16`) y se distribuye ya cuantizado a FP8, lo que reduce el peso en disco y los requisitos de memoria para inferencia respecto al original. Su peso de repositorio es de 112,6 GB, coherente con un MoE de 120B a 8 bits. Está orientado a generación de texto conversacional y sigue el formato de propiedad `model.pipeline_tag: text-generation`.

La relevancia inmediata es la de un modelo abierto de gran tamaño con licencia específica y acceso restringido (gated), requisito indispensable para descargarlo o desplegarlo. La escasez de metadatos públicos de la ficha (idiomas no explícitos, benchmarks no listados, arquitectura interna no detallada) obliga a consultar el repositorio del modelo base en BF16 y la documentación de TAIDE para cualquier decisión de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) de tipo transformer, según la nomenclatura `Nemotron-3-Super` y `A12B`; detalles internos no disponibles |
| Parametros totales | 120B (120.000 millones), deducido del identificador `120B` |
| Parametros activos | 12B (12.000 millones), deducido del identificador `A12B` |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (quantizado a partir de BF16) |
| Idiomas soportados | No disponibles |
| Licencia | `nemotron-version-taide-models-license-agreement` (licencia personalizada, "other") |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El identificador del modelo indica una arquitectura de tipo Mixture of Experts con 120.000 millones de parámetros totales y 12.000 millones activos por token. Se desprende que la ficha se corresponde con una variante de la familia Nemotron-3 Super de TAIDE, adaptada al idioma y corpus de TAIDE (un consorcio de investigación taiwanés), en su versión Chat de diciembre de 2026. El checkpoint publicado es la variante cuantizada a FP8 del modelo base en BF16.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de técnicas de alineamiento como RLHF o DPO, ni innovaciones concretas de atención o decodificación. La referencia `arxiv:2503.01996` presente en los tags del repositorio apunta a un artículo técnico que probablemente contiene esos detalles, junto con la referencia `arxiv:2305.13860`, igualmente asociada a la metodología del modelo, pero no se describen aquí sus contenidos.

## Capacidades

- Generación de texto conversacional en formato chat.
- Integración de razonamiento multi- paso a través del pipeline de `text-generation`.
- Capacidad de seguir instrucciones (modelo etiquetado como conversacional y chat).
- Compatibilidad con formatos de pesos safetensors y despliegue en frameworks estándar de inferencia.
- Capacidades multilingües: no disponibles (los idiomas no están declarados en la ficha).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi- paso: no disponible específicamente, más allá de la naturaleza chat del modelo.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Asistente conversacional de dominio general: la variante Chat y su condición de MoE de 120B con 12B activos permiten servir conversaciones multi-turno con un coste computacional por token considerablemente menor que un modelo denso de 120B, manteniendo calidad de respuesta propia de un modelo grande.
- Despliegue en entornos con memoria optimizada: la versión FP8 reduce el peso a 112,6 GB de repositorio, lo que permite su carga en nodos con GPUs de 80 GB (por ejemplo, H100) o configuraciones multi-GPU en servidores de 2x H100, frente a los más de 240 GB del original BF16.
- Evaluación interna de modelos abiertos taiwaneses: útil para organizaciones que ya han evaluado la capacidad de TAIDE en chino tradicional y necesitan una versión más económica en memoria para pruebas de producción.
- Fine-tuning ligero (LoRA/QLoRA) sobre el checkpoint FP8: el formato faclita adaptaciones específicas de dominio sin cargar el modelo en BF16 completo, proceso habitual en equipos de investigación aplicada.
- Servicios de generación de texto por lotes: la ratio de parámetros activos permite mayor throughput por GPU que un modelo denso equivalente, adecuado para pipelines offline de resumen o clasificación.
- Integración en aplicaciones RAG: aunque el contexto no está documentado, un modelo de este tamaño suele emplearse como generador final tras la recuperación, con la salvedad de verificar la longitud de contexto real antes de planificar el ensamblaje de contexto largo.
- Inferencia bilingüe en el sector público o educativo de Taiwán: la procedencia TAIDE sugiere orientación hacia el chino tradicional, aunque la ficha no lo confirma; sería un caso natural en organismos que ya usan recursos de ese consorcio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 112,6 GB en FP8, por lo que se requiere un nodo con al menos ~128 GB de VRAM (por ejemplo 2x H100 80 GB con NVLink o 1x H200 141 GB) solo para los pesos, más margen para KV cache, particularmente con contextos largos.
- GPU recomendadas para producción: H100 80 GB (configuración multi-GPU), H200, B200; A100 80 GB con cuantizaciones adicionales o distribución por tensor.
- GPU de consumo: no cabe en ninguna consumer GPU actual (RTX 4090/5090 con 24–32 GB) sin cuantización adicional a 4 bits y offloading, y en ese caso la latencia sería alta; el perfil esperado no está documentado.
- Opciones de despliegue: safetensors FP8 es compatible con vLLM (soporte nativo FP8), TensorRT-LLM y TGI con soporte FP8; llama.cpp y Ollama requerirían conversión a GGUF, no publicada en la información disponible.
- Latencia y throughput estimados: no disponibles; dependerían del número de GPUs, del número de expertos activos y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TAIDE Nemotron-3 Super Chat 2612 FP8 (este) | 120B / 12B (MoE) | No disponible | `nemotron-version-taide-models-license-agreement` | Gated en Hugging Face |
| TAIDE Nemotron-3 Super Chat 2612 BF16 | 120B / 12B (MoE) | No disponible | `nemotron-version-taide-models-license-agreement` | Gated en Hugging Face (repo base) |
| Otros modelos MoE de ~120B (p. ej., familia Mixtral/Mistral Large) | No disponible en la información | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento para comparar objetivamente con alternativas de la misma categoría. La información disponible no permite identificar modelos comparables concretos.

## Limitaciones y advertencias

- Acceso restringido: el modelo es gated; es imprescindible aceptar las condiciones de licencia en Hugging Face antes de descargar el checkpoint.
- Licencia personalizada (`nemotron-version-taide-models-license-agreement`): no es una licencia de código abierto estándar (BSD, Apache-2.0, MIT). Debe revisarse en detalle para usos comerciales, redistribución y derivados antes de producción.
- Riesgo de alucinación inherente a modelos generativos de gran escala; no se documentan mecanismos específicos de mitigación.
- Idiomas soportados no declarados: no puede asumirse cobertura multilingüe completa ni calidad uniforme en castellano; solo cabría esperar cobertura de chino tradicional y probablemente inglés, sin confirmación oficial.
- Longitud de contexto no documentada: no debe asumirse un contexto largo sin verificación; los casos de uso con ventanas extensas (RAG, atención al cliente multi-turno clara) requieren confirmación previa.
- Rendimiento en FP8 frente a BF16: la cuantización a 8 bits puede introducir degradación numérica sutil; se recomienda validar tareas sensibles contra el checkpoint BF16.
- Desconocimiento de los datos de entrenamiento, sesgos y filtraciones: la información disponible no detalla composición del dataset ni evaluaciones de sesgo o seguridad.
- Sin benchmarks públicos: no hay evidencia cuantitativa de rendimiento frente a alternativas; las decisiones de producción deben apoyarse en evaluaciones propias.

## Enlaces

- Hugging Face: https://huggingface.co/taide/Nemotron-3-Super-TAIDE-120B-A12B-Chat-2612-FP8
- Modelo base BF16: https://huggingface.co/taide/Nemotron-3-Super-TAIDE-120B-A12B-Chat-2612-BF16
- Paper referenciado en tags: https://arxiv.org/abs/2503.01996
- Paper referenciado en tags: https://arxiv.org/abs/2305.13860
- Organización TAIDE en Hugging Face: https://huggingface.co/taide
