# soniparneet/whisper-small-hindi-finetune

## Resumen

Whisper small fine-tuned para hindi es un ajuste fino completo del modelo de reconocimiento automático del habla `openai/whisper-small` de OpenAI, publicado por el usuario soniparneet. El objetivo es corregir el bajo rendimiento del modelo original en hindi: Whisper small, entrenado de forma generalista sobre casi un centenar de idiomas, apenas ha visto hindi en comparación con el inglés, lo que se traduce en una tasa de error de palabras muy alta. El ajuste reduce esa tasa de 88,27 a 22,68 palabras erróneas por cada 100 en su conjunto de prueba, manteniendo el mismo tamano, velocidad y arquitectura que el modelo base.

Se trata de un fine-tune completo (todos los pesos se actualizan, no LoRA ni adaptadores) sobre 241,7 millones de parámetros, entrenado con unas 74 horas de audio hindi transcrito procedente de dos conjuntos públicos: FLEURS Hindi (6,7 horas) y Kathbath Hindi (68 horas, 45.876 clips). El entrenamiento se realizó en una única GPU T4 gratuita durante 6.000 pasos, aproximadamente cuatro horas, en precisión mixta fp16.

Es relevante ahora porque demuestra que un ajuste fino modesto, con datos públicos y hardware de consumo, puede cerrar buena parte de la brecha de rendimiento de un modelo multilingüe en un idioma concreto. El resultado es un modelo ligero (1 GB de repositorio) que cabe en portátiles y GPUs de consumo, con licencia Apache 2.0, útil como punto de partida para transcripción en hindi y como referencia metodológica para fine-tunes de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), ajuste fino completo |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento (límite de Whisper); clips más largos deben cortarse |
| Tipos de cuantizacion | no disponible (pesos en safetensors fp32/fp16; cuantizaciones GGUF/ONNX no publicadas por el autor) |
| Idiomas soportados | hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper small: un transformer encoder-decoder con 244 millones de pesos en el modelo base, del que se entrenaron todos los parámetros. El encoder procesa espectrogramas mel de 30 segundos y el decoder genera tokens de texto de forma autorregresiva. No hay innovaciones arquitectónicas respecto al original; la contribución es exclusivamente el ajuste fino sobre datos hindi.

El entrenamiento usó FLEURS Hindi (split de entrenamiento, 6,7 horas, 2.115 clips, cada uno repetido dos veces por pasada) y Kathbath Hindi (45.876 clips, 68 horas de lectura en voz alta), sumando unas 74 horas. Se configuró con 6.000 pasos de 16 clips cada uno, tasa de aprendizaje 0,0002 con warmup de 600 pasos y decaimiento coseno, weight decay 0,1 y precisión mixta fp16 sobre una T4. Se descartaron clips de más de 30 segundos y transcripciones de más de 440 tokens. El autor documenta una progresión de experimentos: 6,7 horas de FLEURS ya redujeron el error de 88,27 a 29,02; añadir unas 37 horas de Kathbath lo llevó a 24,22; y añadir unas 75 horas de Kathbath (este modelo) lo situó en 22,68. Una segunda ejecución del mismo recetario dio 23,37, lo que indica cierta varianza entre entrenamientos.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) en hindi, con salida de texto con puntuación y dígitos.
- Transcripción de audio mono a 16 kHz de hasta 30 segundos por segmento.
- Manejo de texto con puntuación y números, aunque con debilidades documentadas en cifras.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni uso como agente.
- Capacidad multilingüe limitada al hindi: el ajuste se realizó solo sobre este idioma.
- No incluye modo thinking, visión ni audio más allá de la transcripción.
- Compatible con el pipeline `automatic-speech-recognition` de transformers y con endpoints compatibles.

## Casos de uso

- Transcripción de reuniones y entrevistas en hindi: el modelo convierte audio de hasta 30 segundos por segmento en texto con puntuación, adecuado para actas y resúmenes posteriores, gracias a su ventana de contexto de audio y a su bajo coste de inferencia en GPU de consumo.
- Subtitulado automático de vídeo en hindi: se segmenta el audio en clips de 30 segundos, se transcriben con el modelo y se sincronizan los subtítulos; la tasa de error del 22,68 % exige revisión humana, pero reduce drásticamente el trabajo manual frente al Whisper small original.
- Generación de transcripciones para corpus lingüísticos y anotación: útil en proyectos de investigación que necesitan pre-anotar audio hindi antes de la revisión humana, con la ventaja de que el modelo es pequeño y se puede ejecutar en local.
- Prototipado de asistentes de voz en hindi: al caber en una GPU T4 o incluso en un portátil, permite iterar rápidamente en demos de dictado o búsqueda por voz sin depender de APIs externas.
- Accesibilidad: transcripción de contenido audiovisual en hindi para personas con discapacidad auditiva, con un coste de infraestructura mínimo y licencia Apache 2.0 que permite uso comercial.
- Evaluación comparativa de fine-tunes: sirve como referencia metodológica para equipos que quieran replicar el proceso en otros idiomas de bajos recursos, dado que el autor documenta el recetario, los datos y la progresión de resultados.
- Preprocesado de datos para entrenamiento de modelos de lenguaje: transcripción masiva de audio hindi para construir datasets de texto, aceptando la necesidad de corrección posterior por la tasa de error.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 418 clips de prueba en hindi (80 minutos), con el modelo nunca entrenado sobre ellos. Menor es mejor.

| Metrica | Whisper small original | Este modelo |
|---|---|---|
| Palabras erróneas por 100, estricto | 88,27 | 22,68 |
| Palabras erróneas por 100, ignorando puntuación | 83,33 | 19,91 |
| Caracteres erróneos por 100, estricto | 50,09 | 8,79 |
| Caracteres erróneos por 100, ignorando puntuación | 49,44 | 8,16 |

Progresión del experimento (palabras erróneas por 100, estricto):

| Paso | Cambio | Resultado |
|---|---|---|
| Inicio | Whisper small original | 88,27 |
| 1 | 6,7 horas de FLEURS Hindi, tasa 1e-5 | 29,02 |
| 2 | Mismos datos, receta más agresiva (2e-4, warmup, coseno, weight decay) | 30,13 |
| 3 | Añadidas unas 37 horas de Kathbath | 24,22 |
| 4 | Añadidas unas 75 horas de Kathbath (este modelo) | 22,68 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 0,5 GB de pesos más overhead de activaciones; en la práctica, menos de 2 GB de VRAM para un clip de 30 segundos.
- GPU recomendadas: T4, RTX 3060, RTX 4090, A100 o H100; el modelo se entrenó en una única T4, lo que confirma que es viable en hardware modesto.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2-4 GB de VRAM; también puede ejecutarse en CPU para transcripciones puntuales.
- Opciones de despliegue: transformers (código de ejemplo del autor), vLLM no aplica directamente a Whisper, llama.cpp/Ollama no tienen soporte nativo de Whisper en este formato, TGI no disponible; alternativas prácticas son transformers con `pipeline("automatic-speech-recognition")` o `faster-whisper` si se convierte el modelo.
- Latencia y throughput: no disponibles en la información proporcionada; el autor solo indica que la velocidad es la misma que Whisper small original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | 241,7 M | 30 s por segmento | Hindi | Apache 2.0 | Hugging Face |
| openai/whisper-small | 244 M | 30 s por segmento | Multilingüe (incluye hindi) | Apache 2.0 | Hugging Face |
| openai/whisper-medium | 769 M | 30 s por segmento | Multilingüe | Apache 2.0 | Hugging Face |
| openai/whisper-large-v3 | 1.550 M | 30 s por segmento | Multilingüe | Apache 2.0 | Hugging Face |

Frente a Whisper small original, este modelo mejora la tasa de error en hindi de 88,27 a 22,68, con el mismo tamano y licencia. Frente a Whisper medium o large-v3, no hay datos de comparación publicados en la información disponible; en general los modelos mayores suelen rendir mejor en hindi, pero a costa de más VRAM y menor velocidad. No se dispone de comparaciones con fine-tunes específicos de hindi de otros autores.

## Limitaciones y advertencias

- Entrenado solo con personas leyendo en voz alta: llamadas telefónicas, conversaciones, ruido de fondo y múltiples hablantes están sin probar y probablemente rindan peor.
- Los números son un punto débil: confunde cifras (70 por 17) y a veces escribe números con letras cuando deberían ser dígitos.
- Nombres propios y palabras poco frecuentes suelen fallar por uno o dos caracteres.
- Los clips de más de 30 segundos deben cortarse previamente; es un límite de Whisper que este modelo no cambia.
- Sigue siendo un modelo pequeño: se espera aproximadamente una palabra de cada cinco necesite corrección, por lo que no es un producto terminado.
- El hindi tiene variantes ortográficas aceptadas (por ejemplo, हालाँकि frente a हालांकि, o आमतौर frente a आम तौर) y números en dígitos o letras; parte del error medido es estilo de escritura, no fallo de audición. El autor estima que unas 3 décimas partes del error del primer paso 4 se deben a estas diferencias.
- Sesgos conocidos: no documentados en la información proporcionada; al entrenarse solo con FLEURS y Kathbath, puede reflejar los sesgos de esos corpus.
- Riesgo de alucinación: no documentado explícitamente, pero es un riesgo inherente a los modelos de transcripción, especialmente en audio ruidoso o silencios.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Solo idioma hindi: no debe usarse para otros idiomas sin un nuevo ajuste.
- Varianza entre ejecuciones: dos entrenamientos con el mismo recetario dieron 23,37 y 22,68, lo que indica que los resultados pueden variar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soniparneet/whisper-small-hindi-finetune
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Kathbath: https://huggingface.co/datasets/ai4bharat/Kathbath
- Conjunto de prueba citado: https://huggingface.co/datasets/adalat-ai/fleurs-ro
- Paper de Whisper (OpenAI): https://arxiv.org/abs/2212.04356
