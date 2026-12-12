# thetemirbolatov/luna-v1

## Resumen

Luna v1 (Луна) es un modelo de lenguaje especializado en razonamiento financiero desarrollado por Muhammad Temirbulatov bajo el sello MIRAJE X. Está orientado a la predicción de tipos de cambio y acciones rusas, combinando análisis técnico (niveles de Fibonacci, RSI, EMA) con análisis fundamental basado en el procesamiento de noticias políticas y macroeconómicas. El modelo se publica en formato safetensors nativo, compatible con Transformers y vLLM.

Arquitectura y tamano: se trata de un transformer basado en la familia Qwen2, con 7.615.616.512 parametros totales (aproximadamente 7,6 mil millones), lo que lo situa en la categoria de modelos de 7B-8B. El repositorio ocupa 15,2 GB en safetensors, coherente con pesos en precision bf16/fp16. La model card esta redactada en ruso y el modelo declara especializacion en el mercado financiero ruso.

Relevancia: es un modelo de nicho con cero descargas y un unico "like" en el momento de la consulta, lo que indica un lanzamiento muy reciente y sin validacion comunitaria. Su interes reside en el enfoque vertical (finanzas + razonamiento + ruso) mas que en capacidades generales, y en que reutiliza una base Qwen2 conocida, lo que facilita su despliegue con herramientas estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen2 (según tags del repositorio) |
| Parametros totales | 7.615.616.512 (~7,6B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos originales en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible oficialmente; la model card esta en ruso y el modelo se declara especializado en el mercado ruso |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que Luna v1 se construye sobre la arquitectura Qwen2, un transformer decoder-only con atencion causal estandar, RoPE y normalizacion RMSNorm, en la variante de aproximadamente 7,6 mil millones de parametros. No se especifica si se trata de un fine-tuning del modelo base Qwen2-7B o de un entrenamiento desde cero; dado el tamano exacto y la coincidencia con la familia Qwen2, lo mas probable es que sea un ajuste fino (SFT) o un proceso de post-entrenamiento sobre dicha base, aunque el autor no lo confirma en la model card.

No se han publicado datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.). La unica informacion sobre el proceso es la declaracion de especializacion: el modelo ha sido orientado a tareas de razonamiento financiero sobre indicadores tecnicos y noticias macroeconomicas. Cualquier detalle adicional sobre el pipeline de entrenamiento debe considerarse no disponible.

## Capacidades

- Razonamiento financiero especializado: analisis tecnico con niveles de Fibonacci, RSI y EMA aplicado a divisas y acciones rusas.
- Analisis fundamental: interpretacion de noticias politicas y macroeconomicas para contextualizar movimientos de mercado.
- Generacion de texto y razonamiento multi-paso, heredados de la base Qwen2 (tag "reasoning").
- Capacidades multilingues: la model card esta en ruso y el modelo se declara orientado al mercado ruso; el resto de idiomas no esta documentado.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes: no documentado.
- Capacidades especiales (vision, audio, modo thinking): no documentadas; el tag "reasoning" sugiere razonamiento explicito, pero no se confirma el uso de etiquetas think.
- Compatibilidad de despliegue: formato safetensors nativo, apto para Transformers y vLLM segun la model card.

## Casos de uso

- Analisis tecnico automatizado de pares de divisas: el modelo puede recibir series de precios y calcular/interpretar niveles de Fibonacci, RSI y EMA para generar informes de tendencia, aprovechando su especializacion declarada en estos indicadores.
- Analisis fundamental de noticias macroeconomicas rusas: procesamiento de titulares y comunicados politicos para estimar su impacto potencial en el rublo o en acciones del mercado ruso, tarea para la que el modelo fue explicitamente entrenado.
- Generacion de resumenes de mercado diarios: a partir de un conjunto de noticias y datos tecnicos, producir un briefing en ruso para analistas o mesas de trading.
- Asistente de research para acciones rusas: respuestas multi-turno sobre fundamentales y tecnicos de un valor concreto, integrable en un chatbot interno de un equipo de inversion.
- Prototipado de estrategias cuantitativas: uso del modelo como componente de razonamiento en un pipeline que combine senales tecnicas con contexto noticioso antes de pasar a un motor de backtesting.
- Educacion financiera en ruso: explicacion de conceptos de analisis tecnico y fundamental a usuarios no expertos, con ejemplos sobre divisas y acciones rusas.
- Filtrado y clasificacion de noticias: etiquetar noticias por relevancia e impacto esperado sobre activos rusos concretos dentro de un sistema de alertas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 15-16 GB solo para pesos, mas overhead de KV cache; se recomienda un minimo de 20-24 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 8-9 GB; en 4 bits, aproximadamente 5-6 GB (cuantizaciones no publicadas oficialmente, valores estimados por el tamano del modelo).
- GPU recomendadas: A100 40/80 GB o H100 para produccion con contexto largo y concurrencia; L40S o A10G como opcion intermedia.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 con margen ajustado, y en RTX 3090/4080 en cuantizacion de 8 o 4 bits.
- Opciones de despliegue: Transformers y vLLM segun la model card; llama.cpp/Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Luna v1 | ~7,6B | no disponible | Finanzas rusas (tecnico + fundamental) | no disponible | Hugging Face, safetensors |
| Qwen2-7B (base) | ~7,6B | 32.768 tokens (segun la familia Qwen2) | Generalista, multilingue | Apache 2.0 (familia Qwen2) | Amplia, con GGUF y cuantizaciones |
| Modelos financieros open source de 7B (p. ej. variantes de FinGPT/Llama) | ~7-8B | variable | Finanzas en ingles | variable | Variable |

La comparacion con Qwen2-7B es la mas directa por compartir arquitectura y tamano: Luna v1 anade especializacion en finanzas rusas pero carece de la documentacion, cuantizaciones y comunidad del modelo base. No se dispone de datos de rendimiento que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publica de calidad en tareas financieras ni generales.
- Licencia no especificada: no se puede confirmar el uso comercial; debe contactarse con el autor antes de cualquier despliegue en produccion.
- Modelo de nicho con cero descargas y un unico "like": sin validacion de la comunidad ni mantenimiento demostrado.
- Riesgo elevado de alucinacion en predicciones financieras: ningun modelo de lenguaje debe usarse como unica fuente para decisiones de inversion.
- Cobertura limitada al mercado ruso y a la lengua rusa; el rendimiento en castellano u otros idiomas no esta documentado.
- Longitud de contexto desconocida, lo que impide planificar casos de uso con documentos largos o conversaciones extensas.
- Sesgos potenciales derivados de los datos de noticias politicas y macroeconomicas rusas utilizados en el ajuste, no auditados.
- Sin cuantizaciones publicadas ni ficha de uso responsable; la integracion en pipelines de produccion requiere validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thetemirbolatov/luna-v1
- Perfil del autor: https://huggingface.co/thetemirbolatov
- Familia Qwen2 (base arquitectonica): https://huggingface.co/Qwen/Qwen2-7B
- Documentacion de vLLM: https://docs.vllm.ai
