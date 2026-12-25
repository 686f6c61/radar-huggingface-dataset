# OpenFormosa/BlueMagpie-TTS-v2

## Resumen

BlueMagpie-TTS-v2 es un modelo de síntesis de voz (text-to-speech) desarrollado por OpenFormosa, orientado al chino mandarín de Taiwán, el hokkien taiwanés y el inglés, con soporte explícito de code-switching entre estas lenguas. El modelo se distribuye en Hugging Face bajo licencia Apache 2.0, con pesos en PyTorch y exportación a ONNX, y un tamaño de repositorio de 4,1 GB.

La propuesta diferencial es la síntesis controlable mediante flow matching y la cobertura de variedades lingüísticas poco representadas en los TTS comerciales, como el hokkien taiwanés (código `nan`). El acceso está restringido (gated): es necesario aceptar las condiciones en la página del repositorio antes de descargar los pesos.

Con 867 descargas y 40 likes en el momento de la consulta, el modelo se posiciona como una alternativa abierta para aplicaciones de voz en contextos taiwaneses y para investigación en code-switching, aunque la información pública disponible sobre arquitectura interna, número de parámetros y benchmarks es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching para TTS (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (exportacion ONNX disponible; cuantizaciones concretas no especificadas) |
| Idiomas soportados | zh (mandarin de Taiwan), en, nan (hokkien taiwanes) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch y ONNX |

## Arquitectura y entrenamiento

El modelo emplea flow matching como paradigma generativo para la síntesis de voz, según las etiquetas del repositorio (`flow-matching`, `controllable-tts`). No se dispone de información pública sobre el backbone concreto (difusión, transformer o híbrido), el número de parámetros, la duración del audio de entrenamiento, la composición del dataset ni si se aplicaron etapas de ajuste fino con preferencias o RLHF.

La característica técnica destacada es el entrenamiento orientado a code-switching entre mandarín de Taiwán, hokkien taiwanés e inglés, junto con controlabilidad de la síntesis. No se han detallado en la información disponible innovaciones adicionales como decodificación especulativa, atención lineal o mecanismos de streaming.

## Capacidades

- Síntesis de voz (text-to-speech) en mandarín de Taiwán, hokkien taiwanés e inglés.
- Code-switching intra-frase entre las tres lenguas soportadas.
- TTS controlable (parámetros de control concretos no especificados en la información disponible).
- Exportación a ONNX para despliegue en entornos sin PyTorch o con requisitos de portabilidad.
- No consta soporte de tool calling, agentes, visión, audio de entrada (ASR) ni modo de razonamiento extendido.

## Casos de uso

- Atención al cliente en Taiwán: el modelo puede generar respuestas de voz en mandarín de Taiwán y cambiar a hokkien taiwanés cuando el usuario lo haga, algo relevante para segmentos de población mayores que usan predominantemente hokkien.
- Locución para medios y contenidos digitales: generación de narraciones en mandarín de Taiwán con inserción natural de términos en inglés, habitual en contextos tecnológicos y corporativos.
- Sistemas de megafonía y transporte público: síntesis de anuncios bilingües mandarín-inglés y avisos en hokkien para estaciones y aeropuertos.
- Accesibilidad y lectura de pantalla: conversión de texto a voz para usuarios con discapacidad visual en las tres lenguas soportadas, con la ventaja de cubrir hokkien taiwanés, ausente en la mayoría de TTS comerciales.
- Investigación en code-switching: banco de pruebas abierto (Apache 2.0) para estudiar síntesis con alternancia de lenguas, evaluación de naturalidad en cambios de idioma y comparación con modelos multilingües genéricos.
- Integración en plataformas de e-learning: generación de material didáctico en inglés con apoyo en mandarín para explicaciones, útil en programas de inmersión lingüística.
- Despliegue en dispositivos con ONNX Runtime: exportación ONNX permite integrar el modelo en aplicaciones locales con requisitos de portabilidad, sin depender de PyTorch en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el número de parámetros no consta; el repositorio ocupa 4,1 GB, lo que da una cota superior orientativa del peso en disco, pero no permite derivar VRAM con precisión).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del repositorio (4,1 GB) sugiere que el modelo podría caber en GPUs de consumo con 8-12 GB en precisión reducida, pero no hay datos oficiales que lo confirmen.
- Opciones de despliegue: PyTorch (librería declarada) y ONNX; no consta soporte oficial de vLLM, llama.cpp, Ollama ni TGI (son modelos de texto y no aplican directamente a TTS).
- Latencia y throughput: no disponible.
- Nota: el acceso está restringido (gated), por lo que la descarga requiere aceptar las condiciones en Hugging Face.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BlueMagpie-TTS-v2 | no disponible | no disponible | zh, en, nan | Apache 2.0 | Hugging Face (gated) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos sobre modelos TTS comparables (parámetros, benchmarks o licencias), por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Acceso restringido: los pesos requieren aceptar condiciones en Hugging Face; esto condiciona la reproducibilidad y la automatización de descargas.
- Idiomas limitados a zh (Taiwán), en y nan; no consta soporte de otras variedades del chino (mandarín continental, cantonés) ni de otras lenguas.
- No hay benchmarks públicos: la calidad de síntesis, naturalidad y robustez ante texto fuera de dominio no están cuantificadas en la información disponible.
- Riesgo de artefactos en code-switching: la alternancia de lenguas es una capacidad declarada, pero sin métricas públicas de evaluación no puede garantizarse su estabilidad en producción.
- Sesgos: no se ha documentado la composición del dataset de entrenamiento, por lo que no pueden evaluarse sesgos de hablante, género, edad o acento.
- Licencia Apache 2.0: permite uso comercial con atribución y sin obligación de compartir derivados, pero conviene revisar las condiciones adicionales del acceso gated en el repositorio.
- Uso responsable: al ser un TTS, existe riesgo de suplantación de voz y deepfakes; no consta en la información disponible una política explícita de uso aceptable más allá del acceso gated.
- Tamaño del repositorio (4,1 GB): hay que prever espacio en disco y ancho de banda para la descarga y el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/OpenFormosa/BlueMagpie-TTS-v2
- Repositorio de código, paper o demo: no disponible en la información proporcionada.
