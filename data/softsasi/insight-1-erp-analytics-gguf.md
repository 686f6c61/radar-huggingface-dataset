# Softsasi/Insight-1-ERP-Analytics-GGUF

## Resumen

Insight-1-ERP-Analytics-GGUF es la distribucion cuantizada a 4 bits (Q4_K_M) del modelo Insight-1-ERP-Analytics, un ajuste fino mediante QLoRA del modelo base Qwen3-4B-Instruct-2507. Lo desarrolla Softsasi, empresa de IA con sede en Bangladesh, y esta orientado a tareas de business intelligence sobre sistemas ERP: analisis financiero, deteccion de fraude contable (forense Benford) y generacion de SQL a partir de lenguaje natural (Text-to-SQL), con soporte bilingue ingles-bengali.

El modelo resuelve el problema de desplegar un asistente analitico especializado en entornos con recursos limitados: al estar cuantizado a 4 bits ocupa aproximadamente 2,5 GB, lo que permite ejecutarlo en servidores VPS modestos, GPUs de consumo y estaciones de trabajo locales mediante Ollama, llama.cpp o LM Studio. La version GGUF esta pensada para integraciones en produccion dentro de aplicaciones ERP reales.

La relevancia actual radica en su caracter de modelo pequeno (4.022 millones de parametros) especializado en un dominio vertical muy concreto, con licencia Apache-2.0 que permite uso comercial sin restricciones. No es un modelo generalista de proposito amplio, sino una pieza de infraestructura para pipelines de analitica de negocio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-4B-Instruct-2507), ajuste fino QLoRA |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la configuracion de ejemplo de llama-server usa -c 4096) |
| Tipos de cuantizacion | Q4_K_M (4 bits); el repositorio solo distribuye esta variante |
| Idiomas soportados | Ingles (en) y bengali (bn) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de 4.022 millones de parametros, y se ajusta mediante QLoRA (cuantizacion a 4 bits del modelo base durante el entrenamiento, con adaptadores LoRA de bajo rango). Segun la model card, el entrenamiento se realizo sobre el dataset Softsasi/Insight-1-ERP-Analytics-Dataset, compuesto por 840 filas orientadas a business intelligence ERP y Text-to-SQL bilingue. La perdida de entrenamiento descendio de 2,0226 (paso 1) a 0,0199 (paso 90), y la perdida de evaluacion paso de 0,23164 (paso 30) a 0,04627 (paso 60).

La innovacion principal no es arquitectonica sino de especializacion: el ajuste convierte un modelo generalista en un asistente de analitica financiera con capacidad de generar SQL estructurado y razonamiento sobre metricas contables (margen de beneficio, ratio corriente, cuentas por cobrar vencidas). El paquete GGUF incluye un Modelfile con la configuracion de chat ChatML propia de Qwen3 para su uso directo en Ollama. No se documentan tecnicas adicionales como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional orientada a dominios de negocio y finanzas.
- Text-to-SQL: traduccion de preguntas en lenguaje natural a consultas SQL sobre esquemas ERP.
- Salida estructurada (structured output) para integracion en pipelines de datos.
- Analisis financiero: calculo e interpretacion de margenes, ratios de liquidez y cuentas por cobrar.
- Analitica forense contable, incluyendo analisis tipo ley de Benford segun la model card.
- Soporte bilingue ingles-bengali.
- Integracion con tool calling y function calling a traves de la API compatible con OpenAI de llama-server (segun la configuracion documentada).
- Despliegue local y en servidor mediante Ollama, llama.cpp y LM Studio.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de analitica financiera en ERP: el modelo recibe metricas contables (margen, ratio corriente, cuentas por cobrar) y genera planes de liquidez o recomendaciones, como en el ejemplo de la model card sobre un plan de liquidez a 30 dias.
- Generacion de SQL sobre bases de datos ERP: un usuario formula una pregunta en lenguaje natural y el modelo produce la consulta SQL correspondiente, que se ejecuta contra el sistema de gestion.
- Integracion en aplicaciones Laravel o Next.js: la model card documenta explicitamente el uso de llama-server con API compatible con OpenAI para conectar el modelo a backends de ERP en produccion.
- Deteccion de anomalias contables: analisis forense de registros financieros para identificar patrones sospechosos o desviaciones estadisticas.
- Despliegue en VPS de bajo coste: con 2,5 GB de pesos, el modelo cabe en servidores modestos y permite ofrecer asistencia analitica sin depender de APIs externas.
- Atencion a usuarios de habla bengali: soporte nativo del idioma para empresas de Bangladesh o con operaciones en la region.
- Automatizacion de informes de negocio: generacion de resumenes y respuestas estructuradas a partir de datos de ERP para paneles de control.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son las metricas de perdida del entrenamiento y la evaluacion sobre el dataset propio. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

| Metrica | Valor | Conjunto | Verificado |
|---|---|---|---|
| Validation Loss (Step 60) | 0,04627 | Softsasi/Insight-1-ERP-Analytics-Dataset (validation) | No |
| Training Loss (Step 1) | 2,0226 | Dataset de entrenamiento | No |
| Training Loss (Step 90) | 0,0199 | Dataset de entrenamiento | No |
| Eval Loss (Step 30) | 0,23164 | Dataset de evaluacion | No |

Ademas, la model card reporta un throughput medido de 59,8 tok/s en una Tesla T4 con la cuantizacion Q4_K_M.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB para los pesos en Q4_K_M, mas overhead de contexto; en la practica, entre 3 y 4 GB con ventana de 4096 tokens.
- GPU recomendadas: Tesla T4 (throughput medido de 59,8 tok/s), asi como cualquier GPU con al menos 4 GB de VRAM.
- Cabe en GPUs de consumo: si, en tarjetas como RTX 3050, RTX 3060, RTX 4060 o superiores con 6-8 GB de VRAM; tambien puede ejecutarse en CPU.
- Opciones de despliegue: Ollama (`ollama run hf.co/Softsasi/Insight-1-ERP-Analytics-GGUF`), llama.cpp (`llama-server`, `llama-cli`), LM Studio y cualquier runtime compatible con GGUF.
- Latencia y throughput: 59,8 tok/s en Tesla T4 segun el autor; no se publican datos para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Insight-1-ERP-Analytics-GGUF | 4,02B | No disponible | ERP BI, Text-to-SQL, bilingue en/bn | Apache-2.0 | GGUF |
| Qwen3-4B-Instruct-2507 (base) | 4,02B | No disponible | Proposito general, multilingue | Apache-2.0 | Safetensors, GGUF |
| Commerce-1-Order-AI (Softsasi) | 8B | No disponible | Pedidos autonomos en restauracion y e-commerce | Apache-2.0 | GGUF |
| Neural-1-Verify (Softsasi) | 1,5B | No disponible | Verificacion de hechos | Apache-2.0 | No disponible |

La comparativa con modelos de Text-to-SQL de otros desarrolladores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El dataset de entrenamiento es muy reducido (840 filas), lo que limita la generalizacion y aumenta el riesgo de sobreajuste a los patrones concretos del corpus.
- Las metricas de perdida declaradas no estan verificadas por terceros y no equivalen a una evaluacion de calidad en tareas reales.
- Riesgo de alucinacion en la generacion de SQL y en el analisis financiero: las consultas generadas deben validarse antes de ejecutarse en produccion.
- Cobertura limitada a dos idiomas (ingles y bengali); el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- La longitud de contexto no esta especificada; la configuracion de ejemplo usa 4096 tokens, por lo que no debe asumirse una ventana mayor.
- Aunque la licencia Apache-2.0 permite uso comercial, el modelo hereda los sesgos y limitaciones del modelo base Qwen3-4B.
- Solo se distribuye la cuantizacion Q4_K_M; no hay variantes de mayor o menor precision en el repositorio.
- El modelo esta disenado para un dominio vertical concreto; su uso como asistente generalista dara resultados inferiores a los de modelos de proposito general del mismo tamano.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Softsasi/Insight-1-ERP-Analytics-GGUF
- Repositorio del adaptador LoRA: https://huggingface.co/Softsasi/Insight-1-ERP-Analytics
- Dataset de entrenamiento: https://huggingface.co/datasets/Softsasi/Insight-1-ERP-Analytics-Dataset
- Demo en ZeroGPU: https://huggingface.co/spaces/Softsasi/Insight-1-ERP-Analytics-Demo
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit
- GitHub: https://github.com/Softsasi/Insight-1-ERP-Analytics
- Suite unificada en GitHub: https://github.com/Softsasi/-Softsasi-AI-Suite
- Ollama: https://ollama.com/Softsasi/insight-1-erp
- Kaggle (modelo): https://www.kaggle.com/models/shakilanowersamrat/insight-1-erp-analytics
- Kaggle (dataset): https://www.kaggle.com/datasets/shakilanowersamrat/insight-1-erp-analytics-dataset-bi-and-sql
- Aplicacion ERP en produccion: https://erp.softsasi.com
- Web del desarrollador: https://www.softsasi.com
