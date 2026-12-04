# OlympusML/qwen35-08b-rag-bridge-br1-default-final

## Resumen

qwen35-08b-rag-bridge-br1-default-final es un ajuste fino por LoRA del modelo Qwen/Qwen3.5-0.8B, desarrollado por OlympusML como parte del proyecto educativo LLM講座2 2026. No es un modelo de propósito general, sino un componente especializado ("bridge") dentro de un sistema de generación aumentada por recuperación (RAG) sobre Wikipedia en japonés: recibe una pregunta y los tres documentos mejor recuperados en una primera búsqueda, y devuelve el título del artículo que debe consultarse en una segunda búsqueda para preguntas de dos saltos. Para el resto de preguntas emite la cadena "なし" (ninguno).

El modelo resuelve un problema muy concreto de los pipelines RAG multi-salto: decidir qué entidad intermedia hay que recuperar antes de poder responder. Con 873.438.784 parámetros (0,87 mil millones) y una arquitectura idéntica a la del modelo base, está pensado para ejecutarse de forma efímera: en la entrega final se carga, se usa para generar el nombre del artículo y se libera antes de arrancar el modelo de respuesta, lo que reduce el pico de memoria del sistema completo.

Su relevancia es acotada pero ilustrativa: demuestra cómo un modelo pequeño ajustado con datos generados por reglas (sin intervención de IA conversacional) puede aportar señal útil en una etapa intermedia de un sistema RAG. El resultado reportado en la model card es una puntuación de 0.71262 en el leaderboard de la competición, combinado con el modelo de respuesta qwen35-08b-rag-sft-v8b-default-final. La licencia es Apache 2.0 y el idioma declarado es exclusivamente japonés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), sin cambios estructurales respecto al base |
| Parámetros totales | 873.438.784 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B (revision `2fc06364715b967f1860aea9cf38778875588b17`) y aplica un ajuste fino supervisado con LoRA de rango 16 y alpha 32 sobre las capas de atención y las capas totalmente conectadas del MLP, durante 2 épocas con tasa de aprendizaje 1e-4. Posteriormente los deltas se suman a los pesos originales y se publica un checkpoint fusionado, por lo que la arquitectura resultante es idéntica a la del modelo base. Todo el procesamiento de datos y el entrenamiento se realizaron en Google Colab.

Los datos de entrenamiento se construyeron de forma puramente mecánica, sin uso de IA conversacional. Se combinaron tres fuentes: JEMHopQA (solo el split de train, filtrado por coincidencia de cadenas y con preguntas adicionales generadas por recombinación reglada de las tripletas de derivación), pares de JSQuAD/JGLUE encadenados mediante reglas fijas para formar preguntas de dos saltos, y cl-nagoya/auto-wiki-qa con el mismo procesamiento que JSQuAD. La etiqueta de salida es el título del artículo intermedio (sin paréntesis finales) para preguntas de dos saltos y "なし" en el resto de casos, derivado automáticamente de las derivaciones del dataset. Los prompts de entrenamiento incorporan los chunks recuperados de Wikipedia japonesa (CC BY-SA 4.0) como contexto de entrada.

## Capacidades

- Clasificación y selección de entidad intermedia: dado un par pregunta + top-3 de documentos, emite un único título de artículo para una segunda búsqueda.
- Detección de preguntas que no requieren segundo salto: devuelve "なし" cuando la pregunta no es de dos saltos (por ejemplo, comparaciones).
- Razonamiento de dos saltos sobre contexto recuperado: lee los tres documentos de la primera búsqueda para identificar la entidad puente.
- Salida restringida a títulos de artículo: formato de respuesta muy acotado, lo que facilita el parseo y la integración en pipelines.
- Multilingüismo: únicamente japonés; no se declara ni se ha validado soporte para otros idiomas.
- Tool calling / function calling: no disponible; la model card no lo menciona.
- Capacidades de agente o multi-step reasoning autónomo: no disponibles como tales; el modelo cubre un único paso dentro de un pipeline orquestado externamente.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Segunda búsqueda en RAG multi-salto: el modelo recibe la pregunta original y los tres documentos recuperados en la primera pasada y devuelve el título del artículo que hay que recuperar a continuación; es su función principal y la única validada en la model card.
- Filtrado de consultas que no requieren segundo salto: al devolver "なし" en preguntas comparativas o de un solo salto, evita recuperaciones innecesarias y reduce coste y latencia del pipeline.
- Orquestación con memoria ajustada: al ser un modelo de 0,87B parámetros, puede cargarse, ejecutarse y liberarse antes de arrancar el modelo de respuesta, tal como se hizo en la entrega final; útil en entornos con VRAM limitada.
- Prototipado educativo de pipelines RAG: sirve como ejemplo reproducible de cómo generar datos de entrenamiento por reglas a partir de JEMHopQA, JSQuAD y auto-wiki-qa sin recurrir a anotación humana ni a modelos generativos.
- Enrutamiento de consultas en asistentes sobre Wikipedia japonesa: integrado como etapa previa a un modelo mayor, decide qué entidad puente explorar antes de redactar la respuesta.
- Evaluación de estrategias de recuperación: al aislar la decisión de "qué recuperar después", permite medir por separado el error de la etapa de bridging frente al del modelo de respuesta.
- Experimentación académica sobre question answering multi-salto en japonés: base para comparar el impacto de distintos esquemas de datos sintéticos por reglas en tareas de hop bridging.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta la puntuación del sistema completo en el leaderboard de la competición (0.71262), que combina este modelo con qwen35-08b-rag-sft-v8b-default-final y no aísla la contribución del bridge.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 1,7-1,8 GB solo para pesos; en fp32, unos 3,5 GB. No se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 con margen para el contexto; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobradamente suficientes.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer modernas, incluida una RTX 3050 de 8 GB o incluso GPUs integradas con memoria unificada suficiente.
- Opciones de despliegue: transformers (carga directa de safetensors), vLLM o TGI para servir en paralelo; llama.cpp u Ollama requerirían conversión a GGUF, no publicada en el repo. El patrón de uso documentado es carga efímera con liberación de memoria antes de cargar el modelo de respuesta.
- Latencia y throughput estimados: no disponibles. Por el tamaño (0,87B) y la salida de un único título, la generación debería ser de pocos tokens y de baja latencia en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen35-08b-rag-bridge-br1-default-final | 873 M | No disponible | Bridge de segunda búsqueda en RAG japonés | Apache 2.0 | Hugging Face (11 descargas) |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | No disponible | Modelo de propósito general | Apache 2.0 | Hugging Face |
| qwen35-08b-rag-sft-v8b-default-final (mismo autor) | ~0,8 B | No disponible | Modelo de respuesta del mismo pipeline | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada; la comparación se limita a parámetros, licencia y función dentro del pipeline.

## Limitaciones y advertencias

- Modelo altamente especializado: no es apto para generación de texto general, código, matemáticas ni conversación; su salida esperada es un título de artículo o "なし".
- Idioma único: solo japonés; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Sesgos: pueden heredarse los del modelo base Qwen3.5-0.8B y los de los datasets de origen (Wikipedia japonesa, JEMHopQA, JSQuAD, auto-wiki-qa), sin que la model card documente análisis de sesgo.
- Riesgo de alucinación: puede emitir títulos de artículo inexistentes o incorrectos, especialmente si la entidad puente no está en los tres documentos de entrada; el pipeline debe tolerar fallos de recuperación.
- Dependencia del formato de entrada: fue entrenado con el esquema exacto de pregunta + top-3 de la primera búsqueda; cambios en el recuperador o en el formato degradan el rendimiento.
- Licencia Apache 2.0 permite uso comercial, pero los datasets de entrenamiento son CC BY-SA 4.0, lo que conviene revisar si se redistribuyen datos derivados.
- Sin benchmarks públicos ni validación independiente: las 11 descargas y 0 likes indican adopción mínima; no hay evidencia de robustez fuera del conjunto de la competición.
- Fecha de creación futura en los metadatos (2026-11-29): conviene verificar la procedencia y estabilidad del repositorio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OlympusML/qwen35-08b-rag-bridge-br1-default-final
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
- Modelo de respuesta del mismo pipeline: https://huggingface.co/OlympusML/qwen35-08b-rag-sft-v8b-default-final
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- cl-nagoya/auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
