# Rotanak168/VoxPocket-V5

## Resumen

VoxPocket-V5 es un modelo de síntesis de voz (text-to-speech) especializado en jemer (khmer), desarrollado por Rotanak168 como espejo de copia de seguridad del modelo original de muyleanging. Se construye mediante ajuste fino (fine-tuning) del modelo base openbmb/VoxCPM1.5, un sistema TTS de aproximadamente 0.89B parámetros que opera a 44.1 kHz. El modelo resuelve el problema de la síntesis de voz de calidad en jemer, un idioma con escasa representación en sistemas TTS comerciales, y añade capacidades de clonación de voz, control de estilo emocional y mezcla de código jemer-inglés.

La relevancia del modelo radica en su enfoque de destilación: se entrena sobre discurso real de jemer combinado con habla sintética generada por VoxCPM2 (el modelo profesor de 2.38B parámetros), lo que permite obtener un modelo 2.7 veces más pequeño que supera a su profesor en la lectura de jemer según las métricas del autor. El modelo maneja tres modos de entrada: jemer puro, jemer con palabras en inglés intercaladas y inglés plano, además de aceptar descripciones de estilo entre paréntesis para modular la emoción de la voz generada.

Con 801.729.856 parámetros reales según los pesos safetensors y un repositorio de 13.2 GB, el modelo está publicado bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. La librería de inferencia es voxcpm y el pipeline declarado es text-to-speech.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VoxCPM (modelo TTS basado en el base openbmb/VoxCPM1.5); detalles internos de la arquitectura no disponibles |
| Parametros totales | 801.729.856 (0.89B segun la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS; la model card recomienda dividir texto largo en frases) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Jemer (km), ingles (en), y mezcla de codigo jemer-ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Frecuencia de muestreo | 44.1 kHz |
| Tamano del repositorio | 13.2 GB |
| Libreria de inferencia | voxcpm |
| Modelo base | openbmb/VoxCPM1.5 |
| Dataset de entrenamiento | muyleanging/VoxPocket-TTS-Khmer-Data-Preview |

## Arquitectura y entrenamiento

El modelo parte de openbmb/VoxCPM1.5, un sistema de síntesis de voz que el autor ajusta finamente sobre datos de jemer. No se dispone de detalles sobre la arquitectura interna del transformer subyacente (número de capas, dimensión de atención, mecanismo de decodificación), más allá de que la librería voxcpm gestiona la inferencia y que el modelo opera a 44.1 kHz. La model card menciona parámetros de generación como cfg_value (2.0 por defecto) e inference_timesteps (10 pasos), lo que sugiere un proceso de generación iterativo con clasificador libre de guía (classifier-free guidance).

El entrenamiento se realizó sobre 778.028 clips que suman aproximadamente 1.010 horas de audio único (1.247 horas contando discurso real duplicado). La composición del dataset incluye 237 horas de habla real de jemer con doble peso para preservar la naturalidad de las voces, unas 600 horas de habla sintética generada por VoxCPM2 (filtrada mediante reconocedor de voz con umbral de ≤15% de error de letra), de las cuales 340 horas son datos nuevos con estilos emocionales (susurro, enfado, alegría, sorpresa, tristeza), lectura larga multi-frase y frases en jemer con palabras en inglés. Además, se emplearon 157 horas de pares de clip de voz más estilo para permitir que una voz clonada cambie de tono. El entrenamiento continuó desde la versión anterior de VoxPocket durante una pasada completa adicional, con el checkpoint principal en el paso 30.000 y checkpoints alternativos en 35.000, 40.000 y 43.200 (final).

## Capacidades

- Síntesis de voz en jemer con una tasa de error de letra mediana del 3,7% en frases no vistas durante el entrenamiento (checkpoint principal, paso 30.000).
- Lectura de jemer mezclado con palabras en inglés y de inglés plano.
- Clonación de voz a partir de un clip de referencia corto (4-9 segundos) junto con la transcripción exacta de lo que se dice en el clip.
- Control de estilo emocional mediante descripciones entre paréntesis: susurro, enfado, alegría, sorpresa, tristeza, excitación, calma, tono serio de locutor de noticias.
- Diseño de voz sin clip de referencia, describiendo la voz en paréntesis (por ejemplo, "mujer joven, voz clara y brillante, tono alegre").
- Generación de audio a 44.1 kHz con streaming de baja latencia (64 ms hasta el primer sonido según el benchmark del autor en RTX 5090).
- Soporte de texto largo, aunque la model card recomienda dividir en frases para obtener el mejor resultado.
- No se menciona soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no aplica a un modelo TTS).

## Casos de uso

- **Atención al cliente automatizada en jemer**: el modelo puede generar respuestas de voz naturales en jemer para sistemas IVR o asistentes telefónicos, con la posibilidad de clonar la voz de un locutor corporativo concreto a partir de un clip de 4-9 segundos y aplicar un tono calmado o serio según el contexto de la llamada.
- **Audiolibros y contenido editorial en jemer**: gracias al control de estilo y a la lectura de párrafos multi-frase, se puede narrar contenido largo dividiendo el texto en frases y concatenando el audio, aplicando un tono de "locutor de noticias serio y claro" para contenido informativo.
- **Localización de vídeos y doblaje**: el soporte de mezcla de código jemer-inglés permite generar voces que pronuncian términos técnicos o marcas en inglés dentro de una frase en jemer, útil para tutoriales y contenido formativo donde abundan anglicismos.
- **Accesibilidad para personas con discapacidad visual**: conversión de texto digital en jemer a voz de alta calidad (44.1 kHz) para lectores de pantalla y aplicaciones de accesibilidad, con la posibilidad de elegir una voz clonada familiar para el usuario.
- **Contenido para redes sociales y podcasts**: generación rápida de voces con estilo emocional (alegre, sorprendido, susurro) para vídeos cortos y podcasts en jemer, sin necesidad de grabar un locutor, con un coste energético de 0,80 Wh por minuto de habla según el benchmark del autor.
- **Prototipado de asistentes de voz multilingües**: al aceptar inglés plano y jemer, el modelo sirve para construir prototipos de asistentes que alternan idiomas, útil en entornos educativos o turísticos en Camboya.
- **Investigación en TTS de bajos recursos**: el modelo y su dataset asociado permiten a investigadores estudiar técnicas de destilación de un modelo profesor (VoxCPM2, 2.38B) a un modelo estudiante (0.89B) para idiomas con pocos datos, con checkpoints intermedios publicados para comparación.

## Benchmarks y rendimiento

Los resultados publicados por el autor comparan VoxPocket con su versión anterior y con VoxCPM2 (2.38B) en 40 frases no vistas, usando el mismo clip de voz, cfg 2.0, 10 pasos y semilla 0, con un reconocedor de voz en jemer (seanghay/Qwen3-ASR-0.6B-Khmer) para contar errores de letra:

| 40 frases no vistas | Error mediano | Error medio | Frases con >10% de errores |
|---|---|---|---|
| VoxPocket (esta version) | 4,3% | 6,1% | 8 / 40 |
| VoxPocket (version anterior) | 6,6% | 7,2% | 10 / 40 |
| VoxCPM2 (2.38B) | 4,8% | 7,0% | 12 / 40 |

En una segunda máquina, el autor reporta 3,7% (paso 30.000) frente a 5,1% de la versión anterior. Los checkpoints alternativos obtienen 4,0% de error mediano (pasos 35.000, 40.000 y 43.200).

Rendimiento en 1× NVIDIA GeForce RTX 5090:

| Metrica | VoxPocket | VoxCPM2 |
|---|---|---|
| Parametros | 0,89B | 2,38B |
| Velocidad | 3,6× tiempo real | 2,7× |
| Tiempo hasta el primer sonido (streaming) | 64 ms | 77 ms |
| Memoria GPU pico (texto corto / largo) | 3,8 / 6,3 GB | 6,5 / 8,9 GB |
| Potencia GPU durante el habla | 173 W | 205 W |
| Energia por minuto de habla | 0,80 Wh | 1,29 Wh |
| RAM de CPU | 1,9 GB | 3,1 GB |

En lectura de texto largo en una sola pasada, el autor indica que esta versión mejora en párrafos cortos (hasta ~3 frases) pero sigue cometiendo errores en párrafos muy largos (450+ caracteres), donde VoxCPM2 es mejor.

## Requisitos de hardware

- **VRAM estimada para inferencia**: 3,8 GB para texto corto y 6,3 GB para texto largo en el benchmark del autor (RTX 5090), con un pico de memoria GPU de 6,3 GB en el peor caso reportado.
- **GPU recomendadas**: NVIDIA RTX 5090 según el benchmark publicado; por el tamaño del modelo (0,89B) y la VRAM reportada, cabe en GPUs de consumo con 8 GB o más de VRAM, aunque no se han publicado pruebas en otras GPU concretas.
- **Cabe en GPU de consumo**: sí, según los datos de memoria reportados (3,8-6,3 GB de VRAM), aunque no se especifican modelos concretos más allá de la RTX 5090.
- **RAM de CPU**: 1,9 GB según el benchmark del autor.
- **Opciones de despliegue**: la librería oficial es voxcpm (con VoxCPM.from_pretrained y el parámetro load_denoiser=False); no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- **Latencia y throughput**: 64 ms hasta el primer sonido en streaming y 3,6× tiempo real en RTX 5090; no se dispone de datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Error mediano (jemer) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoxPocket-V5 | 0,89B | km, en | 4,3% (benchmark del autor) | Apache 2.0 | Hugging Face |
| VoxCPM2 | 2,38B | No disponible en la informacion | 4,8% (benchmark del autor) | No disponible en la informacion | Modelo profesor citado por el autor |
| VoxPocket (version anterior) | No disponible | km, en | 6,6% (benchmark del autor) | Apache 2.0 | Hugging Face (version previa) |

No se dispone de información sobre otros modelos TTS comparables en jemer en la documentación proporcionada.

## Limitaciones y advertencias

- **Texto largo**: en párrafos de 450+ caracteres el modelo comete numerosos errores de lectura; la model card recomienda dividir el texto en frases y concatenar el audio.
- **Palabras duplicadas**: el signo jemer de repetición (ៗ) debe escribirse desarrollado (por ejemplo, ភ្លាមភ្លាម) o dejarse expandir por el paso de texto previo.
- **Clips de referencia**: la clonación de voz requiere clips cortos (4-9 segundos), limpios y con la transcripción exacta de lo que se dice en ellos.
- **Riesgo de alucinación en la transcripción**: el modelo puede generar audio que no coincide exactamente con el texto de entrada, especialmente en frases largas, como indican las métricas de error de letra (4,3% mediano, 6,1% medio en el benchmark).
- **Sesgos**: no se documentan sesgos específicos de género, acento o dialecto en la información disponible; el dataset se compone de habla real y sintética filtrada por reconocedor, lo que puede introducir sesgos del modelo profesor VoxCPM2.
- **Restricciones de licencia**: licencia Apache 2.0, que permite uso comercial; sin embargo, el modelo es un espejo de copia del original de muyleanging, por lo que conviene verificar la licencia y atribución del modelo original.
- **Idiomas**: solo jemer e inglés; no se garantiza calidad en otros idiomas ni en variantes dialectales del jemer.
- **Producción**: no se han publicado pruebas de robustez en dominios ruidosos, voces infantiles o acentos regionales; el benchmark se limita a 40 frases y una GPU concreta (RTX 5090).
- **Dependencia del reconocedor**: las métricas de calidad se basan en un reconocedor ASR concreto (Qwen3-ASR-0.6B-Khmer), lo que puede introducir sesgo en la evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rotanak168/VoxPocket-V5
- Modelo original (espejo): https://huggingface.co/muyleanging/VoxPocket-TTS-Khmer
- Demo en Spaces: https://huggingface.co/spaces/muyleanging/VoxPocket-TTS-Demo
- Modelo base: https://huggingface.co/openbmb/VoxCPM1.5
- Dataset de entrenamiento: https://huggingface.co/datasets/muyleanging/VoxPocket-TTS-Khmer-Data-Preview
- Reconocedor ASR usado en la evaluacion: https://huggingface.co/seanghay/Qwen3-ASR-0.6B-Khmer
