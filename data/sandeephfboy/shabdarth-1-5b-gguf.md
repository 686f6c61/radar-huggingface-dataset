# Sandeephfboy/shabdarth-1.5b-gguf

## Resumen
`shabdarth-1.5b-gguf` es un modelo de lenguaje pequeño (SLM) especializado en traducción y diccionario entre hindi e inglés, publicado por el usuario Sandeephfboy en Hugging Face. Se obtiene mediante un ajuste fino con QLoRA (Unsloth, 4 bits) sobre el modelo base `unsloth/Qwen2.5-1.5B-Instruct`, y se distribuye cuantizado en formato GGUF Q4_K_M para su ejecución offline en equipos con poca memoria.

El modelo hereda de Qwen2.5-1.5B-Instruct una arquitectura transformer densa de aproximadamente 1.543 millones de parámetros (1.5B), con capacidad conversacional y soporte multilingüe, y añade un comportamiento específico orientado a la generación de salidas estructuradas de diccionario (significado, traducción y ejemplos de uso). Su relevancia radica en que permite desplegar un asistente bilingüe hindi-inglés en dispositivos de consumo, portátiles, móviles o incluso placas como Raspberry Pi, sin conexión a internet ni GPU dedicada.

El entrenamiento se realizó con el corpus paralelo inglés-hindi de IIT Bombay (`cfilt/iitb-english-hindi`) junto con muestras personalizadas de diccionario inglés-hindi, con una longitud máxima de secuencia de 1024 tokens. La licencia Apache 2.0 facilita su uso comercial y personal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer densa (derivada de Qwen2.5-1.5B-Instruct) |
| Parámetros totales | 1.543.714.304 (≈1.5B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el entrenamiento usó secuencia máxima de 1024 tokens) |
| Tipos de cuantización | GGUF Q4_K_M (distribuido); el modelo base permite otras cuantizaciones GGUF |
| Idiomas soportados | Hindi (hi), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo se basa en Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de la familia Qwen2.5, adaptado mediante QLoRA en 4 bits con la librería Unsloth (versión 2026.12.14, transformers 4.56.2). El ajuste fino emplea el corpus paralelo inglés-hindi de IIT Bombay (`cfilt/iitb-english-hindi`) combinado con muestras personalizadas de diccionario inglés-hindi, con una longitud máxima de secuencia de 1024 tokens.

No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset personalizado, ni si se aplicaron etapas de RLHF o DPO adicionales sobre el ajuste supervisado. La innovación principal no es arquitectónica, sino de especialización y despliegue: se convierte un modelo instructivo generalista de 1.5B en un asistente bilingüe de diccionario y traducción, y se cuantiza a Q4_K_M para reducir el peso del repositorio a 1.0 GB y habilitar inferencia en CPU y dispositivos de baja memoria.

## Capacidades
- Traducción bidireccional inglés-hindi e hindi-inglés.
- Generación de salidas estructuradas de diccionario: significado, traducción al hindi y ejemplos de uso para palabras concretas.
- Generación de texto conversacional en formato chat con plantilla Qwen2.5 (`<|im_start|>` / `<|im_end|>`).
- Ejecución offline en dispositivos con poca RAM mediante GGUF Q4_K_M.
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`) y con herramientas de inferencia local como LM Studio u Ollama.
- Capacidades heredadas del modelo base Qwen2.5-1.5B-Instruct (razonamiento básico, generación de texto), aunque el ajuste fino está orientado a tareas de traducción y diccionario.
- No se documenta soporte explícito de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso
- Diccionario offline para estudiantes: el modelo responde a consultas del tipo "Explain the word 'Perseverance' and translate to Hindi" devolviendo significado, traducción y ejemplo, lo que permite usarlo como diccionario bilingüe sin conexión en aplicaciones educativas.
- Traducción inglés-hindi en dispositivos de bajo recursos: al ejecutarse en GGUF Q4_K_M sobre CPU, puede integrarse en portátiles, móviles o Raspberry Pi para traducir texto en entornos sin internet.
- Asistente de traducción en atención al cliente: con el system prompt de diccionario y traducción, puede gestionar consultas bilingües de usuarios hispanohablantes de hindi o viceversa en chats de soporte de bajo volumen.
- Herramienta de apoyo a la localización: útil para traducir cadenas cortas, glosarios y fichas de producto entre inglés e hindi en pipelines de localización con revisión humana posterior.
- Prototipado rápido de aplicaciones bilingües: gracias a su tamaño de 1.5B y a la licencia Apache 2.0, sirve para validar flujos de traducción y diccionario en entornos de desarrollo sin infraestructura GPU.
- Enseñanza de vocabulario en aulas o aplicaciones educativas: la salida estructurada (significado, traducción, ejemplo) encaja con ejercicios de vocabulario inglés-hindi generados dinámicamente.
- Despliegue en entornos air-gapped: al ser un GGUF offline, puede instalarse en sistemas aislados de red para traducción y consulta de vocabulario.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: con GGUF Q4_K_M el archivo pesa aproximadamente 1.0 GB, por lo que se requiere del orden de 1.5-2 GB de RAM/VRAM para cargar el modelo y el contexto.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecución en CPU. Cualquier GPU consumer con ≥2 GB de VRAM (por ejemplo, GTX 1650, RTX 3050 o superiores) puede ejecutarlo.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer actuales y en equipos integrados.
- Opciones de despliegue: LM Studio, Ollama (según la model card), llama.cpp y cualquier runtime compatible con GGUF; también es compatible con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles. La model card afirma que funciona "de forma muy rápida" en móviles, portátiles y Raspberry Pi, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| shabdarth-1.5b-gguf | ≈1.5B | No disponible (entrenado con 1024 tokens) | Traducción y diccionario hindi-inglés | Apache 2.0 | GGUF Q4_K_M |
| Qwen2.5-1.5B-Instruct | ≈1.5B | No disponible en esta ficha | Instrucciones generales multilingües | Apache 2.0 | Safetensors, GGUF |
| Modelos de traducción hindi-inglés dedicados (p. ej. IndicTrans) | No disponible | No disponible | Traducción neuronal hindi-inglés | No disponible | No disponible |

El modelo se diferencia del Qwen2.5-1.5B-Instruct original por su especialización en diccionario y traducción hindi-inglés y por distribuirse ya cuantizado en GGUF Q4_K_M. Frente a sistemas de traducción dedicados como IndicTrans, ofrece además salida conversacional y estructurada de diccionario, a costa de un tamaño mayor y de no estar evaluado con benchmarks públicos en la información disponible.

## Limitaciones y advertencias
- Modelo pequeño (1.5B) ajustado con QLoRA: la calidad de traducción y de definiciones puede ser inferior a la de modelos mayores o sistemas de traducción dedicados.
- Riesgo de alucinación en significados, traducciones y ejemplos, especialmente con palabras poco frecuentes o fuera del dominio del corpus de entrenamiento.
- Contexto limitado: el entrenamiento usó secuencias de hasta 1024 tokens y no se documenta la longitud de contexto efectiva del modelo cuantizado.
- Cobertura lingüística restringida a hindi e inglés; no se garantiza un buen comportamiento en castellano u otros idiomas.
- La cuantización Q4_K_M introduce pérdida de precisión respecto al modelo base en punto flotante.
- No se documentan evaluaciones de sesgos, seguridad ni robustez; conviene revisar las salidas antes de usarlas en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria publicada.
- Licencia Apache 2.0: permite uso comercial y personal, pero debe conservarse el aviso de licencia y atribución correspondiente.

## Enlaces
- Hugging Face: https://huggingface.co/Sandeephfboy/shabdarth-1.5b-gguf
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct
- Dataset: https://huggingface.co/datasets/cfilt/iitb-english-hindi
- Librería Unsloth: https://github.com/unslothai/unsloth
