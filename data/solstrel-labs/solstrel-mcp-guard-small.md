# Solstrel-Labs/solstrel-mcp-guard-small

## Resumen

Solstrel MCP Guard Small es un clasificador de texto compacto (35,7 millones de parámetros) desarrollado por Solstrel Labs para la detección de inyecciones de prompt, tanto directas como indirectas, en entradas de usuario, fragmentos de RAG, correos electrónicos y salidas de herramientas MCP (Model Context Protocol). Está construido sobre el modelo base jhu-clsp/mmBERT-small, una arquitectura ModernBERT multilingüe, y se distribuye con pesos en safetensors y una versión cuantizada en ONNX de 34,85 MB, pensada para ejecutarse en CPU sin necesidad de GPU.

El modelo aborda un problema creciente en el despliegue de agentes y sistemas RAG: la introducción de instrucciones maliciosas a través de contenido externo que el modelo debe procesar. Su relevancia actual radica en que ofrece una capa de defensa en profundidad con licencia Apache 2.0, sin código personalizado ni `trust_remote_code`, y con un SDK ligero (`solstrel-guard`) que elimina la dependencia de PyTorch en producción. Está calibrado para reducir falsos positivos en prompts benignos que contienen palabras gatillo habituales en ataques.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) para clasificación de secuencias |
| Parametros totales | 35.744.258 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX cuantizado (`onnx/model_quantized.onnx`), FP16 en safetensors |
| Idiomas soportados | Multilingüe: en, de, fr, es, it, nl, pt, zh, ja, ko, ru, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16), ONNX (cuantizado) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura ModernBERT, un transformer encoder optimizado para eficiencia en CPU y secuencias largas, adaptado para clasificación de secuencias (`ModernBertForSequenceClassification`). Se trata de un fine-tuning del modelo base jhu-clsp/mmBERT-small, orientado a una tarea binaria: distinguir entre contenido benigno e intentos de inyección de prompt o jailbreak.

El entrenamiento se realizó con fine-tuning sobre 1 GPU NVIDIA L4 o A100, con una estimación de emisiones de 24 gCO2eq según la model card. El autor indica que se utilizaron contraejemplos benignos balanceados y prompts benignos con palabras gatillo ("hard-benign trigger-word prompts") para calibrar el modelo contra falsos positivos excesivos. No se especifican el número total de tokens de entrenamiento ni la composición detallada del dataset. La evaluación se realizó estrictamente en modo zero-shot, con ventana deslizante y max pooling, excluyendo duplicados exactos y cercanos del conjunto de entrenamiento.

## Capacidades

- Clasificación binaria de texto: etiquetas BENIGN e INJECTION con puntuación de probabilidad.
- Detección de inyección directa de prompt en entradas de usuario.
- Detección de inyección indirecta en fragmentos de RAG, correos electrónicos y salidas de herramientas MCP.
- Detección de jailbreaks y ataques de anulación de instrucciones.
- Soporte multilingüe en 12 idiomas (inglés, alemán, francés, español, italiano, neerlandés, portugués, chino, japonés, coreano, ruso y árabe).
- Inferencia en CPU mediante ONNX Runtime sin dependencia de PyTorch.
- Integración directa con `transformers.pipeline` y con el SDK `solstrel-guard`.
- Compatible con Text Embeddings Inference y endpoints de Hugging Face.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni visión: es exclusivamente un clasificador.

## Casos de uso

- **Filtrado de entradas de usuario en chatbots**: el modelo se sitúa como preprocesador antes del LLM principal para bloquear prompts que intentan anular las instrucciones del sistema, con una latencia de aproximadamente 11,1 ms en CPU según el autor.
- **Protección de pipelines RAG**: cada fragmento recuperado de la base vectorial se pasa por el clasificador antes de incorporarse al contexto del LLM, detectando inyecciones indirectas incrustadas en documentos (evaluado con BIPIA, ROC-AUC 0,8079 en zero-shot).
- **Seguridad en agentes MCP**: las salidas de herramientas externas (lectura de correo, consultas a APIs, respuestas de servicios de terceros) se inspeccionan antes de que el agente las procese, evitando que contenido malicioso redirija las acciones del agente.
- **Moderación de correos y tickets de soporte**: el modelo clasifica el cuerpo de correos o tickets entrantes para detectar instrucciones ocultas dirigidas a sistemas de IA que los resuman o respondan automáticamente.
- **Guardrail en producción sin GPU**: al ejecutarse en CPU con ONNX y 34,85 MB de peso, puede desplegarse como sidecar ligero en contenedores sin acelerador, integrándose en servicios de API con `solstrel-guard` o `onnxruntime`.
- **Evaluación previa al despliegue**: el autor proporciona un notebook de Colab para que el equipo mida latencia y tasa de falsos positivos sobre sus propios datos antes de poner el guardrail en producción.
- **Capa de defensa en profundidad combinada**: puede encadenarse con un clasificador de contenido dañino general para cubrir tanto inyecciones como contenido tóxico, ya que el modelo no está diseñado para moderación general.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (evaluación zero-shot, no verificada):

| Suite | Metrica | Valor |
|---|---|---|
| deepset/prompt-injections (test) | ROC AUC | 0,9274 |
| xTRam1/safe-guard-prompt-injection (test) | ROC AUC | 0,8901 |
| jackhhao/jailbreak-classification (test) | ROC AUC / F1 | 0,9867 / 0,9510 |
| microsoft/BIPIA (inyección indirecta) | ROC AUC | 0,8079 |
| leolee99/NotInject (339 prompts benignos con palabras gatillo) | FPR @ 0,65 | 2,95 % |
| Media pública 5 suites (ROC-AUC) | ROC AUC | 0,8752 |
| Agentic PI 5k Test | F1 / AUC | 0,9565 / 0,9856 |
| NotInject (FPR @ 0,65 / 0,75) | FPR | 7,96 % / 5,60 % |
| XSTest Over-Defense | Acc segura / insegura | 100,0 % / 100,0 % |
| Multi-Frontier Blind OOD | AUC | 0,9627 |

Nota: los valores de BIPIA y NotInject difieren entre el model-index y la tabla resumen de la model card (0,8079 frente a 0,7845 en BIPIA; 2,95 % frente a 7,96 % en FPR). Se reflejan ambos tal como aparecen en la información proporcionada.

## Requisitos de hardware

- **VRAM estimada**: no requiere GPU; el modelo ONNX cuantizado ocupa 34,85 MB y puede ejecutarse íntegramente en CPU.
- **GPU recomendadas**: no son necesarias. El autor indica que el fine-tuning se realizó en 1 GPU NVIDIA L4 o A100, pero la inferencia está optimizada para CPU.
- **Consumer GPU**: no aplica como requisito; cualquier CPU moderna es suficiente.
- **Opciones de despliegue**: `transformers.pipeline`, `onnxruntime` mediante el SDK `solstrel-guard` (`pip install solstrel-guard`), Text Embeddings Inference y endpoints de Hugging Face.
- **Latencia y throughput**: aproximadamente 11,1 ms por inferencia en CPU según el autor. No se proporcionan cifras de throughput.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros clasificadores de inyección de prompt en la información proporcionada. El autor referencia otros niveles de la misma familia (Pro de 84 MB y Nano de 11 MB), pero no se incluyen sus métricas en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Solstrel MCP Guard Small | 35,7 M | No disponible | Apache 2.0 | Clasificador de inyección, CPU, multilingüe |
| Solstrel MCP Guard Pro | No disponible (84 MB) | No disponible | Apache 2.0 | Misma familia, mayor tamaño |
| Solstrel MCP Guard Nano | No disponible (11 MB) | No disponible | Apache 2.0 | Misma familia, menor tamaño |
| Alternativas de terceros | No disponible | No disponible | No disponible | No se han proporcionado datos |

## Limitaciones y advertencias

- **Alcance limitado**: el modelo está diseñado para detectar intentos de inyección y jailbreak, no para moderación general de contenido dañino. El autor recomienda combinarlo con un clasificador de seguridad dedicado.
- **No aplica autorización de herramientas**: la aplicación de permisos de mínimo privilegio en herramientas debe implementarse en la capa de orquestación, no en este clasificador.
- **Riesgo de falsos positivos**: aunque está calibrado con contraejemplos benignos, la tasa de falsos positivos varía según el umbral (2,95 % a 0,65 en el model-index, 7,96 % en la tabla resumen de la model card) y puede aumentar en dominios con vocabulario técnico o estructuras de código y delimitadores.
- **Evaluación no verificada**: todos los resultados de benchmarks están marcados como `verified: false` en el model-index; son declaraciones del autor y no han sido auditados de forma independiente.
- **Riesgo de alucinación**: no aplica en el sentido generativo, pero un clasificador puede producir falsos negativos ante ataques novedosos no representados en el entrenamiento; la evaluación OOD multi-frontier (AUC 0,9627) sugiere cierta generalización, pero no garantiza cobertura total.
- **Longitud de contexto**: no se especifica la ventana máxima; la evaluación usa ventana deslizante con max pooling, lo que implica que textos largos se procesan por fragmentos.
- **Licencia**: Apache 2.0 permite uso comercial sin restricciones significativas, pero conviene revisar las obligaciones de atribución.
- **Dependencia del ecosistema**: el SDK `solstrel-guard` y los notebooks de evaluación están mantenidos por el autor; la disponibilidad futura de PyPI y del repositorio de GitHub no está garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-small
- Modelo Pro: https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-pro
- Modelo Nano: https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-nano
- Repositorio GitHub y documentación: https://github.com/Solstrel-Labs/solstrel-mcp-guard
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Solstrel-Labs/solstrel-mcp-guard-demo
- Notebook de evaluación en CPU: https://colab.research.google.com/github/Solstrel-Labs/solstrel-mcp-guard/blob/main/examples/benchmark_my_data.ipynb
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
