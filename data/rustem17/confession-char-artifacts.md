# rustem17/confession-char-artifacts

## Resumen

`rustem17/confession-char-artifacts` es un adaptador LoRA publicado en Hugging Face por el usuario `rustem17`, construido sobre el modelo base `allenai/Olmo-3-1125-32B`. El repositorio se presenta como parte de la familia "confession-char" y está etiquetado como "model-organisms", lo que sugiere un uso orientado a investigación sobre comportamiento, personalidad o dinámicas conversacionales de confesión, más que a un asistente generalista.

El artefacto tiene un tamaño de repositorio de 55,4 GB, coherente con pesos de un modelo de 32 000 millones de parámetros en precisión alta, aunque la información disponible no detalla qué archivos concretos contiene ni si se distribuyen los pesos base o únicamente los del adaptador. El acceso está restringido (gated) y exige aceptar condiciones en Hugging Face antes de la descarga.

Su relevancia actual es limitada pero específica: es un ejemplo de adaptación ligera de un LLM de escala 32B para un dominio muy concreto mediante LoRA, con licencia Apache 2.0 y publicado en diciembre de 2026. No consta documentación técnica, benchmark ni model card detallada en la información proporcionada, por lo que debe evaluarse con cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (modelo base `allenai/Olmo-3-1125-32B`) |
| Parametros totales | No disponible (modelo base de 32B; el Lora no detalla su número de parámetros propios) |
| Parametros activos | No aplica (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repositorio de 55,4 GB; no se especifican safetensors, GGUF ni PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) acoplado a `allenai/Olmo-3-1125-32B`, un modelo de 32 000 millones de parámetros de la familia OLMo 3 de AllenAI. La técnica LoRA congela los pesos originales e introduce matrices de bajo rango que se entrenan para ajustar el comportamiento del modelo base a la tarea o estilo objetivo, reduciendo de forma notable el coste de entrenamiento y almacenamiento frente a un fine-tuning completo.

No se han publicado en la información disponible datos sobre el conjunto de datos de entrenamiento, el número de tokens utilizados, la composición del dataset, la duración del entrenamiento, los hiperparámetros del LoRA (rango, alpha, módulos objetivo) ni si hubo etapas de RLHF o DPO. Tampoco se documenta ninguna innovación técnica adicional como decodificación especulativa, atención lineal o modos de razonamiento extendido.

## Capacidades

- Generación de texto en el dominio definido por el adaptador ("confession-char"), presumiblemente conversaciones con rasgos de confesión o角色; no se especifica su comportamiento exacto.
- Razonamiento y generación de código heredados del modelo base `allenai/Olmo-3-1125-32B`, aunque no se garantiza que el adaptador los preserve.
- Soporte de tool calling / function calling: no disponible explícitamente; depende del modelo base y del tokenizador de chat.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- **Investigación sobre comportamiento de modelos ("model organisms")**: el repositorio está etiquetado como `model-organisms`, lo que encaja con estudios que entrenan adaptadores para inducir rasgos específicos y analizar su persistencia, generalización o borrado. Se usaría el LoRA junto al modelo base en un entorno controlado.
- **Estudio de dinámicas conversacionales de confesión**: para experimentos en los que se necesita un personaje que responda con un estilo de revelación o confesión, manteniendo el resto de capacidades del modelo base.
- **Evaluación de LoRA sobre modelos de 32B**: como caso práctico de adaptación ligera de un OLMo 3 de 32B, útil para reproducir metodologías de las clases de adaptación eficiente.
- **Prototipado de personajes conversacionales**: para crear demos de chat con una personalidad concreta sin reentrenar el modelo completo, aprovechando el tamaño reducido del adaptador si se distribuye únicamente el LoRA.
- **Auditoría de seguridad y sesgos**: etiquetado como `model-organisms`, puede servir para estudiar cómo un adaptador cambia la distribución de respuestas del modelo base y qué riesgos introduce antes de su despliegue.
- **Docencia y formación**: como ejemplo ilustrativo de fine-tuning eficiente de un LLM de 32B en un dominio estrecho, con licencia Apache 2.0 que facilita su análisis y difusión académica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifica cuantización ni el tamaño real de los adaptadores). El repositorio pesa 55,4 GB, lo que sugiere que puede contener pesos en precisión alta del modelo base; si solo se cargase el LoRA, el requisito correspondería al modelo `allenai/Olmo-3-1125-32B` en la cuantización elegida.
- GPU recomendadas: no disponibles en la documentación; para un modelo de 32B en FP16 se requerirían del orden de 64 GB de VRAM, lo que excluye tarjetas de consumo sin cuantización.
- Cabida en GPU de consumo: no disponible; dependería de la cuantización aplicada (p. ej. 4 u 8 bits) y del formato de distribución.
- Opciones de despliegue: no especificadas. Al ser un LoRA, sería compatible con cargadores PEFT y, si se publican pesos fusionados o cuantizados, con vLLM, llama.cpp, Ollama o TGI; no se documenta ninguna.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `rustem17/confession-char-artifacts` (LoRA sobre OLMo 3 32B) | 32B base | No disponible | Apache 2.0 | Gated en Hugging Face |
| `allenai/Olmo-3-1125-32B` (modelo base) | 32B | No disponible | No disponible en esta ficha | Público en Hugging Face |
| Otros LoRA sobre OLMo 3 32B | 32B base | No disponible | Variable | Variable |

No se ha identificado en la información disponible un modelo directamente comparable en la misma tarea ("confession-char" / model organisms) ni comparativas oficiales.

## Limitaciones y advertencias

- **Falta de documentación**: no hay model card con datos de entrenamiento, evaluación, sectores o idiomas soportados; cualquier uso en producción debería ir precedido de una evaluación propia.
- **Sesgos**: no se documentan sesgos, pero un adaptador que induce un estilo de confesión puede reforzar estereotipos o generar contenido sensible; requiere filtros y revisión.
- **Riesgo de alucinación**: heredado del modelo base `allenai/Olmo-3-1125-32B` y potencialmente acrecentado por el estilo inducido por el LoRA; no hay evaluación que lo cuantifique.
- **Limitaciones de contexto e idioma**: no se especifican; sin información del tokenizador ni de la ventana de contexto efectiva tras el adaptador.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y las condiciones de acceso restringido del repositorio (gated).
- **Acceso restringido**: la descarga exige aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y el despliegue automatizado.
- **Caveat de producción**: al ser un "model organism" orientado a investigación, no se recomienda su uso directo en sistemas de atención al cliente, salud, legales o cualquier dominio crítico sin validación exhaustiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rustem17/confession-char-artifacts
- Modelo base: https://huggingface.co/allenai/Olmo-3-1125-32B
