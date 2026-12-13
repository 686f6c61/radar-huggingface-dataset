# SveBorg/gemmpen-lora

## Resumen

GemmPen-lora es un adaptador LoRA de generación de texto desarrollado por SveBorg, un docente que lo entrenó sobre el modelo base unsloth/gemma-4-e4b-it-unsloth-bnb-4bit para automatizar la corrección de exámenes manuscritos y la generación de feedback personalizado para estudiantes. El adaptador se presentó en el hackathon The Gemma 4 Good, en la categoría Future of Education, y su objetivo es transformar la calificación tradicional (una nota numérica) en retroalimentación pedagógicamente útil que cita el propio texto del alumno, explica patrones de error y propone ejercicios dirigidos.

El modelo resuelve un problema concreto de escala: el autor gestiona 240 estudiantes que escriben al menos cuatro exámenes al año, lo que supone más de 960 textos manuscritos, con un coste de 20-30 minutos por corrección. El adaptador se entrenó con 38 exámenes reales anotados por el propio profesor, y se apoya en el sistema de calificación del estado alemán de Renania del Norte-Westfalia (NRW), con cuatro categorías lingüísticas puntuadas de 0 a 15.

La relevancia actual del proyecto reside en su enfoque de privacidad: todo el procesamiento es offline, sin nube ni conexión a internet, de modo que los datos de los estudiantes no abandonan el aula. El adaptador se distribuye con licencia Apache 2.0 y está orientado exclusivamente al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Gemma 4 (modelo base unsloth/gemma-4-e4b-it-unsloth-bnb-4bit) |
| Parametros totales | no disponible (tamano del repo: 0,1 GB, correspondiente al adaptador) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El modelo base se distribuye en bnb-4bit; el adaptador se publica en safetensors |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) entrenado con la librería Unsloth y TRL sobre el checkpoint Gemma 4 E4B instruction-tuned cuantizado en 4 bits con bitsandbytes. No se trata por tanto de un modelo completo, sino de un conjunto de pesos de bajo rango que se aplican sobre el modelo base; el repositorio ocupa 0,1 GB, coherente con un adaptador y no con un modelo de pesos completos. La arquitectura subyacente es la del transformer Gemma 4 en su variante E4B, aunque la model card no detalla el número de parámetros totales ni la longitud de contexto del checkpoint base.

El entrenamiento se realizó mediante SFT (supervised fine-tuning) sobre un dataset propio y custom compuesto por 38 exámenes manuscritos en inglés, procedentes de dos clases del autor, corregidos y anotados manualmente por él. El proceso se dividió en tres tareas especializadas, cada una ajustada por separado: análisis de errores y puntuación según rúbrica, análisis de estructura argumental (claim, reason, example con regla todo-o-nada) y generación de feedback dirigido al estudiante en inglés accesible de nivel B1-B2. No se documenta el uso de RLHF ni DPO, ni el número de tokens de entrenamiento.

La innovación técnica destacable no está en la arquitectura sino en el diseño de la tarea: la separación en tres subtareas especializadas frente a un único prompt generalista, y la calibración del tono y la profundidad del feedback según la puntuación del estudiante (guía paciente y fundacional para un 3/15, refinamiento estilístico para un 14/15).

## Capacidades

- Generación de texto especializada en retroalimentación educativa en inglés.
- Análisis de errores lingüísticos con categorización en gramática, estructura de la oración, vocabulario general y vocabulario específico de la materia, incluyendo conectores.
- Puntuación según rúbrica con citas textuales del escrito del alumno como evidencia.
- Análisis de estructura argumental: verifica que cada argumento contenga claim, reason y example, aplicando la regla todo-o-nada de la rúbrica original.
- Generación de feedback dirigido al estudiante con citas de 2 a 4 pasajes específicos de su propio texto.
- Explicación de patrones de error en lugar de simple señalización de fallos.
- Adaptación del tono y la profundidad al nivel de competencia del estudiante.
- Redacción en inglés accesible de nivel B1-B2, sin revelar directamente la corrección.
- No se documenta soporte de tool calling, function calling, capacidades de agente, razonamiento multi-paso genérico, visión, audio ni modo thinking.

## Casos de uso

- Corrección de exámenes manuscritos en el aula: el adaptador forma parte del pipeline GemmPen, que lee exámenes manuscritos, los puntúa contra la rúbrica del profesor y genera feedback individualizado, todo de forma offline y sin que los datos de los estudiantes salgan del centro.
- Evaluación de expresión escrita en inglés como lengua extranjera: el modelo analiza gramática, estructura oracional y vocabulario con citas textuales, adecuado para centros que sigan el sistema de calificación NRW con escala 0-15 por categoría.
- Enseñanza de escritura argumentativa: la tarea de análisis estructural comprueba si cada argumento contiene claim, reason y example, lo que permite detectar de forma sistemática argumentos incompletos en ensayos persuasivos.
- Feedback formativo a gran escala: con 240 estudiantes y más de 960 exámenes anuales, el modelo reduce el tiempo de corrección y devuelve a cada alumno una explicación de sus patrones de error en lugar de solo una nota.
- Generación de ejercicios personalizados: el feedback incluye ejercicios dirigidos a los errores específicos del estudiante, útil para planes de refuerzo individualizados.
- Despliegue en entornos con requisitos estrictos de privacidad: al funcionar sin nube ni internet, encaja en colegios con normativa de protección de datos que impide enviar trabajos de menores a servicios externos.
- Investigación educativa: el adaptador y su dataset de 38 exámenes anotados pueden servir como base para estudiar la calidad del feedback automatizado frente al humano en contextos de rúbrica calibrada.

## Benchmarks y rendimiento

Los datos siguientes proceden del model-index de la model card y están declarados por el autor, sin verificación independiente.

| Metrica | Modelo fine-tuned | Modelo base |
|---|---|---|
| Longitud media de salida | 1060 caracteres | 350 caracteres |
| Salidas por debajo de 400 caracteres | 0% | 89% |
| Pasajes específicos citados por respuesta | 2-4 | no disponible |
| Dirección directa al estudiante | 100% | no disponible |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,1 GB, pero requiere cargar el modelo base Gemma 4 E4B para inferencia; la VRAM necesaria depende del checkpoint base, cuyo tamaño no se detalla en la información disponible.
- El modelo base se distribuye cuantizado en bnb-4bit, lo que reduce los requisitos de memoria frente a una carga en precisión completa; no se especifican cifras exactas de VRAM.
- GPU recomendadas: no disponible. Al tratarse de un modelo de aproximadamente 4B de parámetros en su variante E4B, es plausible que quepa en GPU de consumo, pero la información proporcionada no confirma modelos concretos.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta del repositorio) y Unsloth para carga del adaptador; no se mencionan vLLM, llama.cpp, Ollama ni TGI de forma explícita más allá de la etiqueta text-generation-inference.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GemmPen-lora | Adaptador LoRA sobre Gemma 4 E4B | no disponible | Feedback educativo y corrección por rúbrica | Apache 2.0 | Hugging Face |
| Gemma 4 E4B IT (base) | no disponible | no disponible | Generación de texto general e instrucciones | Según checkpoint base | Hugging Face |
| Alternativas de corrección automática | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros adaptadores o modelos directamente comparables en la misma categoría de feedback educativo con rúbrica NRW en la documentación proporcionada.

## Limitaciones y advertencias

- El adaptador se entrenó con solo 38 exámenes de dos clases concretas del autor, lo que limita su generalización a otros niveles, asignaturas, rúbricas o estilos de corrección.
- El sistema de calificación está calibrado para el estándar del estado alemán de Renania del Norte-Westfalia (NRW), con cuatro categorías de 0 a 15 puntos; su uso fuera de ese marco requiere recalibración.
- El modelo solo soporta inglés; no se documenta soporte de otros idiomas, lo que incluye el castellano.
- Riesgo de alucinación: al citar pasajes del texto del estudiante, existe la posibilidad de que el modelo genere citas inexactas o atribuya errores no presentes, algo que no se ha evaluado de forma independiente.
- Los benchmarks declarados son métricas custom del autor (longitud de salida, porcentaje de salidas cortas, número de citas, dirección directa) y no están verificados; no hay evaluación en tareas estándar ni comparación con correctores humanos.
- El feedback evita revelar la corrección directamente, lo que puede no encajar en todos los contextos pedagógicos o en usos donde se espera una respuesta correctiva explícita.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar también la licencia del modelo base Gemma 4 y las condiciones de los checkpoints de Unsloth.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- En producción, el pipeline depende del reconocimiento de escritura manuscrita, cuyo rendimiento no se documenta y puede introducir errores previos a la corrección.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SveBorg/gemmpen-lora
- Demo en vivo: https://gemmpen.vercel.app
- Vídeo de presentación: https://youtu.be/IeDM1mJ3J2M
- Hackathon The Gemma 4 Good: https://www.kaggle.com/competitions/gemma-4-good-hackathon
- Modelo base: https://huggingface.co/unsloth/gemma-4-e4b-it-unsloth-bnb-4bit
