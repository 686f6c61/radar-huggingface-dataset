# vishwasp007/apim-auditor-0.5b-v6-orpo2k-full

## Resumen

`apim-auditor-0.5b-v6-orpo2k-full` es un modelo de lenguaje especializado en auditoría de seguridad de APIs, desarrollado por el usuario vishwasp007 a partir del modelo base Qwen2.5-Coder-0.5B-Instruct. Su propósito es analizar configuraciones y políticas de Azure API Management (APIM) en busca de problemas de seguridad alineados con el OWASP API Top 10, ofreciendo recomendaciones de endurecimiento en formato conversacional. Con 494 millones de parámetros, está diseñado para ejecutarse en CPU y entornos con recursos limitados.

El modelo se ha afinado mediante ORPO (Odds Ratio Preference Optimization) sobre 2.000 pares de preferencia sin fuga de datos, aplicando LoRA en las capas 8 a 23 con rango 16 y alpha 32, y una longitud máxima de secuencia de 1024 tokens. Incorpora además un ajuste WiSE-FT con alpha 0.95 para preservar capacidades del modelo base, y se distribuye tanto en formato PEFT safetensors como en GGUF cuantizado Q5_K_M generado con llama-imatrix.

Es relevante porque cubre un nicho muy concreto —la auditoría de configuraciones APIM— con un modelo lo bastante pequeño para inferencia en CPU, lo que permite integrarlo en pipelines de CI/CD o herramientas locales de revisión de seguridad sin depender de GPUs ni de servicios externos. Su licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-Coder-0.5B-Instruct) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens durante el entrenamiento (contexto nativo del base no especificado en la informacion disponible) |
| Tipos de cuantizacion | GGUF Q5_K_M (generado con llama-imatrix); pesos PEFT safetensors en precision original |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) y GGUF (Q5_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-0.5B-Instruct, un transformer decoder-only denso de 494 millones de parámetros. Sobre él se aplicó un ajuste fino supervisado con ORPO, una técnica que combina la pérdida de preferencia con el ajuste supervisado en una sola etapa, eliminando la necesidad de una fase separada de RLHF o DPO. El entrenamiento utilizó 2.000 pares de preferencia etiquetados como "zero-leakage" (sin solapamiento entre entrenamiento y evaluación), durante 2 épocas.

La configuración LoRA se aplicó en las capas 8 a 23 con rango 16 y `lora_alpha=32`, con una longitud máxima de secuencia de 1024 tokens. Se incorporó WiSE-FT con alpha 0.95, una técnica de interpolación de pesos que mitiga la degradación de capacidades generales tras el ajuste. El artefacto GGUF se generó con cuantización Q5_K_M guiada por llama-imatrix, lo que optimiza la asignación de bits por capa para preservar el rendimiento en CPU.

## Capacidades

- Generación de texto conversacional orientada a tareas de auditoría de seguridad de APIs.
- Análisis de configuraciones y políticas de Azure API Management (APIM) frente a riesgos del OWASP API Top 10.
- Emisión de recomendaciones de endurecimiento y remediación en formato de respuesta estructurada.
- Razonamiento sobre configuraciones de seguridad y clasificación de hallazgos.
- Capacidad de código heredada del modelo base Qwen2.5-Coder (no garantizada tras el ajuste).
- Inferencia en CPU gracias al artefacto GGUF Q5_K_M.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Revisión de políticas APIM en CI/CD: el modelo puede analizar fragmentos de configuración de Azure API Management antes de un despliegue y señalar configuraciones de riesgo, integrándose como paso de validación en pipelines automatizados.
- Auditoría local sin conexión: al ejecutarse en CPU con el GGUF Q5_K_M, permite revisar configuraciones en entornos aislados o air-gapped donde no se pueden enviar datos a servicios en la nube.
- Asistente de seguridad para desarrolladores: puede responder preguntas sobre el OWASP API Top 10 aplicadas a APIM, ofreciendo explicaciones y remediaciones en formato conversacional.
- Triaje de hallazgos: dado un conjunto de configuraciones sospechosas, el modelo puede clasificar y priorizar los riesgos según su severidad y categoría OWASP.
- Formación y concienciación: sirve como herramienta didáctica para equipos que aprenden a endurecer APIs, explicando por qué una política concreta es insegura.
- Preprocesado en pipelines de análisis: puede generar borradores de informes de auditoría que luego revisa un analista humano, reduciendo el tiempo de redacción.
- Validación de plantillas de infraestructura: aplicable a la revisión de definiciones declarativas de APIM (Bicep, ARM, Terraform) en busca de patrones inseguros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cuantización Q5_K_M (modelo de 0,5 GB en repositorio); en precisión completa, aproximadamente 1 GB.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer con 2 GB o más puede alojarlo, pero está optimizado para CPU.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3050, etc.) y en Raspberry Pi o mini-PC con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el adaptador PEFT puede cargarse con transformers + PEFT.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| apim-auditor-0.5b-v6-orpo2k-full | 494 M | 1024 (entrenamiento) | Auditoría APIM / OWASP API Top 10 | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-0.5B-Instruct | 494 M | 32 K (nativo) | Código general | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 494 M | 32 K (nativo) | Propósito general | Apache 2.0 | Hugging Face |

El modelo especializado sacrifica amplitud (solo inglés, contexto de entrenamiento de 1024 tokens) a cambio de precisión en un dominio concreto. Frente al base Qwen2.5-Coder, pierde capacidades generales de código y contexto largo, pero gana alineación específica para auditoría APIM. No se dispone de benchmarks comparativos publicados.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés; no se garantiza un rendimiento correcto en castellano u otros idiomas.
- La longitud de contexto efectiva durante el entrenamiento es de 1024 tokens, lo que limita el análisis de configuraciones APIM extensas en una sola pasada.
- Riesgo de alucinación inherente a modelos de 0,5 B: puede inventar categorías OWASP, nombres de políticas APIM o remediaciones inexistentes.
- Sesgos: no documentados en la información disponible; al derivar de un modelo base entrenado con datos web, puede heredar sesgos de ese corpus.
- El ajuste ORPO sobre un dataset pequeño (2.000 pares) puede provocar sobreajuste al estilo de las respuestas de entrenamiento.
- No se han publicado evaluaciones independientes ni benchmarks; el rendimiento real en producción es desconocido.
- Aunque la licencia Apache 2.0 permite uso comercial, el autor no ofrece garantías sobre la idoneidad para auditorías de seguridad reales; debe usarse como asistente, no como sustituto de una revisión humana.
- El modelo no sustituye a herramientas de análisis estático ni a escáneres de seguridad; sus hallazgos requieren validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vishwasp007/apim-auditor-0.5b-v6-orpo2k-full
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- OWASP API Security Top 10: https://owasp.org/API-Security/editions/2023/en/0x11-t10/
- Documentación de Azure API Management: https://learn.microsoft.com/azure/api-management/
- Repositorio llama.cpp (runtime GGUF): https://github.com/ggerganov/llama.cpp
- Paper ORPO: https://arxiv.org/abs/2403.07691
- Paper WiSE-FT: https://arxiv.org/abs/2109.01903
