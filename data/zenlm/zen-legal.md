# zenlm/zen-legal

## Resumen

Zen Legal es un presete de dominio de Zen LM, proyecto co-desarrollado por Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation (organización 501(c)(3)), orientado a extracción de cláusulas y organización de texto legal. El repositorio `zenlm/zen-legal` se presenta explícitamente como un *shared-weight domain preset*: comparte los mismos pesos base de 8B con otros seis repositorios del grupo (`zen-pro`, `zen-finance`, `zen-medical`, `zen-multilingual`, `zen-sql` y `zen-translate`), por lo que no es un modelo especializado entrenado de forma independiente.

La arquitectura subyacente es de tipo Qwen3, con 8.190.735.360 parámetros totales según los metadatos del Hub, empaquetado en formato safetensors y ejecutable con la librería `transformers`. Su relevancia práctica radica en ofrecer un punto de partida ligero (8B) y con licencia Apache-2.0 para tareas de procesamiento documental legal, aunque el alcance real de su especialización está limitado por el diseño compartido de pesos.

El modelo está etiquetado únicamente para inglés (`en`) y su pipeline es `text-generation`. Fue publicado en marzo de 2026 y actualizado en diciembre de 2026, con un total de 108 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (según tags; detalles internos no disponibles) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repositorio en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

La información disponible indica que `zenlm/zen-legal` utiliza una arquitectura basada en Qwen3, con 8.190.735.360 parámetros totales y pesos distribuidos en formato safetensors (16,4 GB de tamaño de repositorio). El modelo se etiqueta como `domain-preset` dentro del grupo de presets de dominio de Zen LM y comparte los pesos base con otros seis repositorios del proyecto, lo que implica que su configuración y posiblemente su prompt o ajuste de dominio son lo que diferencia a `zen-legal` del resto de presets.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF o DPO, ni innovaciones técnicas específicas como decodificación especulativa o atención lineal. Tampoco se documenta si el preset incorpora algún tipo de ajuste fino adicional sobre los pesos base o si únicamente modifica la configuración de despliegue.

## Capacidades

- Generación de texto en inglés para tareas de dominio legal.
- Extracción de cláusulas y organización de texto legal, según la descripción del autor.
- Soporte de `text-generation` mediante `transformers` y compatibilidad declarada con `text-generation-inference` y `endpoints_compatible`.
- Capacidades de razonamiento, código, matemáticas y visión: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Modo thinking, audio u otras capacidades especiales: no disponibles.

## Casos de uso

- **Extracción de cláusulas en contratos en inglés**: el modelo puede recibir el texto de un contrato y devolver las cláusulas relevantes (confidencialidad, indemnización, rescisión) en formato estructurado, aprovechando el preset de dominio legal.
- **Organización y clasificación de documentación legal**: útil para etiquetar y agrupar documentos por tipo (NDA, contrato de servicios, política de privacidad) en pipelines de gestión documental.
- **Revisión preliminar de cumplimiento normativo**: el preset puede asistir en la localización de menciones a obligaciones regulatorias en texto legal en inglés, como paso previo a la revisión humana.
- **Resumen de contratos para equipos no jurídicos**: generación de resúmenes en inglés de documentos extensos para stakeholders internos, con la advertencia de que no sustituye asesoramiento legal.
- **Construcción de asistentes conversacionales de consulta legal interna**: integrado vía `text-generation-inference` o endpoints compatibles, puede servir de base para un chatbot que responda preguntas sobre documentos cargados por la organización.
- **Preprocesado en pipelines de e-discovery**: apoyo en la identificación y extracción de pasajes relevantes de grandes volúmenes documentales en inglés antes de pasar a herramientas de análisis más específicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 8,19B parámetros, en FP16 se requieren aproximadamente 16-17 GB de VRAM; en cuantización de 8 bits, en torno a 9-10 GB; en 4 bits, alrededor de 5-6 GB (estimaciones derivadas del tamaño del modelo, no publicadas por el autor).
- **GPU recomendadas**: A100 40GB, H100, L40S o A6000 para FP16 sin cuantizar; RTX 4090 (24 GB) permite FP16 con margen ajustado y cuantizaciones con holgura.
- **Compatibilidad con GPU de consumo**: sí, en GPUs consumer de 24 GB (RTX 3090, RTX 4090) en FP16 o en GPUs de 8-12 GB con cuantización de 4-8 bits, siempre que se generen los pesos cuantizados (no publicados en el repositorio).
- **Opciones de despliegue**: `transformers` (soporte declarado), `text-generation-inference` (tag `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp y Ollama no están confirmados en la información disponible.
- **Latencia y throughput estimados**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zenlm/zen-legal | 8,19B | No disponible | Apache-2.0 | Hugging Face (108 descargas) | Preset de dominio legal compartido con otros seis repositorios |
| zenlm/zen-pro | 8,19B (mismos pesos) | No disponible | Apache-2.0 | Hugging Face | Mismo peso base, preset generalista |
| zenlm/zen-finance | 8,19B (mismos pesos) | No disponible | Apache-2.0 | Hugging Face | Mismo peso base, preset financiero |
| Base Qwen3 8B | ~8B | No disponible en esta ficha | Apache-2.0 (según el proyecto Qwen3) | Hugging Face | Modelo base del que derivan los presets |

La comparativa con modelos legales independientes de otros proveedores no está disponible en la información consultada.

## Limitaciones y advertencias

- **No es un especialista entrenado de forma independiente**: el propio autor advierte que los siete repositorios del grupo comparten los mismos pesos base de 8B, por lo que la mejora efectiva frente al modelo base en tareas legales no está cuantificada ni verificada en la información disponible.
- **Riesgo de alucinación**: al tratarse de un modelo de 8B sin benchmarks publicados, la fiabilidad en extracción de cláusulas o interpretación legal debe validarse empíricamente antes de usarlo en producción.
- **Idioma**: solo inglés (`en`). No apto para contratos o documentación en castellano u otros idiomas sin validación previa.
- **Sesgos**: no se documentan análisis de sesgos en la información disponible.
- **Longitud de contexto**: no disponible, lo que impide garantizar el procesamiento de contratos extensos sin estrategias de troceado.
- **Uso comercial**: la licencia Apache-2.0 permite uso comercial, pero conviene revisar `LICENSE` y `NOTICE` del repositorio por si el proyecto añade condiciones adicionales.
- **Asesoramiento legal**: el modelo no sustituye la revisión de un profesional jurídico; adecuado solo como herramienta de apoyo en pipelines con supervisión humana.
- **Madurez**: con 108 descargas y 1 like, el modelo no cuenta con evidencia pública de adopción ni evaluación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen-legal
- Colección Zen Legal: https://huggingface.co/collections/zenlm/zen-legal-legal-text
- Sitio del proyecto Zen LM: https://zenlm.io
- Documentación: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
