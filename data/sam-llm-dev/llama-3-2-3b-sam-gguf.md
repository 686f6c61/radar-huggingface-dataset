# sam-llm-dev/Llama-3.2-3B-SAM-GGUF

## Resumen

Llama-3.2-3B-SAM (Small Assistant Model) es un ajuste fino mediante QLoRA del modelo `meta-llama/Llama-3.2-3B-Instruct`, desarrollado por el usuario sam-llm-dev. Su objetivo es ofrecer explicaciones educativas densas en hechos, con un enfoque en eficiencia de memoria y velocidad, de modo que pueda ejecutarse en hardware de consumo modesto y dispositivos de borde sin sobrecarga significativa. El modelo se distribuye principalmente en formato GGUF, lo que facilita su despliegue con llama.cpp y herramientas derivadas como Ollama.

El modelo parte de la arquitectura transformer de Llama 3.2 3B, con 3.212.749.888 parámetros totales, y ha sido ajustado sobre el dataset `sam-llm-dev/SAM-Family-Dataset`, que según el changelog del autor alcanzó las 4.500 líneas tras la versión v1.2. La model card declara un enfoque docente: descomponer conceptos de forma clara y concisa para estudiantes y educadores.

Es relevante ahora porque representa un ejemplo típico de ajuste fino ligero sobre un modelo base bien conocido, orientado a entornos con restricciones de VRAM. No obstante, los resultados de evaluación publicados por el propio autor son limitados y poco favorables en tareas matemáticas, por lo que debe considerarse un modelo experimental orientado a educación y conversación, no a razonamiento cuantitativo fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Llama 3.2 3B: 128k segun el modelo original, no confirmado en esta ficha) |
| Tipos de cuantizacion | FP16, Q8_0, Q4_K_M (según la model card) |
| Idiomas soportados | en (inglés) |
| Licencia | llama3.2 (Llama 3.2 Community License Agreement) |
| Formato de pesos | GGUF (repo), transformers como librería declarada |

## Arquitectura y entrenamiento

El modelo es un ajuste fino QLoRA del checkpoint instructivo de Llama 3.2 3B, que emplea una arquitectura transformer decoder-only con atención causal estándar. No se introducen cambios arquitectónicos propios: la innovación se limita al proceso de adaptación mediante QLoRA, que congela los pesos base en baja precisión y entrena adaptadores de bajo rango. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO adicionales.

Según el changelog del autor, la versión v1.1 utilizó un conjunto de entrenamiento deduplicado para aumentar la variedad, y la v1.2 amplió el dataset a 4.500 líneas. El dataset asociado es `sam-llm-dev/SAM-Family-Dataset`. La model card menciona una hoja de ruta hacia la v2.0 con un pipeline RAG y una herramienta de ejecución de código/Python para verificar hechos, lo que sugiere que el autor reconoce limitaciones actuales en precisión factual y matemática.

## Capacidades

- Generación de texto conversacional en inglés, orientada a explicaciones educativas claras y concisas.
- Descomposición de conceptos para estudiantes y educadores (enfoque declarado de "teaching focus").
- Conversación multi-turno básica, heredada del modelo instructivo base.
- No se documenta soporte explícito de tool calling o function calling en la información disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso verificado.
- Capacidades multilingües limitadas al inglés según la model card.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido.
- El autor advierte explícitamente que el modelo no debe usarse para matemáticas.

## Casos de uso

- Asistencia educativa en el aula o autoaprendizaje: el modelo puede generar explicaciones breves y estructuradas de conceptos, aprovechando su ajuste específico para descomponer ideas de forma didáctica. Adecuado por su enfoque declarado en enseñanza y su bajo consumo de VRAM.
- Despliegue en dispositivos de borde o portátiles modestos: con cuantización Q4_K_M ocupa aproximadamente 2,5–3,0 GB, por lo que puede ejecutarse en equipos sin GPU dedicada o con GPU de gama baja, sirviendo como tutor local sin conexión.
- Prototipado rápido de chatbots conversacionales en inglés: al ser un modelo pequeño y con formato GGUF, permite iterar con llama.cpp u Ollama en entornos de desarrollo con recursos limitados.
- Generación de material de estudio borrador: puede producir resúmenes y explicaciones iniciales que un docente revise y corrija, reduciendo el tiempo de redacción de guiones o apuntes.
- Experimentación académica con QLoRA: sirve como caso de estudio de ajuste fino eficiente sobre Llama 3.2 3B, útil para investigadores que quieran reproducir o comparar pipelines de bajo rango.
- Base para pipelines RAG educativos: la hoja de ruta del autor hacia la v2.0 con RAG sugiere que el modelo puede integrarse como generador en sistemas de recuperación aumentada para responder preguntas sobre documentación didáctica, aunque la verificación factual deberá recaer en el pipeline externo.
- Demo de inferencia local en entornos con restricciones de memoria: útil para talleres o tutoriales que muestren cómo ejecutar un LLM de 3B en hardware de consumo.

## Benchmarks y rendimiento

Los únicos datos publicados provienen de la model card del autor y consisten en una evaluación propia de 20 preguntas, sin especificar el conjunto exacto ni la métrica más allá del porcentaje de acierto.

| Variante | Sin Python (estándar) | Con Python (intérprete de código) |
|---|---|---|
| Llama-3.2-3B-SAM-v1.0-Q4_K_M.gguf | 50,0 % (10/20) | 45,0 % (9/20) |
| Llama-3.2-3B-SAM-v1.0-F16.gguf | 55,0 % (11/20) | 40,0 % (8/20) |
| Llama-3.2-3B-SAM-v1.0-Q8_0.gguf | 25,0 % (5/20) | 35,0 % (7/20) |

El autor reconoce que estos resultados "no son óptimos" y advierte que el modelo no debe usarse para matemáticas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada según la model card:
  - FP16: aproximadamente 7,0–7,5 GB.
  - Q8_0: aproximadamente 4,0–4,5 GB.
  - Q4_K_M: aproximadamente 2,5–3,0 GB.
- Las estimaciones incluyen sobrecarga de la ventana de contexto; sin offloading a GPU se utiliza RAM del sistema.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una RTX 3060 de 12 GB o superior puede ejecutar FP16 con holgura; una RTX 4060 de 8 GB o una GPU integrada con suficiente RAM compartida pueden ejecutar Q4_K_M.
- Cabe en GPU de consumo: sí, especialmente en cuantizaciones Q4_K_M y Q8_0.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) para GGUF; transformers para los pesos completos si se cargan desde el repo base o adaptadores. No se documenta soporte específico de vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Llama-3.2-3B-SAM | 3.212.749.888 | no disponible | llama3.2 | GGUF | Ajuste QLoRA educativo, evaluación propia limitada |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.888 | 128k (modelo original) | llama3.2 | safetensors, GGUF (comunidad) | Modelo base oficial, evaluación estándar publicada por Meta |
| Qwen2.5-3B-Instruct | ~3,09 mil millones | 32k (128k con YaRN) | Apache 2.0 | safetensors, GGUF | Alternativa de tamaño similar con licencia permisiva |
| Phi-3.5-mini-instruct | ~3,8 mil millones | 128k | MIT | safetensors, GGUF | Enfoque en razonamiento y código, licencia permisiva |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- El propio autor advierte que los resultados de evaluación son pobres y que el modelo no debe usarse para matemáticas.
- Riesgo elevado de alucinación en datos factuales: no se documenta verificación factual ni pipeline RAG en la versión actual (previsto para v2.0).
- Idiomas: solo se declara inglés; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- Longitud de contexto: no confirmada en la información del ajuste; debe verificarse experimentalmente antes de usarlo en conversaciones largas.
- Licencia Llama 3.2 Community License: impone restricciones de uso comercial (umbral de 700 millones de usuarios mensuales), obligaciones de atribución ("Built with Llama") y sujeción a la Política de Uso Aceptable de Meta.
- Modelo experimental con pocas descargas (1.808) y likes (2): no hay evidencia de validación independiente.
- El dataset de ajuste es pequeño (4.500 líneas en v1.2), lo que limita la generalización y aumenta el riesgo de sobreajuste al estilo del corpus.
- No se documenta soporte de tool calling, agentes ni funciones avanzadas; no debe asumirse su disponibilidad en producción.
- El repositorio ocupa 25,8 GB, lo que sugiere la presencia de múltiples cuantizaciones; conviene verificar los archivos antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sam-llm-dev/Llama-3.2-3B-SAM-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de ajuste: https://huggingface.co/datasets/sam-llm-dev/SAM-Family-Dataset
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Política de uso aceptable de Meta: https://www.llama.com/usage-policy/
- Contacto del autor: samllmdev@gmail.com
