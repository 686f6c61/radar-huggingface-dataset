# SubMaroon/Kithos-26B-A4B

## Resumen

Kithos-26B-A4B es un modelo de lenguaje de tipo mixture-of-experts (MoE) obtenido mediante la fusión de pesos de cuatro modelos derivados de la familia Gemma 4 (arquitectura `gemma4`), todos ellos en su variante de 26B de parámetros totales y aproximadamente 4B de parámetros activos. Lo publica el usuario SubMaroon en Hugging Face y está orientado específicamente a roleplay y generación creativa conversacional, con soporte declarado para SillyTavern.

El autor parte de MeroMero Heretic (una versión "uncensored" de Gemma 4) y le incorpora deltas de dos modelos propios, Boulesis v2.1 y Kitchoon Reforged, calculados como la diferencia entre cada modelo y el Heretic original de coder3101. Los deltas se aplican a la mitad de intensidad sobre las capas Q/K de los bloques 0 a 29 (96 tensores editados en total), dejando intactos embeddings y componentes de visión. El resultado busca un equilibrio entre la base sólida de MeroMero y un estilo de escritura más variado para roleplay.

Es relevante ahora porque ejemplifica una práctica creciente en la comunidad open source: la creación de modelos especializados mediante merges quirúrgicos de tensores sobre bases MoE grandes, sin reentrenamiento, y con licencia Apache 2.0. Su tamaño de repositorio (51,6 GB) y su enfoque en roleplay lo sitúan en el nicho de modelos "uncensored" para asistentes de personaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia gemma4) |
| Parametros totales | 26B (según nombre del modelo; recuento no verificado) |
| Parametros activos | A4B, aproximadamente 4B (según nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Gemma 4 en su configuración 26B-A4B: un transformer con capas de mezcla de expertos donde se activan aproximadamente 4B de parámetros por token, lo que reduce el coste computacional de inferencia frente a un modelo denso de 26B. Incluye componentes de visión (embeddings y módulo visual) que en este merge permanecen sin modificar respecto a MeroMero Heretic.

No se ha realizado entrenamiento adicional. La construcción es un merge de pesos por capas: se calcula el delta de Boulesis v2.1 y de Kitchoon Reforged respecto a coder3101/gemma-4-26B-A4B-it-heretic, y se suma a MeroMero Heretic al 50 % de fuerza en los tensores Q y K de las capas 0 a 29. Los modelos de origen son versiones "heretic" (ablaciones de rechazo/seguridad) afinadas para roleplay. No hay información disponible sobre datos de entrenamiento, número de tokens, uso de RLHF/DPO ni innovaciones técnicas adicionales.

## Capacidades

- Generación de texto en inglés con estilo narrativo y conversacional orientado a roleplay.
- Roleplay multi-personaje y mantenimiento de personajes coherentes en diálogos largos (capacidad inferida del propósito declarado; sin métricas publicadas).
- Integración con SillyTavern, según las etiquetas del repositorio.
- Comportamiento "uncensored": los modelos base heretic han sido ablacionados para reducir rechazos, por lo que el modelo tiende a responder a peticiones que las versiones alineadas rechazarían.
- Capacidades de visión heredadas de la base Gemma 4, aunque no modificadas en este merge y no documentadas para esta ficha.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Roleplay conversacional en SillyTavern: el modelo está construido y etiquetado específicamente para este escenario; su fusión busca un estilo de escritura menos plano que MeroMero, adecuado para sesiones de personaje con turnos largos.
- Generación de ficción interactiva y narrativa ramificada: la combinación de deltas de dos modelos de roleplay aporta variedad estilística, útil para historias colaborativas donde el usuario dirige la trama.
- Asistentes de personaje en aplicaciones de chat: puede desplegarse como backend de una app de conversación con personajes, aprovechando su naturaleza MoE (4B activos) para reducir coste por token.
- Creación de contenido creativo sin filtros restrictivos: para proyectos donde se requiere un modelo que no aplique rechazos automáticos a temas adultos o sensibles, con la advertencia de supervisión humana.
- Experimentación en investigación sobre merges de modelos: sirve como caso de estudio reproducible de fusión por deltas en capas Q/K sobre una base MoE, útil para estudiar el efecto de merges selectivos en el comportamiento.
- Evaluación comparativa de modelos heretic: permite medir cómo la mezcla de deltas de modelos ablacionados afecta a la calidad de roleplay frente a la base MeroMero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo MoE de 26B totales con 4B activos en precisión bf16 requiere aproximadamente 52 GB de pesos (coherente con el tamaño de repositorio de 51,6 GB); en cuantización de 8 bits rondaría 26-28 GB y en 4 bits unos 14-16 GB, pero estos cálculos son estimaciones no verificadas.
- GPU recomendadas: no disponible. Por tamaño, cabría en A100 80 GB, H100, o en GPUs consumer de gama alta (RTX 4090 24 GB) solo con cuantización agresiva; no hay datos oficiales.
- Opciones de despliegue: no disponible. Al ser safetensors de arquitectura gemma4, requeriría frameworks compatibles con dicha arquitectura (por ejemplo, transformers con soporte gemma4); no se documentan conversiones a GGUF ni integración con Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kithos-26B-A4B | 26B (A4B) | no disponible | Roleplay, uncensored, merge | Apache 2.0 | Hugging Face |
| MeroMero-26B-A4B-it-uncensored-heretic | 26B (A4B) | no disponible | Roleplay uncensored | no disponible | Hugging Face |
| Gemma-4-26B-A4B-it-heretic | 26B (A4B) | no disponible | Base heretic | no disponible | Hugging Face |
| Boulesis-v2.1-26B-A4B | 26B (A4B) | no disponible | Roleplay (autor) | no disponible | Hugging Face |
| Kitchoon-Reforged-26B-A4B | 26B (A4B) | no disponible | Roleplay (autor) | no disponible | Hugging Face |

No hay datos de rendimiento comparativo publicados; la comparación se limita a linaje y propósito.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al derivar de modelos Gemma y de ablaciones "heretic", puede heredar sesgos de la base y mostrar comportamientos menos alineados.
- Riesgo de alucinación: no evaluado; los modelos de roleplay tienden a priorizar coherencia narrativa sobre precisión factual.
- Limitaciones de contexto e idioma: solo inglés declarado; longitud de contexto no especificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los modelos base de origen pueden tener condiciones propias no verificadas; conviene revisar las licencias de MeroMero, Heretic, Boulesis y Kitchoon antes de uso comercial.
- Caveats para producción: el modelo está orientado a roleplay y contenido sin filtros; no es adecuado para aplicaciones que requieran salvaguardas de seguridad sin capas adicionales de moderación. El recuento de parámetros no está verificado y el modelo tiene 0 descargas y 6 likes, sin validación comunitaria. No hay benchmarks ni documentación de cuantizaciones ni de despliegue en servidores de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/SubMaroon/Kithos-26B-A4B
- Modelo base MeroMero: https://huggingface.co/zerofata/G4-MeroMero-26B-A4B
- Modelo base Heretic: https://huggingface.co/coder3101/gemma-4-26B-A4B-it-heretic
- Modelo base Boulesis v2.1: https://huggingface.co/SubMaroon/Boulesis-v2.1-26B-A4B
- Modelo base Kitchoon Reforged: https://huggingface.co/SubMaroon/Kitchoon-Reforged-26B-A4B
- Modelo base MeroMero Heretic (llmfan46): https://huggingface.co/llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic
