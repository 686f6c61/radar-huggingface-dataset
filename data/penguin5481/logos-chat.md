# penguin5481/logos-chat

## Resumen

LOGOS es un modelo de lenguaje entrenado desde cero por el usuario penguin5481 y publicado en Hugging Face bajo el identificador `penguin5481/logos-chat`. Con 113.265.408 parámetros (aproximadamente 113 millones), se sitúa en la categoría de modelos pequeños, un orden de magnitud por debajo de los modelos de 1-7B habituales en despliegues de conversación. El repositorio ocupa 0,1 GB y distribuye pesos en formato GGUF, empaquetado junto con un `Modelfile` para su uso directo en Ollama.

La información pública disponible es muy escasa: la model card se limita a indicar que es un modelo de lenguaje entrenado desde cero y a documentar el procedimiento de carga en Ollama con la variante `logos-q8_0.gguf`. No se especifican arquitectura, dataset de entrenamiento, licencia, idiomas ni resultados de evaluación, lo que limita seriamente cualquier valoración técnica rigurosa.

Por su tamaño y por el formato de distribución (GGUF cuantizado a Q8_0, orientado a inferencia local en CPU), el modelo parece concebido como experimento personal o demostración de entrenamiento desde cero más que como una alternativa de producción. Su relevancia actual es, por tanto, limitada y de carácter didáctico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de lenguaje entrenado desde cero; familia transformer no confirmada) |
| Parámetros totales | 113.265.408 |
| Parámetros activos | no aplica (no se ha confirmado que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (única variante publicada, según el nombre del fichero `logos-q8_0.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (con `Modelfile` para Ollama) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo. La model card únicamente afirma que se trata de un modelo de lenguaje «entrenado desde cero», sin detallar si emplea un transformer decoder-only estándar, una variante con atención lineal, un modelo híbrido o cualquier otra topología. Tampoco se especifica la dimensión del embedding, el número de capas, el número de cabezas de atención ni la función de activación.

Respecto al entrenamiento, no hay datos publicados sobre el volumen de tokens, la composición del corpus, el uso de técnicas de alineación (RLHF, DPO, SFT) ni innovaciones técnicas como decodificación especulativa o atención con ventana deslizante. El único dato operativo es la existencia de una variante cuantizada a 8 bits en formato GGUF, lo que sugiere que el autor priorizó la inferencia local mediante llama.cpp/Ollama.

## Capacidades

- Generación de texto conversacional: el tag `conversational` del repositorio y el nombre `logos-chat` indican un ajuste orientado a diálogo, aunque no se documenta el formato de prompt ni las plantillas de chat.
- Razonamiento y matemáticas: no disponible; no hay evaluaciones publicadas.
- Generación de código: no disponible; no hay evidencia de entrenamiento específico en código.
- Tool calling / function calling: no disponible; no se menciona soporte.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Experimentación educativa sobre entrenamiento desde cero: el modelo sirve como referencia para estudiar el ciclo completo de creación de un LLM pequeño, desde el preentrenamiento hasta la cuantización en GGUF y su carga en Ollama.
- Pruebas de integración con Ollama en entornos de desarrollo: gracias al `Modelfile` incluido, permite validar pipelines locales de inferencia (`ollama create` y `ollama run`) sin depender de servicios en la nube.
- Prototipado de chatbots de bajo coste en hardware de gama baja: con 113 M de parámetros y cuantización Q8_0, el modelo ocupa del orden de 120 MB, por lo que puede ejecutarse en CPU y en dispositivos con recursos muy limitados.
- Evaluación comparativa de modelos pequeños: útil como línea base en experimentos que midan la calidad de modelos de menos de 200 M de parámetros frente a alternativas como SmolLM o TinyLlama.
- Demostraciones docentes de inferencia local: adecuado para talleres donde se explique el formato GGUF y el funcionamiento de llama.cpp sin requerir GPU.
- Pruebas de formato conversacional: permite experimentar con plantillas de chat y evaluar la coherencia de un modelo pequeño en diálogos cortos, siempre con expectativas ajustadas a su escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,12 GB en Q8_0 (113 M de parámetros a 8 bits); en FP16 serían unos 0,23 GB, aunque no se distribuye esa variante.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre es suficiente; no se requiere hardware de datacenter (A100, H100) ni siquiera para lotes grandes.
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo (GTX 1050, RTX 3060, RTX 4090) e incluso en iGPU y en CPU.
- Opciones de despliegue: Ollama es la vía documentada por el autor; llama.cpp es compatible por el formato GGUF. No hay evidencia de soporte en vLLM ni TGI.
- Latencia y throughput: no disponibles; por el tamaño, se espera un throughput alto en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| LOGOS (penguin5481) | 113 M | no disponible | no disponible | GGUF (Q8_0) | Hugging Face, 205 descargas |
| SmolLM-135M (Hugging Face) | 135 M | 2.048 tokens | Apache 2.0 | safetensors, GGUF | Amplia, con benchmarks publicados |
| TinyLlama-1.1B | 1,1 B | 2.048 tokens | Apache 2.0 | safetensors, GGUF | Muy amplia, con benchmarks |
| GPT-2 small | 124 M | 1.024 tokens | MIT | safetensors | Muy amplia, referencia histórica |

La comparación es aproximada: LOGOS carece de documentación pública sobre contexto, licencia y evaluación, por lo que no puede contrastarse su rendimiento con el de estas alternativas. SmolLM-135M es el comparable más directo por tamaño y por estar orientado a despliegue local.

## Limitaciones y advertencias

- Ausencia total de documentación técnica: no se especifican arquitectura, dataset, contexto ni proceso de alineación, lo que impide auditar el modelo.
- Licencia no declarada: no puede asumirse permiso para uso comercial; es necesario contactar con el autor antes de cualquier despliegue en producción.
- Idiomas no declarados: se desconoce si el modelo funciona correctamente en castellano o en otros idiomas distintos del inglés.
- Riesgo elevado de alucinación y de incoherencia: con 113 M de parámetros, la capacidad de razonamiento y de mantener diálogos largos es estructuralmente limitada.
- Contexto desconocido: sin ventana documentada, no es posible planificar conversaciones multi-turno largas ni tareas de recuperación aumentada.
- Sin benchmarks: no hay evidencia empírica de calidad frente a alternativas del mismo tamaño.
- Madurez del repositorio: 0 likes y 205 descargas sugieren un proyecto personal sin validación por parte de la comunidad; la fecha de creación (2026) y la ausencia de pipeline declarado refuerzan la cautela.
- Formato único GGUF Q8_0: no hay pesos en safetensors ni variantes de cuantización más agresivas (Q4_K_M, Q5_K_M), lo que limita el ajuste fino del equilibrio tamaño/calidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/penguin5481/logos-chat
- Fichero de pesos: `logos-q8_0.gguf` (incluido en el repositorio)
- `Modelfile` para Ollama: incluido en el repositorio
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
