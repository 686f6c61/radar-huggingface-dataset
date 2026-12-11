# XiaofengAlg/Aerospace-llama3_1_8B_instruct

## Resumen

Aerospace-llama3_1_8B_instruct es un ajuste fino (fine-tuning) supervisado del modelo Meta Llama 3.1 8B Instruct, desarrollado por el usuario XiaofengAlg y publicado en Hugging Face en septiembre de 2024. El modelo está especializado en el dominio aeroespacial y entrenado con datasets de instrucciones de industria, concretamente BAAI/IndustryInstruction y su variante BAAI/IndustryInstruction_Aerospace. El objetivo es ofrecer un asistente conversacional bilingüe (chino-inglés) que responda con vocabulario y contexto propios del sector aeroespacial, donde los modelos generalistas suelen ser imprecisos.

Técnicamente es un transformer decoder-only denso de 8.030.261.248 parámetros (8B), derivado directamente de la arquitectura Llama 3.1, por lo que hereda su ventana de contexto de 128.000 tokens, su tokenizador de 128.256 entradas y su soporte nativo de tool calling y multilingüismo. El ajuste se realizó con Llama-Factory, el framework de fine-tuning ampliamente usado en la comunidad, y el resultado se distribuye en formato safetensors compatible con transformers y text-generation-inference.

Su relevancia es acotada pero clara: es un ejemplo de especialización vertical de bajo coste sobre un modelo abierto consolidado, útil para prototipos de asistentes técnicos en aviación, satélites o ingeniería aeronáutica. La ficha se basa únicamente en la información disponible en la model card y los metadatos de Hugging Face; no se han publicado resultados de benchmarks ni detalles del proceso de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1) |
| Parametros totales | 8.030.261.248 (8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredado de Llama 3.1 8B Instruct) |
| Tipos de cuantizacion | No disponible en la model card; al ser safetensors es cuantizable a GGUF/AWQ/GPTQ con herramientas estándar (no confirmado por el autor) |
| Idiomas soportados | Chino e inglés (bilingüe según tags); la lista oficial de idiomas figura como no disponible |
| Licencia | Llama 3.1 Community License (license:llama3.1) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Meta-Llama-3.1-8B-Instruct |
| Metodo de ajuste | Fine-tuning supervisado con Llama-Factory sobre datasets de industria |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |
| Tamano del repositorio | 16,1 GB |

## Arquitectura y entrenamiento

El modelo reutiliza íntegramente la arquitectura de Llama 3.1 8B Instruct: un transformer decoder-only denso con atención por grupos (GQA), activación SwiGLU, normalización RMSNorm pre-normativa y embeddings rotatorios (RoPE) con escalado para contexto largo. No hay cambios arquitectónicos respecto al modelo base; el ajuste es puramente de pesos. El tokenizador es el de Llama 3.1, con 128.256 tokens y vocabulario optimizado para multilingüismo, lo que facilita el soporte chino-inglés sin retokenización.

El entrenamiento consistió en un fine-tuning supervisado (SFT) usando Llama-Factory sobre los datasets BAAI/IndustryInstruction y BAAI/IndustryInstruction_Aerospace, orientados a instrucciones de dominio industrial y aeroespacial. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, la presencia de RLHF/DPO posteriores ni hiperparámetros como tasa de aprendizaje o número de épocas. Tampoco se documentan innovaciones técnicas propias (decodificación especulativa, atención lineal, etc.); las capacidades de contexto largo y tool calling provienen del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno en chino e inglés, con vocabulario y terminología del sector aeroespacial.
- Razonamiento técnico de dominio: consultas sobre componentes, procedimientos, normativa y conceptos de ingeniería aeroespacial.
- Soporte de tool calling / function calling heredado de Llama 3.1 8B Instruct (formato de herramientas de Llama 3.1).
- Capacidad de agentes y razonamiento multi-paso, limitada por el tamaño de 8B y la calidad del ajuste de dominio.
- Contexto largo de hasta 128.000 tokens, útil para documentación técnica extensa, manuales o informes.
- Capacidades multilingües del modelo base (Llama 3.1 soporta oficialmente ocho idiomas), aunque el ajuste se centra en chino e inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode) en la información disponible.

## Casos de uso

- Asistente técnico de atención al cliente en aerolíneas o fabricantes: el modelo puede gestionar conversaciones multi-turno con contexto largo (hasta 128.000 tokens) para resolver dudas sobre especificaciones de aeronaves, procedimientos de mantenimiento o políticas de equipaje, usando el vocabulario de dominio aprendido.
- Consulta de documentación técnica y manuales: con su ventana de contexto extendida, se puede cargar un manual de mantenimiento o una normativa aeronáutica completa y hacer preguntas concretas sobre procedimientos, sin necesidad de fragmentar el documento.
- Generación y revisión de textos técnicos bilingües: redacción de informes de ingeniería, fichas de componentes o correspondencia técnica en chino e inglés, aprovechando el ajuste bilingüe del modelo.
- Prototipado de agentes de soporte a ingenieros: integrado mediante tool calling en un pipeline que consulte bases de datos de componentes, catálogos de piezas o sistemas de tickets, el modelo puede orquestar pasos y devolver respuestas contextualizadas.
- Formación y onboarding interno: chatbot que responde preguntas de nuevos empleados sobre terminología aeroespacial, procesos internos o conceptos de ingeniería, con un tono y vocabulario adaptados al sector.
- Extracción y resumen de información de informes técnicos: resumir documentos largos de ensayos, certificaciones o análisis de fallos en chino o inglés, apoyándose en el contexto de 128.000 tokens.
- Base para fine-tuning adicional: al ser un modelo de 8B con licencia Llama 3.1 y pesos safetensors, sirve como punto de partida para especializaciones más concretas (por ejemplo, aviónica o propulsión) con coste de cómputo moderado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones específicas del dominio aeroespacial, ni comparaciones con el modelo base. Cualquier cifra de rendimiento debería obtenerse mediante evaluación propia.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 18-24 GB para contexto moderado.
- Cuantización a 8 bits (INT8): alrededor de 8-9 GB de VRAM; a 4 bits (GGUF Q4_K_M o AWQ/GPTQ): aproximadamente 5-6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para servicio de producción con contexto largo y concurrencia; L40S o RTX A6000 (48 GB) para despliegues de gama profesional.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en FP16 con contexto moderado, y en RTX 3090/4080 o superiores con cuantización 4-8 bits; en GPUs de 8-12 GB solo con cuantización agresiva y contexto reducido.
- Opciones de despliegue: transformers, text-generation-inference (TGI, etiqueta endpoints_compatible), vLLM, llama.cpp/Ollama (tras conversión a GGUF), Llama-Factory para reentrenamiento.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del hardware, la cuantización y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Acceso |
|---|---|---|---|---|---|
| Aerospace-llama3_1_8B_instruct | 8B | 128.000 | Aeroespacial, bilingüe zh/en | Llama 3.1 Community | Gated |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128.000 | Generalista, multilingüe | Llama 3.1 Community | Gated |
| Qwen2.5-7B-Instruct | 7B | 128.000 (32.768 nativo, extensible) | Generalista, fuerte en chino | Apache 2.0 | Abierto |
| Mistral-7B-Instruct-v0.3 | 7B | 32.000 | Generalista | Apache 2.0 | Abierto |

El modelo se diferencia de las alternativas generalistas por su ajuste de dominio aeroespacial y su enfoque bilingüe chino-inglés, pero no se dispone de datos de rendimiento que permitan afirmar que supera al modelo base o a Qwen2.5 en tareas del sector. Frente a Qwen2.5-7B-Instruct, la licencia Llama 3.1 es más restrictiva que Apache 2.0, y el acceso es gated.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar las condiciones de la licencia Llama 3.1 en Hugging Face antes de descargar los pesos.
- Licencia Llama 3.1 Community: permite uso comercial con condiciones (atribución, límite de 700 millones de usuarios mensuales para licenciatarios, restricciones de uso aceptable); no es una licencia de código abierto pura y debe revisarse antes de producción.
- Riesgo de alucinación: como todo modelo de 8B ajustado por SFT, puede generar datos técnicos plausibles pero incorrectos (especificaciones, cifras, normativa), especialmente en un dominio de alta precisión como el aeroespacial.
- Especialización limitada: el ajuste se basa en datasets de instrucciones de industria; no hay evidencia de evaluación en tareas aeroespaciales reales ni de validación por expertos del sector.
- Idiomas: el ajuste se centra en chino e inglés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea inferior al del modelo base.
- Sesgos: no se documentan análisis de sesgos; al heredar el modelo base, puede reproducir sesgos de sus datos de preentrenamiento.
- Sin benchmarks publicados: no hay métricas que permitan comparar su calidad con el modelo base o con alternativas; se recomienda evaluación propia antes de cualquier uso en producción.
- Madurez del proyecto: 4 descargas y 1 like en el momento de la consulta, lo que indica escasa validación comunitaria; el autor no ofrece documentación detallada de entrenamiento ni soporte.
- No apto para decisiones críticas de seguridad: no debe usarse como única fuente en contextos de certificación aeronáutica o decisiones de ingeniería sin revisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XiaofengAlg/Aerospace-llama3_1_8B_instruct
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3.1-8B-Instruct
- Dataset BAAI/IndustryInstruction: https://huggingface.co/datasets/BAAI/IndustryInstruction
- Dataset BAAI/IndustryInstruction_Aerospace: https://huggingface.co/datasets/BAAI/IndustryInstruction_Aerospace
- Llama-Factory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
