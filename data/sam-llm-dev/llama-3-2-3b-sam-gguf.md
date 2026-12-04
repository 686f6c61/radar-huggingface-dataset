# sam-llm-dev/Llama-3.2-3B-SAM-GGUF

## Resumen

Llama-3.2-3B-SAM (Small Assistant Model) es un ajuste fino mediante QLoRA del modelo meta-llama/Llama-3.2-3B-Instruct, desarrollado por el usuario sam-llm-dev. Su objetivo declarado es ofrecer explicaciones educativas densas en hechos, rápidas y con un consumo de VRAM reducido, de modo que pueda ejecutarse en hardware de consumo modesto y dispositivos de borde. Se distribuye principalmente en formato GGUF, lo que facilita su despliegue con llama.cpp y Ollama.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B, con 3.212.749.888 parámetros totales y una ventana de contexto de 128.000 tokens según la familia base (no confirmada explícitamente en la model card del autor). El ajuste se realizó sobre el dataset sam-llm-dev/SAM-Family-Dataset, con una revisión v1.1 que emplea un conjunto de entrenamiento deduplicado.

Es relevante ahora porque ocupa el nicho de asistentes educativos ligeros y desplegables en local, con cuantizaciones Q4_K_M que caben en torno a 2,5-3 GB de VRAM. No obstante, los benchmarks publicados por el propio autor son muy limitados (una prueba de 20 preguntas) y el propio autor advierte que el modelo no debe usarse para matemáticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.212.749.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card del autor (la familia Llama 3.2 3B soporta 128.000 tokens) |
| Tipos de cuantizacion | FP16, Q8_0, Q4_K_M (GGUF) |
| Idiomas soportados | en (inglés) |
| Licencia | Llama 3.2 Community License Agreement |
| Formato de pesos | GGUF (repo principal); base en safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only de Meta con normalización RMSNorm, activación SwiGLU y atención con RoPE, al que se aplicó un ajuste fino QLoRA (cuantización de 4 bits de los pesos base durante el entrenamiento y adaptadores de bajo rango). El dataset de ajuste es sam-llm-dev/SAM-Family-Dataset, orientado a explicaciones educativas; la versión v1.1 emplea una copia deduplicada para aumentar la variedad del ajuste.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron etapas de RLHF o DPO posteriores al ajuste supervisado. Tampoco se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) más allá de la propia cuantización GGUF para inferencia.

## Capacidades

- Generación de texto conversacional con enfoque educativo y explicaciones concisas.
- Razonamiento básico y descomposición de conceptos para estudiantes y docentes.
- Capacidad de código y matemáticas limitada: el propio autor advierte que no debe confiarse en el modelo para cálculos.
- Soporte de tool calling / function calling: no disponible de forma explícita en la model card (heredado potencialmente de la base Instruct, sin verificar).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.
- Ejecución en hardware de baja VRAM y dispositivos de borde gracias a las cuantizaciones GGUF.

## Casos de uso

- Asistente educativo en local: el modelo puede generar explicaciones paso a paso de conceptos científicos o técnicos para estudiantes, ejecutándose en un portátil con GPU de 4-6 GB gracias a la cuantización Q4_K_M.
- Tutor de repaso en dispositivos de borde: desplegado con llama.cpp u Ollama en una Raspberry Pi o mini-PC, ofrece respuestas conversacionales sin conexión a internet, útil en entornos con conectividad limitada.
- Generación de material didáctico breve: resúmenes, definiciones y preguntas de comprensión para apuntes o guiones de clase, aprovechando su ajuste hacia explicaciones densas en hechos.
- Prototipado rápido de chatbots educativos: su formato GGUF y compatibilidad con endpoints lo hacen adecuado para validar flujos conversacionales antes de migrar a modelos mayores.
- Filtrado y reescritura de contenido académico: simplificación de párrafos técnicos a un registro divulgativo en inglés para blogs o newsletters educativas.
- Base para pipelines de RAG educativos: combinado con un recuperador documental, puede responder preguntas sobre temarios concretos; el propio autor prevé integrar RAG y una herramienta de cálculo en la versión 2.0.
- Experimentación académica con QLoRA: sirve como ejemplo reproducible de ajuste fino de un modelo de 3B en recursos limitados para cursos de IA.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor proceden de una prueba propia de 20 preguntas (presumiblemente de matemáticas o razonamiento), no de benchmarks estándar:

| Variante | Sin Python (estándar) | Con Python (intérprete de código) |
|---|---|---|
| Llama-3.2-3B-SAM-v1.0-Q4_K_M.gguf | 50,0 % (10/20) | 45,0 % (9/20) |
| Llama-3.2-3B-SAM-v1.0-F16.gguf | 55,0 % (11/20) | 40,0 % (8/20) |
| Llama-3.2-3B-SAM-v1.0-Q8_0.gguf | 25,0 % (5/20) | 35,0 % (7/20) |

El autor reconoce que estos resultados no son óptimos y desaconseja el uso del modelo para matemáticas. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada según el autor: FP16 ~7,0-7,5 GB; Q8_0 ~4,0-4,5 GB; Q4_K_M ~2,5-3,0 GB (incluye overhead de la ventana de contexto).
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU consumer con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, RTX 4090) puede ejecutar las cuantizaciones Q4_K_M y Q8_0; FP16 requiere 8 GB o más.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más usando Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; la librería declarada es transformers y los tags indican compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-3.2-3B-SAM | 3.212 M | no disponible (base: 128k) | Llama 3.2 Community | Hugging Face (GGUF) | Ajuste educativo QLoRA, solo inglés |
| meta-llama/Llama-3.2-3B-Instruct | 3.212 M | 128.000 | Llama 3.2 Community | Hugging Face | Modelo base, multilingüe, benchmarks públicos |
| Qwen2.5-3B-Instruct | ~3.090 M | 32.768 | Apache 2.0 | Hugging Face | Multilingüe, uso comercial permisivo |
| Phi-3.5-mini-instruct | ~3.800 M | 128.000 | MIT | Hugging Face | Fuerte en razonamiento y código |

Los datos de rendimiento comparativo de Llama-3.2-3B-SAM frente a estas alternativas no están disponibles; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Rendimiento débil en matemáticas y cálculo, según admite el propio autor; no debe usarse para tareas aritméticas sin herramientas externas.
- Benchmarks propios muy limitados (20 preguntas) y sin validación en suites estándar; fiabilidad no contrastada.
- Solo inglés declarado; no se garantiza calidad en castellano ni otros idiomas.
- Riesgo de alucinación inherente a un modelo de 3B ajustado con un dataset pequeño y no documentado en detalle.
- Sesgos desconocidos: no se documenta composición del dataset ni evaluación de sesgos.
- Licencia Llama 3.2 Community: permite uso comercial con restricciones (política de uso aceptable de Meta, obligación de atribución y de nombrar el modelo como "Built with Llama"); revisar el texto completo antes de producción.
- Contexto efectivo no verificado en la model card del autor; aunque la base soporte 128k, el ajuste fino puede degradar el uso de contextos largos.
- Repositorio de 23,7 GB con múltiples cuantizaciones; conviene descargar solo el archivo GGUF necesario.
- Fecha de creación del repositorio inusualmente futura (2026) según los metadatos; verificar integridad y procedencia antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/sam-llm-dev/Llama-3.2-3B-SAM-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Dataset de ajuste: https://huggingface.co/datasets/sam-llm-dev/SAM-Family-Dataset
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Política de uso aceptable de Meta: https://www.llama.com/llama3_2/use-policy/
- Contacto del autor: samllmdev@gmail.com
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
