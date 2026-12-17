# shukla14/hindi-ner-checkpoints

## Resumen

`shukla14/hindi-ner-checkpoints` es un adaptador LoRA publicado en Hugging Face para el modelo base Qwen/Qwen3.5-0.8B, orientado a reconocimiento de entidades nombradas (NER) en hindi. El adaptador extrae entidades de tipo PER (persona), ORG (organización) y LOC (localización) de una frase en hindi y devuelve la respuesta en JSON estricto con el formato `{"entities":[{"text":"...","type":"PER"}]}`. Lo desarrolla el usuario shukla14 y forma parte de un proyecto de investigación con código y análisis disponibles en un repositorio de GitHub.

El modelo base, Qwen3.5-0.8B, tiene 763.215.680 parámetros en el modelo de texto, arquitectura híbrida que combina Gated DeltaNet (atención lineal) con atención completa, 24 capas, dimensión oculta 1024 y vocabulario de 248.320 tokens. El adaptador LoRA se entrenó con r=16, alpha=32, dropout=0.05 y módulos objetivo all-linear, lo que supone 10.822.656 parámetros entrenables. La relevancia actual radica en que demuestra que un modelo generativo pequeño puede superar ampliamente a su versión base en una tarea estructurada de NER en hindi: 76,13 de micro-F1 frente a 37,01 del modelo base con 3-shot, con solo un 0,58 % de salidas JSON inválidas.

El repositorio ocupa 2,0 GB, no contiene tokenizador (se debe cargar el del modelo base) y se distribuye bajo licencia Apache 2.0. El pipeline declarado es text-generation, aunque la tarea real es NER con salida JSON.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer híbrido (Gated DeltaNet linear attention + full attention), 24 capas, hidden 1024 |
| Parametros totales | 763.215.680 (modelo base de texto) + 10.822.656 parámetros entrenables del adaptador LoRA |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (longitud máxima de entrenamiento: 512 tokens) |
| Tipos de cuantizacion | No disponible (entrenado en bf16; el adaptador es compatible con cuantización del modelo base, pero no se documenta) |
| Idiomas soportados | Hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-0.8B, un modelo de 763.215.680 parámetros con arquitectura híbrida que alterna capas de Gated DeltaNet (atención lineal) con capas de atención completa, 24 capas, dimensión oculta 1024 y embeddings atados con un vocabulario de 248.320 tokens. Solo se utiliza el modelo de lenguaje del base; no se emplea ningún componente multimodal.

El fine-tuning emplea LoRA con r=16, alpha=32, dropout=0.05 y módulos objetivo all-linear, resultando en 10.822.656 parámetros entrenables. La pérdida se calcula únicamente sobre los tokens de respuesta. Hiperparámetros: learning rate 0.0002, schedule coseno, warmup 0.03, weight decay 0.01, 1 época, batch efectivo 32, longitud máxima 512, semilla 42 y precisión mixta bf16. Los datos de entrenamiento son `train_20k` del dataset `shukla14/naamapadam-hi-ner-json-cleaned`, derivado de `ai4bharat/naamapadam`. El entrenamiento se realizó en una Tesla T4 durante 12.437,4 segundos. El checkpoint seleccionado fue `checkpoint-625`, elegido por micro-F1 de validación (70,24) sin usar el conjunto de test para la selección.

## Capacidades

- Extracción de entidades nombradas en hindi de tipo PER, ORG y LOC a partir de una frase.
- Generación de salida en JSON estricto con el esquema `{"entities":[{"text":"...","type":"..."}]}`.
- Generación de texto en hindi heredada del modelo base Qwen3.5-0.8B.
- Modo de razonamiento desactivado en la inferencia recomendada (`enable_thinking=False` en la plantilla de chat).
- Decodificación greedy recomendada por el autor.
- No se documenta soporte de tool calling, function calling, agentes ni capacidades multimodales en el adaptador.
- Capacidad multilingüe limitada al hindi (etiqueta de idioma `hi`).

## Casos de uso

- Anonimización de textos en hindi: el adaptador identifica nombres de personas, organizaciones y localizaciones en documentos para sustituirlos por marcadores antes de compartir datos con terceros o entrenar otros modelos.
- Enriquecimiento de corpus periodísticos en hindi: extracción automática de entidades en artículos de noticias para construir grafos de conocimiento o índices de búsqueda por entidad.
- Etiquetado asistido para anotadores humanos: el modelo preanota entidades PER/ORG/LOC y los anotadores corrigen, reduciendo el coste de creación de datasets NER en hindi.
- Procesamiento de documentos administrativos y gubernamentales en hindi: detección de organismos y localizaciones en formularios, comunicados o expedientes para su clasificación posterior.
- Integración en pipelines de análisis de redes sociales en hindi: extracción de menciones a personas y organizaciones en publicaciones para monitorización de temas o detección de tendencias.
- Componente de un sistema RAG en hindi: identificación de entidades en la consulta del usuario para filtrar o priorizar documentos recuperados por entidad.
- Evaluación comparativa de modelos pequeños en tareas estructuradas: el adaptador sirve como referencia reproducible (código y datos públicos) para medir el impacto del fine-tuning LoRA en NER con modelos generativos de menos de 1.000 millones de parámetros.

## Benchmarks y rendimiento

Evaluación sobre el conjunto de test de naamapadam hi (867 frases anotadas manualmente), con coincidencia exacta de texto y tipo y política de JSON estricto (una salida inválida cuenta como cero predicciones).

| Sistema | Precisión | Recall | F1 | PER F1 | ORG F1 | LOC F1 | JSON inválido (%) |
|---|---|---|---|---|---|---|---|
| Fine-tuned (este adaptador) | 74,61 | 77,71 | 76,13 | 79,03 | 68,94 | 78,88 | 0,58 |
| Modelo base, 3-shot | 29,64 | 49,25 | 37,01 | 41,50 | 33,78 | 35,05 | 5,31 |

Intervalo de confianza bootstrap al 95 % para micro-F1 (1.000 remuestreos de frases): 73,57 - 78,52. Micro-F1 de validación del checkpoint seleccionado: 70,24.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 763 millones de parámetros en bf16 requiere aproximadamente 1,5-2 GB de VRAM para los pesos, más la memoria de activaciones y del adaptador LoRA (10,8 millones de parámetros entrenables, unos 43 MB en fp32 o 22 MB en bf16).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor entrenó en una Tesla T4.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares con 4 GB o más de VRAM. También es viable en CPU para inferencia puntual.
- Opciones de despliegue: el autor documenta carga con `transformers` + `peft` (`PeftModel.from_pretrained`). No se documenta compatibilidad explícita con vLLM, llama.cpp, Ollama o TGI; al ser un adaptador PEFT sobre un modelo base, requeriría fusión de pesos o soporte de adaptadores en el servidor de inferencia.
- Latencia y throughput estimados: no disponible. El entrenamiento completo (1 época sobre 20.000 ejemplos) tardó 12.437,4 segundos en una Tesla T4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | F1 (naamapadam hi) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este adaptador (Qwen3.5-0.8B + LoRA NER) | 763M base + 10,8M LoRA | No disponible (entrenamiento a 512) | NER hindi (PER/ORG/LOC) en JSON | 76,13 micro-F1 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base, 3-shot) | 763M | No disponible | Generación de texto / NER zero-few-shot | 37,01 micro-F1 | Apache 2.0 | Hugging Face |
| Modelos NER encoder dedicados en hindi (p. ej. basados en XLM-R o MuRIL) | No disponible en la información proporcionada | No disponible | NER token-level | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de otros modelos NER en hindi en la información proporcionada, por lo que la comparativa se limita al modelo base y a una referencia genérica a encoders NER sin cifras verificables.

## Limitaciones y advertencias

- Entrenado sobre etiquetas proyectadas automáticamente desde naamapadam, por lo que hereda sus convenciones y errores (por ejemplo, tratamiento inconsistente de títulos, organismos gubernamentales y nacionalidades adjetivales).
- Solo reconoce tres tipos de entidad: PER, ORG y LOC. No cubre otras categorías NER (fechas, cantidades, obras, etc.).
- No evaluado fuera de hindi de estilo periodístico; el rendimiento en otros registros (conversacional, técnico, literario) es desconocido.
- Riesgo de alucinación y de salidas JSON mal formadas: aunque la tasa de JSON inválido es baja (0,58 % en test), el autor recomienda validar las salidas con el parser JSON del repositorio.
- El repositorio no incluye tokenizador; es obligatorio cargar el del modelo base Qwen/Qwen3.5-0.8B.
- La construcción del prompt debe seguir la plantilla del repositorio de GitHub (`src/utils/prompts.py`, system prompt + user message) y aplicar la plantilla de chat con `enable_thinking=False`; usar otro formato puede degradar el rendimiento.
- Uso previsto declarado: investigación sobre NER en hindi con modelos generativos pequeños. Aunque la licencia Apache 2.0 permite uso comercial, no hay evaluación en producción ni garantías de robustez fuera del dominio de noticias.
- El adaptador no ha sido evaluado en tareas distintas de NER; su comportamiento como generador de texto libre en hindi no está caracterizado.

## Enlaces

- Hugging Face: https://huggingface.co/shukla14/hindi-ner-checkpoints
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de código y análisis: https://github.com/utkarsh2338/hindi-ner-research
- Dataset de entrenamiento: https://huggingface.co/datasets/shukla14/naamapadam-hi-ner-json-cleaned
- Dataset original: https://huggingface.co/datasets/ai4bharat/naamapadam
