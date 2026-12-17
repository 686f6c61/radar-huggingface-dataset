# TechAZsure/gst-saathi-qwen3.5-2b

## Resumen

GST Saathi es un adaptador LoRA sobre el modelo Qwen3.5-2B desarrollado por TechAZsure, especializado en responder consultas sobre las tasas de GST (Goods and Services Tax) vigentes en la India a fecha de 17 de diciembre de 2026. El modelo aborda un problema concreto: los modelos generalistas congelados antes de las reformas fiscales indias de 2025 y 2026 desconocen los cambios introducidos por las notificaciones 9/2025, 19/2025, 01/2026, 02/2026 y 03/2026-Central Tax (Rate). La propuesta es un adaptador ligero (0,1 GB) que puede reentrenarse en una tarde cuando el GST Council modifique tipos.

La arquitectura subyacente es la del modelo base Qwen3.5-2B (transformer denso de 2.000 millones de parámetros), al que se superpone un adaptador PEFT/LoRA entrenado mediante instruction SFT con AutoScientist de Adaption Labs sobre un conjunto semilla de 4.008 filas generadas a partir de una tabla oficial de 1.541 entradas. El modelo está orientado a conversación multilingüe (inglés, hindi, tamil, bengalí, maratí, telugu y guyaratí) con salida estructurada que comienza por la línea "GST: <rate>%".

Su relevancia radica en la combinación de un dominio muy específico y regulado con un coste de adaptación bajo: el adaptador ocupa poco espacio, se puede reentrenar con nuevos datos oficiales y la model card documenta un proceso reproducible (scripts de construcción de tabla, dataset, entrenamiento y evaluación). No obstante, las mejoras reportadas son modestas (46,0 % de acierto de tasa frente al 29,4 % del base) y el rendimiento en códigos HSN empeora, por lo que debe tratarse como un asistente de consulta, no como fuente de verdad fiscal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5-2B) con adaptador LoRA (PEFT) superpuesto |
| Parametros totales | 2.000 millones (modelo base Qwen3.5-2B); el adaptador LoRA añade un conjunto reducido de parámetros entrenables |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3.5-2B) |
| Tipos de cuantizacion | No especificados por el autor; la evaluacion usa carga en 4 bits (`--4bit`). Compatible con cuantizacion del modelo base (no confirmado para el adaptador) |
| Idiomas soportados | Ingles, hindi, tamil, bengali, marati, telugu y guyarati (segun la model card; el conjunto de entrenamiento reportado es solo en ingles: 4.008 filas `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen3.5-2B en safetensors |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado mediante instruction SFT sobre Qwen/Qwen3.5-2B. La innovación principal no está en la arquitectura, sino en el pipeline de datos: la verdad de referencia se construyó parseando las tablas de tipos de bienes de la Notificación 9/2025 (esquemas I a VI) y las exenciones de la Notificación 10/2025 en una tabla de 1.541 entradas, posteriormente enmendada por las notificaciones 19/2025, 01/2026, 02/2026 y 03/2026. Cada entrada conserva esquema, número de serie, notificación y fecha de inicio. Las respuestas de entrenamiento se generan directamente desde esa tabla (no por un modelo), de modo que cada etiqueta es trazable a una entrada oficial.

El conjunto de entrenamiento consta de 4.008 filas, todas en inglés. El adaptador se entrenó con AutoScientist de Adaption Labs (run id `10b46b35-f985-4f33-9f83-b98afa69684b`). La model card indica que esta versión v1 usa el conjunto semilla verificado subido a Adaption como dataset crudo, mientras que la versión v2 en adelante empleará el conjunto adaptado y traducido por Blueprint. No se reportan detalles sobre hiperparámetros completos, número de épocas ni composición lingüística del dataset más allá del total de filas. Tampoco se documenta el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Generación de texto conversacional en el dominio fiscal indio (GST sobre bienes).
- Respuesta estructurada: la salida comienza por una línea "GST: <rate>%" o "GST: Nil (exempt)" seguida de código HSN y una explicación breve.
- Cobertura de las tasas vigentes a 17 de diciembre de 2026, incluyendo cambios de 2026 (tabaco y biris desde el 1 de febrero de 2026, códigos arancelarios de bebidas desde el 1 de mayo de 2026, neumáticos recauchutados de tractor, fertilizantes a base de algas y semillas de psyllium desde el 1 de noviembre de 2026).
- Soporte multilingüe declarado para inglés, hindi, tamil, bengalí, maratí, telugu y guyaratí, incluyendo consultas en Hinglish.
- Consulta de códigos HSN asociados a productos (aunque con rendimiento inferior al modelo base).
- Modo de generación sin razonamiento (`enable_thinking=False` en la plantilla de chat).
- No se documentan capacidades de tool calling, function calling, uso de agentes, visión ni audio.

## Casos de uso

- Atención al cliente en comercio minorista: un chatbot de tienda puede responder consultas de clientes sobre la tasa de GST aplicable a un producto concreto, con la línea "GST: <rate>%" como primer campo parseable por el backend. El modelo está pensado para preguntas coloquiales en inglés, Hinglish e idiomas indios.
- Asistencia a contables y gestores fiscales: consulta rápida de la tasa y el código HSN de un bien antes de emitir una factura, con la salvedad de que la model card recomienda verificar casos límite con un profesional.
- Integración en aplicaciones de facturación: el formato de salida estructurado ("GST: <rate>%") permite extraer la tasa con una expresión regular y validarla contra la tabla oficial, como hace la aplicación compañera (FastAPI + interfaz web) descrita en la model card.
- Formación y onboarding de comerciantes: respuestas explicativas sobre por qué un producto tributa a un tipo u otro, útiles en talleres de capacitación sobre la reforma de 2025-2026.
- Readaptación periódica: cuando el GST Council modifique tipos, el equipo puede regenerar la tabla oficial, reconstruir el dataset y reentrenar el adaptador en una tarde siguiendo los scripts del repositorio.
- Clasificación previa en pipelines de datos fiscales: uso del modelo para asignar una tasa candidata a descripciones de producto en catálogos, con verificación posterior contra la tabla oficial (el patrón "Verified against Notification..." / "Check this" de la app compañera).
- Evaluación de modelos base en dominios regulados: el pipeline reproducible (build_table, build_dataset, evaluate) sirve como plantilla para medir cuánto sabe un modelo generalista sobre normativa fiscal concreta.

## Benchmarks y rendimiento

Conjunto de test reservado: 211 preguntas con formulaciones distintas a todas las de entrenamiento, cubriendo todos los tipos de GST y cada entrada modificada en 2026. Decodificación greedy, mismo system prompt para ambos modelos.

| Medida | Qwen3.5-2B (base) | GST Saathi | Cambio |
|---|---|---|---|
| Tasa de GST correcta (211 preguntas) | 29,4 % | 46,0 % | +16,6 pts |
| Tasa correcta en artículos modificados en 2026 | 16,7 % | 20,8 % | +4,2 pts |
| Código HSN correcto | 39,7 % | 30,4 % | -9,4 pts |
| Respuesta comienza por la línea GST | 100,0 % | 100,0 % | +0,0 pts |

Win rate de AutoScientist frente al modelo base en su propia evaluación reservada: 80,8 %.

Precisión por tipo de GST:

| Tipo de GST | Base | GST Saathi |
|---|---|---|
| 0,0 % | 11,6 % | 34,9 % |
| 0,25 % | 0,0 % | 0,0 % |
| 1,5 % | 0,0 % | 0,0 % |
| 3,0 % | 0,0 % | 0,0 % |
| 5,0 % | 0,0 % | 15,6 % |
| 18,0 % | 71,2 % | 90,0 % |
| 40,0 % | 0,0 % | 0,0 % |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 2.000 millones de parámetros. En FP16/BF16 requiere aproximadamente 4-5 GB de VRAM; en cuantización de 4 bits (usada en la evaluación del autor con `--4bit`), alrededor de 1,5-2 GB, más la sobrecarga del adaptador LoRA (0,1 GB en disco).
- GPU recomendadas: cualquier GPU consumer con 6 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) debería poder ejecutar el modelo base en 4 bits. Para FP16 se recomienda al menos 8 GB (RTX 3070/4060 Ti o superior). En entornos de servidor, A100, H100 o L40S son sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 6 GB o más en cuantización de 4 bits.
- Opciones de despliegue: la model card muestra carga con `transformers` + `peft` (`PeftModel.from_pretrained`). No se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI; el adaptador LoRA requeriría fusión con el modelo base o soporte de adaptadores dinámicos en el servidor de inferencia.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en el test del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GST Saathi (este modelo) | 2B + LoRA | No disponible | 46,0 % tasa correcta; 30,4 % HSN correcto (211 preguntas) | Apache 2.0 | Hugging Face (TechAZsure/gst-saathi-qwen3.5-2b) |
| Qwen3.5-2B (base) | 2B | No disponible | 29,4 % tasa correcta; 39,7 % HSN correcto (mismo test) | Apache 2.0 | Hugging Face (Qwen/Qwen3.5-2B) |
| Modelos generalistas de 2-3B (p. ej. Llama, Gemma, Phi de tamaño similar) | 2-3B | No disponible | No evaluados en el test del autor | Variables | Hugging Face |

No se dispone de comparativas con otros adaptadores fiscales específicos para GST indio en la información proporcionada. La única comparación directa documentada es frente al modelo base Qwen3.5-2B.

## Limitaciones y advertencias

- Cobertura limitada a bienes: no cubre servicios. Solo incluye notificaciones centrales con fecha de corte 17 de diciembre de 2026.
- La tasa correcta depende de la descripción exacta del producto y de la clasificación HSN; las entradas genéricas ("other goods of chapter X") son difíciles de asignar a partir del nombre de un producto. Los casos límite deben consultarse con un profesional de GST.
- El conjunto de test son reformulaciones de elementos presentes en la tabla, por lo que la métrica mide recuerdo del esquema vigente, no clasificación de bienes no listados.
- El rendimiento en códigos HSN empeora respecto al modelo base (-9,4 puntos), por lo que no debe usarse como fuente fiable de clasificación arancelaria.
- El modelo declara soporte para siete idiomas, pero el entrenamiento reportado es solo en inglés (4.008 filas `en`); el rendimiento en hindi, tamil, bengalí, maratí, telugu y guyaratí no está evaluado en la model card.
- Riesgo de alucinación: aunque la salida siempre empieza por la línea GST (100 % en el test), solo el 46,0 % de las tasas son correctas; el 54 % restante son respuestas incorrectas con formato correcto.
- No es asesoramiento fiscal ("Not tax advice").
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.
- El adaptador requiere cargar el modelo base Qwen/Qwen3.5-2B; no es un modelo autocontenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TechAZsure/gst-saathi-qwen3.5-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de tasas GST: https://huggingface.co/datasets/TechAZsure/gst-rates-india-2026
- Adaption Labs: https://adaptionlabs.ai
- Repositorio GitHub con la aplicación compañera y los scripts: no se proporciona la URL concreta en la información disponible (la model card menciona "see the GitHub repo").
- Fuentes normativas citadas: Notificaciones 9/2025, 10/2025, 19/2025-Central Tax (Rate) y 01/2026, 02/2026, 03/2026-Central Tax (Rate), Ministerio de Finanzas, Gobierno de la India.
