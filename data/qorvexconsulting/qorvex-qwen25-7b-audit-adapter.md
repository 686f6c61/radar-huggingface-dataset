# qorvexconsulting/qorvex-qwen25-7b-audit-adapter

## Resumen

Qorvex Qwen2.5-7B Audit Adapter es un adaptador LoRA/QLoRA desarrollado por Qorvex Consulting sobre el modelo base Qwen/Qwen2.5-7B-Instruct, orientado a tareas de seguridad de la informacion, auditoria de TI y seguridad en la nube. Se distribuye como pesos PEFT en formato safetensors (0,2 GB) y no como un modelo completo: requiere cargar el base model de Qwen para funcionar.

El adaptador hereda la arquitectura transformer decoder-only de Qwen2.5-7B-Instruct (7.000 millones de parametros aproximados, contexto de 128.000 tokens en el modelo base) y anade un ajuste fino especifico para dominios de auditoria. Su relevancia radica en que permite especializar un modelo generalista de 7B en tareas de cumplimiento y analisis de riesgos sin reentrenar desde cero, aunque el acceso esta restringido (gated) y el repositorio no presenta descargas ni likes en el momento de la consulta.

La informacion publica disponible es muy limitada: no se detallan hiperparametros del ajuste, dataset de entrenamiento ni resultados de evaluacion. Esta ficha recoge lo verificable y marca explicitamente como "no disponible" el resto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-7B-Instruct) + adaptador LoRA/QLoRA (PEFT) |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen2.5-7B-Instruct tiene ~7.600 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha del adaptador; el base model soporta hasta 128.000 tokens |
| Tipos de cuantizacion | No disponible (el adaptador es LoRA/QLoRA; la cuantizacion depende del base model) |
| Idiomas soportados | Ingles (tag `en`) |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors (PEFT adapter) |
| Libreria | peft |
| Tamano del repo | 0,2 GB |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT (LoRA/QLoRA) que se inyecta sobre las capas lineales del transformer Qwen2.5-7B-Instruct. No se publica el rango (r), alpha, modulos objetivo ni la configuracion de cuantizacion del entrenamiento QLoRA. Tampoco se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o SFT adicionales sobre el base model.

El dominio declarado por los tags es ai-security, it-audit y cloud-security, lo que sugiere un ajuste supervisado orientado a preguntas y respuestas tecnicas de auditoria y seguridad. No hay informacion sobre innovaciones tecnicas propias del adaptador (decodificacion especulativa, atencion lineal, etc.); todas las capacidades estructurales provienen del base model Qwen2.5-7B-Instruct.

## Capacidades

- Generacion de texto en ingles orientada a dominios de seguridad de la informacion, auditoria de TI y seguridad en la nube (segun los tags declarados).
- Hereda del base model Qwen2.5-7B-Instruct las capacidades generales de razonamiento, codigo y matematicas, aunque el ajuste puede degradar ligeramente el rendimiento fuera de dominio.
- Soporte de tool calling / function calling: no confirmado para el adaptador; el base model Qwen2.5-Instruct lo soporta.
- Soporte de agentes y razonamiento multi-paso: no confirmado especificamente para el adaptador.
- Capacidades multilingues: limitadas al ingles segun el tag `en`; el base model soporta mas idiomas, pero el adaptador no declara cobertura adicional.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Revision automatizada de configuraciones cloud: el adaptador puede analizar fragmentos de politicas IAM, security groups o configuraciones de buckets y senalar desviaciones respecto a buenas practicas, aprovechando el ajuste en cloud-security.
- Asistencia en auditorias de TI: generacion de checklists, preguntas de control y borradores de hallazgos a partir de descripciones de procesos, reduciendo el tiempo de redaccion del auditor.
- Triage de hallazgos de seguridad: clasificacion y priorizacion de vulnerabilidades descritas en lenguaje natural, con explicaciones tecnicas y recomendaciones de remediacion.
- Soporte a equipos SOC en analisis de alertas: resumen de eventos y sugerencia de pasos de contencion, siempre con revision humana dado el riesgo de alucinacion.
- Generacion de documentacion de cumplimiento: borradores de politicas, procedimientos y respuestas a cuestionarios de auditoria (ISO 27001, SOC 2) a partir de notas internas.
- Formacion interna: asistente conversacional para explicar conceptos de seguridad y auditoria a personal no especializado, desplegado sobre el base model en infraestructura propia.
- Clasificacion de riesgos en pipelines de revision: integrado como paso de pre-analisis en flujos de aprobacion de cambios de infraestructura, marcando cambios que requieren revision de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador suma 0,2 GB; el base model Qwen2.5-7B-Instruct en FP16 requiere ~15-16 GB de VRAM, en 8-bit ~8 GB y en 4-bit ~4-5 GB.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para FP16; RTX 3090/4080 (16 GB) para cuantizacion 8-bit; GPUs consumer de 8 GB para 4-bit con contexto reducido.
- Cabe en GPU consumer: si, en RTX 4090/3090 sin cuantizar y en GPUs de 8-12 GB con cuantizacion 4-bit.
- Opciones de despliegue: vLLM y TGI con soporte de adaptadores LoRA; llama.cpp/Ollama requieren fusionar el adaptador con el base model o usar soporte LoRA experimental; transformers + peft para prototipado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qorvex Qwen2.5-7B Audit Adapter | Adaptador sobre 7B | Heredado (hasta 128k en base) | Auditoria/seguridad | other (gated) | Restringida |
| Qwen2.5-7B-Instruct (base) | ~7,6B | 128k | Generalista | Apache 2.0 (segun Qwen) | Publica |
| Adaptadores LoRA comunitarios de seguridad sobre Qwen/Llama | Variable | Heredado | Seguridad/auditoria | Variable | Publica en su mayoria |

No se dispone de datos de rendimiento del adaptador para comparar numericamente con alternativas. La principal diferencia frente al base model es la especializacion de dominio; frente a otros adaptadores de seguridad, la limitacion clave es el acceso restringido y la ausencia de evaluaciones publicadas.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar; no es apto para uso inmediato en produccion sin gestion de licencia.
- Licencia "other": las condiciones concretas no estan detalladas en la informacion disponible; verificar permisos de uso comercial antes de desplegar.
- Solo ingles declarado: el rendimiento en castellano no esta garantizado aunque el base model sea multilingue.
- Riesgo de alucinacion: en dominios de auditoria y seguridad, las recomendaciones generadas deben validarse por personal cualificado; no usar como unica fuente de cumplimiento.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al base model ni de degradacion en tareas generales.
- Repositorio sin traccion (0 descargas, 0 likes) y creado recientemente: madurez y mantenimiento no verificables.
- El adaptador no es autonomo: requiere descargar y servir Qwen2.5-7B-Instruct, con los requisitos de hardware y licencia de este.

## Enlaces

- Hugging Face: https://huggingface.co/qorvexconsulting/qorvex-qwen25-7b-audit-adapter
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Libreria PEFT: https://huggingface.co/docs/peft
