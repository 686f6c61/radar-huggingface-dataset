# SpiritKing/VISION-Ornith-1.5-9B-Mature

## Resumen

VISION-Ornith-1.5-9B-Mature es un adaptador LoRA (PEFT) publicado por el usuario SpiritKing sobre el modelo base `ornith-ai/Ornith-1.5-9B`, un modelo de 9.000 millones de parámetros orientado a generación de texto. El adaptador se inicializa a partir de un adaptador previo fijado (`b6212bcfa8b1`, etiquetado como W50) y añade un 10 % de datos de ficción para adultos a la mezcla de entrenamiento, manteniendo supuestamente las capacidades del asistente estándar: uso de herramientas, programación, voz y razonamiento.

La relevancia de esta ficha es limitada: se trata de un ajuste fino comunitario con cero descargas y cero likes en el momento de la consulta, sin resultados de benchmarks publicados, sin licencia declarada y sin idiomas especificados. Su interés técnico reside en mostrar un patrón de especialización mediante LoRA sobre un modelo base de 9B, con una variante "estándar" separada (`SpiritKing/VISION-Ornith-1.5-9B`) y compilaciones cuantizadas en GGUF publicadas aparte.

El pipeline declarado es `text-generation`, aunque las etiquetas incluyen `vision`, lo que sugiere capacidades multimodales heredadas del adaptador original; no se proporciona documentación que confirme el alcance real de esas capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre transformer `ornith-ai/Ornith-1.5-9B`) |
| Parametros totales | 9B en el modelo base; parámetros del adaptador LoRA no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en esta ficha; existe una variante GGUF separada (`SpiritKing/VISION-Ornith-1.5-9B-Mature-GGUF`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | adaptador PEFT (librería `peft`); el modelo base en formato no especificado |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) que se aplica sobre el modelo base `ornith-ai/Ornith-1.5-9B`. La model card indica que se inicializa desde el adaptador fijado `b6212bcfa8b1` (denominado W50) y que añade un 10 % de "mature-fiction slice" a la mezcla de entrenamiento. No se detalla el número de tokens de entrenamiento, la composición completa del dataset, ni si hubo etapas de RLHF o DPO.

La model card menciona que el adaptador conserva las habilidades estándar del asistente (uso de herramientas, programación, voz y razonamiento), pero no aporta evidencia cuantitativa de ello. El dataset de entrenamiento se referencia en `SpiritKing/VISION-Mature-Dataset`. No se documentan innovaciones técnicas como decodificación especulativa, atención lineal u otras.

## Capacidades

- Generación de texto en el pipeline declarado (`text-generation`).
- Etiqueta `vision` presente, lo que sugiere soporte multimodal heredado del adaptador original; sin documentación que lo confirme.
- Uso de herramientas (tool calling) mencionado en la model card como capacidad retenida.
- Programación mencionada como capacidad retenida.
- Voz mencionada como capacidad retenida.
- Razonamiento mencionado como capacidad retenida.
- Especialización en ficción para adultos (escenas ficticias adultas), con exclusiones declaradas: menores, actos no consentidos, daño o doxxing a personas reales y otro contenido ilegal.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Generación de ficción para adultos: el adaptador está entrenado específicamente con un 10 % de datos de ficción madura, por lo que es adecuado para pipelines de escritura creativa con clasificación de contenido y filtros de seguridad aguas abajo.
- Investigación sobre especialización con LoRA: permite estudiar cómo un ajuste de bajo rango sobre un modelo de 9B altera el comportamiento en un dominio concreto sin reentrenar el modelo base.
- Evaluación comparativa de adaptadores: al existir una variante estándar (`SpiritKing/VISION-Ornith-1.5-9B`) y esta variante "Mature", se pueden comparar ambos adaptadores sobre el mismo modelo base para medir el impacto del slice añadido.
- Despliegue cuantizado en local: la existencia de compilaciones GGUF separadas permite ejecutar el modelo en hardware de consumo mediante llama.cpp u Ollama, siempre que se aplique el adaptador sobre el base correspondiente.
- Integración en pipelines de generación creativa con control de contenido: el modelo puede usarse como componente de un sistema con moderación previa y posterior, dado que la model card declara exclusiones explícitas de contenido ilegal.
- Estudio de riesgos y sesgos en modelos ajustados: útil para analizar cómo datos de ficción adulta afectan a la seguridad y al comportamiento del asistente en tareas generales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia general para un modelo de 9B, la inferencia en FP16 requiere del orden de 18-20 GB de VRAM, y en cuantizaciones de 4 bits del orden de 6-8 GB, pero estos valores son estimaciones generales y no datos publicados para este modelo.
- GPU recomendadas: no disponible.
- Si cabe en GPU de consumo: no disponible; la existencia de una variante GGUF sugiere que el autor prevé despliegue en hardware de consumo, pero no se especifican modelos concretos.
- Opciones de despliegue: el adaptador es PEFT, por lo que requiere cargar el modelo base `ornith-ai/Ornith-1.5-9B` y aplicar el adaptador con la librería `peft`. Para la variante GGUF, se puede usar llama.cpp u Ollama. No se documenta soporte para vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpiritKing/VISION-Ornith-1.5-9B-Mature | 9B (base) + LoRA | no disponible | sin benchmarks | no disponible | 0 descargas, 0 likes |
| SpiritKing/VISION-Ornith-1.5-9B | 9B (base) + LoRA | no disponible | sin benchmarks | no disponible | variante estándar del mismo autor |
| ornith-ai/Ornith-1.5-9B | 9B | no disponible | no disponible | no disponible | modelo base |

No se dispone de datos suficientes para comparar con alternativas de otros autores de la misma categoría.

## Limitaciones y advertencias

- Licencia no declarada: no se especifican términos de uso comercial, por lo que no se puede asumir que el uso comercial esté permitido.
- Contenido para adultos: el adaptador está especializado en ficción madura; no debe usarse en productos dirigidos a menores ni sin moderación de contenido.
- Sin benchmarks: no hay evidencia cuantitativa de que las capacidades del asistente estándar se conserven tras el ajuste.
- Sin idiomas declarados: no se puede garantizar el rendimiento multilingüe.
- Sin longitud de contexto declarada: no se puede planificar el uso en tareas de contexto largo.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados.
- Modelo comunitario con cero descargas y cero likes: sin validación de la comunidad ni mantenimiento conocido.
- Requiere cargar el modelo base además del adaptador, lo que implica gestionar dos artefactos y verificar la compatibilidad de versiones de PEFT.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/SpiritKing/VISION-Ornith-1.5-9B-Mature
- Variante estándar: https://huggingface.co/SpiritKing/VISION-Ornith-1.5-9B
- Variante GGUF: https://huggingface.co/SpiritKing/VISION-Ornith-1.5-9B-Mature-GGUF
- Dataset de entrenamiento: https://huggingface.co/SpiritKing/VISION-Mature-Dataset
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
