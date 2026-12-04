# vyogotech/Vyogo-Coder-v1-Devstral-24B-GGUF

## Resumen

Vyogo-Coder v1.0 (también denominado Vyogo Frappe Coder 25B, etiqueta interna `r8c`) es un ajuste fino del modelo Devstral-Small-2-24B-Instruct-2512 de Mistral AI, desarrollado por Vyogo Technologies y especializado en el framework Frappe y el ERP ERPNext. Su objetivo es ofrecer a equipos que trabajan con estas plataformas un modelo autoalojado con fluidez específica de dominio, evitando el coste por token de las API comerciales y manteniendo el control sobre esquemas y código propietarios. Se distribuye exclusivamente en formato GGUF cuantizado (Q4_K_M y Q8_0) para su ejecución con llama.cpp u Ollama.

El modelo hereda la arquitectura transformer de Devstral-Small-2, con aproximadamente 23.570 millones de parámetros totales, y añade un ajuste fino orientado a tareas de desarrollo sobre Frappe: hooks `doc_events`, esquemas, automatización CLI y resolución de problemas de foro. Incluye una plantilla de chat con soporte nativo de tool calling, pensada para integrarse en agentes de codificación como OpenHands u OpenCode mediante una API compatible con OpenAI.

La relevancia actual del modelo radica en su enfoque vertical: en lugar de competir en capacidades generales, se posiciona como una herramienta de productividad para el ecosistema ERPNext, un nicho con escasa representación en modelos abiertos. La licencia Elastic 2.0 permite uso interno autoalojado gratuito, pero restringe la reventa como servicio gestionado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Devstral-Small-2-24B-Instruct-2512) |
| Parámetros totales | 23.572.403.200 (23,57 mil millones) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuración recomendada); hasta 64K en hardware con suficiente memoria |
| Tipos de cuantización | Q4_K_M (13,35 GiB) y Q8_0 (23,33 GiB); BF16 solo bajo acuerdo empresarial |
| Idiomas soportados | inglés (`en`) |
| Licencia | Elastic License 2.0 (ELv2) |
| Formato de pesos | GGUF (llama.cpp); BF16 bajo acuerdo comercial |

## Arquitectura y entrenamiento

El modelo parte de Devstral-Small-2-24B-Instruct-2512, un transformer denso de Mistral AI orientado a agentes de codificación, y se ajusta mediante fine-tuning supervisado sobre datos específicos de Frappe y ERPNext. La model card no detalla el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; únicamente indica que el ajuste busca "fluidez de dominio y tecnología" y que se excluyeron repositorios privados o de clientes del modelo base.

La innovación principal no es arquitectónica sino de empaquetado: ambos GGUF incorporan la plantilla de chat con reconocimiento de herramientas, de modo que los agentes de codificación funcionan correctamente y el chat plano no filtra marcado de herramientas (la model card reporta 0 tokens de herramienta filtrados en conversación normal). Se recomienda `--jinja -fa on` con atención flash, temperatura 0.15, `min-p` 0.01 y penalización de repetición 1.05 para inferencia estable.

## Capacidades

- Generación de texto y razonamiento técnico en inglés, con foco en el dominio Frappe/ERPNext.
- Codificación en Python y SQL dentro del contexto Frappe (hooks, esquemas, scripts de servidor).
- Tool calling nativo mediante plantilla de chat compatible con la API de OpenAI (`native_tool_calling = true`).
- Integración con agentes de codificación multi-paso (OpenHands, OpenCode, VS Code).
- Automatización CLI y manipulación de esquemas (reportada al 80,0% en pruebas no vistas).
- Fluidez de plataforma: framework Frappe, instalación y resolución de problemas de foro de desarrolladores.
- Conversación multi-turno con contexto de hasta 32K tokens (64K en hardware amplio).
- Sin capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think no documentadas).

## Casos de uso

- **Desarrollo de aplicaciones ERPNext**: el modelo genera y explica hooks `doc_events`, controladores y esquemas personalizados, aprovechando su fluidez específica del framework para acelerar el desarrollo de módulos internos.
- **Asistente de codificación en IDE**: conectado a VS Code u OpenCode mediante el endpoint compatible con OpenAI en `http://localhost:8080/v1`, ofrece autocompletado y explicaciones de código Frappe sin enviar código propietario a la nube.
- **Automatización de tareas CLI**: con un 80,0% de acierto en pruebas de automatización CLI no vistas, puede generar scripts de migración, comandos `bench` y utilidades de mantenimiento para despliegues ERPNext.
- **Resolución de incidencias en foros y soporte interno**: su entrenamiento en problemas reales de foro de desarrolladores permite usarlo como asistente de primera línea para diagnosticar errores de configuración o de permisos en Frappe.
- **Agentes autónomos de refactorización**: integrado en OpenHands con tool calling nativo, puede ejecutar tareas multi-paso de análisis y modificación de repositorios Frappe en un entorno controlado.
- **Generación de consultas SQL sobre el modelo de datos ERPNext**: traduce preguntas de negocio a consultas SQL sobre tablas de ERPNext, útil para informes internos y paneles de datos.
- **Despliegue en estación de trabajo con GPU de consumo**: con Q4_K_M cabe en una RTX 3090/4090 de 24 GB a 32K de contexto, lo que permite a un desarrollador individual ejecutar el modelo en local sin infraestructura adicional.

## Benchmarks y rendimiento

Resultados reportados por el autor (evaluaciones propias, no benchmarks académicos estándar):

| Evaluación | Resultado |
|---|---|
| Fluidez de dominio y plataforma (sin herramientas) | 93,1% (228/245) |
| Fluidez de dominio y plataforma (con herramientas de consulta) | 93,5% (229/245) |
| Preparación smoke (Q4_K_M y Q8_0) | 99,99% (8/8) |
| Fiabilidad conversacional y disciplina de herramientas | 92,5% (37/40), 0 tokens de herramienta filtrados |
| Automatización CLI y esquemas no vistos | 80,0% (8/10) |
| Codificación Frappe Python/SQL a libro cerrado | 66,7% (12/18) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **Q4_K_M (13,35 GiB)**: VRAM mínima de ~19,9 GiB a 32K de contexto (~17,4 GiB con caché KV en Q8_0). Recomendado en GPU única de 24 GB (RTX 3090/4090, L4, A10G), Mac de 36 GB o servidor CPU de 32–48 GB.
- **Q8_0 (23,33 GiB)**: VRAM mínima de ~29,8 GiB a 32K (~27,3 GiB con caché KV en Q8_0). Recomendado en GPU de 40–48 GB (L40S, RTX A6000/6000 Ada, A100 40GB) o Mac de 48–64+ GB.
- **Mac de 24 GB**: usar Q4_K_M con contexto de 8K o 16K y caché KV en `q8_0`.
- **Despliegue**: llama.cpp (`llama-server` con `--jinja -fa on`), Ollama (`ollama run hf.co/vyogotech/Vyogo-Coder-v1-Devstral-24B-GGUF:Q4_K_M`), contenedor CUDA de llama.cpp vía Podman. Para BF16 en clústeres vLLM se requiere acuerdo empresarial.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| Vyogo-Coder v1.0 | 23,57B | 32K (64K ampliable) | Frappe/ERPNext | Elastic 2.0 | GGUF |
| Devstral-Small-2-24B-Instruct-2512 (base) | ~24B | no disponible | Agentes de codificación general | Apache 2.0 | safetensors, GGUF |
| Modelos de codificación general de ~24B (p. ej. Qwen2.5-Coder-32B) | 32B | 128K (típico) | Código general | Apache 2.0 | safetensors, GGUF |

El modelo base Devstral ofrece licencia Apache 2.0 más permisiva y capacidades generales de codificación, pero carece del ajuste específico para Frappe. Los modelos de codificación general de mayor tamaño suelen tener ventanas de contexto más amplias y licencias más flexibles, a costa de mayor requisito de memoria y menor especialización vertical.

## Limitaciones y advertencias

- **Idioma**: solo soporta inglés; no se documenta capacidad multilingüe, lo que limita su uso en equipos hispanohablantes sin traducción intermedia.
- **Licencia restrictiva**: Elastic 2.0 permite uso interno autoalojado, pero la reventa como servicio gestionado o alojado para terceros requiere acuerdo comercial con Vyogo Technologies.
- **Sesgo de dominio**: el ajuste fino en Frappe/ERPNext puede degradar el rendimiento en tareas de codificación fuera de ese ecosistema; el 66,7% en codificación a libro cerrado sugiere margen de mejora incluso dentro del dominio.
- **Riesgo de alucinación**: no se documentan evaluaciones de factualidad ni tasas de alucinación; en un dominio ERP con APIs cambiantes entre versiones (v15/v16), conviene verificar las respuestas contra la documentación oficial.
- **Benchmarks propios**: los resultados reportados provienen de evaluaciones internas del autor, sin validación externa ni comparación con benchmarks estándar.
- **Contexto limitado frente a alternativas**: 32K por defecto es inferior a los 128K habituales en modelos de codificación contemporáneos, lo que restringe el análisis de repositorios grandes.
- **Formato exclusivo GGUF**: no hay pesos safetensors públicos; el ajuste fino adicional requiere contactar con el proveedor para obtener BF16.
- **Marca registrada**: Frappe y ERPNext son marcas de Frappe Technologies; este lanzamiento es independiente y no está respaldado por dicha empresa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vyogotech/Vyogo-Coder-v1-Devstral-24B-GGUF
- Versión más reciente (v1.1b): https://huggingface.co/vyogotech/Vyogo-Coder-v1.1b-Devstral-24B-GGUF
- Modelo base: https://huggingface.co/unsloth/Devstral-Small-2-24B-Instruct-2512
- Contacto empresarial: dev@vyogo.tech
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
