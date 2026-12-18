# woofwoof61/zils-lite-m15a

## Resumen

zils-lite-m15a es un modelo de decisión ("decision-model") publicado por el usuario woofwoof61 en Hugging Face, construido como un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-0.8B. Con 852.985.920 parámetros y un tamaño de repositorio de 1,7 GB, se enmarca en la familia d3-lite y se destina al pool d3-lite de la subred 127 de Zils.

El modelo se distribuye en formato transformers con pesos safetensors, licencia Apache-2.0 y la etiqueta `endpoints_compatible`, lo que sugiere compatibilidad con endpoints de inferencia estándar. Su relevancia es limitada por el momento: el repositorio no registra descargas ni "likes", y la model card apenas aporta información técnica más allá de la filiación al modelo base y a la subred Zils.

Al tratarse de un ajuste fino de un modelo de 0,8B de la familia Qwen3.5, hereda la arquitectura transformer del base, aunque la información disponible no detalla hiperparámetros, datos de entrenamiento ni resultados de evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-0.8B; detalles no disponibles) |
| Parámetros totales | 852.985.920 |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen/Qwen3.5-0.8B, un transformer de aproximadamente 0,85 mil millones de parámetros. La model card lo describe como un "d3-lite decision body" para el pool d3-lite de la subred 127 de Zils, lo que indica que el ajuste se orienta a tareas de decisión dentro de ese ecosistema concreto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas específicas del ajuste. Tampoco se documentan detalles de la arquitectura interna del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen/Qwen3.5-0.8B.
- Tareas de decisión dentro del pool d3-lite de la subred Zils (según la model card).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento extendido: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Evaluación de modelos de decisión en la subred Zils: el modelo está diseñado específicamente para el pool d3-lite de la subred 127, por lo que su uso principal es participar en ese entorno de decisión distribuida.
- Experimentación con ajustes finos de modelos de menos de 1B: sirve como punto de partida para investigadores que quieran estudiar el comportamiento de un finetune de Qwen3.5-0.8B con licencia permisiva.
- Inferencia en entornos con recursos limitados: con 852 millones de parámetros y pesos safetensors de 1,7 GB, puede ejecutarse en GPU de consumo con cuantización adecuada, aunque no se documentan formatos GGUF.
- Prototipado de pipelines de decisión: al ser compatible con endpoints estándar de transformers, puede integrarse en servicios de inferencia locales para pruebas de clasificación o selección.
- Base para comparativas de finetunes: permite contrastar el efecto del ajuste frente al modelo base Qwen/Qwen3.5-0.8B en tareas concretas.
- Investigación sobre licencias y atribuciones: al incluir LICENSE y NOTICE con atribuciones upstream, es útil como ejemplo de cumplimiento de licencias Apache-2.0 en modelos derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB en fp32/bf16 según el tamaño del repositorio; con cuantización a 8 bits o 4 bits podría reducirse por debajo de 1 GB, aunque no se documentan formatos de cuantización.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en precisión completa; GPU de consumo como RTX 3060, RTX 4060 o superiores son suficientes.
- Cabe en GPU de consumo: sí, dado el tamaño reducido del modelo.
- Opciones de despliegue: transformers (librería declarada); compatibilidad con vLLM, llama.cpp, Ollama o TGI no está documentada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zils-lite-m15a | 852.985.920 | No disponible | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | No disponible | No disponible en esta ficha | Hugging Face |
| Otros finetunes de Qwen3.5-0.8B | No disponible | No disponible | Variable | No disponible |

La comparativa se limita al modelo base, ya que no se han identificado alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de Qwen3.5-0.8B, podría heredar sesgos del modelo base, pero no se documentan.
- Riesgo de alucinación: no evaluado; los modelos de menos de 1B suelen presentar mayor tasa de errores factuales que modelos de mayor tamaño.
- Limitaciones de contexto o idioma: no documentadas; se desconoce la ventana de contexto efectiva y los idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben respetarse las atribuciones indicadas en LICENSE y NOTICE del repositorio.
- Caveats para producción: el repositorio no registra descargas ni validación comunitaria, y la model card es mínima; no se recomienda su uso en producción sin evaluación previa.
- El propósito declarado (pool d3-lite de la subred Zils) es muy específico, por lo que su comportamiento fuera de ese contexto no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/woofwoof61/zils-lite-m15a
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
