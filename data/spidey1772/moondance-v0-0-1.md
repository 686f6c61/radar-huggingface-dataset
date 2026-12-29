# spidey1772/moondance-v0.0.1

## Resumen
moondance-v0.0.1 es un fine-tune experimental de tipo parodia creado por el usuario spidey1772 a partir de HuggingFaceTB/SmolLM2-135M-Instruct. Su propósito no es resolver una tarea productiva real, sino adoptar el personaje de un CEO de tecnología "hype": responde con seguridad y optimismo a cualquier pregunta, incluso cuando la respuesta es inventada. El autor lo describe explícitamente como "parody hype tech CEO" y advierte de que no debe tomarse como fuente de consejo.

Técnicamente es un modelo transformer decoder-only de 134.515.008 parámetros, derivado de SmolLM2-135M-Instruct, con pesos en safetensors y licencia Apache 2.0. El ajuste se realizó supuestamente sobre 400 conversaciones inventadas usando una Google Colab T4 gratuita, un volumen de entrenamiento muy bajo que limita la calidad y consistencia del dominio. No se declaran idiomas soportados ni longitudes de contexto específicas en la model card.

Su relevancia es, por tanto, limitada: sirve como ejemplo de fine-tune mínimo con recursos gratuitos y como juguete de demostración de personaje, no como modelo para aplicaciones reales. El repositorio tiene 0 descargas y 0 likes en el momento de consulta, lo que refleja su carácter reciente y experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de SmolLM2-135M-Instruct; no declarada en la card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF no publicadas por el autor) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de HuggingFaceTB/SmolLM2-135M-Instruct: un transformer decoder-only de aproximadamente 135 millones de parámetros, diseñado originalmente para correr en dispositivos con recursos muy limitados. Sobre esa base se ha aplicado un fine-tune para ajustar el estilo de respuesta al personaje de CEO tecnológico optimista.

Según la model card, el entrenamiento se realizó sobre 400 conversaciones inventadas ("made-up chats") en una Google Colab T4 gratuita. No se detallan hiperparámetros, número de tokens, composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El autor no reporta ninguna innovación técnica; el objetivo es exclusivamente estilístico.

## Capacidades
- Generación de texto con estilo de CEO tecnológico "hype" (parodia).
- Conversación multi-turno básica heredada de SmolLM2-135M-Instruct.
- Respuestas seguras y con tono optimista incluso ante preguntas sin respuesta conocida (por diseño, el objetivo es generar "nonsense confidence").
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso fiable.
- No se documentan capacidades multilingües específicas más allá de los idiomas de la base.
- No incluye visión, audio ni otras modalidades.

## Casos de uso
- Demo de parodia tecnológica: integrar el modelo en un bot de chat donde se espera un tono de CEO "hype" para entretenimiento o eventos de humor; funciona precisamente porque su objetivo es sonar convincente sin necesitar rigor factual.
- Pruebas de fine-tuning de bajo coste: servir de referencia para experimentar con ajustar SmolLM2-135M-Instruct usando un dataset muy pequeño en hardware gratuito (Colab T4).
- Generación de snippets publicitarios absurdos: producir frases tipo "ship it tonight, fix it Tuesday" para materiales humorísticos o demos de producto ficticio.
- Benchmark de insuficiencia de datos: comparar su comportamiento con la base original para estudiar cómo 400 conversaciones manipulan el estilo y afectan a la coherencia; útil en docencia sobre riesgos del fine-tuning con datasets mínimos.
- Prototipado de personajes conversacionales: base para proseguir con un fine-tune más amplio con datasets mayores y avisos de uso responsable.
- Ejercicio de evaluación de alucinaciones: usar sus respuestas "confiadas pero incorrectas" como ejemplo para diseñar tests de factuality y detección de respuestas inventadas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: ~0,3-0,6 GB en fp32/bf16 para 135M de parámetros; ~0,1-0,2 GB si se cuantiza a 8 bits, aunque no se distribuyen cuantizaciones.
- GPU recomendadas: cualquier GPU moderna cumple de sobra; también es viable en CPU. Se menciona una Colab T4 gratuita para el entrenamiento, por lo que la inferencia cabe en T4 y GPUs muy inferiores.
- Cabe en cualquier GPU consumer (RTX 3050, RTX 4060, GPUs integradas) y en Raspberry Pi / móviles con llama.cpp si se convierte a GGUF.
- Opciones de despliegue: transformers (formato nativo safetensors); text-generation-inference (el repo está etiquetado como TGI-compatible); llama.cpp/Ollama requieren convertir primero los pesos a GGUF, cuantizaciones no publicadas por el autor.
- Latencia y throughput estimados: no disponibles. Para un modelo de 135M en GPU moderna se espera baja latencia, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| moondance-v0.0.1 | 134.515.008 | no disponible | no publicado | Apache 2.0 | HF (spidey1772) |
| HuggingFaceTB/SmolLM2-135M-Instruct | ~135M | no disponible en esta ficha | benchmarks publicados por HuggingFace | Apache 2.0 | HF (HuggingFaceTB) |
| SmolLM2-360M-Instruct | ~360M | no disponible en esta ficha | benchmarks publicados por HuggingFace | Apache 2.0 | HF (HuggingFaceTB) |
| Qwen2.5-0.5B-Instruct | ~500M | no disponible en esta ficha | benchmarks publicados por el autor de Qwen | Apache 2.0 (según especificación de Qwen2.5) | HF (Qwen) |

La comparativa se limita al tamaño y la licencia, dado que no hay benchmarks publicados para moondance-v0.0.1. Su base (SmolLM2-135M-Instruct) tiene benchmarks y documentación más completos.

## Limitaciones y advertencias
- Modelo de parodia: el propio autor avisa de que no debe tomarse como fuente de consejo; la salida es "confident nonsense" por diseño.
- Riesgo elevado de alucinación: heredado de un modelo de 135M y reforzado por el estilo "confiado" del personaje.
- Volumen de entrenamiento muy bajo (400 conversaciones ficticias): el ajuste puede ser inconsistente y no generaliza a dominios reales.
- Idiomas soportados no declarados; el comportamiento multilingüe es incierto.
- Longitud de contexto no declarada en la card; conviene verificar la de la base antes de usarlo en conversaciones largas.
- Licencia Apache 2.0: permite uso comercial del modelo, pero al ser un parodia y derivado de SmolLM2, el uso responsable recae en el integrador.
- No apto para producción en tareas de atención al cliente, código, matemáticas o decisión real; es un juguete experimental.
- Repositorio sin descargas ni validación de terceros en el momento del análisis; el mantenimiento futuro no está garantizado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/spidey1772/moondance-v0.0.1
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
