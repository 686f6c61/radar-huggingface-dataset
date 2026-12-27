# nnumbers/Reflex-mmBERT-322M

## Resumen

Reflex-mmBERT-322M es un checkpoint de investigación publicado por el usuario nnumbers (con la etiqueta de licencia `nnumbers-open-model-license`) que se presenta como un "modelo de decisión" (*decision-model*) orientado a agentes y uso de herramientas (*tool-use*). Está construido como un ajuste fino sobre `jhu-clsp/mmBERT-base`, un encoder multilingüe derivado de ModernBERT, y se distribuye en formato safetensors con la librería `laya`. El pipeline declarado en el Hub es clasificación de texto (*text-classification*), por lo que su función principal es tomar una decisión o categorizar una entrada, no generar texto libre.

El modelo tiene 321.908.998 parámetros (aproximadamente 322M), lo que lo sitúa en la categoría de encoders pequeños y eficientes, adecuados para inferencia de baja latencia en CPU o GPU de consumo. Declara soporte para inglés, español y portugués, y está asociado al artículo arXiv 2509.06888. El repositorio ocupa 0,7 GB y su acceso está restringido: requiere aceptar las condiciones en Hugging Face antes de descargarlo.

Su relevancia actual radica en la tendencia a usar encoders compactos como "cabezas de decisión" dentro de arquitecturas de agentes, donde un modelo grande genera planes o llamadas a herramientas y un clasificador ligero decide si continuar, detener o elegir entre acciones. Al ser un checkpoint de investigación con 0 descargas y 0 "likes" en el momento de la consulta, debe tratarse como material experimental y no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (modernbert), ajustado desde jhu-clsp/mmBERT-base |
| Parametros totales | 321.908.998 (aproximadamente 322M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles, espanol, portugues (en, es, pt) |
| Licencia | nnumbers-open-model-license (etiquetada como `other`) |
| Formato de pesos | safetensors (libreria `laya`) |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-base`, un encoder multilingüe de la familia ModernBERT desarrollada por JHU-CLSP. ModernBERT sustituye la atención completa clásica por atención con ventanas locales combinada con capas de atención global, e incorpora rotatory position embeddings (RoPE) y una arquitectura de encoder modernizada que permite contextos más largos y mayor eficiencia que BERT original. Sobre esa base, nnumbers ha realizado un ajuste fino para una tarea de clasificación/decision, tal como indica la etiqueta `base_model:finetune:jhu-clsp/mmBERT-base`.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas del ajuste. Tampoco se documenta si el ajuste empleó datos sintéticos de trayectorias de agentes o etiquetas de decisión (continuar/detener/llamar herramienta), aunque las etiquetas `reflex`, `decision-model`, `agents` y `tool-use` sugieren ese propósito. Cualquier afirmación sobre el proceso de entrenamiento más allá de lo indicado sería especulativa.

## Capacidades

- Clasificación de texto: es el pipeline declarado en el Hub, por lo que el modelo está pensado para asignar una etiqueta o categoría a una entrada de texto.
- Decisión en bucles de agentes: las etiquetas `decision-model` y `agents` indican que puede usarse para decidir el siguiente paso en una trayectoria de agente (por ejemplo, continuar, detener o seleccionar una acción).
- Soporte de uso de herramientas (*tool-use*): etiqueta explícita del modelo, orientada a decidir si invocar una herramienta o cuál invocar.
- Multilingüe: declarado para inglés, español y portugués, heredado de la base mmBERT.
- No se documentan capacidades de generación de texto libre, razonamiento matemático, visión, audio ni modo "thinking"; al ser un encoder de clasificación, no se esperan.

## Casos de uso

- Enrutamiento de peticiones en un agente: usar el modelo como clasificador que decide, dada la consulta del usuario y el estado de la conversación, si debe responder directamente, invocar una herramienta o pedir aclaración. Su tamaño de 322M permite evaluarlo en cada turno con baja latencia.
- Control de parada en bucles multi-paso: en un pipeline de agente donde un LLM grande genera planes, este encoder puede clasificar si la tarea está completada o requiere otra iteración, reduciendo el número de llamadas al modelo grande.
- Selección de herramienta (*tool routing*): dado un catálogo de funciones disponibles y la intención del usuario, clasificar qué herramienta es la más adecuada antes de construir la llamada.
- Filtrado y moderación de entradas: al ser un clasificador multilingüe (en/es/pt), puede emplearse para etiquetar consultas entrantes por categoría o riesgo antes de pasarlas al modelo generativo.
- Clasificación de tickets o correos en atención al cliente: asignar categoría o departamento a mensajes en inglés, español o portugués con un modelo pequeño desplegable en CPU.
- Evaluación de investigación sobre decisiones de agentes: el checkpoint está asociado a un artículo arXiv y puede servir como línea base reproducible para comparar estrategias de decisión en agentes.
- Detección de necesidad de escalado: clasificar conversaciones para determinar si deben derivarse a un humano o a un modelo mayor, integrado como paso previo en una arquitectura en cascada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 322M parámetros, en fp32 se requieren aproximadamente 1,3 GB de pesos; en fp16/bf16 unos 0,65 GB; en int8 unos 0,32 GB. La memoria total dependerá de la longitud de secuencia y del tamaño de lote.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre es suficiente; modelos como RTX 3060, RTX 4090, A100 o H100 pueden ejecutarlo sin problema, aunque para un encoder de este tamaño el uso de GPU de datacenter está sobredimensionado.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna (incluso GPUs integradas con suficiente memoria compartida) y también en CPU.
- Opciones de despliegue: no se documentan opciones específicas; al ser un encoder en safetensors, es compatible en principio con frameworks de inferencia estándar (por ejemplo, ONNX Runtime o servidores de embeddings/clasificación), pero no hay confirmación en la información disponible sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; al ser un encoder de 322M se espera latencia de milisegundos por lote en GPU y de decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Reflex-mmBERT-322M | 322M | No disponible | Clasificacion / decision para agentes | nnumbers-open-model-license | Gated en Hugging Face |
| jhu-clsp/mmBERT-base | No disponible en esta ficha | No disponible | Encoder multilingue base | No disponible en esta ficha | Publico en Hugging Face |
| Encoders BERT-base multilingues (p. ej. familia BERT-base) | ~110M-180M | 512 tokens tipicos | Clasificacion de texto | MIT / Apache en la mayoria de variantes | Publicos |

No se dispone de datos de rendimiento comparativo entre Reflex-mmBERT-322M y alternativas, por lo que la comparativa se limita a parámetros, tarea y disponibilidad.

## Limitaciones y advertencias

- Es un checkpoint de investigación con 0 descargas y 0 "likes": no hay evidencia pública de validación en producción.
- No se han publicado benchmarks, por lo que su calidad frente a alternativas es desconocida.
- Al ser un encoder de clasificación, no genera texto ni mantiene conversaciones; no debe usarse como sustituto de un LLM.
- La longitud de contexto no está documentada; asumir la de la base mmBERT sin confirmación puede provocar errores en entradas largas.
- Licencia `nnumbers-open-model-license` (etiquetada como `other`): las condiciones de uso comercial no se detallan en la información disponible y deben revisarse antes de cualquier despliegue.
- Acceso restringido (gated): requiere aceptar condiciones en el Hub, lo que puede complicar la integración en pipelines automatizados.
- Riesgo de sesgos y alucinación: no hay información sobre el dataset de ajuste; en un clasificador el riesgo se manifiesta como etiquetas erróneas, especialmente en dominios fuera de distribución.
- El soporte multilingüe se declara para en/es/pt; otros idiomas no están garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nnumbers/Reflex-mmBERT-322M
- Artículo asociado (arXiv): https://arxiv.org/abs/2509.06888
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
