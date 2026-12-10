# NorahAlobaied/Mawrooth-ALLaM-7B-LoRA

## Resumen

Mawrooth (مَوروث) es un adaptador LoRA para el modelo base humain-ai/ALLaM-7B-Instruct-preview, desarrollado por NorahAlobaied, especializado en la explicación de poesía nabatí saudí. El adaptador transforma un modelo de propósito general en árabe en un sistema de explicación estructurada de versos nabatíes, con una salida organizada en cinco secciones fijas: vocabulario, análisis del verso, contexto cultural, explicación completa y descripción visual en inglés.

El proyecto resuelve un problema de nicho: la poesía nabatí (الشعر النبطي) es una tradición oral beduina del Golfo que emplea dialecto y léxico propios, escasamente representados en los corpus de los modelos de lenguaje convencionales. El adaptador incorpora un diccionario de referencia externo (mawrooth_dictionary.json) que se inyecta en el prompt para anclar la explicación de términos difíciles y reducir la fabricación de información.

Técnicamente se trata de un adaptador PEFT de tipo LoRA sobre un transformer de 7.000 millones de parámetros, con licencia Apache 2.0 y un tamaño de repositorio de 0,1 GB (solo los pesos del adaptador). El modelo está pensado para despliegue en GPU de consumo mediante cuantización 4-bit NF4, y se distribuye junto con utilidades Python y una interfaz Gradio para la generación automática de imágenes a partir de la descripción visual.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (ALLaM-7B-Instruct-preview) |
| Parámetros totales | 7B en el modelo base; adaptador LoRA de tamaño no disponible (repo de 0,1 GB) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el código de ejemplo trunca a 2048 tokens) |
| Tipos de cuantización | 4-bit NF4 con doble cuantización (bitsandbytes), según el código de ejemplo |
| Idiomas soportados | Árabe (ar); salida de descripción visual en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | humain-ai/ALLaM-7B-Instruct-preview |
| Librería | peft |
| Dataset de entrenamiento | NorahAlobaied/Mawrooth-Nabati-Dataset |
| Descargas / likes | 21 / 0 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre ALLaM-7B-Instruct-preview, un transformer decoder-only de 7.000 millones de parámetros desarrollado por HUMAIN (Arabia Saudí) y orientado al árabe. El repositorio contiene únicamente los pesos LoRA en safetensors, que se cargan con PeftModel.from_pretrained sobre el modelo base cuantizado. No se especifican en la información disponible el rango (rank), el alpha, los módulos objetivo ni el número de pasos de entrenamiento del adaptador.

El entrenamiento se realizó sobre el dataset Mawrooth-Nabati-Dataset, un corpus de versos nabatíes con explicaciones estructuradas en las cinco secciones que el modelo aprende a reproducir. El sistema combina el ajuste fino con una estrategia de recuperación léxica en tiempo de inferencia: la función extract_terms busca términos del verso en un diccionario JSON y los inyecta en el prompt como contexto de referencia. El prompt de sistema impone reglas estrictas contra la fabricación de información (prohibición de inventar topónimos, tribus o eventos no presentes en el verso o el diccionario, y marcado explícito de incertidumbre con "(غير مؤكد)"). No se documenta en la información disponible el uso de RLHF, DPO ni datos de preferencias.

## Capacidades

- Generación de texto en árabe con registro de árabe estándar moderno (fuṣḥā), salvo la sección de descripción visual, que se emite en inglés.
- Explicación estructurada de versos nabatíes en cinco secciones fijas y ordenadas: vocabulario, análisis del verso, contexto cultural, explicación y descripción visual.
- Glosado de léxico dialectal nabatí apoyado en un diccionario de referencia externo inyectado en el prompt.
- Descomposición paso a paso del significado de un verso (análisis interpretativo).
- Aportación de contexto cultural beduino y saudí de carácter general.
- Generación de descripciones visuales en inglés aptas para alimentar un generador de imágenes (integración con Pollinations en la interfaz de ejemplo).
- Conversación multi-turno mediante plantilla de chat (apply_chat_template) del modelo base.
- No se documentan capacidades de tool calling, function calling, agentes autónomos, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Explicación divulgativa de poesía nabatí: el adaptador recibe un verso y devuelve las cinco secciones estructuradas, lo que permite publicar glosas listas para un blog o una aplicación cultural sin trabajo editorial adicional por verso.
- Diccionario dialectal interactivo: combinando el adaptador con mawrooth_dictionary.json, un usuario puede consultar el significado de términos nabatíes concretos y obtener ejemplos contextualizados en versos reales.
- Preservación del patrimonio oral: digitalización de corpus poéticos con anotación semiautomática de vocabulario y contexto cultural, útil para archivos y proyectos de humanidades digitales.
- Generación de material visual para exposiciones: la sección de descripción en inglés se conecta a un generador de imágenes (Pollinations en la interfaz proporcionada) para producir ilustraciones de los versos, adecuado para museos o contenido educativo.
- Asistente educativo para estudiantes de literatura saudí: el modelo explica el verso paso a paso y marca explícitamente la incertidumbre, lo que reduce el riesgo de que el alumnado asuma datos inventados sobre tribus o lugares.
- Prototipado rápido de aplicaciones culturales: el adaptador se carga sobre el modelo base en 4-bit y cabe en una GPU de consumo, lo que permite montar una demo Gradio en un cuaderno de Colab sin infraestructura dedicada.
- Investigación sobre adaptación de bajo rango en lenguas de bajos recursos: sirve como caso de estudio de ajuste LoRA sobre un modelo árabe para un dominio dialectal muy específico con un dataset reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 7B en 4-bit NF4 ocupa aproximadamente 4-5 GB de pesos; con caché KV y overhead de activaciones, se recomienda un mínimo de 8 GB de VRAM. En fp16 serían necesarios unos 14-16 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para 4-bit (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090); A100 o H100 para despliegue en fp16 con mayor concurrencia.
- Cabe en GPU de consumo: sí, en 4-bit NF4 con device_map="auto"; el código de ejemplo está pensado para ejecutarse en Google Colab.
- Opciones de despliegue: transformers + peft + bitsandbytes (ruta documentada por el autor), interfaz Gradio incluida (mawrooth_app.py). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; la fusión del adaptador en el modelo base permitiría usar esos motores, pero no está descrito en la información disponible.
- Latencia y throughput: no disponibles. La generación de ejemplo usa max_new_tokens=500, temperature=0.3, top_p=0.9 y repetition_penalty=1.15, con truncación del prompt a 2048 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mawrooth-ALLaM-7B-LoRA | 7B (base) + LoRA | no disponible | Poesía nabatí saudí | Apache 2.0 | Hugging Face (adaptador PEFT) |
| humain-ai/ALLaM-7B-Instruct-preview | 7B | no disponible | Árabe general, instrucciones | no disponible en la información proporcionada | Hugging Face |
| Modelos árabes generalistas de 7B (por ejemplo, variantes de la familia LLaMA ajustadas a árabe) | 7B | variable | Árabe general | variable | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Mawrooth con alternativas en la tarea de explicación de poesía nabatí; no se conocen adaptadores públicos equivalentes para este dominio concreto en la información proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: el adaptador está entrenado exclusivamente para explicar versos nabatíes; su comportamiento fuera de esa tarea no está evaluado y probablemente degrade respecto al modelo base.
- Riesgo de alucinación cultural: pese a las reglas del prompt de sistema que prohíben inventar topónimos, tribus o eventos, un modelo de 7B puede seguir generando atribuciones culturales incorrectas; la marca "(غير مؤكد)" depende de que el modelo la aplique de forma consistente.
- Dependencia del diccionario externo: la calidad del glosado léxico depende de la cobertura de mawrooth_dictionary.json; los términos ausentes no se anclan y quedan a merced del conocimiento paramétrico del modelo.
- Sesgos: no se documentan evaluaciones de sesgo; al tratar cultura tribal y beduina, existe riesgo de estereotipos o simplificaciones.
- Idioma: salida principal en árabe estándar; no se garantiza calidad en dialectos nabatíes distintos del saudí ni en otros registros.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base ALLaM-7B-Instruct-preview tiene condiciones propias que deben verificarse por separado antes de un despliegue comercial.
- Producción: el repositorio tiene 21 descargas y 0 likes, sin benchmarks publicados; no hay evidencia de robustez en entornos reales. La interfaz de ejemplo trunca el prompt a 2048 tokens, lo que limita versos largos o contextos extensos.
- Formato: al ser un adaptador PEFT, requiere cargar el modelo base completo; no es un modelo autónomo y no se distribuyen pesos fusionados.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/NorahAlobaied/Mawrooth-ALLaM-7B-LoRA
- Modelo base: https://huggingface.co/humain-ai/ALLaM-7B-Instruct-preview
- Dataset de entrenamiento: https://huggingface.co/datasets/NorahAlobaied/Mawrooth-Nabati-Dataset
- Librería PEFT: https://github.com/huggingface/peft
- Librería bitsandbytes: https://github.com/bitsandbytes-foundation/bitsandbytes
