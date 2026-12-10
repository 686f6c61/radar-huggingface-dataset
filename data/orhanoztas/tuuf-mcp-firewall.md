# OrhanOztas/tuuf-mcp-firewall

## Resumen

TUUf MCP Firewall es un modelo de clasificación de texto desarrollado por OrhanOztas, construido sobre el encoder multilingüe jhu-clsp/mmBERT-base. Su función concreta es detectar intentos de prompt injection y contenido malicioso dirigido a servidores que implementan el Model Context Protocol (MCP), el estándar abierto promovido por Anthropic para conectar modelos de lenguaje con herramientas y fuentes de datos externas. Se trata, por tanto, de un guardrail especializado en la capa de seguridad de agentes, no de un modelo generativo.

El modelo resuelve un problema acuciante en despliegues agénticos: cuando un LLM recibe resultados de herramientas MCP (contenido web, correos, ficheros, respuestas de API), esos datos pueden contener instrucciones ocultas que secuestren el comportamiento del agente. TUUf actúa como filtro previo, clasificando texto como benigno o malicioso antes de que entre en el contexto del modelo principal. Con 307 millones de parámetros y arquitectura ModernBERT, es lo bastante pequeño para ejecutarse en CPU o GPU de gama baja con latencia baja, lo que lo hace viable como paso intermedio en cada llamada a herramienta.

Es relevante ahora porque la superficie de ataque de los sistemas agénticos crece más rápido que las defensas: MCP se ha adoptado masivamente en 2025-2026 y los incidentes de prompt injection en cadenas de herramientas son un vector documentado. Un clasificador dedicado, multilingüe (inglés y turco declarados, con orientación multilingüe por el modelo base) y exportable a ONNX y transformers.js, encaja en pipelines tanto de servidor como de navegador. El acceso está restringido (gated) en Hugging Face y requiere aceptar condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, base jhu-clsp/mmBERT-base) |
| Parametros totales | 307.531.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo incluye safetensors y ONNX) |
| Idiomas soportados | en, tr, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |
| Tarea | text-classification (guardrail binario/multiclase) |
| Tamano del repo | 3,1 GB |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Descargas | 13 |
| Likes | 1 |
| Creado | 2026-11-19 |
| Actualizado | 2026-11-23 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de jhu-clsp/mmBERT-base, un encoder ModernBERT multilingüe desarrollado por el grupo JHU CLSP. ModernBERT introduce mejoras sobre BERT clásico: atención con rotación posicional (RoPE), alternancia de capas de atención global y local, y un preentrenamiento sobre un corpus mucho mayor y más reciente (incluyendo código). El resultado es un encoder eficiente en contexto largo y rápido en inferencia, adecuado para clasificación de secuencias.

No se dispone de información pública sobre la composición del dataset de entrenamiento, el número de tokens de fine-tuning, si se aplicó destilación, aumentación de datos o técnicas de calibración de umbrales. Tampoco se documentan innovaciones específicas más allá de la herencia de ModernBERT. La exportación a ONNX y la compatibilidad con transformers.js y text-embeddings-inference sugieren que el autor priorizó el despliegue multiplataforma (servidor y cliente) sobre el rendimiento bruto.

## Capacidades

- Clasificación de texto orientada a detección de prompt injection en entradas y salidas de herramientas MCP.
- Etiquetado de contenido malicioso, instrucciones ocultas y payloads de jailbreak en texto no confiable.
- Soporte multilingüe declarado (inglés y turco explícitos; multilingüe por el modelo base).
- Inferencia en CPU y GPU gracias a la arquitectura encoder y a la exportación ONNX.
- Ejecución en navegador mediante transformers.js.
- Integración con pipelines de Hugging Face y text-embeddings-inference.
- No es un modelo generativo: no produce texto, no razona y no soporta tool calling por sí mismo; su función es clasificar.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Filtrado de resultados de herramientas MCP: antes de inyectar la respuesta de un servidor MCP (lectura de web, correo, ficheros) en el contexto del agente, se pasa por TUUf para detectar instrucciones inyectadas. Su tamaño permite evaluarlo en cada llamada sin dominar el presupuesto de latencia.
- Guardrail de entrada en asistentes con acceso a datos externos: clasificar mensajes de usuario y contenido recuperado por RAG para bloquear intentos de jailbreak o exfiltración de system prompt.
- Protección de agentes de navegador: integrado vía transformers.js, puede ejecutarse en el cliente para inspeccionar el DOM o el texto de páginas antes de que el agente actúe sobre ellas.
- Moderación en pipelines de atención al cliente: clasificar conversaciones multi-turno y derivar a revisión humana los casos marcados como maliciosos, reduciendo el coste frente a un LLM juez.
- Auditoría de logs y trazas de agentes: procesar en lote las trazas almacenadas para identificar patrones de inyección y construir un corpus de incidentes.
- Capa de defensa en profundidad en gateways de LLM: combinado con reglas deterministas y un LLM juez para las decisiones de mayor riesgo, usando el clasificador como primer filtro barato y de baja latencia.
- Despliegue en entornos con requisitos de soberanía o sin GPU: al ser un encoder de 307 M de parámetros con exportación ONNX, cabe en CPU y en dispositivos modestos, lo que facilita su uso en infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 0,6-0,7 GB para los pesos (307 M de parámetros), más overhead de activaciones; en fp32, aproximadamente 1,2 GB.
- En CPU: viable para clasificación de secuencias cortas; la arquitectura ModernBERT está optimizada para throughput en CPU.
- GPU recomendadas: cualquier GPU consumer moderna sirve (RTX 3060, RTX 4090); en servidor, T4, L4, A10G o superiores son sobredimensionadas para este tamaño.
- Cabe holgadamente en GPU consumer e incluso en entornos integrados con cuantización ONNX.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, transformers.js, text-embeddings-inference, endpoints compatibles de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Acceso |
|---|---|---|---|---|---|
| TUUf MCP Firewall | 307 M | no disponible | Detección de prompt injection en MCP | Apache 2.0 | Gated |
| jhu-clsp/mmBERT-base | no disponible | no disponible | Encoder multilingüe base | no disponible | Público |
| ProtectAI deberta-v3-base-prompt-injection | ~184 M | 512 | Detección de prompt injection | Apache 2.0 | Público |
| Llama Prompt Guard 2 (86M/22M) | 86 M / 22 M | 512 | Detección de jailbreak/injection | Llama 4 | Público |

La comparativa es orientativa: no se dispone de benchmarks del modelo que permitan afirmar superioridad frente a estas alternativas. TUUf se diferencia por su especialización en el ecosistema MCP y por la exportación a transformers.js, mientras que Prompt Guard 2 ofrece menor tamaño y mayor adopción comunitaria, y los clasificadores de ProtectAI están más probados en producción generalista.

## Limitaciones y advertencias

- No hay benchmarks publicados: el rendimiento real en detección (falsos positivos y negativos) es desconocido y debe validarse con un conjunto propio antes de producción.
- Sesgos: al derivar de mmBERT-base y entrenarse con datos no documentados, puede heredar sesgos lingüísticos y culturales; el soporte real fuera de inglés y turco no está verificado.
- Riesgo de alucinación no aplica (no genera texto), pero sí de clasificación errónea: un guardrail nunca es perfecto y debe combinarse con otras defensas.
- Limitación de contexto: no se documenta la longitud máxima de entrada; ModernBERT soporta secuencias largas, pero el fine-tuning puede haber fijado una ventana menor.
- Licencia Apache 2.0 permite uso comercial, pero el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face; conviene revisar los términos adicionales del autor.
- Adopción muy baja (13 descargas, 1 like): no hay evidencia de uso en producción ni de mantenimiento a largo plazo.
- Modelo base mmBERT-base: verificar la licencia y términos del modelo base antes de redistribuir derivados.
- No sustituye a un LLM juez en decisiones de alto riesgo; su valor está en el filtrado barato de primera línea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OrhanOztas/tuuf-mcp-firewall
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Especificación MCP: https://modelcontextprotocol.io
- Documentación de transformers.js: https://huggingface.co/docs/transformers.js
- Documentación de text-embeddings-inference: https://huggingface.co/docs/text-embeddings-inference
