# udomain/kestrel-explainer-4b-v3.1-gguf

## Resumen

Kestrel-Explainer-4B v3.1 (GGUF Q5_K_M) es una cuantización de 5 bits del modelo Kestrel-Explainer-4B v3.1, desarrollado por el usuario udomain y afinado a partir de Qwen/Qwen3-4B. Se trata de un modelo especializado en análisis de cumplimiento normativo de la PDPO de Hong Kong (Personal Data (Privacy) Ordinance, Capítulo 486), orientado a evaluar dossiers estáticos y memorandos de incidentes para determinar si constituyen una violación de protección de datos personales (DPP, Data Protection Principle).

El modelo resuelve un problema muy concreto: clasificar y explicar, con salida JSON estructurada, si un incidente descrito en texto constituye una infracción de los principios DPP de la normativa hongkonesa, evitando las alucinaciones de la versión anterior (v3) sobre la sección 65 y el DPP3. Con 4.022.468.096 parámetros, una ventana de contexto de hasta 6k tokens verificada y un peso de 2,7 GB en disco, está pensado para ejecutarse en GPUs de consumo de 6-8 GB sin offload a CPU.

Su relevancia radica en la combinación de tamaño reducido, licencia Apache 2.0, formato GGUF listo para Ollama y llama.cpp, y un conjunto de evaluaciones internas publicadas (eval_v2.1/locked, N=944) que documentan su comportamiento en tareas de compliance. Es un modelo de nicho, no un asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-4B) |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 8192 tokens en llama-server; evaluado en 2k/4k/6k |
| Tipos de cuantizacion | GGUF Q5_K_M (5 bits K-quant); el repo base ofrece BF16 y W4A16 GPTQ |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q5_K_M, 2,7 GB); safetensors en el repo base |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado de Qwen3-4B mediante cuantización a GGUF Q5_K_M. No se dispone de información sobre el proceso de afinado (número de tokens, composición del dataset, uso de RLHF/DPO o P-DPO pese a la etiqueta "pdpo" en los tags) en la información proporcionada. La model card menciona que la versión v3.1 corrige afirmaciones no fundamentadas de la v3 sobre la sección 65 y el DPP3 en dossiers estáticos, lo que sugiere un ajuste supervisado orientado a reducir alucinaciones normativas.

La innovación técnica destacable no está en la arquitectura sino en el empaquetado: cuantización Q5_K_M que reduce el peso a 2,7 GB manteniendo un 100% de acierto en la prueba de contexto largo L4 (2k/4k/6k en posiciones start/middle/end) y un 100% de schema_ok en el harness principal. El modelo requiere el formato de chat non-thinking de Qwen3 (enable_thinking=False) y un SYSTEM prompt específico incluido en el repo.

## Capacidades

- Clasificación de cumplimiento PDPO (Cap. 486): determina si un incidente constituye infracción de los principios DPP con salida JSON estructurada (schema_ok del 100% en el harness principal).
- Explicación normativa: genera razonamiento en texto sobre por qué un incidente vulnera o no la normativa hongkonesa.
- Detección de datos personales sensibles: identifica HKID, contraseñas en texto plano y otros identificadores en memorandos de incidentes.
- Reflexión credential-free DPP4: evalúa el principio DPP4 sin requerir credenciales (con matices, ver limitaciones).
- Contexto largo: manejo verificado de hasta 6k tokens con recuperación del 100% en posiciones start/middle/end.
- Multilingüe limitado: inglés y chino.
- No soporta tool calling, function calling, agentes multi-step, visión ni audio según la información disponible.

## Casos de uso

- Triaje de incidentes de privacidad: el modelo recibe un memorando de incidente y devuelve un JSON con el veredicto de cumplimiento y los DPP afectados, lo que permite automatizar la primera fase de revisión en equipos legales de empresas con operaciones en Hong Kong.
- Generación de explicaciones para auditores: dado un dossier estático, produce un razonamiento en lenguaje natural sobre la infracción, útil para documentar decisiones de compliance ante la PCPD.
- Detección de fugas de datos personales en logs: al identificar HKID y credenciales en texto plano, puede integrarse en pipelines de revisión de incidentes para marcar exposiciones accidentales.
- Formación interna de equipos: sirve como herramienta de práctica que explica por qué un escenario concreto constituye o no una violación de la PDPO, con contexto de hasta 6k tokens para casos detallados.
- Pre-filtrado en flujos de denuncia: clasifica automáticamente memorandos entrantes para priorizar los que requieren revisión humana urgente por infracción de DPP.
- Despliegue en entornos con recursos limitados: al caber en GPUs de 6-8 GB y ejecutarse en CPU con llama-server (smoke test 3/3 en JSON estricto), es viable en estaciones de trabajo de equipos legales sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el harness oficial eval_v2.1/locked (N=944):

| Metrica | Harness principal | Harness legacy (v4_legacy) |
|---|---|---|
| Hard blockers (myth, gold_span_leak, schema_ok) | 3/3 PASSED | 3/3 PASSED |
| Precisión primaria DPP (label) | 99,05% (935/944) | 96,82% (914/944) |
| Macro-F1 multi-DPP explícito (P7) | 0,8588 | 0,9444 |
| Reflex DPP4 credential-free (E1) | 0,0% (0/54) | 0,0% (0/54) |
| Precisión de veredicto | 91,84% | 92,48% |
| Contexto largo L4 (2k/4k/6k, start/middle/end) | 100% | 100% |
| Smoke test CPU llama-server (JSON estricto) | 3/3 | — |

No se han publicado comparaciones con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB con Q5_K_M (el peso del fichero es de 2,7 GB más overhead de contexto).
- Cabe en GPUs de consumo de 6 GB y 8 GB sin offload a CPU, según la model card.
- GPUs recomendadas: RTX 3060 6 GB, RTX 4060 8 GB, RTX 3070 8 GB; también viable en CPU pura con llama-server.
- Opciones de despliegue: Ollama (`ollama run hf.co/udomain/kestrel-explainer-4b-v3.1-gguf:Q5_K_M`), llama.cpp (`llama-server -ngl 99 -c 8192`), y variantes BF16/W4A16 para vLLM en el repo base.
- Latencia y throughput: no disponibles en la información proporcionada. El smoke test en CPU con llama-server pasó 3/3 pruebas de JSON estricto.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (analistas de cumplimiento PDPO especializados). Como referencia del modelo base:

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Kestrel-Explainer-4B v3.1 GGUF | 4B | 8k | Apache 2.0 | Compliance PDPO Hong Kong |
| Qwen3-4B (base) | 4B | 32k (típico en Qwen3) | Apache 2.0 | Propósito general |
| Alternativas de compliance PDPO | no disponible | no disponible | no disponible | no disponible |

No se han publicado comparaciones directas con otros modelos de compliance en la información disponible.

## Limitaciones y advertencias

- El reflex DPP4 credential-free (E1) obtiene un 0,0% (0/54), lo que indica que el modelo no detecta correctamente este principio sin credenciales; la model card lo atribuye a una calibración legacy del gold, pero es un fallo documentado.
- El Macro-F1 multi-DPP (P7) cae a 0,8588 en el harness principal frente a 0,9444 en el legacy, lo que sugiere variabilidad entre harnesses.
- Es un modelo de nicho: solo cubre la PDPO de Hong Kong y solo en inglés y chino. No es un asistente generalista ni debe usarse para otras jurisdicciones sin validación.
- Riesgo de alucinación normativa: la v3 alucinaba sobre la sección 65 y el DPP3; la v3.1 lo corrige en dossiers estáticos, pero no hay garantía fuera de ese dominio.
- Requiere el SYSTEM prompt incluido en el repo y el formato non-thinking de Qwen3; usarlo sin ese prompt degrada la calidad de salida.
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo afinado sobre Qwen3-4B conviene revisar también los términos del modelo base.
- No soporta tool calling ni agentes; la salida es JSON estructurado para clasificación, no para orquestación.
- El tamaño del repo (2,9 GB) y las 293 descargas indican adopción baja; no hay validación independiente de los benchmarks publicados.

## Enlaces

- Hugging Face (GGUF Q5_K_M): https://huggingface.co/udomain/kestrel-explainer-4b-v3.1-gguf
- Repo BF16: https://huggingface.co/udomain/kestrel-explainer-4b-v3.1
- Repo W4A16 GPTQ (vLLM): https://huggingface.co/udomain/kestrel-explainer-4b-v3.1-w4a16
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
