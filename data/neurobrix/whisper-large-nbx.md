# Neurobrix/whisper-large-nbx

## Resumen

`Neurobrix/whisper-large-nbx` es un ajuste fino (finetune) del modelo `openai/whisper-large` de OpenAI, publicado por Neurobrix y orientado a reconocimiento automático del habla (ASR) con inferencia local. Se distribuye dentro del ecosistema propietario de Neurobrix (librería `neurobrix`, formato de pesos `nbx`) con kernels Triton, lo que lo posiciona como una alternativa de despliegue on-premise frente a las implementaciones estándar de Whisper en PyTorch o CTranslate2.

El modelo hereda la arquitectura encoder-decoder transformer de Whisper large, pensada para transcripción multilingüe y traducción de voz. Su interés práctico radica en la combinación de una base ampliamente validada (Whisper large) con un runtime optimizado para ejecución local, lo que reduce la dependencia de infraestructura cloud en pipelines de transcripción.

El repositorio ocupa 25,5 GB, coherente con pesos en precisión alta del modelo base, y requiere aceptar condiciones de acceso (gated) en Hugging Face antes de la descarga. La información pública disponible es limitada: no se detallan idiomas soportados, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (heredada de openai/whisper-large) |
| Parametros totales | no disponible (el modelo base Whisper large tiene aproximadamente 1.550 millones, dato no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper large trabaja con ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | formato propietario `nbx` (librería `neurobrix`) |

## Arquitectura y entrenamiento

El modelo es un finetune de `openai/whisper-large`, que emplea una arquitectura encoder-decoder basada en transformer: el encoder procesa espectrogramas log-Mel de audio y el decoder genera tokens de texto de forma autorregresiva. Whisper large está diseñado para transcripción multilingüe, identificación de idioma y traducción de voz a texto.

Neurobrix añade sobre esta base un stack de inferencia propio con kernels Triton y el formato `nbx`, orientado a ejecución local. No se ha publicado información sobre el dataset de ajuste fino, el número de tokens de entrenamiento, la composición de los datos ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas del finetune más allá del runtime y el formato de pesos.

## Capacidades

- Reconocimiento automático del habla (ASR): transcripción de audio a texto, pipeline declarado en Hugging Face.
- Herencia de las capacidades de Whisper large: detección de idioma y traducción de voz, sujetas a verificación en este finetune concreto.
- Inferencia local mediante kernels Triton y el runtime `neurobrix`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica (modelo de ASR).
- Capacidades multilingües: no disponibles en la ficha, aunque el modelo base las soporta.
- Capacidades especiales (modo thinking, visión, audio adicional): no disponibles.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo convierte grabaciones de audio en texto para generar resúmenes posteriores; su naturaleza encoder-decoder y la ventana de 30 segundos de Whisper permiten procesar reuniones largas por segmentos.
- Subtitulado de video: generación de subtítulos automáticos en pipelines de postproducción, ejecutando la inferencia en local para evitar el envío de material confidencial a servicios en la nube.
- Dictado médico o legal: transcripción de notas de voz en entornos con requisitos de privacidad, aprovechando el despliegue on-premise que habilita el runtime `neurobrix`.
- Atencion al cliente con analisis de llamadas: transcripción masiva de grabaciones de call center para control de calidad y analítica, con coste marginal reducido al ejecutarse en hardware propio.
- Indexacion y busqueda de audio: convertir archivos de audio en texto para alimentar motores de búsqueda o sistemas RAG sobre contenido hablado.
- Accesibilidad: generación de transcripciones en tiempo casi real para personas con discapacidad auditiva en entornos controlados con GPU local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha; el repo ocupa 25,5 GB, por lo que la inferencia en precisión alta probablemente requiera GPUs con al menos 24-40 GB de VRAM, aunque no se confirma.
- GPU recomendadas: no disponible; por el tamano del repositorio, cabria esperar A100, H100 o GPUs de gama alta con suficiente memoria.
- Cabe en consumer GPU: no confirmado; una RTX 4090 (24 GB) podria ser insuficiente en precisión alta si los pesos superan esa cifra.
- Opciones de despliegue: runtime `neurobrix` con kernels Triton (opción nativa); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Disponibilidad |
|---|---|---|---|---|---|
| Neurobrix/whisper-large-nbx | no disponible (base ~1.550 M) | no disponible (ventanas de 30 s) | Apache 2.0 | runtime `neurobrix` (Triton), local | gated en Hugging Face |
| openai/whisper-large | ~1.550 M | ventanas de 30 s | Apache 2.0 (en la version original de OpenAI) | PyTorch, Transformers, CTranslate2 | publico |
| openai/whisper-large-v3 | ~1.550 M | ventanas de 30 s | Apache 2.0 | PyTorch, Transformers, CTranslate2 | publico |

La ventaja diferencial del modelo de Neurobrix es el runtime local con Triton y el formato `nbx`, frente a la disponibilidad universal y el ecosistema de herramientas de las versiones oficiales de Whisper. No hay datos de rendimiento para comparar calidad de transcripcion.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga, lo que puede complicar la automatizacion de pipelines.
- Ecosistema propietario: el formato `nbx` y la librería `neurobrix` limitan la portabilidad; no se documenta compatibilidad con Transformers, CTranslate2, vLLM o llama.cpp.
- Idiomas no documentados: aunque el modelo base es multilingüe, no se confirma el comportamiento del finetune en idiomas distintos del ingles.
- Riesgo de alucinacion: como todos los modelos de ASR basados en Whisper, puede generar texto plausible en segmentos de silencio o audio degradado.
- Sesgos: no se han documentado evaluaciones de sesgo del finetune; hereda los sesgos del modelo base.
- Datos de entrenamiento desconocidos: sin información sobre el dataset de ajuste, no es posible evaluar deriva respecto al modelo original.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse qué condiciones adicionales impone el acceso gated y el uso del runtime `neurobrix`.
- Para produccion: al no haber benchmarks publicados ni latencias documentadas, es necesaria una evaluacion propia antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/whisper-large-nbx
- Modelo base: https://huggingface.co/openai/whisper-large
