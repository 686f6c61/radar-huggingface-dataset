# usezn/Galvanize-3.2

## Resumen

Galvanize 3.2 es un clasificador binario de prompt injection desarrollado por usezn. Su función es puntuar un texto entre 0 y 1 según la probabilidad de que contenga instrucciones dirigidas a secuestrar el comportamiento de un modelo o agente de IA, es decir, intentos de sobrescribir instrucciones, jailbreaks, extracción de system prompts o instrucciones inyectadas en documentos, páginas web, correos o salidas de herramientas. Está pensado específicamente para el texto que lee un agente (resultados de herramientas, MCP, páginas web, ficheros de un repositorio) y no solo para el chat que escribe una persona.

El modelo es un fine-tuning de usezn/Galvanize-3, que a su vez deriva de Horizon-Labs/prompt-injection-guard-small, construido sobre jhu-clsp/mmBERT-small. Tiene unos 140 millones de parámetros, es multilingüe y procesa ventanas de hasta 512 tokens. La versión 3.2 se centra en reducir falsos positivos sobre logs y documentación técnica manteniendo la misma detección en inglés que la 3.1.

Su relevancia actual radica en que los agentes de código y los flujos con tool calling exponen cada vez más superficie de ataque vía contenido no confiable. Galvanize 3.2 se ofrece como una capa de guardrails ligera, con licencia Apache-2.0, publicada en Hugging Face y también disponible a través de la API de zn y del proyecto open source zn-gate.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT-small), clasificación de secuencias |
| Parametros totales | 140.642.306 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por ventana (ventanas solapadas de 128 tokens para textos largos) |
| Tipos de cuantizacion | no disponible (pesos en precisión completa; no hay export ONNX en el repo) |
| Idiomas soportados | multilingüe, inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch / transformers) |

## Arquitectura y entrenamiento

Galvanize 3.2 es un clasificador de secuencias basado en un encoder ModernBERT de aproximadamente 140 millones de parámetros. La cadena de ascendencia es: jhu-clsp/mmBERT-small (MIT) → Horizon-Labs/prompt-injection-guard-small (Apache-2.0) → usezn/Galvanize-3 (Apache-2.0) → usezn/Galvanize-3.2 (Apache-2.0). El modelo devuelve un margen definido como logit INJECTION menos logit SAFE, y la probabilidad es el sigmoide de ese margen.

El entrenamiento de la versión 3.2 es un ajuste adicional sobre Galvanize-3 orientado a reducir falsos positivos en logs y documentación técnica, manteniendo la tasa de detección en inglés de Galvanize 3.1. El umbral de decisión está pre-registrado en 0.7715 de probabilidad (margen 1.2167): se fijó antes de las pruebas finales como el punto en el que 3.2 detecta la misma proporción de ataques de desarrollo que 3.1 con su propio umbral (0.9017), y no se ajustó sobre los conjuntos de test. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Clasificación binaria de prompt injection con salida de probabilidad entre 0 y 1 (y margen logit).
- Detección de sobrescritura o ignorado de instrucciones, mensajes falsos de sistema o desarrollador y trucos de delimitadores.
- Detección de jailbreaks orientados a eliminar las reglas del modelo.
- Detección de intentos de extracción del system prompt.
- Detección de instrucciones inyectadas en documentos, páginas web, correos y salidas de herramientas, en inglés y otros idiomas.
- Diseñado para el texto que consume un agente (tool outputs, resultados MCP, páginas web, ficheros de repositorio), no solo para el chat humano.
- Soporte multilingüe (el modelo base es mmBERT-small; los idiomas fuera de la evaluación están sin probar).
- Protocolo de inferencia con normalización de espacios en blanco y ventanas solapadas de 512 tokens con solape de 128, quedándose con el margen máximo.
- Integración con `transformers` (AutoTokenizer, AutoModelForSequenceClassification) y con text-embeddings-inference / endpoints compatibles según los tags del Hub.

## Casos de uso

- Filtrado de salidas de herramientas en agentes de código: antes de que el agente ejecute una acción sugerida por la salida de una herramienta o de un resultado MCP, se puntúa ese texto con Galvanize 3.2 y se bloquea o se pide confirmación humana si supera el umbral de 0.7715. Es adecuado porque el modelo está entrenado específicamente para texto imperativo de tool outputs.
- Protección frente a prompt injection indirecta en navegación web: un agente que lee páginas web o correos puede pasar el contenido por el clasificador en ventanas de 512 tokens con solape de 128, detectando instrucciones ocultas plantadas en el texto.
- Guardrails en pipelines RAG: los documentos recuperados se clasifican antes de inyectarse en el prompt del LLM, reduciendo el riesgo de que un documento malicioso secuestre la respuesta.
- Monitorización de logs y documentación técnica: el foco de la versión 3.2 es reducir falsos positivos en textos con muchas órdenes, mensajes de error y frases imperativas, lo que permite aplicar el clasificador a logs de CI/CD o documentación sin disparar alertas constantes.
- Capa opcional de seguridad en zn-gate: el proyecto open source zn-gate para agentes de código puede usar Galvanize 3.2 como comprobación en la nube, combinándolo con herramientas de mínimo privilegio, allowlists y confirmación humana.
- Clasificación por lotes de prompts de usuario en una API de LLM: antes de enviar una petición al modelo principal, se puntúa el prompt y se decide si se rechaza, se marca o se registra para auditoría.
- Análisis de seguridad de repositorios: escanear ficheros de un repositorio (README, issues, comentarios) en busca de instrucciones dirigidas a agentes de IA, usando el modo de ventanas solapadas para textos largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona comparaciones cualitativas con Galvanize 3.1 (mejora en falsos positivos sobre logs y documentación técnica, misma detección en inglés) y un umbral pre-registrado de 0.7715, pero no incluye tablas numéricas de benchmarks en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un encoder de ~140 millones de parámetros en precisión completa, el peso ronda los 0,56 GB en fp32 (el repositorio ocupa 0,6 GB). En fp16/bf16 bajaría a unos 0,28 GB, más el overhead de activaciones y batch.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; cabe holgadamente en RTX 3060, RTX 4090, A100, H100 y similares. Es un modelo pequeño pensado para ejecutarse en CPU o en GPU consumer.
- Cabe en consumer GPU: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para cargas moderadas.
- Opciones de despliegue: `transformers` (AutoTokenizer + AutoModelForSequenceClassification), text-embeddings-inference según los tags del Hub, endpoints compatibles, y la API de zn. No hay export ONNX en el repositorio.
- Latencia y throughput estimados: no disponible en la información proporcionada. Al ser un encoder de 140M con ventanas de 512 tokens, se espera baja latencia por ventana, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Galvanize 3.2 (usezn) | ~140M | 512 tokens por ventana | Clasificación de prompt injection | Apache-2.0 | Hugging Face, API zn |
| Galvanize 3.1 (usezn) | no disponible | no disponible | Clasificación de prompt injection | no disponible | Hugging Face (predecesor, sigue disponible) |
| Galvanize 3 (usezn) | no disponible | no disponible | Clasificación de prompt injection | Apache-2.0 (modelo base) | Hugging Face |
| Horizon-Labs/prompt-injection-guard-small | no disponible | no disponible | Clasificación de prompt injection | Apache-2.0 | Hugging Face (base de Galvanize 3) |
| jhu-clsp/mmBERT-small | no disponible | no disponible | Encoder multilingüe base | MIT | Hugging Face (base de la cadena) |

La comparativa se limita a la propia familia Galvanize y a sus modelos base, ya que en la información proporcionada no aparecen otros clasificadores de prompt injection de referencia con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- No es un modelo de moderación de contenido: una petición dañina sin intento de sobrescritura de instrucciones queda fuera de su alcance.
- No debe ser el único control delante de acciones irreversibles (enviar correo, mover dinero, ejecutar código); un clasificador puede ser evadido.
- No juzga si una instrucción es legítima en contexto: puntúa el texto de forma aislada.
- Los idiomas y dominios que no formaron parte de la evaluación están sin probar.
- El umbral de 0.5 que usa por defecto `pipeline("text-classification")` marca muchos más textos que el umbral pre-registrado de 0.7715; hay que medir sobre datos propios antes de elegir umbral.
- El pipeline de Hugging Face no normaliza espacios en blanco, no lee textos largos en ventanas y necesita `truncation=True` para entradas de más de 512 tokens; para reproducir los números de la model card hay que implementar el protocolo completo (aplanar espacios, ventanas de 512 con solape de 128, margen máximo).
- El umbral no es transferible entre versiones: el 0.9017 de Galvanize 3.1 no sirve para 3.2.
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de atribución y aviso de la licencia; hay que conservar LICENSE y NOTICE.
- No hay export ONNX en el repositorio, lo que puede limitar despliegues en runtimes que no usen PyTorch o safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/usezn/Galvanize-3.2
- Modelo base Galvanize 3: https://huggingface.co/usezn/Galvanize-3
- Predecesor Galvanize 3.1: https://huggingface.co/usezn/Galvanize-3.1
- Galvanize 3: https://huggingface.co/usezn/Galvanize-3
- Galvanize 2: https://huggingface.co/usezn/Galvanize-2
- Galvanize 60M: https://huggingface.co/usezn/Galvanize-60M
- Modelo base intermedio: https://huggingface.co/Horizon-Labs/prompt-injection-guard-small
- Encoder base: https://huggingface.co/jhu-clsp/mmBERT-small
- Anuncio de Galvanize 3.2: https://usezn.com/blog/galvanize-3-2/
- Documentación de la API zn: https://usezn.com/docs/
- Repositorio zn-gate: https://github.com/usezn/zn
