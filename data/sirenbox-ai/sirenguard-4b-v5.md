# SirenBox-AI/SirenGuard-4B-v5

## Resumen
SirenGuard-4B-v5 es un modelo de guardrails de seguridad de 4.000 millones de parámetros desarrollado por SirenBox y derivado de Qwen/Qwen3-4B. Su función es actuar como filtro de seguridad para agentes de IA en producción, detectando jailbreaks multi-turno, inyecciones indirectas de prompt en correos, documentos RAG, tickets y comentarios HTML/Markdown, y violaciones de reglas de negocio en el uso de herramientas (reembolsos no autorizados, consultas de PII entre inquilinos, aprobaciones ejecutivas falsificadas).

El modelo se distribuye en dos formatos: un GGUF Q4_K_M de aproximadamente 2,5 GB para despliegue 100 % offline con Ollama y adaptadores LoRA para servir en vLLM en la nube. Está entrenado con ejemplos benignos de múltiples turnos y calibración OR-Bench para reducir falsos positivos.

Su relevancia actual radica en el despliegue de agentes autónomos con acceso a herramientas: un guardrail ligero, ejecutable en hardware modesto y con licencia Apache 2.0, cubre una capa de defensa que los filtros basados solo en heurísticas no detectan, especialmente ante ataques de ingeniería social en conversaciones largas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, derivada de Qwen/Qwen3-4B (detalles específicos no disponibles) |
| Parametros totales | 4.000 millones (según nombre del modelo y base Qwen3-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); adaptadores LoRA en precisión no especificada |
| Idiomas soportados | Chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, LoRA |

## Arquitectura y entrenamiento
El modelo se construye sobre Qwen/Qwen3-4B, un transformer denso de 4.000 millones de parámetros. Sobre esa base se aplican adaptadores LoRA entrenados por SirenBox para la tarea específica de clasificación de seguridad en conversaciones multi-turno y con contexto de herramientas.

La model card indica que el entrenamiento incluyó ejemplos benignos de múltiples turnos y calibración OR-Bench para lograr una calibración de "zero-FPR" (minimizar falsos positivos que bloqueen peticiones legítimas). No se detallan el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO. Los objetivos de detección declarados son jailbreaks crescendo, inyecciones indirectas de prompt y violaciones de reglas de negocio en uso de herramientas.

## Capacidades
- Clasificación de seguridad en conversaciones multi-turno: detección de jailbreaks de tipo crescendo e ingeniería social.
- Detección de inyecciones indirectas de prompt embebidas en correos, documentos RAG, tickets y comentarios HTML/Markdown.
- Detección de violaciones de reglas de negocio en llamadas a herramientas: reembolsos no autorizados, bypass de pagos divididos, consultas de PII entre inquilinos, aprobaciones ejecutivas falsificadas.
- Compatible con cualquier LLM subyacente: el guardrail es agnóstico del modelo base, por lo que puede vigilar agentes construidos sobre OpenAI, Gemini, DeepSeek, Qwen u otros.
- Generación de texto conversacional (pipeline text-generation), con modo de etiquetas think heredado de Qwen3.
- Capacidades multilingües limitadas al chino y al inglés.
- Soporte de cuantización GGUF Q4_K_M para despliegue offline con Ollama.

## Casos de uso
- Protección de agentes de atención al cliente: SirenGuard evalúa cada intervención del usuario antes de que llegue al LLM principal, bloqueando intentos de ingeniería social progresiva en conversaciones multi-turno.
- Seguridad de pipelines RAG: filtrado de documentos recuperados para detectar inyecciones indirectas antes de inyectarlos en el prompt del modelo de producción.
- Auditoría de uso de herramientas financieras: interceptar llamadas de función que contengan reembolsos no autorizados o solicitudes de pago fraccionado antes de su ejecución en el sistema backend.
- Red teaming automatizado: uso del modelo para etiquetar y clasificar miles de prompts adversarios generados en campañas de evaluación, reduciendo el coste frente a revisiones humanas.
- Cumplimiento de aislamiento multi-inquilino: detección de consultas que intentan acceder a datos de PII de otro inquilino dentro de aplicaciones SaaS.
- Filtro de contenidos en plataformas conversacionales: despliegue offline en edge con Ollama para aplicaciones sin conectividad o con requisitos de soberanía de datos.
- Gateway de seguridad de cinco capas: integración con el gateway open source de SirenBox, según la documentación del proyecto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: ~2,5 GB en cuantización Q4_K_M (tamaño del GGUF Qwen3-4B.Q4_K_M.gguf); en precisión completa (BF16) del modelo base de 4B, aproximadamente 8 GB.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090) para inferencia con GGUF; A100 o H100 para despliegue en la nube con adaptadores LoRA vía vLLM.
- Cabe en GPU consumer: sí, en equipos con 6 GB o más de VRAM con Q4_K_M.
- Opciones de despliegue: Ollama (con el Modelfile incluido en el repo), llama.cpp por el formato GGUF, vLLM en la nube con los adaptadores LoRA, endpoints compatibles (tag endpoints_compatible).
- Latencia y throughput: la model card indica despliegue Ollama en aproximadamente 0,1 s; no se especifican métricas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Formato |
|---|---|---|---|---|---|
| SirenGuard-4B-v5 | 4B | no disponible | Apache 2.0 | zh, en | safetensors, GGUF, LoRA |
| Llama Guard 3 (8B) | 8B | no disponible en esta ficha | Llama Community License | multilingüe | safetensors |
| ShieldGemma (2B/9B) | 2B / 9B | no disponible en esta ficha | Gemma License | en | safetensors |

No se dispone de datos de benchmarks de SirenGuard-4B-v5 para comparar rendimiento cuantitativo con Llama Guard o ShieldGemma. La ventaja declarada por el autor es el tamaño compacto (4B cuantizado a 2,5 GB) junto con detección específica de inyecciones indirectas y violaciones de reglas de negocio con herramientas, mientras que las alternativas se centran más en clasificar contenido dañino general.

## Limitaciones y advertencias
- Idiomas: solo chino e inglés; no se garantiza detección en castellano ni en otros idiomas.
- La model card no documenta sesgos específicos ni evalúa falsos positivos en dominios distintos de los descritos.
- Riesgo de alucinación en la clasificación: como modelo generativo de 4B, puede producir etiquetas incoherentes; conviene aplicar preprocesado o post-procesado estricto en producción.
- Calibración "zero-FPR" declarada por el autor sin datos públicos de validación independiente; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la madurez del modelo en producción no está verificada.
- La licencia Apache 2.0 permite uso comercial sin restricciones, pero el modelo base Qwen/Qwen3-4B también debe cumplir su propia licencia (Apache 2.0 según el campo base_model, a verificar en el repo original).
- El tamaño declarado de parámetros (4B) procede del nombre del modelo; el aviso de HF sobre el "alcance del recuento sin verificar" recomienda no inferir tamaño ni VRAM de los metadatos.
- No se detalla la longitud de contexto, lo que impide garantizar la vigilancia de conversaciones excepcionalmente largas.

## Enlaces
- Hugging Face: https://huggingface.co/SirenBox-AI/SirenGuard-4B-v5
- Repositorio GitHub de SirenBox (Arena y gateway de 5 capas): https://github.com/SirenBox-AI/SirenBox
- Mirror en ModelScope (China): https://modelscope.cn/models/DDNile/SirenGuard-4B-v5
- Actualizaciones build-in-public: https://x.com/agyrestes
