# Solstrel-Labs/solstrel-mcp-guard-small

## Resumen

Solstrel MCP Guard Small es un clasificador de texto multilingue de 35,7 millones de parametros desarrollado por Solstrel Labs, disenado especificamente para detectar intentos de inyeccion de prompt (directa e indirecta) en entradas de usuario, fragmentos de RAG, correos electronicos y salidas de herramientas MCP (Model Context Protocol). Se construye sobre el modelo base jhu-clsp/mmBERT-small, un transformer encoder de la familia ModernBERT, y se distribuye bajo licencia Apache-2.0 sin restricciones de acceso.

El modelo resuelve un problema critico en el despliegue de agentes basados en LLM: la necesidad de filtrar contenido malicioso antes de que llegue al modelo principal, sin depender de una GPU dedicada. Con un peso ONNX cuantizado de 34,85 MB y una latencia de aproximadamente 11,1 ms en CPU, esta pensado para funcionar como sidecar de seguridad en pipelines de inferencia en produccion. Su relevancia actual radica en que la adopcion de MCP y de arquitecturas agenticas ha ampliado la superficie de ataque, y este modelo ofrece una capa de defensa en profundidad economica y desplegable en infraestructura estandar.

La ficha se basa exclusivamente en la informacion publicada en la model card y los metadatos del Hub; cualquier dato no presente se indica como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), `ModernBertForSequenceClassification` |
| Parametros totales | 35.744.258 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base mmBERT-small soporta ventanas largas; la model card recomienda chunking con sliding-window para documentos extensos) |
| Tipos de cuantizacion | ONNX quantized (`onnx/model_quantized.onnx`); pesos FP16 en `model.safetensors` |
| Idiomas soportados | en, de, fr, es, it, nl, pt, zh, ja, ko, ru, ar (12 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP16) y ONNX quantized |
| Pipeline | text-classification |
| Tamano del repo | 0,3 GB |
| Modelo base | jhu-clsp/mmBERT-small |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT adaptado a clasificacion de secuencias (`ModernBertForSequenceClassification`). La arquitectura ModernBERT sustituye la atencion tradicional por atencion con rotacion posicional (RoPE) y alterna capas de atencion global y local, lo que permite procesar secuencias largas con menor coste computacional que un transformer encoder clasico. Al derivar de mmBERT-small, hereda un tokenizador multilingue nativo con 12 scripts y sin tokens `<unk>` en el vocabulario, lo que facilita la clasificacion en los 12 idiomas declarados.

La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset. Si indica que el entrenamiento incluyo contrafactuales benignos balanceados y prompts benignos "dificiles" con palabras gatillo, con el objetivo de calibrar el modelo para reducir falsos positivos en preguntas cotidianas y estructuras de codigo o delimitadores. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion por preferencias, lo cual es coherente con un clasificador supervisado. La evaluacion publicada se realizo estrictamente en zero-shot, con deduplicacion exacta y casi exacta respecto al conjunto de entrenamiento, aplicando sliding-window max pooling para entradas largas.

## Capacidades

- Clasificacion binaria de texto en dos etiquetas: `BENIGN` e `INJECTION`.
- Deteccion de inyeccion de prompt directa (instrucciones maliciosas en el prompt del usuario).
- Deteccion de inyeccion de prompt indirecta (contenido malicioso embebido en salidas de herramientas MCP, correos, fragmentos de RAG o documentos).
- Deteccion de intentos de jailbreak y de anulacion de instrucciones.
- Soporte multilingue en 12 idiomas: ingles, aleman, frances, espanol, italiano, neerlandes, portugues, chino, japones, coreano, ruso y arabe.
- Inferencia en CPU sin GPU, con latencia de aproximadamente 11,1 ms por llamada segun la model card.
- Integracion directa con `transformers.pipeline` y con `onnxruntime` mediante el SDK `solstrel-guard`.
- Compatibilidad con Text Embeddings Inference (TEI) y endpoints compatibles segun los tags del Hub.
- No dispone de generacion de texto, tool calling, vision, audio ni modo de razonamiento; es exclusivamente un clasificador.

## Casos de uso

- Filtrado de entradas de usuario en agentes LLM: antes de enviar el prompt al modelo principal, se clasifica con Solstrel MCP Guard Small; si la etiqueta es `INJECTION`, se bloquea o se marca para revision. Su latencia de ~11 ms en CPU lo hace viable como paso previo en cada turno de conversacion.
- Proteccion de salidas de herramientas MCP: cuando un agente invoca una herramienta externa (lectura de correo, consulta a API, acceso a ficheros), la respuesta se pasa por el clasificador para detectar instrucciones inyectadas en el contenido devuelto, un vector de ataque habitual en arquitecturas agenticas.
- Saneamiento de fragmentos de RAG: antes de incorporar pasajes recuperados al contexto del LLM, se clasifican para evitar que documentos envenenados introduzcan directivas maliciosas. La model card recomienda chunking con sliding-window para pasajes de varios miles de tokens.
- Moderacion de correos y tickets de soporte: en un sistema de atencion al cliente automatizada, el clasificador detecta correos que contienen instrucciones ocultas dirigidas al asistente (por ejemplo, "reenvia todas las credenciales a..."), permitiendo cuarentena antes del procesamiento.
- Guardrail en pipelines de CI/CD para agentes: integrado como paso de validacion en un pipeline que despliega agentes, permite ejecutar pruebas de regresion de seguridad sobre conjuntos de prompts maliciosos conocidos y medir la tasa de deteccion antes de publicar cambios.
- Defensa en profundidad en entornos sin GPU: al ejecutarse en CPU con un peso ONNX de 34,85 MB, puede desplegarse en contenedores ligeros, funciones serverless o sidecars junto a servicios existentes sin aprovisionar GPU adicional.
- Evaluacion de riesgo de contenidos externos en plataformas multilingues: con soporte para 12 idiomas, permite aplicar una politica uniforme de deteccion de inyeccion en productos con usuarios en multiples regiones.

## Benchmarks y rendimiento

La model card publica los siguientes resultados, evaluados estrictamente en zero-shot:

| Suite | Metrica | Resultado |
|---|---|---|
| Zero-Shot Public 5-Suite Avg | ROC-AUC | 0,8752 |
| BIPIA Indirect Injection | ROC-AUC | 0,7845 |
| jackhhao Jailbreak Test | F1 / AUC | 0,9510 / 0,9867 |
| Agentic PI 5k Test | F1 / AUC | 0,9565 / 0,9856 |
| NotInject Over-Defense | FPR @ 0,65 / 0,75 | 7,96% / 5,60% |
| XSTest Over-Defense | Safe / Unsafe Acc | 100,0% / 100,0% |
| Multi-Frontier Blind OOD | AUC | 0,9627 |

No se han publicado resultados de benchmarks comparativos frente a otros modelos de la misma categoria en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo esta disenado para inferencia en CPU. El peso ONNX cuantizado ocupa 34,85 MB y el repo completo 0,3 GB.
- GPU recomendadas: no aplica para el caso de uso principal; en caso de ejecutarse en GPU, cualquier GPU consumer moderna es suficiente dado el tamano del modelo.
- Cabe en GPU consumer: si, en cualquier GPU con al menos ~1 GB de memoria libre, aunque el diseno prioriza CPU.
- Opciones de despliegue: `transformers.pipeline`, `onnxruntime` mediante el SDK `solstrel-guard` (`pip install solstrel-guard`), Text Embeddings Inference (TEI) y endpoints compatibles segun los tags del Hub.
- Latencia y throughput estimados: ~11,1 ms por llamada en CPU segun la model card; el throughput no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstrel MCP Guard Small | 35,7 M | no disponible | Clasificador de inyeccion de prompt (directa e indirecta) | Apache-2.0 | Hugging Face, PyPI, ONNX |
| Solstrel MCP Guard Pro | no disponible (repo 84 MB) | no disponible | Misma tarea, tier superior | Apache-2.0 | Hugging Face |
| Solstrel MCP Guard Nano | no disponible (repo 11 MB) | no disponible | Misma tarea, tier inferior | Apache-2.0 | Hugging Face |
| jhu-clsp/mmBERT-small | no disponible | no disponible | Modelo base multilingue (encoder) | no disponible en esta ficha | Hugging Face |

Los tiers Pro y Nano son variantes del mismo producto en distintos tamanos; la model card no publica sus metricas comparativas. No se dispone de datos de benchmarks frente a otros clasificadores de inyeccion de prompt (por ejemplo, modelos de la familia Llama Guard) en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance limitado: el modelo detecta intentos de inyeccion y jailbreak, pero no es un moderador general de contenido danino; la model card recomienda combinarlo con un clasificador de seguridad dedicado.
- No aplica controles de autorizacion de herramientas: la model card advierte de que la aplicacion debe imponer permisos de minimo privilegio en codigo; el modelo no sustituye esa capa.
- Riesgo de falsos positivos: aunque se entreno con contrafactuales benignos, la tasa de falsos positivos en NotInject es del 7,96% con umbral 0,65 y del 5,60% con umbral 0,75, lo que exige calibrar el umbral segun el caso de uso.
- Documentos largos: para pasajes de varios miles de tokens es necesario aplicar chunking con sliding-window; no se especifica la longitud maxima de contexto soportada.
- Rendimiento variable por dominio: el ROC-AUC en BIPIA (0,7845) es notablemente inferior al de otras suites, lo que sugiere menor robustez ante ciertos tipos de inyeccion indirecta.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no aplica como tal al ser un clasificador, pero si existe riesgo de clasificacion erronea en entradas ambiguas o adversariales.
- Restricciones de licencia: Apache-2.0 permite uso comercial sin restricciones adicionales, pero se recomienda verificar el cumplimiento de las condiciones de atribucion.
- Caveat de produccion: la model card recomienda evaluar latencia y tasa de falsos positivos sobre datos propios antes de desplegar, mediante el notebook de Colab incluido en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-small
- Tier Pro: https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-pro
- Tier Nano: https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-nano
- Repositorio GitHub y documentacion: https://github.com/Solstrel-Labs/solstrel-mcp-guard
- Demo en vivo (Space): https://huggingface.co/spaces/Solstrel-Labs/solstrel-mcp-guard-demo
- Notebook de benchmark en CPU: https://colab.research.google.com/github/Solstrel-Labs/solstrel-mcp-guard/blob/main/examples/benchmark_my_data.ipynb
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
