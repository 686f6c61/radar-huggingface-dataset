# psychometrics-ai/seedling-124m-gpt2-seed2012

## Resumen

`seedling-124m-gpt2-seed2012` es un modelo de generación de texto de la familia Seedling, publicado por la organización psychometrics-ai en Hugging Face. Por su nombre y tamaño (124 millones de parámetros) y por su etiqueta de arquitectura, se trata de una instancia de GPT-2 de 124M entrenada con una semilla concreta (2012), lo que apunta a un uso orientado a experimentos de reproducibilidad y evaluación psicométrica de modelos de lenguaje.

La model card es mínima: indica que el entrenamiento sigue en curso y que se completará cuando finalice. No hay información sobre dataset, tokens de entrenamiento, hiperparámetros ni procedimiento de alineación. El repositorio ocupa 19,9 GB, un tamaño muy superior al esperado para un GPT-2 de 124M en precisión estándar (unos 0,5 GB en fp32), lo que sugiere la presencia de múltiples checkpoints o artefactos de entrenamiento además de los pesos finales.

Su relevancia actual es limitada como modelo de producción, pero puede ser útil como referencia controlada en estudios de variabilidad entre semillas, análisis de sesgos o experimentos de interpretabilidad con un modelo pequeño, entrenable en hardware de consumo y con licencia MIT permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only), segun nombre e informacion disponible |
| Parametros totales | 124 millones (segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio con libreria transformers; tamano de 19,9 GB) |

## Arquitectura y entrenamiento

El nombre del modelo indica una arquitectura GPT-2 de 124 millones de parámetros, es decir, un transformer decoder-only con atención causal completo, habitual en la familia GPT-2 small. No se dispone de detalles sobre número de capas, dimensiones de embeddings, cabezas de atención ni configuración exacta de tokenizador, aunque la etiqueta `transformers` y el pipeline `text-generation` son coherentes con una implementación estándar de GPT-2.

La model card señala explícitamente que el entrenamiento está en progreso y que la documentación se añadirá al finalizar. No consta información sobre volumen de tokens, composición del corpus, uso de RLHF/DPO ni técnicas de decodificación especulativa. El sufijo `seed2012` sugiere que el entrenamiento se realizó con la semilla 2012 como parte de una suite con múltiples semillas, pero este dato no está confirmado en la documentación disponible.

## Capacidades

- Generación de texto autoregresiva en inglés, propia de un GPT-2 de 124M.
- Razonamiento básico y coherencia a corto plazo, limitada por el tamaño del modelo.
- Generación de código muy limitada y sin garantías de corrección.
- No consta soporte de tool calling ni de function calling.
- No consta soporte de agentes ni de razonamiento multi-paso estructurado.
- Capacidades multilingües no disponibles: solo inglés declarado.
- No consta modo de razonamiento explícito (etiquetas think) ni capacidades de visión o audio.

## Casos de uso

- Experimentos de reproducibilidad: entrenar o evaluar el modelo junto a otras semillas de la suite Seedling para medir la varianza entre inicializaciones con la misma configuración.
- Investigación en interpretabilidad: un GPT-2 de 124M permite analizar circuitos internos y activaciones con recursos moderados, y la licencia MIT facilita la publicación de resultados.
- Evaluación de sesgos y toxicidad: usar el modelo como sujeto de pruebas en pipelines de auditoría psicométrica, en línea con el nombre de la organización autora.
- Fine-tuning ligero en dominios concretos: ajustar el modelo con LoRA o adaptadores en datasets pequeños en inglés para tareas de generación controlada (resúmenes, plantillas, clasificación generativa).
- Educación y prototipado: servir el modelo en local con Ollama, llama.cpp o transformers para demostraciones de generación de texto sin coste de API.
- Generación de datos sintéticos a pequeña escala: producir borradores o pares pregunta-respuesta para arrancar pipelines de anotación, validando posteriormente la calidad.
- Baseline en comparativas de modelos: usar el modelo como línea base débil para calibrar el salto de rendimiento frente a modelos de mayor tamaño en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de perplejidad, y el entrenamiento figura como en curso.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 y 0,25 GB en fp16 para los pesos; con overhead de runtime, entre 1 y 2 GB en configuraciones habituales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en CPU sin problemas para generación de pocos tokens.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (librería declarada), y por compatibilidad con arquitectura GPT-2 estándar deberían ser viables llama.cpp, Ollama y vLLM, aunque no están confirmadas en la documentación.
- Latencia y throughput estimados: no disponibles; para un 124M en GPU consumer se esperan decenas o cientos de tokens por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| seedling-124m-gpt2-seed2012 | 124M | no disponible | MIT | Hugging Face (psicometricos-ai) |
| GPT-2 small (openai-community/gpt2) | 124M | 1024 tokens | MIT | Hugging Face, ampliamente usado |
| distilgpt2 | 82M | 1024 tokens | MIT | Hugging Face |
| Pythia-160M | 160M | 2048 tokens | Apache 2.0 | Hugging Face (EleutherAI) |

La comparativa de rendimiento no está disponible porque el modelo no publica métricas. Frente a GPT-2 small y distilgpt2, la diferencia principal es el propósito experimental de la suite Seedling (semilla fija) y el estado de entrenamiento en curso; frente a Pythia-160M, este último ofrece contexto de 2048 tokens y documentación completa de entrenamiento.

## Limitaciones y advertencias

- Modelo en entrenamiento: la model card advierte de que el entrenamiento está en curso, por lo que los pesos pueden estar incompletos o cambiar sin aviso.
- Sin documentación de datos: se desconoce el corpus de entrenamiento, lo que impide evaluar sesgos, contaminación de benchmarks o cumplimiento de requisitos regulatorios.
- Riesgo de alucinación alto: un modelo de 124M sin ajuste por instrucciones tiende a generar texto plausible pero factualmente incorrecto.
- Solo inglés: no hay soporte declarado para castellano ni otros idiomas.
- Sin contexto documentado: no consta la longitud máxima de contexto ni el tokenizador exacto, lo que complica su integración directa en producción.
- Licencia MIT: permisiva para uso comercial, pero al ser un modelo de 124M sin evaluación publicada no se recomienda en aplicaciones de cara al usuario sin validación previa.
- Repositorio de 19,9 GB: descargar el modelo completo puede requerir espacio considerable y revisar qué artefactos contiene (checkpoints intermedios, pesos en varios formatos).

## Enlaces

- Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-seed2012
- Perfil del autor: https://huggingface.co/psychometrics-ai
