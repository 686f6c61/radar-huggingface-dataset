# Softsasi/Insight-1-ERP-Analytics

## Resumen

Insight-1-ERP-Analytics es un adaptador LoRA de 4B parámetros desarrollado por Softsasi, un autor independiente con publicaciones centradas en el ecosistema de Bangladesh. Se construye sobre el modelo base Qwen3-4B-Instruct-2507 (en su variante pre-cuantizada a 4 bits de Unsloth) y está especializado en inteligencia de negocio para sistemas ERP: generación de informes ejecutivos, diagnóstico financiero, consultas Text-to-SQL y payloads JSON estructurados. El modelo opera en modo instruct sin "thinking" para priorizar la latencia en respuestas de API empresariales.

El problema que aborda es la brecha entre los LLM generalistas y las necesidades concretas de analítica financiera operativa: cálculo de KPIs de capital circulante, detección de anomalías contables mediante la ley de Benford, segmentación RFM, modelado de cobros y consultas SQL multi-tenant seguras. El adaptador se entrena con 800 ejemplos más 40 de validación en formato ChatML, en inglés y bengalí, lo que lo posiciona como una solución bilingüe poco habitual en el nicho ERP.

Su relevancia actual radica en el tamaño reducido (4B) y en la disponibilidad de pesos GGUF cuantizados a Q4_K_M (~2,5 GB), lo que permite despliegue en GPU de consumo y en entornos con recursos limitados. La licencia Apache-2.0 facilita su integración comercial, aunque el alcance del fine-tuning es estrecho y el dataset de entrenamiento es reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B-Instruct-2507) con adaptador LoRA (QLoRA, r=16, alpha=32, dropout=0.05, all-linear) |
| Parametros totales | 4,0B (modelo base); el adaptador LoRA añade un conjunto reducido de pesos entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | GGUF Q4_K_M (~2,5 GB); el modelo base se distribuye en bnb-4bit; el adaptador en safetensors |
| Idiomas soportados | Ingles (en) y bengali (bn) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parámetros. El fine-tuning se realizó con QLoRA (cuantización de 4 bits del base más adaptadores de bajo rango), con r=16, alpha=32, dropout=0,05 y aplicación en todas las capas lineales. El entrenamiento se ejecutó en una Tesla T4 con un pico de 10,25 GiB de VRAM, durante 90 pasos (época 2,14, 1.420.705 tokens) en 40 minutos y 17 segundos. La pérdida de entrenamiento descendió de 2,0226 en el paso 1 a 0,0199 en el paso 90; la pérdida de validación alcanzó 0,04627 en el paso 60.

El dataset de entrenamiento consta de 800 ejemplos de entrenamiento más 40 de validación, en formato ChatML y bilingüe inglés-bengalí, etiquetado como `Softsasi/Insight-1-ERP-Analytics-Dataset`. No se documenta en la información disponible el uso de RLHF o DPO, ni la composición detallada del corpus más allá de su orientación a ERP, finanzas y Text-to-SQL. El modelo opera explícitamente en modo instruct sin razonamiento extendido ("non-thinking instruct mode"), una decisión de diseño orientada a reducir latencia en respuestas de API.

## Capacidades

- Generación de informes ejecutivos estratégicos en inglés y bengalí con estructura de cinco partes: resumen ejecutivo, alertas críticas, oportunidades estratégicas, mitigación de riesgos y plan de 30-60-90 días.
- Análisis financiero cuantitativo: cash runway, cobertura de cuentas por pagar, aging de cuentas por cobrar y DSO, volatilidad de flujo de caja, análisis forense con la ley de Benford, segmentación RFM, riesgo de rotura de stock y riesgo de fuga de empleados.
- Text-to-SQL para MySQL multi-tenant (con filtro `created_by`) y PostgreSQL/Prisma, orientado a consultas analíticas.
- Generación de payloads JSON estrictos para cuadros de mando de salud financiera, categorización inteligente de gastos y marcado de auditoría de importes redondos.
- Matemáticas de economía unitaria: ciclo de conversión de efectivo (DIO + DSO - DPO), análisis de punto de equilibrio, ratio LTV:CAC, punto de pedido y EOQ, descomposición de varianzas.
- Q&A interactivo para CFO y analistas: diagnóstico de capital circulante, modelado de cobros a 30 días y triaje de supervivencia de caja a 14 días.
- Capacidad conversacional multi-turno en inglés y bengalí.
- No se documenta soporte de tool calling, function calling, agentes autónomos, visión ni audio en la información disponible.

## Casos de uso

- **Informes ejecutivos automatizados para dirección financiera**: el modelo genera briefings de cinco secciones a partir de datos de ERP, adecuado para equipos que necesitan resúmenes periódicos sin intervención manual y con salida bilingüe para plantillas en Bangladesh.
- **Diagnóstico de capital circulante en tiempo real**: un analista introduce métricas de aging de cobros y pagos y obtiene un diagnóstico cuantitativo con recomendaciones de cobro a 30 días, útil en herramientas de tesorería.
- **Generación de consultas SQL analíticas**: integrado en un backend que traduce preguntas de negocio a SQL para MySQL o PostgreSQL, con el filtro multi-tenant incorporado para evitar fugas de datos entre clientes.
- **Auditoría de gastos y detección de anomalías**: el modelo clasifica gastos y marca importes redondos sospechosos con estado de auditoría en JSON, lo que permite alimentar un pipeline de compliance de forma automática.
- **Cuadros de mando JSON para aplicaciones BI**: la salida JSON estricta se consume directamente en frontends o dashboards, reduciendo la necesidad de post-procesado y validación manual.
- **Asistente CFO conversacional**: un chatbot interno que responde preguntas sobre supervivencia de caja a 14 días, punto de equilibrio o LTV:CAC, con contexto multi-turno y baja latencia por el modo instruct sin razonamiento extendido.
- **Segmentación de clientes RFM**: el modelo calcula puntuaciones RFM y las entrega en formato estructurado para campañas de marketing o priorización comercial.

## Benchmarks y rendimiento

Los únicos datos disponibles son las métricas de entrenamiento y validación declaradas por el autor, no verificadas de forma independiente:

| Metrica | Valor |
|---|---|
| Validation Loss (paso 60) | 0,04627 |
| Training Loss (paso 90) | 0,0199 |
| Training Loss (paso 27) | 0,3620 |
| Training Loss (paso 71) | 0,0328 |
| Validation Loss (paso 30) | 0,23164 |
| Throughput GGUF Q4_K_M en Tesla T4 | 59,8 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las métricas anteriores corresponden al dataset propietario `Softsasi/Insight-1-ERP-Analytics-Dataset` (split de validación) y no son comparables con evaluaciones de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA es ligero, pero requiere cargar el modelo base Qwen3-4B-Instruct-2507. En bf16, el base ocupa aproximadamente 8 GB; en cuantización de 4 bits, alrededor de 2,5-3 GB.
- GPU recomendadas: Tesla T4 (validada por el autor para entrenamiento e inferencia GGUF), A100, H100 para despliegues de mayor concurrencia. El entrenamiento se completó con 10,25 GiB de pico en T4.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 4-6 GB de VRAM usando la versión GGUF Q4_K_M (~2,5 GB), como RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: transformers + PEFT, llama.cpp, Ollama (paquete oficial `ollama run Softsasi/insight-1-erp`), text-generation-inference (etiqueta presente en el repo) y el Space de ZeroGPU del autor.
- Latencia y throughput: 59,8 tok/s medidos con GGUF Q4_K_M en Tesla T4 según el autor. No se dispone de datos de latencia para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Insight-1-ERP-Analytics | 4B (LoRA) | No disponible | ERP BI, finanzas, Text-to-SQL bilingüe EN/BN | Apache-2.0 | HF (LoRA + GGUF), Ollama, Kaggle |
| Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | Propósito general, instruct | Apache-2.0 | HF |
| Neural-1-Verify (Softsasi) | 1,5B | No disponible | Verificación de hechos | Apache-2.0 | HF |
| Commerce-1-Order-AI (Softsasi) | 8B | No disponible | Pedidos autónomos en restauración y e-commerce | Apache-2.0 | HF (LoRA + GGUF) |

La comparativa con modelos de propósito general especializados en finanzas o Text-to-SQL de otros autores no está disponible en la información proporcionada. Los modelos de la misma suite de Softsasi se incluyen por proximidad de ecosistema, no por equivalencia funcional.

## Limitaciones y advertencias

- El dataset de entrenamiento es muy reducido (800 ejemplos de entrenamiento y 40 de validación), lo que limita la generalización fuera de los dominios cubiertos y aumenta el riesgo de sobreajuste a los formatos vistos.
- Las métricas de pérdida declaradas no están verificadas de forma independiente (`verified: false` en el model-index) y no equivalen a evaluaciones de calidad en tareas reales.
- El alcance idiomático se limita a inglés y bengalí; no se documenta soporte para castellano ni otros idiomas.
- Riesgo de alucinación en cálculos financieros y consultas SQL: al ser un modelo de 4B con fine-tuning estrecho, conviene validar las salidas numéricas y el SQL generado antes de ejecutarlo en producción.
- No se documentan sesgos específicos, pero al entrenarse con un dataset pequeño y de un contexto empresarial concreto (Bangladesh), puede reflejar sesgos de ese dominio.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre la exactitud de las salidas financieras; el uso en decisiones de negocio requiere supervisión humana.
- El modo instruct sin razonamiento extendido reduce latencia pero puede penalizar tareas que requieran cadenas de razonamiento largas.
- No se documenta la longitud de contexto efectiva del adaptador; se hereda del base, pero no se confirma en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Softsasi/Insight-1-ERP-Analytics
- Versión GGUF: https://huggingface.co/Softsasi/Insight-1-ERP-Analytics-GGUF
- Demo en ZeroGPU: https://huggingface.co/spaces/Softsasi/Insight-1-ERP-Analytics-Demo
- Dataset: https://huggingface.co/datasets/Softsasi/Insight-1-ERP-Analytics-Dataset
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit
- Repositorio GitHub: https://github.com/Softsasi/Insight-1-ERP-Analytics
- Suite unificada en GitHub: https://github.com/Softsasi/-Softsasi-AI-Suite
- Paquete Ollama: https://ollama.com/Softsasi/insight-1-erp
- Kaggle (modelo): https://www.kaggle.com/models/shakilanowersamrat/insight-1-erp-analytics
- Kaggle (dataset): https://www.kaggle.com/datasets/shakilanowersamrat/insight-1-erp-analytics-dataset-bi-and-sql
- Aplicación ERP del autor: https://erp.softsasi.com
- Perfil del autor: https://huggingface.co/Softsasi
