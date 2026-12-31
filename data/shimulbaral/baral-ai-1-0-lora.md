# shimulbaral/baral-ai-1.0-lora

## Resumen

Baral AI 1.0 (baral-ai-1.0-lora) es un adaptador LoRA desarrollado por Shimul Baral que convierte el modelo base Qwen2.5-3B-Instruct (en su variante cuantizada en 4 bits de Unsloth) en un asistente orientado prioritariamente al bengalí. El modelo se presenta como "Bengali-first" y busca cubrir dialectos regionales, banglish (bengalí escrito con caracteres latinos), gramática y poesía bengalí, además de inglés.

El adaptador se ha entrenado con Unsloth y la librería TRL sobre la base de 3.000 millones de parámetros de la familia Qwen2, por lo que hereda la arquitectura transformer decoder-only y la ventana de contexto de Qwen2.5-3B. El repositorio ocupa 0,9 GB y publica los pesos en formato safetensors con licencia Apache 2.0.

Su relevancia actual es limitada pero concreta: es un ejemplo de ajuste fino de bajo coste (LoRA sobre 4 bits) para una lengua con poca cobertura en los grandes modelos comerciales, y sirve como referencia para quien quiera replicar el proceso con Unsloth y TRL en una única GPU de consumo. El modelo no tiene descargas registradas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), adaptador LoRA sobre base cuantizada en 4 bits |
| Parametros totales | 3.000 millones en el modelo base (Qwen2.5-3B-Instruct); tamaño del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-3B) |
| Tipos de cuantizacion | Base entrenada en 4 bits (bnb-4bit); cuantizaciones del adaptador no disponibles |
| Idiomas soportados | Bengalí (bn) e inglés (en) segun la model card; el campo de metadatos solo declara inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre `unsloth/Qwen2.5-3B-Instruct-bnb-4bit`, es decir, sobre la variante de Qwen2.5-3B-Instruct cuantizada a 4 bits con bitsandbytes. La arquitectura subyacente es un transformer decoder-only de 3.000 millones de parámetros de la familia Qwen2, con la cabeza de instrucciones original. El adaptador LoRA se ha entrenado con Unsloth y TRL, lo que segun la model card permite "un entrenamiento 2x más rápido" que el flujo estándar de Hugging Face.

No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset, la metodología de ajuste (SFT, DPO, RLHF) ni hiperparámetros del LoRA (rango, alpha, capas objetivo). Tampoco se documenta si hubo etapas de alineación posteriores ni decodificación especulativa u otras optimizaciones de inferencia. La especialización declarada es cualitativa: dialectos bengalíes, banglish, gramática y poesía.

## Capacidades

- Generación de texto en bengalí e inglés, con foco declarado en bengalí.
- Comprensión de dialectos regionales del bengalí segun la model card.
- Manejo de banglish (bengalí romanizado), habitual en conversaciones informales en línea.
- Asistencia con gramática, estructura de oraciones y aprendizaje del idioma bengalí.
- Lectura, escritura y discusión de poesía bengalí.
- Hereda las capacidades de instrucción de Qwen2.5-3B-Instruct, aunque no se documenta el grado de conservación tras el ajuste.
- No se documenta soporte específico de tool calling, agentes, visión o audio en la información proporcionada.

## Casos de uso

- Chatbot de atención al cliente en bengalí: el adaptador está afinado para responder de forma natural en bengalí y banglish, lo que lo hace adecuado para mercados de Bangladés y Bengala Occidental en los que el cliente escribe de forma mixta entre escritura bengalí y transliteración latina.
- Asistencia educativa en gramática bengalí: puede usarse como tutor que corrige estructura de oraciones y explica usos gramaticales, aprovechando el ajuste específico en gramática que declara la model card.
- Generación y análisis de poesía bengalí: útil en aplicaciones culturales o educativas que necesiten componer o comentar versos en bengalí, una tarea poco cubierta por modelos generalistas.
- Normalización de banglish a bengalí estándar: en pipelines de moderación de contenido o análisis de redes sociales, el modelo puede convertir texto romanizado bengalí a escritura bengalí para su posterior procesado.
- Prototipado de asistentes locales en GPU de consumo: al ser un LoRA sobre una base de 3B en 4 bits, puede desplegarse en una sola GPU de gama media para validar productos conversacionales en bengalí antes de escalar a un modelo mayor.
- Investigación sobre ajuste fino eficiente: el repositorio sirve como ejemplo reproducible de entrenamiento LoRA con Unsloth y TRL sobre una lengua de bajos recursos, útil para investigadores que quieran replicar el flujo con otros idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 3B en 4 bits ocupa aproximadamente 2 GB de pesos; con el adaptador LoRA y la caché KV, la inferencia requiere del orden de 4-6 GB de VRAM en configuraciones típicas (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM, como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090; para despliegue en servidor, A10G, L4, A100 o H100.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070 y superiores.
- Opciones de despliegue: transformers con el adaptador LoRA fusionado o cargado aparte; llama.cpp y Ollama requieren fusionar el adaptador y exportar a GGUF (no documentado por el autor); vLLM y TGI soportan LoRA, aunque la cuantización bnb-4bit de la base puede limitar la compatibilidad con vLLM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| baral-ai-1.0-lora | 3B (base) + LoRA | No disponible | Apache 2.0 | Hugging Face, 0 descargas | Especializado en bengalí y banglish |
| Qwen2.5-3B-Instruct | 3B | 32.768 tokens (segun documentacion publica del modelo base) | Apache 2.0 | Ampliamente disponible | Modelo base; cobertura multilingüe generalista, sin especialización bengalí |
| Adaptadores LoRA de terceros sobre Qwen2.5-3B | 3B (base) + LoRA | Depende del adaptador | Variable | Variable | No se han identificado alternativas comparables específicas en la información disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Baral AI con estas alternativas.

## Limitaciones y advertencias

- El campo de idiomas de los metadatos de Hugging Face solo declara inglés, mientras que la model card declara bengalí e inglés; conviene verificar el comportamiento real en bengalí antes de usarlo en producción.
- No se documentan datos de entrenamiento ni evaluaciones, por lo que el riesgo de alucinación y de sesgos es desconocido.
- Al ser un adaptador LoRA sobre una base cuantizada en 4 bits, la pérdida de precisión de la cuantización se traslada a la inferencia.
- La especialización en dialectos y banglish es una afirmación cualitativa del autor sin métricas que la respalden.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen2.5-3B-Instruct, también Apache 2.0.
- El modelo no tiene descargas registradas y fue creado en diciembre de 2026, por lo que su validación comunitaria es nula.
- No se documenta el método de fusión del adaptador ni la compatibilidad con motores de inferencia como vLLM o llama.cpp, lo que puede añadir trabajo de integración.

## Enlaces

- Hugging Face: https://huggingface.co/shimulbaral/baral-ai-1.0-lora
- Sitio web del asistente: https://baral-ai-pink.vercel.app/
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit
