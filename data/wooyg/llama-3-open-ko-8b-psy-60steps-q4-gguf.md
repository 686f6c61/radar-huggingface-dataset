# wooyg/Llama-3-Open-Ko-8B-psy-60steps-Q4-gguf

## Resumen

Llama-3-Open-Ko-8B-psy-60steps-Q4-gguf es un modelo de lenguaje derivado de la familia Llama 3, ajustado por el usuario wooyg y publicado en formato GGUF cuantizado en Q4_K_M para su uso con llama.cpp. El identificador sugiere un fine-tuning sobre una variante coreana de Llama 3 (Open-Ko) orientada a dominio psicológico o conversacional ("psy"), entrenado durante 60 pasos ("60steps") y posteriormente cuantizado a 4 bits. El modelo cuenta con 8.030.261.248 parámetros totales, lo que lo sitúa en la categoría de 8B típica de Llama 3.

La relevancia de esta publicación es limitada: se trata de un artefacto derivado de un fine-tuning ligero (60 pasos), sin model card técnica detallada, sin licencia declarada y sin resultados de evaluación publicados. El repositorio ocupa 4,9 GB, coherente con un único archivo GGUF Q4_K_M de un modelo de 8B. La model card únicamente documenta el proceso de conversión con Unsloth y los comandos de uso con llama-cli y llama-mtmd-cli.

No debe confundirse con un lanzamiento oficial de Meta: es un derivado comunitario de pesos Llama 3 modificados, y cualquier uso en producción requiere validar primero su comportamiento real, dado que no hay benchmarks ni documentación de entrenamiento disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3), no confirmada en detalle por el autor |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la base Llama 3 soporta 8K; no confirmado para este fine-tuning) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible (el nombre sugiere base coreana "Open-Ko", sin confirmacion) |
| Licencia | no disponible |
| Formato de pesos | GGUF (archivo `llama-3-8b.Q4_K_M.gguf`) |
| Tamano del repositorio | 4,9 GB |
| Herramienta de conversion | Unsloth |
| Compatibilidad | llama.cpp, llama-cli, llama-mtmd-cli, endpoints compatibles |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de 8B parámetros, herencia directa de Llama 3. El autor no documenta la configuración exacta de capas, dimensiones ocultas ni cabezas de atención, por lo que los detalles arquitectónicos concretos no están disponibles. El nombre "Open-Ko" apunta a una variante adaptada al coreano, pero no se especifica si se trata de una extensión de vocabulario, un continued pretraining o un fine-tuning supervisado sobre la base Llama 3.

El proceso de entrenamiento declarado se limita a un fine-tuning de 60 pasos realizado con Unsloth, una librería de optimización de entrenamiento (LoRA/QLoRA acelerado) que permite reducir el uso de memoria y aumentar la velocidad. No se indica el dataset utilizado, el número de tokens de entrenamiento, la composición de los datos, ni si hubo etapas de RLHF, DPO o alineación adicional. Tampoco se detalla la técnica de ajuste (LoRA, QLoRA, full fine-tuning) ni los hiperparámetros. La conversión a GGUF se realizó con la misma herramienta.

No se documenta ninguna innovación técnica destacable más allá del uso de Unsloth para el ajuste y la cuantización Q4_K_M para el despliegue.

## Capacidades

- Generación de texto autoregresiva propia de un modelo Llama 3 de 8B.
- Razonamiento básico y respuesta conversacional multi-turno (esperable por herencia de la base, no verificado).
- Generación de código y matemáticas a nivel de modelo 8B (no evaluado en este fine-tuning).
- Soporte de tool calling y function calling: no confirmado; depende de si la base conserva el formato de plantilla de Llama 3.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponibles; el nombre sugiere orientación al coreano, sin verificación.
- Capacidad multimodal: la model card menciona `llama-mtmd-cli`, pero no hay evidencia de que el modelo incluya torre visual; probablemente sea una plantilla genérica de la card.
- Modo thinking: no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Experimentación con fine-tunes comunitarios de Llama 3: útil para investigadores que quieran reproducir el pipeline de Unsloth y comparar el efecto de 60 pasos de ajuste sobre la base.
- Prototipado rápido en local con llama.cpp: el archivo Q4_K_M de 4,9 GB permite ejecutar el modelo en portátiles con GPU consumer y validar respuestas antes de invertir en un despliegue mayor.
- Pruebas de conversación en coreano (si se confirma la base Open-Ko): escenarios de chat de bajo volumen donde se quiera evaluar la calidad del ajuste antes de adoptarlo.
- Integración en pipelines de generación de texto offline: al ser GGUF, puede embeberse en herramientas de escritorio o CLI sin dependencia de servicios en la nube.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la degradación de Q4_K_M frente a pesos completos en tareas de razonamiento.
- Base para nuevos fine-tunes: al estar en GGUF y derivar de Llama 3, puede servir como punto de partida para experimentos de ajuste con LoRA sobre la versión cuantizada.
- Docencia y demostraciones: su tamaño reducido y formato estándar facilitan talleres sobre cuantización y despliegue con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 5-6 GB para el archivo Q4_K_M (4,9 GB de pesos más overhead de contexto y KV cache).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; en datacenter, A100 o H100 solo si se busca throughput alto con lotes grandes.
- Cabe en GPU consumer: sí, en cualquier GPU con 8 GB o más de VRAM; también puede ejecutarse en CPU con llama.cpp (rendimiento limitado).
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), servidor compatible con endpoints, Ollama (previa importación del GGUF), y cualquier runtime que acepte GGUF. No se ha publicado versión para vLLM ni TGI.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y del backend. En una RTX 4090 con llama.cpp es razonable esperar decenas de tokens por segundo, pero no hay medición oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-Open-Ko-8B-psy-60steps-Q4-gguf | 8,03B | no disponible | GGUF Q4_K_M | no disponible | Hugging Face (0 descargas) |
| Llama 3 8B (Meta) | 8,03B | 8K | safetensors, GGUF | Llama 3 Community License | Amplia, oficial |
| Mistral 7B Instruct | 7,24B | 32K | safetensors, GGUF | Apache 2.0 | Amplia, oficial |
| Qwen2.5 7B Instruct | 7,62B | 128K | safetensors, GGUF | Apache 2.0 (mayoría de variantes) | Amplia, oficial |

La comparación es desfavorable en términos de trazabilidad: frente a las alternativas oficiales, este modelo carece de licencia declarada, benchmarks y documentación de entrenamiento, lo que dificulta su adopción en producción.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia de que el fine-tuning de 60 pasos mejore o degrade las capacidades de la base.
- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; además, al derivar de Llama 3, hereda potencialmente las restricciones de la Llama 3 Community License, que exige atribución y limita ciertos usos.
- Riesgo de alucinación: inherente a los modelos de 8B, agravado por la falta de evaluación del fine-tuning.
- Idiomas no confirmados: aunque el nombre sugiere coreano, no hay verificación; el comportamiento en castellano es incierto.
- Contexto no documentado: no se sabe si el fine-tuning preserva los 8K de la base o los reduce.
- Model card mínima: sin información sobre dataset, hiperparámetros ni metodología, lo que impide reproducir el entrenamiento.
- Cero descargas y cero likes: no hay señal de validación por parte de la comunidad.
- Fecha de creación futura (2026-12-10) en los metadatos: posible artefacto del registro; conviene verificar la integridad del repositorio antes de usarlo.
- Formato GGUF únicamente: no hay pesos originales en safetensors en este repositorio, lo que limita el reajuste fino o la inspección de pesos.
- La mención a `llama-mtmd-cli` en la card no implica capacidades multimodales reales; probablemente sea texto de plantilla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wooyg/Llama-3-Open-Ko-8B-psy-60steps-Q4-gguf
- Unsloth (herramienta de entrenamiento y conversión): https://github.com/unslothai/unsloth
- llama.cpp (runtime de inferencia GGUF): https://github.com/ggml-org/llama.cpp
- Llama 3 (modelo base, Meta): https://huggingface.co/meta-llama/Meta-Llama-3-8B
