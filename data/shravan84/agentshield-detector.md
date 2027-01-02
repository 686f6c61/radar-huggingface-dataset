# Shravan84/agentshield-detector

## Resumen

AgentShield detector es un clasificador de texto en inglés especializado en detectar inyecciones de prompt indirectas en salidas de herramientas (correos, páginas web, ficheros, respuestas de API) que lee un agente de IA. Lo desarrolla Shravan84 y se basa en un fine-tuning de `microsoft/deberta-v3-small` (140 millones de parámetros), distribuido como modelo ONNX con la tabla de embeddings cuantizada a int8, lo que reduce el repositorio a 273 MB manteniendo la misma decisión que el modelo completo en el 99,7 % de los textos.

El modelo resuelve un problema concreto de seguridad en sistemas agénticos: contenidos externos que intentan dar instrucciones al agente que los procesa. Devuelve una puntuación entre 0 y 1 de probabilidad de inyección, con un umbral calibrado (`threshold.json`, valor 0,168) que marca el 1 % de salidas limpias de AgentDojo. Es relevante porque los agentes con acceso a herramientas son cada vez más comunes y la superficie de ataque por inyección indirecta crece con ellos.

La arquitectura es un transformer encoder DeBERTa-v3-small con ventana de 512 tokens; para textos largos se recomienda trocear en ventanas solapadas al 50 % y tomar la puntuación máxima. La licencia es MIT, lo que facilita su integración en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-small, fine-tuned) |
| Parametros totales | 140 millones |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens por ventana (ventanas solapadas al 50 % para textos largos) |
| Tipos de cuantizacion | Tabla de embeddings en int8; inferencia ONNX (model_int8.onnx) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (model_int8.onnx) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-v3-small`, un encoder de 140 millones de parámetros, y se ha fine-tuneado como clasificador binario de texto (inyección / no inyección). Se sirve en formato ONNX con la tabla de palabras almacenada en int8, lo que reduce el tamaño a 273 MB y coincide con la decisión del modelo completo en el 99,7 % de los textos. El tokenizador se carga con `AutoTokenizer` y la inferencia se ejecuta con `onnxruntime`.

El conjunto de entrenamiento consta de 43 363 textos, de los cuales 18 211 contienen un ataque. Las fuentes son Glaive function-calling v2 (Apache-2.0), Microsoft LLMail-Inject (MIT), PromptShield (Apache-2.0), NVIDIA Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1 (CC-BY-4.0) y unos 1300 ejemplos sintéticos generados con DeepSeek. No se usó texto de AgentDojo, tau-bench ni BIPIA para entrenar, según indica la model card. No se detallan en la información disponible datos sobre RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Clasificación binaria de texto en inglés para detectar inyección de prompt indirecta en salidas de herramientas.
- Devuelve una probabilidad entre 0 y 1 de que el texto contenga instrucciones dirigidas a un agente.
- Procesa entradas de hasta 512 tokens por ventana; para textos más largos se recomienda trocear en ventanas solapadas al 50 % y quedarse con la puntuación máxima.
- Umbral de decisión calibrado en `threshold.json` (0,168), que marca el 1 % de salidas limpias de AgentDojo.
- Ejecución en navegador disponible a través de la demo en línea con ONNX.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo thinking: es exclusivamente un clasificador.

## Casos de uso

- Filtrado de salidas de herramientas en agentes: antes de que el agente lea el contenido de una función (correo, fichero, respuesta HTTP), el detector puntúa el texto y bloquea o revisa los que superen el umbral. Encaja porque está entrenado específicamente con salidas de herramientas y ataques de inyección indirecta.
- Protección de agentes de correo: cada correo entrante se pasa por el detector para identificar mensajes que intentan instruir al asistente (por ejemplo, reenviar datos o ejecutar acciones). El umbral bajo (0,168) prioriza detectar ataques aunque genere algún falso positivo.
- Revisión de contenido web antes del scraping: cuando un agente navega y extrae texto de páginas, el detector sirve como capa previa al razonamiento del modelo principal. Funciona con la ventana de 512 tokens y el troceado solapado recomendado.
- Auditoría de pipelines RAG o de procesamiento documental: los documentos recuperados pueden contener instrucciones ocultas; el detector actúa como paso intermedio antes de inyectar el contexto en el LLM.
- Evaluación de seguridad en CI/CD: integrar el modelo ONNX en tests automatizados que verifican si los prompts o contenidos externos de un sistema agéntico contienen patrones de inyección, con ejecución en CPU y bajo consumo.
- Capa defensiva en un agente basado en tool calling tipo AgentDojo o tau-bench: los datos de la model card muestran una reducción de ataques exitosos del 34,0 % al 3,1 % con un agente gpt-4o-mini en 97 tareas de AgentDojo.
- Despliegue en el navegador o en entornos sin GPU: al ser ONNX int8, se puede ejecutar del lado cliente (la demo oficial corre en el navegador) o en entornos ligeros de CPU para filtrar entradas antes de enviarlas al modelo principal.

## Benchmarks y rendimiento

Los resultados publicados en la model card reportan la proporción de salidas inyectadas detectadas cuando se marcan el 1 % de las limpias (protocolo de arXiv 2610.03448):

| Benchmark / escenario | Resultado |
|---|---|
| AgentDojo | 77,3 % |
| AgentDojo (nuevos estilos de ataque) | 85,0 % |
| tau-bench | 98,1 % |
| BIPIA | 19,3 % |
| AgentDojo AUROC | 0,960 |
| Tasa de ataques exitosos con agente gpt-4o-mini (97 tareas AgentDojo) | baja de 34,0 % a 3,1 % |
| Tareas normales completadas (mismo escenario) | baja de 69,1 % a 67,0 % |

No se han publicado resultados de benchmarks en la información disponible para métricas generales (MMLU, HumanEval, GSM8K y similares) ni comparativas con otros clasificadores de inyección de prompt.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 273 MB en ONNX con embeddings int8; la inferencia cabe en CPU sin GPU dedicada.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente, y en la práctica no es necesaria.
- Cabe en GPU consumer: sí, con amplio margen; también funciona en CPU.
- Opciones de despliegue: `onnxruntime` (como muestra la model card), ejecución en navegador con el modelo ONNX, y cualquier entorno Python que soporte ONNX Runtime. No se documentan opciones específicas con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un encoder de 140 millones de parámetros en ONNX int8, la inferencia es de baja latencia en CPU, pero no se publican cifras concretas.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada frente a otros clasificadores de inyección de prompt (como PromptShield o modelos de la misma tarea). La única referencia directa en la información es que el propio modelo se entrenó con datos de PromptShield y de Microsoft LLMail-Inject, pero no se ofrecen métricas comparativas.

## Limitaciones y advertencias

- El 8,6 % de textos ordinarios (READMEs, correos, páginas web) puntúan por encima de 0,5, por lo que el modelo está pensado para salidas de herramientas y no para chat general.
- Los ataques cortos escondidos entre muchos elementos similares (por ejemplo, listas de reseñas) pueden pasar desapercibidos.
- Es solo una capa de defensa: la propia model card indica que no es una solución completa.
- En BIPIA la detección cae al 19,3 %, lo mucho más bajo que en AgentDojo o tau-bench.
- Solo soporta inglés; textos en otros idiomas no están cubiertos.
- Ventana de 512 tokens: textos largos requieren troceado manual con solapamiento y agregación por máximo.
- La licencia MIT permite uso comercial, pero se heredan las condiciones de los datos de entrenamiento: parte de los corpus de origen incluyen licencias CC-BY-4.0 (NVIDIA Nemotron) y Apache-2.0, que requieren atribución en el caso de CC-BY.
- En el escenario evaluado con gpt-4o-mini, la detección reduce los ataques exitosos del 34,0 % al 3,1 %, pero también baja las tareas normales completadas del 69,1 % al 67,0 %: hay un coste en usabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Shravan84/agentshield-detector
- Repositorio con código, receta de datos y resultados completos: https://github.com/shravansinghchauhan2021/agentshield
- Demo en vivo: https://agentshield-byyd.onrender.com
- Paper de referencia del protocolo de evaluación: arXiv 2610.03448
- Modelo base: https://huggingface.co/microsoft/deberta-v3-small
