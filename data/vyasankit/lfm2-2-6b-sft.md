# vyasankit/LFM2-2.6B-SFT

## Resumen

LFM2-2.6B-SFT es un ajuste fino supervisado (SFT) del modelo base LiquidAI/LFM2-2.6B, desarrollado por el usuario vyasankit y publicado en Hugging Face el 25 de diciembre de 2026. Se ha entrenado sobre el conjunto de datos HuggingFaceH4/Multilingual-Thinking con TRL (versión 1.20.0) y está diseñado para razonamiento multilingüe con etiquetas think.

El modelo resuelve el problema de dotar a LFM2 de un comportamiento de razonamiento explícito en varios idiomas mediante una fase de fine-tuning supervisado. Su relevancia radica en que hereda la arquitectura y el tamaño del modelo base (2,6 B parámetros) y añade un formato de salida de razonamiento, lo que permite utilizarlo en pipelines de agentes, análisis estructurado y generación de código con trazas de pensamiento.

No obstante, el modelo se publica sin model card detallada: no se especifican datos de entrenamiento, hiperparámetros, licencia ni resultados de evaluación. El repositorio tiene un tamaño de 0,0 GB, lo que sugiere que los pesos pueden no estar disponibles todavía o que el repositorio está vacío.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de LiquidAI/LFM2-2.6B; no se detalla en la model card) |
| Parametros totales | 2,6 B (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el dataset de entrenamiento es Multilingual-Thinking, pero no se lista el conjunto exacto de idiomas) |
| Licencia | no disponible (la model card incluye el campo `licence: license` sin valor) |
| Formato de pesos | safetensors (según los tags del repositorio) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning supervisado (SFT) del modelo LiquidAI/LFM2-2.6B. La model card indica que se ha entrenado con TRL 1.20.0, Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 5.0.1 y Tokenizers 0.23.3. El dataset utilizado es HuggingFaceH4/Multilingual-Thinking.

No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas específicas introducidas durante el ajuste. Tampoco se detalla la arquitectura interna (tipo de atención, normalización, etc.) del modelo base, más allá de lo que pueda inferirse de su nombre.

## Capacidades

- Generación de texto en formato conversacional (chat), según el ejemplo de `pipeline` con mensajes con roles `user`.
- Razonamiento explícito mediante etiquetas think, inferido del nombre del dataset de entrenamiento (Multilingual-Thinking).
- Soporte multilingüe, al menos en la medida en que el dataset Multilingual-Thinking lo cubra.
- No se confirma soporte de tool calling ni de function calling.
- No se confirma capacidad de visión, audio ni otras modalidades.
- No se confirma soporte de agentes o razonamiento multi-paso más allá del formato de razonamiento.
- No se confirman capacidades específicas de código o matemáticas.

## Casos de uso

- Razonamiento conversacional multilingüe: el modelo puede usarse como chatbot con trazas de razonamiento explícitas, aprovechando el dataset Multilingual-Thinking para respuestas en varios idiomas.
- Prototipado de pipelines de razonamiento: útil para experimentar con salidas que incluyen etiquetas think en tareas de análisis o resolución de problemas.
- Investigación sobre SFT y TRL: sirve como ejemplo reproducible de un ajuste fino con TRL sobre el dataset Multilingual-Thinking.
- Generación de respuestas con cadena de pensamiento en entornos educativos o de análisis: el formato de razonamiento permite inspeccionar el proceso intermedio.
- Evaluación comparativa de fine-tunings de LFM2: puede usarse como referencia frente a otros SFT del mismo modelo base.
- Integración en aplicaciones de chat con Hugging Face `pipeline`: el código de inicio rápido muestra un uso directo con `device_map="auto"` y `max_new_tokens=128`.
- No se recomienda para producción sin validación previa, dado que no hay benchmarks ni licencia definida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; para un modelo de 2,6 B parámetros en precisión de 16 bits se requiere aproximadamente 5,2 GB de memoria solo para los pesos, sin contar activaciones ni caché, pero no se aporta dato oficial.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible; el ejemplo de la model card usa `device_map="auto"`, pero no se especifica hardware.
- Opciones de despliegue: Hugging Face `transformers` con `pipeline` (según el ejemplo de la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vyasankit/LFM2-2.6B-SFT | 2,6 B | no disponible | no disponible | no disponible | Hugging Face (repo posiblemente vacío) |
| LiquidAI/LFM2-2.6B | 2,6 B | no disponible | no disponible | no disponible en esta ficha | Hugging Face (modelo base) |
| Otros SFT de LFM2 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no evaluado; al ser un SFT sobre un dataset de razonamiento, puede generar trazas de pensamiento plausibles pero incorrectas.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada y los idiomas exactos no se listan.
- Restricciones de licencia: la licencia no está definida (`licence: license` sin valor), por lo que no se puede asumir uso comercial.
- El tamaño del repositorio es de 0,0 GB, lo que sugiere que los pesos pueden no estar disponibles o no haberse subido correctamente.
- No hay benchmarks, métricas de evaluación ni información sobre hiperparámetros de entrenamiento.
- No se confirma compatibilidad con formatos GGUF ni con herramientas de despliegue como vLLM u Ollama.
- Etiquetas think: la model card no las describe explícitamente; su comportamiento debe validarse antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vyasankit/LFM2-2.6B-SFT
- Modelo base: https://huggingface.co/LiquidAI/LFM2-2.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceH4/Multilingual-Thinking
- Repositorio TRL: https://github.com/huggingface/trl
