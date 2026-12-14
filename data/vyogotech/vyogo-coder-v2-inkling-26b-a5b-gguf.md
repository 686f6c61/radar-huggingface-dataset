# vyogotech/Vyogo-Coder-v2-Inkling-26B-A5B-GGUF

## Resumen

Vyogo-Coder-v2-Inkling-26B-A5B es un ajuste fino del modelo base thinkingmachines/Inkling-2-Mini, desarrollado por Vyogo Technologies y orientado al dominio de desarrollo sobre Frappe Framework y ERPNext. El modelo se distribuye en formato GGUF y está etiquetado como trabajo en curso. La model card indica que la arquitectura es un transformer con mezcla de expertos (MoE), con una nomenclatura que sugiere 26B parámetros totales y aproximadamente 5B activos por token, aunque el recuento de parámetros no está verificado.

El modelo es relevante por su especialización vertical: en lugar de competir en capacidades generales, apunta a la generación de código y scaffolding de DocTypes dentro del ecosistema Frappe/ERPNext, un nicho con convenciones propias que los modelos generalistas cubren de forma irregular. La licencia Elastic 2.0 impone restricciones relevantes para uso comercial en servicios gestionados.

En el momento de la última actualización, los pesos del checkpoint inicial fueron retirados de publicación tras pruebas de QA interactivas que detectaron olvido catastrófico fuera de dominio, fuga de tokens multilingües y regresiones de repetición. El autor indica que está reconstruyendo el corpus de entrenamiento con replay de conocimiento general y código general, cobertura de abstención y una puerta de QA automatizada antes de publicar los pesos definitivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la model card |
| Parametros totales | 26B (segun nomenclatura del nombre; no verificado) |
| Parametros activos | Aproximadamente 5B por token (segun nomenclatura "A5B"; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Elastic License 2.0 (ELv2) |
| Formato de pesos | GGUF |
| Modelo base | thinkingmachines/Inkling-2-Mini (Apache 2.0) |
| Tamano del repositorio | 254,2 GB |
| Estado | Pesos retirados temporalmente (QA hold); reentrenamiento en curso |

## Arquitectura y entrenamiento

La model card describe el modelo como un MoE de 26B parámetros totales con unos 5B activos, construido como ajuste fino del modelo thinkingmachines/Inkling-2-Mini. No se detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de RLHF o DPO. El ajuste está claramente orientado al dominio: las etiquetas incluyen frappe, erpnext y vyogo, y la documentación menciona convenciones de scaffolding de DocTypes de Frappe como parte del corpus.

La información más relevante desde el punto de vista técnico es la del proceso de QA: el autor retiró el primer checkpoint completo tras detectar en pruebas interactivas tres fallos no capturados por las evaluaciones de dominio: olvido catastrófico fuera de dominio, fuga de tokens multilingües y regresiones de repetición. El plan de reentrenamiento incluye replay de conocimiento general y código general, cobertura de abstención más estricta, convenciones actualizadas de scaffolding de DocTypes y una puerta de QA automatizada anti-colapso. No se documentan innovaciones arquitectónicas propias; el valor diferencial es el ajuste de dominio, no la arquitectura.

## Capacidades

- Generación de código orientada a Frappe Framework y ERPNext, incluyendo scaffolding de DocTypes.
- Generación de texto y código general, aunque el autor reconoce olvido catastrófico fuera de dominio en el primer checkpoint.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; el autor reporta fuga de tokens multilingües como defecto detectado.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Scaffolding de DocTypes en ERPNext: el modelo se entrenó con convenciones actualizadas de DocType scaffolding, por lo que puede generar definiciones de DocType, controladores y fixtures coherentes con las prácticas de Frappe, reduciendo el trabajo manual de configuración inicial de módulos.
- Migración y refactor de código Frappe: útil para transformar código heredado de versiones anteriores de Frappe a las convenciones actuales, siempre que se valide la salida, dado el riesgo de regresiones documentado.
- Asistencia en desarrollo de apps personalizadas sobre ERPNext: generación de hooks, parches y scripts de migración dentro de una app Frappe, un dominio con APIs y patrones específicos que los modelos generalistas cubren de forma irregular.
- Generación de pruebas para controladores de DocType: el modelo puede producir tests unitarios sobre la lógica de negocio de un DocType, aprovechando el conocimiento del dominio para cubrir casos límite propios de Frappe.
- Documentación técnica de módulos ERPNext: redacción de documentación y guías de integración a partir del código y de las convenciones del framework.
- Despliegue local en entornos con requisitos de privacidad: al distribuirse en GGUF, puede ejecutarse en infraestructura propia sin enviar código de cliente a servicios externos, algo relevante para consultoras que trabajan con datos de ERP sensibles.
- Prototipado rápido de integraciones: generación de conectores entre ERPNext y servicios externos (pasarelas de pago, APIs de terceros) usando los patrones de integración de Frappe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona evaluaciones de dominio y pruebas de QA interactivas, pero no publica cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parámetros no está verificado y el tamaño del repositorio (254,2 GB) corresponde a múltiples cuantizaciones GGUF, no a un único archivo.
- GPU recomendadas: no disponible en la información proporcionada.
- Viabilidad en GPU de consumo: no disponible; dependerá de la cuantización concreta y del número real de parámetros activos.
- Opciones de despliegue: llama.cpp y cualquier runtime compatible con GGUF (Ollama, LM Studio). vLLM y TGI no aplican directamente al formato GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Enfoque |
|---|---|---|---|---|---|
| Vyogo-Coder-v2-Inkling-26B-A5B | 26B totales / ~5B activos (no verificado) | no disponible | Elastic 2.0 | Pesos retirados temporalmente (QA hold) | Frappe / ERPNext |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | Apache 2.0 | Publicado | Generalista |
| Modelos de código generalistas de tamaño similar | no disponible | no disponible | Variable | Publicados | Código general |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas. La comparación cualitativa más directa es con el modelo base, que es generalista y de licencia más permisiva.

## Limitaciones y advertencias

- Los pesos están retirados de publicación en el momento de la última actualización; el repositorio no contiene un checkpoint listo para producción.
- El autor documenta olvido catastrófico fuera de dominio en el primer checkpoint: el modelo puede degradarse notablemente en tareas generales de código y conocimiento.
- Se detectaron fuga de tokens multilingües y regresiones de repetición no capturadas por las evaluaciones de dominio; la fiabilidad en generación larga es dudosa.
- La licencia Elastic 2.0 restringe el uso comercial: no permite ofrecer el modelo como servicio gestionado ni redistribuirlo como producto sin cumplir las condiciones de ELv2. Revisar el archivo LICENSE antes de cualquier uso comercial.
- El recuento de parámetros no está verificado y no debe inferirse de los tamaños de archivo del repositorio.
- No hay información sobre sesgos, idiomas soportados ni longitud de contexto.
- Riesgo de alucinación en APIs y convenciones de Frappe: validar siempre la salida contra la documentación oficial del framework.
- Estado de trabajo en curso: no apto para producción hasta que se publiquen los pesos definitivos y sus evaluaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vyogotech/Vyogo-Coder-v2-Inkling-26B-A5B-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Elastic 2.0: https://www.elastic.co/licensing/elastic-license
- Frappe Framework: https://frappeframework.com
- ERPNext: https://erpnext.com
