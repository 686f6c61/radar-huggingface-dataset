# Suvir-Misra/Vidhi-Mitra-GST-SLM-48M

## Resumen

Vidhi-Mitra GST SLM v1 es un modelo de lenguaje de 48,5 millones de parámetros entrenado desde cero (inicialización aleatoria) por el autor independiente Suvir-Misra, especializado en la Ley del Impuesto sobre Bienes y Servicios (GST) de la India y en jurisprudencia de tributación indirecta. Emplea una arquitectura Mini-Llama de tipo transformer causal con RMSNorm, SwiGLU, RoPE y embeddings atados, y una ventana de contexto de 1.024 tokens, lo que lo sitúa en la categoría de modelos ultraligeros orientados a dispositivos con recursos limitados (CPU, móvil, sistemas empotrados).

El modelo se distribuye bajo licencia Apache 2.0, soporta inglés e hindi y está diseñado para generar razonamiento estatutario estructurado en formato IRAC (Issue, Rule, Analysis, Conclusion), así como resoluciones judiciales de siete partes y modelos de solicitudes reglamentarias (FORM GST RFD-01, APL-01, DRC-06, entre otras). Su propuesta de valor es la eficiencia de tokens y la capacidad de ejecutarse en entornos sin GPU dedicada, sacrificando amplitud de conocimiento general en favor de una especialización vertical muy acotada.

Es relevante ahora porque demuestra que un modelo de menos de 50 millones de parámetros, entrenado con un pipeline de alineación multietapa (SFT, RL con GRPO y ORPO, y WiSE-FT), puede abordar tareas de razonamiento legal estructurado con tasas de identificación de provisiones estatutarias reportadas del 88,4%, aunque con una ventana de contexto muy reducida y un alcance idiomático y temático limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mini-Llama causal transformer (RMSNorm, SwiGLU FFN, RoPE con rotate_half, sin sesgo lineal, embeddings atados) |
| Parametros totales | 48.507.392 (48,5M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | FP16, BF16, FP32, GGUF (Q4_K_M, Q8_0) |
| Idiomas soportados | Ingles (en), hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers), GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 10 capas con tamaño oculto de 512, 8 cabezas de atención (dimensión por cabeza de 64) y tamaño intermedio de FFN de 1.408 con activación SwiGLU. Usa RMSNorm con épsilon de 1e-6, embeddings posicionales rotatorios (RoPE con theta de 10.000,0) y embeddings atados entre la capa de entrada y el lm_head. El vocabulario es de 32.000 tokens con un tokenizador SentencePiece propio más 256 ranuras de respaldo de bytes para seguridad ante caracteres desconocidos.

El entrenamiento se realizó desde cero en cuatro etapas: (1) preentrenamiento sobre un corpus curado de la CGST Act, IGST Act, UTGST Act, circulares y notificaciones del CBIC, y sentencias del Tribunal Supremo de la India, tribunales superiores y CESTAT; (2) ajuste supervisado (SFT) sobre consultas estatutarias formateadas con cadenas de razonamiento (etiquetas think) y formulaciones IRAC; (3) aprendizaje por refuerzo con GRPO y ORPO, evaluado mediante verificadores legales programáticos que recompensan citas estatutarias correctas y coherencia lógica y penalizan repeticiones y alucinaciones; y (4) una etapa de post-entrenamiento (diciembre de 2026) para adjudicación de siete partes y aplicaciones estatutarias de seis secciones, combinando SFT, ORPO y WiSE-FT con lambda de 0,400, val_loss de 0,4242, reward de 0,905, format de 0,875 y f1 de 0,851. La interpolación WiSE-FT entre checkpoints de SFT y de preferencias busca preservar exactitud en citas sin sacrificar fluidez.

## Capacidades

- Generación de texto especializada en derecho tributario indio (GST y aduanas).
- Razonamiento estatutario estructurado en formato IRAC (Issue, Rule, Analysis, Conclusion).
- Resolución de adjudicación judicial en siete partes (de "I. Brief Facts" a "VII. Operative Order / Decree") para disputas de GST y aduanas.
- Generación de aplicaciones estatutarias y proformas (FORM GST RFD-01, FORM GST APL-01, FORM GST DRC-06, FORM A y FORM C.A.-1 de aduanas).
- Análisis de condiciones de crédito fiscal de entrada (ITC) y créditos bloqueados (secciones 16, 17(5) y 49).
- Interpretación de notificaciones de requerimiento y adjudicación (secciones 73, 74 y 75).
- Cobertura de reembolsos, estructura de derechos invertidos y suministros de tasa cero (secciones 54 y 56).
- Referencia a provisiones de registro, incautación y detención (secciones 67, 69 y 132) y a resoluciones anticipadas (AAR/AAAR) y CESTAT.
- Capacidades multilingües limitadas a inglés e hindi.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.
- Modo de razonamiento mediante etiquetas think, introducido en la etapa de SFT.

## Casos de uso

- Asistencia a profesionales tributarios en la clasificación de elegibilidad de ITC: el modelo puede analizar si un crédito está disponible o bloqueado según las secciones 16 y 17(5), generando un razonamiento IRAC con citas estatutarias que el profesional verifica antes de presentar declaraciones.
- Generación de borradores de respuestas a requerimientos (show-cause notices): con una ventana de 1.024 tokens, el modelo produce análisis estructurado de las secciones 73 y 74 y sugiere la provisión aplicable, adecuado para despachos que necesitan borradores rápidos en CPU.
- Rellenado asistido de formularios reglamentarios: el modelo puede generar proformas de FORM GST RFD-01 o APL-01 a partir de una descripción textual del caso, útil en herramientas internas de gestoría.
- Formación y consulta en dispositivos móviles o empotrados: al ocupar menos de 0,4 GB en FP32 y ser cuantizable a Q4_K_M, puede desplegarse en un portátil o teléfono para consultas de referencia rápida sin conexión.
- Preprocesamiento en pipelines de análisis legal: sirve como primer filtro para clasificar consultas por sección estatutaria antes de derivarlas a un modelo mayor o a un revisor humano, reduciendo coste computacional.
- Soporte bilingüe inglés-hindi en atención a contribuyentes: permite responder consultas básicas sobre procedimientos de GST en ambos idiomas en entornos con recursos limitados, con revisión humana obligatoria.
- Investigación académica sobre alineación de modelos pequeños: su pipeline documentado (SFT, GRPO, ORPO, WiSE-FT) con verificadores programáticos sirve como caso de estudio reproducible para especialización vertical de SLM.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre benchmarks de QA estatutario de tributación indirecta india:

| Benchmark | Resultado |
|---|---|
| Identificación de provisión estatutaria | 88,4% |
| Análisis de elegibilidad y excepciones de ITC | 84,1% |
| Fundamentación de notificaciones de penalización/adjudicación (Sec 73 vs 74) | 86,7% |
| Tasa de alucinación zero-shot en provisiones fiscales estándar | < 4,2% |

No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible. No se dispone de comparaciones directas con modelos de referencia en la documentación proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2 GB en FP16 (48,5M parámetros × 2 bytes), alrededor de 0,1 GB en cuantización Q4_K_M y aproximadamente 0,4 GB en FP32.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; el modelo cabe holgadamente en tarjetas de gama baja como GTX 1050, RTX 3050 o incluso en iGPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: transformers (PyTorch), llama.cpp y Ollama mediante los pesos GGUF (Q4_K_M, Q8_0), y text-generation-inference (el repositorio incluye la etiqueta endpoints_compatible).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera inferencia en tiempo real en CPU moderna, pero no se aportan cifras medidas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables en la información proporcionada para establecer una comparación cuantitativa fiable con alternativas de la misma categoría. A continuación se ofrece una comparación estructural con modelos ligeros de propósito general ampliamente conocidos, indicando "no disponible" donde no hay datos verificables.

| Modelo | Parametros | Contexto | Licencia | Especializacion | Idiomas |
|---|---|---|---|---|---|
| Vidhi-Mitra GST SLM 48M | 48,5M | 1.024 | Apache 2.0 | GST y tributación indirecta india | en, hi |
| SmolLM-135M (HuggingFace) | 135M | 2.048 | Apache 2.0 | Propósito general | en |
| Qwen2.5-0.5B | 494M | 32.768 | Apache 2.0 | Propósito general | multilingüe |
| TinyLlama-1.1B | 1.100M | 2.048 | Apache 2.0 | Propósito general | en |

Los datos de contexto y licencia de los modelos comparados son de referencia general; el rendimiento relativo en tareas de GST no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Ventana de contexto muy reducida (1.024 tokens), insuficiente para documentos legales extensos o conversaciones multi-turno largas.
- Entrenado desde cero con un corpus especializado; su conocimiento general fuera del ámbito GST y aduanas es muy limitado y no debe usarse como modelo de propósito general.
- Riesgo de alucinación en citas estatutarias: aunque el autor reporta una tasa inferior al 4,2% en provisiones estándar, toda cita debe verificarse contra notificaciones oficiales del CBIC, estatutos y resoluciones judiciales vigentes.
- El modelo no constituye asesoramiento legal, certificación de contable ni representación en litigios; requiere revisión humana en el bucle antes de presentar apelaciones, respuestas a requerimientos o declaraciones anuales.
- Cobertura idiomática limitada a inglés e hindi; no se documenta soporte de otras lenguas indias.
- Sesgos potenciales derivados del corpus de entrenamiento (jurisprudencia y normativa india), no evaluados de forma independiente en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el uso de las salidas recae en el implementador.
- No se documentan capacidades de tool calling, agentes ni multimodalidad, lo que limita su integración en pipelines automatizados complejos.
- Fecha de creación del repositorio (2026-11-20) y actualización (2026-12-03) según los metadatos de Hugging Face; el autor indica una etapa de post-entrenamiento en diciembre de 2026.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suvir-Misra/Vidhi-Mitra-GST-SLM-48M
- Perfil del autor: https://huggingface.co/Suvir-Misra
- No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos asociados a este modelo.
