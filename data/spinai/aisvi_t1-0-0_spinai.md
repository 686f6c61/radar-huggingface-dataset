# Spinai/AISVI_T1.0.0_SPINAI

## Resumen
AISVI_T1.0.0_SPINAI es un modelo de embeddings derivado por fine-tuning de Qwen/Qwen3-Embedding-4B, desarrollado por Spinai. Su propósito declarado es la extracción de características (feature-extraction) orientada al enrutamiento de herramientas (tool-routing) y al uso de herramientas (tool-use), es decir, generar representaciones vectoriales que permitan decidir qué herramienta o función invocar en un pipeline de agentes. Con 4.021.774.336 parámetros, se sitúa en la gama media de modelos de embeddings de alta dimensionalidad.

El modelo hereda la arquitectura transformer densa de la familia Qwen3 y se distribuye en formato safetensors con la librería transformers, además de ser compatible con text-embeddings-inference y endpoints. Su ámbito lingüístico declarado es coreano (ko) e inglés (en), lo que lo aleja de los modelos de embeddings multilingües generalistas y lo orienta a aplicaciones bilingües ko-en. El repositorio ocupa 8,1 GB y está sujeto a acceso restringido (gated) en Hugging Face.

Su relevancia actual radica en la especialización: en lugar de competir como embedding generalista, se posiciona como componente de selección de herramientas dentro de arquitecturas de agentes, un nicho donde los embeddings generalistas rinden peor. La licencia aisvi-personal-use limita fuertemente su adopción comercial, y la escasa tracción (2 descargas, 0 likes) indica que es un artefacto reciente y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3-Embedding-4B) |
| Parametros totales | 4.021.774.336 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | aisvi-personal-use (licencia "other" en el Hub) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo es un fine-tuning de Qwen/Qwen3-Embedding-4B, un transformer denso de aproximadamente 4.000 millones de parámetros diseñado originalmente para generar embeddings de texto. AISVI_T1.0.0_SPINAI conserva esa arquitectura y la especializa mediante ajuste supervisado orientado a tool-routing y tool-use, de modo que las representaciones resultantes separan consultas según la herramienta que deben activar. La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset de ajuste ni si se emplearon técnicas de RLHF o DPO.

No se han publicado detalles sobre innovaciones técnicas específicas (atención lineal, decodificación especulativa u otras), ni sobre la estrategia de pooling o normalización de los vectores resultantes. Tampoco se especifica la dimensionalidad de salida de los embeddings, dato crítico para su integración en bases vectoriales.

## Capacidades
- Generación de embeddings de texto para extracción de características (pipeline feature-extraction).
- Enrutamiento de herramientas: producir representaciones que permitan seleccionar la función o API adecuada ante una consulta.
- Soporte de tool-use dentro de pipelines de agentes, según los tags del repositorio.
- Capacidades bilingües limitadas a coreano e inglés.
- Compatibilidad con text-embeddings-inference y con endpoints desplegables.
- No es un modelo generativo: no produce texto, razonamiento, código ni matemáticas por sí mismo.
- No dispone de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso
- Enrutamiento de herramientas en agentes: el modelo convierte la consulta del usuario en un vector y lo compara contra embeddings de descripciones de herramientas para seleccionar la función correcta; su ajuste específico en tool-routing lo hace más preciso que un embedding generalista en esta tarea.
- Búsqueda semántica bilingüe ko-en: indexar documentación en coreano e inglés y recuperar por similitud vectorial, aprovechando que ambos idiomas están declarados como soportados.
- Clasificación de intenciones en asistentes conversacionales: usar los embeddings como entrada a un clasificador ligero que decida la acción del asistente sin invocar un LLM completo.
- Deduplicación y agrupación de consultas: agrupar consultas de usuarios por similitud vectorial para analítica de soporte o detección de temas recurrentes.
- Filtrado previo en pipelines RAG: descartar documentos irrelevantes antes de pasarlos a un modelo generativo, reduciendo coste y latencia.
- Enrutamiento de peticiones en arquitecturas multi-modelo: decidir a qué modelo especializado derivar cada consulta según su embedding.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en fp16/bf16: en torno a 8 GB solo para pesos, más overhead de activaciones y del runtime.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4-5 GB; en 4 bits, alrededor de 2,5-3 GB (estimaciones teóricas a partir del número de parámetros; no confirmadas por el autor).
- GPU recomendadas para producción: A100, H100 o L40S para lotes grandes y baja latencia; RTX 4090 o A6000 para despliegue en una sola GPU.
- Cabe en GPU de consumo con 8-12 GB de VRAM si se cuantiza; en fp16 requiere al menos 12-16 GB.
- Opciones de despliegue: transformers, text-embeddings-inference (soportado según tags), endpoints de Hugging Face; vLLM, llama.cpp u Ollama no están confirmados para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| AISVI_T1.0.0_SPINAI | 4,02 B | no disponible | ko, en | aisvi-personal-use (restringida) | Embeddings para tool-routing |
| Qwen/Qwen3-Embedding-4B (base) | ~4 B | no disponible | multilingüe | según Qwen3-Embedding | Embeddings generalistas |
| Embedding generalista tipo BGE-M3 | ~0,57 B | 8.192 tokens | multilingüe | MIT | Embeddings generalistas |

El modelo base Qwen3-Embedding-4B ofrece cobertura multilingüe amplia y una licencia más permisiva, mientras que AISVI restringe idiomas a ko/en y su licencia a uso personal, a cambio de una especialización declarada en tool-routing. Frente a embeddings generalistas más pequeños como BGE-M3, AISVI multiplica por siete el número de parámetros y pierde cobertura idiomática y permisividad de licencia.

## Limitaciones y advertencias
- Licencia aisvi-personal-use: restringe el uso comercial; es imprescindible revisar los términos antes de cualquier despliegue en producción.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que complica la automatización de descargas en CI/CD.
- Solo soporta coreano e inglés; no es adecuado para consultas en castellano u otros idiomas.
- Es un modelo de embeddings, no generativo: no puede responder preguntas ni ejecutar herramientas por sí mismo.
- Riesgo de alucinación no aplica en sentido estricto, pero sí de falsos positivos en el enrutamiento: puede asignar una herramienta incorrecta si la consulta es ambigua.
- Sin benchmarks publicados ni validación comunitaria (2 descargas, 0 likes): el rendimiento real es desconocido.
- No se especifican dimensionalidad de embeddings, contexto máximo ni estrategia de normalización, datos necesarios para integrarlo correctamente.
- Fecha de creación futura en el Hub (2026-11-27): conviene verificar la integridad y procedencia del repositorio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Spinai/AISVI_T1.0.0_SPINAI
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-4B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
