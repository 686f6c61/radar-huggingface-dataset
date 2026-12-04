# webmp3/Sakura-Qwen4-35B-A3B-imatrix-GGUF

## Resumen

Sakura-Qwen4-35B-A3B-imatrix-GGUF es una cuantización en formato GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario webmp3 bajo el paraguas del proyecto Sakura. Se trata, por tanto, de un artefacto derivado: no introduce un modelo nuevo, sino que redistribuye los pesos del modelo base de Qwen en cuantizaciones optimizadas mediante imatrix (importance matrix), una técnica que calibra la cuantización a partir de estadísticas de activación para reducir la pérdida de calidad en bits bajos.

El modelo base es un transformer de tipo Mixture of Experts con 35B de parámetros nominales y 3B activos por token (según la nomenclatura A3B), lo que lo sitúa en la categoría de modelos eficientes en cómputo de inferencia pese a su tamaño total. El repositorio declara 56.376.690.560 parámetros reales en safetensors, un dato que conviene contrastar con la denominación comercial del modelo base.

La relevancia de esta ficha es acotada: el repositorio tiene 0 descargas y 0 likes, la model card está incompleta (el autor indica que la subida está en progreso) y no se han publicado especificaciones, benchmarks ni detalles de entrenamiento. Todo lo que sigue se limita a lo que puede inferirse de los metadatos disponibles, marcando explícitamente como "no disponible" cualquier dato ausente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, según nomenclatura A3B del modelo base; detalles no disponibles |
| Parametros totales | 56.376.690.560 (dato real en safetensors); denominación comercial 35B |
| Parametros activos | 3B por token (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con calibración imatrix; niveles concretos (Q4_K_M, Q5_K_S, etc.) no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 66,1 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es, por su denominación, un Mixture of Experts con 35B de parámetros y 3B activos por token. La arquitectura concreta (número de expertos, dimensión de atención, uso de atención lineal o híbrida, etc.) no está documentada en la información disponible. El recuento real de parámetros en safetensors (56,4B) sugiere que la cifra comercial de 35B podría referirse a parámetros activos o a una convención de nombrado distinta, pero no hay datos para confirmarlo.

Sobre el proceso de cuantización: el tag imatrix indica que se ha empleado una importance matrix para calibrar la pérdida de precisión al comprimir los pesos, técnica habitual en el ecosistema llama.cpp para mejorar la calidad de cuantizaciones de 4 y 5 bits. No se especifican el dataset de calibración, el número de muestras ni los niveles de cuantización publicados. Tampoco hay información sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) más allá de lo que pueda contener la model card original de Qwen, que no se ha proporcionado.

## Capacidades

- Generación de texto conversacional: el tag "conversational" sugiere un ajuste orientado a diálogo, aunque no se detalla el formato de prompt.
- Razonamiento y matemáticas: capacidad esperable en un modelo de la familia Qwen, pero no confirmada por datos del repositorio.
- Generación de código: no confirmada explícitamente; el modelo base Qwen suele incluir capacidad de código, pero no hay evidencia en esta ficha.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas está vacío).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU consumer: el formato GGUF y la licencia Apache 2.0 permiten ejecutar el modelo con llama.cpp u Ollama en hardware de gama alta, siempre que la VRAM o la RAM disponible cubran el tamaño del archivo cuantizado elegido.
- Prototipado de asistentes conversacionales: el tag "conversational" y la naturaleza MoE con 3B activos lo hacen adecuado para experimentar con chat multi-turno en entornos con recursos limitados de cómputo por token.
- Evaluación comparativa de cuantizaciones: al ser una cuantización imatrix, sirve para medir la degradación de calidad frente al modelo base en tareas de razonamiento y generación, si se dispone de la versión original.
- Integración en pipelines de inferencia con endpoints compatibles: el tag "endpoints_compatible" sugiere compatibilidad con servidores de inferencia estándar (por ejemplo, servidores compatibles con la API de OpenAI), útil para montar un servicio interno de pruebas.
- Investigación sobre eficiencia de MoE: con 3B activos por token, permite estudiar el equilibrio entre calidad y coste de inferencia en arquitecturas dispersas.
- Fine-tuning o destilación sobre pesos cuantizados: no recomendado directamente sobre GGUF, pero el modelo base (Qwen/Qwen4-35B-A3B) puede servir como punto de partida si se accede a los pesos originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 66,1 GB, lo que corresponde a un conjunto de archivos con varios niveles de cuantización. Una cuantización de 4 bits rondaría los 30-35 GB; una de 5 bits, los 38-42 GB; una de 8 bits, los 60 GB o más. Estas cifras son estimaciones basadas en el recuento de parámetros y no en datos publicados.
- GPU recomendadas: para cuantizaciones de 4-5 bits, una RTX 4090 (24 GB) no sería suficiente para cargar el modelo completo en VRAM; haría falta una A100 40/80 GB, H100 o varias GPU consumer en paralelo. Para cuantizaciones de 8 bits, se necesitarían 80 GB de VRAM o más.
- GPU consumer: posible solo con cuantizaciones muy agresivas (2-3 bits) o con offloading parcial a RAM del sistema, con la penalización de latencia correspondiente.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa para este tipo de modelos, por lo que requerirían los pesos originales en safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Sakura-Qwen4-35B-A3B-imatrix-GGUF | 56,4B (real) | 3B | no disponible | Apache 2.0 | GGUF |
| Qwen/Qwen4-35B-A3B (base) | 35B (nominal) | 3B | no disponible | Apache 2.0 | safetensors |
| Otras cuantizaciones GGUF del mismo base | 35B (nominal) | 3B | no disponible | Apache 2.0 | GGUF |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que impide validar la calidad de la cuantización por parte de la comunidad.
- Model card incompleta: el autor indica que la subida está en progreso y que la tarjeta completa llegará después; no hay información sobre niveles de cuantización, dataset de calibración ni formato de prompt.
- Discrepancia de parámetros: el recuento real (56,4B) no coincide con la denominación comercial (35B), lo que puede deberse a la convención de nombrado del modelo base o a un error de etiquetado; conviene verificar antes de usarlo en producción.
- Riesgo de alucinación: inherente a los modelos generativos; sin benchmarks publicados no puede acotarse su magnitud.
- Sesgos: no documentados.
- Limitaciones de contexto e idioma: no disponibles; el campo de idiomas está vacío en los metadatos.
- Licencia: Apache 2.0 permite uso comercial, pero al ser una cuantización derivada conviene revisar también las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- Producción: sin datos de latencia, throughput ni evaluación de calidad, no es recomendable desplegarlo en entornos productivos sin una validación previa contra el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-Qwen4-35B-A3B-imatrix-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
