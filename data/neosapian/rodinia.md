# NeoSapian/Rodinia

## Resumen
Rodinia es un modelo de inteligencia de decisión financiera desarrollado por Sociodynamics AI, distribuido en Hugging Face bajo el identificador NeoSapian/Rodinia. A diferencia de los modelos financieros generativos, Rodinia no produce explicaciones en lenguaje natural: recibe un estado financiero (noticias, información de cartera, descripciones de mercado) junto con preguntas de decisión tipadas y devuelve distribuciones de probabilidad calibradas sobre opciones predefinidas. Está construido sobre una arquitectura Qwen 3.5 de texto (según el tag qwen3_5_text) y cuenta con 1.006.672.704 parámetros reales en safetensors, aunque el autor lo comercializa como un modelo de 0,8B.

El modelo se sometió a un ajuste fino completo (full fine-tuning) y utiliza calibración de temperatura ajustada sobre un conjunto de validación retenido, de modo que sus probabilidades de salida son directamente utilizables en sistemas de decisión posteriores. Su interfaz se articula en torno a tres tipos de decisión: Choice (selección entre opciones predefinidas), Score (evaluación ordinal) y Noul (decisión binaria sí/no). Cada inferencia requiere un único forward pass por estado, lo que lo hace adecuado para pipelines de clasificación de alto rendimiento.

Es relevante ahora porque propone un patrón distinto al de los LLM generativos aplicados a finanzas: en lugar de pedir al modelo que razone en texto libre, se le pide que clasifique con probabilidades calibradas, algo más fácil de auditar, integrar y monitorizar en producción. Su licencia es "other" (no estándar), lo que exige revisión legal antes de un uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Rodinia 0.8B (base Qwen 3.5 de texto, tag qwen3_5_text) |
| Parámetros totales | 1.006.672.704 (≈1,0B reales en safetensors; comercializado como 0,8B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (repo en safetensors; no se documentan GGUF ni cuantizaciones) |
| Idiomas soportados | inglés (en) |
| Licencia | other (licencia no estándar, requiere revisión) |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Librería | transformers |
| Tamaño del repo | 2,0 GB |
| Calibración | temperature scaling ajustada en split retenido |
| Tipos de decisión | Choice, Score, Noul |

## Arquitectura y entrenamiento
Rodinia parte de un transformer de texto de la familia Qwen 3.5 y se sometió a un ajuste fino completo sobre datos del dominio financiero. La innovación central no está en la arquitectura del backbone, sino en la interfaz de decisión: el modelo procesa un estado financiero x y una pregunta q, extrae los logits correspondientes a tokens de respuesta predefinidos y aplica un softmax con temperatura calibrada T para obtener una distribución de probabilidad sobre las opciones candidatas. La decisión final es el argmax de esa distribución. Este diseño evita la generación libre y reduce la superficie de error a la clasificación sobre un vocabulario cerrado de opciones.

El proceso de entrenamiento incluye calibración de temperatura ajustada sobre un split de validación retenido, con el objetivo de que las probabilidades reflejen confianza real y no solo ranking. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO; esa información figura como no disponible. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades
- Clasificación financiera tipada: selección entre opciones (Choice), evaluación ordinal (Score) y decisión binaria (Noul).
- Producción de distribuciones de probabilidad calibradas por temperatura, aptas para umbrales y sistemas de decisión posteriores.
- Interpretación de estados financieros en texto: titulares de noticias, descripciones de estado de mercado e información de cartera.
- Análisis de sentimiento financiero y clasificación temática de titulares.
- Evaluación de riesgo y análisis de cartera mediante preguntas de decisión predefinidas.
- Inferencia de un solo forward pass por estado, sin generación autoregresiva de texto.
- No soporta tool calling ni function calling según la documentación disponible.
- No se documentan capacidades de agente, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Multilingüe limitado: solo inglés declarado.

## Casos de uso
- Clasificación temática de titulares financieros: se formula una pregunta Choice con un conjunto cerrado de temas (resultados, fusiones, regulación, macro) y el modelo devuelve la distribución de probabilidad por tema, integrable en un feed de noticias etiquetado.
- Análisis de sentimiento con umbrales calibrados: usando una pregunta Score ordinal (muy negativo a muy positivo), las probabilidades calibradas permiten fijar cortes de confianza y derivar señales de trading o alertas.
- Evaluación de riesgo de una cartera: se describe el estado de la cartera en texto y se lanza una pregunta Noul ("¿supera el umbral de riesgo?") para obtener una decisión binaria con probabilidad asociada.
- Enrutamiento de consultas en atención al cliente financiera: el modelo clasifica la consulta entrante en categorías predefinidas (Choice) para dirigirla al equipo o flujo adecuado, con un único forward pass por consulta.
- Filtrado y priorización de alertas de cumplimiento: se evalúan comunicaciones o eventos de mercado contra preguntas binarias (Noul) para decidir si requieren revisión humana, usando la probabilidad calibrada como criterio de escalado.
- Señal auxiliar en pipelines cuantitativos: las distribuciones de probabilidad por opción pueden incorporarse como features en modelos de scoring o de asignación de activos, aprovechando la calibración para no sobreponderar predicciones inseguras.
- Monitorización de carteras y generación de informes estructurados: el modelo produce decisiones tipadas que se serializan directamente en JSON para dashboards, sin necesidad de parsear texto libre.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en fp16: aproximadamente 2 GB solo para pesos (1,0B parámetros × 2 bytes), más overhead de activaciones y contexto; en la práctica, entre 3 y 4 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 1 GB para pesos; en 4 bits, en torno a 0,5-0,6 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para fp16; A100, H100 o L40S para despliegues de alto throughput por lotes.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070, RTX 4090 o superiores, incluso en fp16.
- Opciones de despliegue: transformers (librería declarada), vLLM o TGI para servir por lotes; llama.cpp u Ollama solo si se generan cuantizaciones GGUF, que no se documentan.
- Latencia y throughput: no disponibles en la información proporcionada; al tratarse de un único forward pass por estado sobre un modelo de ~1B, se espera una latencia baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rodinia (NeoSapian) | ≈1,0B reales (0,8B nominal) | no disponible | Clasificación financiera tipada con probabilidades calibradas | other | Hugging Face, 93 descargas |
| Modelos financieros generativos de ~1-3B | variable | variable | Generación de texto y explicaciones financieras | variable | Hugging Face |
| Clasificadores BERT financieros (p. ej. FinBERT) | ~0,1-0,3B | ~512 tokens | Clasificación de sentimiento y temática | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo ni de una lista detallada de alternativas en la información proporcionada; la comparación anterior es cualitativa y se basa en categorías de modelos, no en resultados medidos.

## Limitaciones y advertencias
- Licencia "other": no es una licencia estándar de código abierto; es imprescindible revisar los términos antes de cualquier uso comercial o redistribución.
- Solo inglés declarado: el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Longitud de contexto no documentada: no se puede asumir una ventana amplia para documentos financieros largos.
- Riesgo de alucinación y de calibración deficiente fuera de la distribución de entrenamiento: las probabilidades calibradas pueden volverse sobreconfiadas ante estados financieros atípicos.
- Sesgos potenciales derivados de los datos de ajuste fino financiero, cuya composición no se detalla; pueden aparecer sesgos de mercado, geográficos o temporales.
- No es un modelo generativo: no debe usarse para redactar explicaciones, informes o respuestas en lenguaje natural.
- No se documentan capacidades de tool calling ni de agente, por lo que no es adecuado para flujos multi-paso autónomos.
- Advertencia de producción: al ser un modelo de decisión financiera, cualquier uso en trading o gestión de riesgos debe ir acompañado de validación humana y monitorización de la calibración en el tiempo.
- El número de descargas (93) y de likes (1) es bajo, lo que sugiere escasa validación comunitaria hasta la fecha.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/NeoSapian/Rodinia
- Imagen de arquitectura: https://huggingface.co/NeoSapian/Rodinia/resolve/main/rodinia-architecture.png
- Desarrollador: Sociodynamics AI (referenciado en la model card; no se proporciona URL directa)
