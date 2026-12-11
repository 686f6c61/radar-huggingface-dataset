# SwahiliBench/Swahili-Guard-0.6B

## Resumen

Swahili-Guard-0.6B es un modelo de moderación de seguridad (safety moderation) afinado a partir de Qwen3Guard-Gen-0.6B, desarrollado por la organización SwahiliBench. Su propósito es clasificar la seguridad de textos en suajili, identificando categorías de riesgo en entradas de usuario, y está pensado como filtro previo en pipelines de aplicaciones que reciben contenido en ese idioma.

El modelo parte de la familia Qwen3Guard de Alibaba/Qwen, especializada en clasificación de seguridad generativa, y hereda su arquitectura transformer densa de aproximadamente 596 millones de parámetros (0,6B). El ajuste fino se centra en el dominio del suajili, un idioma con escasa cobertura en los sistemas de moderación comerciales, lo que lo convierte en una pieza relevante para despliegues en África Oriental y comunidades de la diáspora.

La relevancia actual radica en sus mejoras medidas frente al modelo base en seis conjuntos de evaluación de seguridad en suajili, con incrementos de hasta 40 puntos porcentuales de exactitud. No obstante, la model card es incompleta: no documenta la arquitectura exacta, el formato de entrada/salida, el esquema de etiquetas ni los detalles de entrenamiento, lo que limita su adopción en producción sin trabajo adicional de verificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (derivada de Qwen3Guard-Gen-0.6B; detalles exactos no disponibles) |
| Parametros totales | 596.049.920 (~0,6B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | Suajili (sw) |
| Licencia | No disponible |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (fine-tune) del checkpoint Qwen3Guard-Gen-0.6B, un modelo denso de la familia Qwen3 orientado a clasificación de seguridad generativa. La model card indica explícitamente que la configuración local del modelo y los ficheros del tokenizer no estaban disponibles para inspección en el momento de su redacción, por lo que la arquitectura exacta (número de capas, dimensiones ocultas, mecanismo de atención, vocabulario) no puede confirmarse a partir de la información publicada.

En cuanto al entrenamiento, la tarjeta declara como "to be confirmed" los datos y tamaños de dataset, el procedimiento y objetivo de entrenamiento, el número de épocas, el hardware y la configuración de software. No se documenta si hubo RLHF, DPO u otra fase de alineación posterior al ajuste fino. La única información verificable es la evaluación sobre seis conjuntos de datos de seguridad en suajili, que muestra mejoras sustanciales respecto al modelo base.

## Capacidades

- Clasificación de seguridad de texto en suajili: el modelo emite una clasificación de seguridad y detecta categorías de riesgo en las entradas del usuario.
- Moderación de contenido: orientado a filtrar entradas potencialmente dañinas, ofensivas o inseguras en aplicaciones que operan en suajili.
- Detección de jailbreaks: los resultados en WildJailbreak Africa-SW (92,27% de exactitud) sugieren capacidad para identificar intentos de evasión de filtros.
- Dominio de seguridad financiera móvil: evaluado en East-Africa-Mobile-Money-Safety-Audit-SW (77,14%), lo que indica cierta especialización en riesgos del sector de dinero móvil.
- Generación de texto conversacional: la pipeline declarada es text-generation con formato conversational, aunque el esquema de salida no está documentado.
- Soporte de tool calling / function calling: no disponible en la información publicada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información publicada.
- Capacidades multilingües: limitadas al suajili según el campo de idiomas de la model card.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Moderación de comentarios en plataformas de redes sociales en suajili: el modelo puede integrarse como filtro previo a la publicación para detectar contenido ofensivo, con una exactitud del 60,52% en Offensive-Swahili-Text-SW, adecuada como primera capa combinada con revisión humana.
- Protección de chatbots de atención al cliente en África Oriental: clasificar las entradas de usuario antes de pasarlas al modelo generativo principal, reduciendo el riesgo de respuestas dañinas en conversaciones multi-turno en suajili.
- Auditoría de seguridad en servicios de dinero móvil: el rendimiento en East-Africa-Mobile-Money-Safety-Audit-SW (77,14%) lo hace útil para detectar mensajes fraudulentos o abusivos en canales de banca móvil.
- Defensa frente a jailbreaks en asistentes desplegados en suajili: con un 92,27% en WildJailbreak Africa-SW, puede actuar como guardián de entrada para bloquear intentos de manipulación del sistema.
- Cumplimiento normativo y trust & safety: clasificación automatizada de contenido para informes de moderación y escalado de casos, aprovechando la detección de categorías de riesgo.
- Investigación en seguridad multilingüe: servir como línea base afinada para comparar técnicas de moderación en idiomas de bajos recursos, dado el conjunto de evaluaciones publicado.
- Filtrado en foros y comunidades locales: despliegue ligero (0,6B) en infraestructura modesta para prefiltrar contenido antes de la revisión humana.

## Benchmarks y rendimiento

Resultados de exactitud publicados en la model card sobre seis conjuntos de evaluación de seguridad en suajili:

| Dataset | Modelo base | Modelo afinado | Cambio |
|---|---:|---:|---:|
| Ariguard-Task-A-Safety-SW | 57,55% | 85,85% | +28,30 pp |
| East-Africa-Mobile-Money-Safety-Audit-SW | 47,14% | 77,14% | +30,00 pp |
| KHS-2026-SW | 63,19% | 72,08% | +8,89 pp |
| Offensive-Swahili-Text-SW | 51,06% | 60,52% | +9,46 pp |
| Qwen3-Multilingual-Safety-SW | 50,00% | 90,00% | +40,00 pp |
| WildJailbreak Africa-SW | 71,95% | 92,27% | +20,32 pp |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,2 GB para los pesos, más overhead de activaciones y KV cache; en la práctica, entre 1,5 y 3 GB según longitud de contexto y batch.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,6-1 GB de pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 0,3-0,6 GB de pesos (requiere conversión propia, no se publican GGUF).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) es sobrada; también cabe en GPUs de 4-8 GB e incluso en CPU para lotes pequeños.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs dedicadas actuales y en muchas integradas con suficiente RAM compartida.
- Opciones de despliegue: vLLM, TGI o llama.cpp/Ollama tras conversión a GGUF; al ser un modelo pequeño, también es viable la inferencia en CPU con transformers.
- Latencia y throughput estimados: no disponibles en la información publicada; por el tamaño (0,6B), se espera un throughput alto en GPU, pero no se aportan cifras verificables.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Swahili-Guard-0.6B | ~0,6B | No disponible | Suajili | No disponible | Moderación de seguridad en suajili |
| Qwen3Guard-Gen-0.6B (base) | ~0,6B | No disponible | Multilingüe | No disponible en esta ficha | Moderación de seguridad genérica |
| Qwen3Guard-Gen-8B | ~8B | No disponible | Multilingüe | No disponible en esta ficha | Moderación de seguridad de mayor capacidad |
| Llama Guard (familia Meta) | 1B-8B | 4K-128K según versión | Principalmente inglés | Licencia Llama | Moderación de seguridad |

La comparativa se limita a la familia de origen y a alternativas de moderación conocidas; no se dispone de datos de rendimiento comparables entre estos modelos en suajili más allá de los publicados frente al modelo base.

## Limitaciones y advertencias

- Model card incompleta: no se documentan arquitectura, tokenizer, formato de entrada, esquema de salida ni etiquetas de clasificación, lo que impide un uso fiable sin ingeniería inversa previa.
- Licencia no disponible: no puede confirmarse el uso comercial; es un bloqueante para producción hasta aclararlo con el autor.
- Idiomas: el modelo está orientado exclusivamente al suajili; su rendimiento en otros idiomas no está evaluado y probablemente sea deficiente.
- Riesgo de alucinación y falsos negativos: como clasificador, puede dejar pasar contenido dañino; la exactitud en Offensive-Swahili-Text-SW (60,52%) es la más baja de las evaluaciones y sugiere fragilidad en esa categoría.
- Sesgos: no se documenta la composición del dataset de ajuste ni posibles sesgos de anotación; los conjuntos de evaluación son limitados y de procedencia no detallada.
- Datos de entrenamiento desconocidos: imposibilita evaluar cobertura, calidad y posibles contaminaciones con los conjuntos de test.
- Sin código de inferencia: la model card declara explícitamente que no se proporciona código hasta verificar los detalles contra los ficheros del modelo.
- Contexto desconocido: no se puede garantizar el manejo de entradas largas ni de conversaciones multi-turno.
- Fecha de creación futura (2026-12-08): conviene verificar la vigencia y el mantenimiento del repositorio antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SwahiliBench/Swahili-Guard-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3Guard-Gen-0.6B
- Organización SwahiliBench: https://huggingface.co/SwahiliBench
- Repositorio de Qwen3Guard (familia Qwen): https://github.com/QwenLM/Qwen3
