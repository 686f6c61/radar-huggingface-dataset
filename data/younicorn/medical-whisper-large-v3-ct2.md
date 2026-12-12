# Younicorn/Medical-Whisper-Large-v3-CT2

## Resumen

Medical-Whisper-Large-v3-CT2 es una conversión a formato CTranslate2 del modelo Na0s/Medical-Whisper-Large-v3, un fine-tuning de Whisper Large v3 orientado al dominio médico. El modelo lo publica el usuario Younicorn y no introduce entrenamiento nuevo: su aportación es empaquetar los pesos del modelo base en dos variantes de precisión almacenadas (`float16` e `int8_float16`) optimizadas para el motor de inferencia CTranslate2, lo que facilita el despliegue en CPU y GPU con selección del tipo de cómputo en el momento de la carga.

La relevancia práctica está en el rendimiento de despliegue: el repositorio ocupa 4,6 GB y ofrece una variante `float16` de 3.090 MB y otra `int8_float16` de 1.554 MB, aproximadamente la mitad de descarga y de memoria. Esto permite servir reconocimiento de voz médico en infraestructura modesta sin renunciar al modelo base de Whisper Large v3, cuya arquitectura transformer encoder-decoder de aproximadamente 1.550 millones de parámetros es la referencia para transcripción multilingüe de alta calidad.

Al ser una conversión de formato, hereda las capacidades y limitaciones del modelo base (transcripción, traducción de voz, detección de idioma y marcas de tiempo), pero no se documentan en la información disponible datos sobre el corpus médico de fine-tuning, los idiomas efectivamente cubiertos ni métricas de error de transcripción en dominio clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Large v3), convertido a CTranslate2 |
| Parametros totales | no disponible (el modelo base Whisper Large v3 tiene aproximadamente 1.550 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper Large v3 procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | Almacenados: `float16`, `int8_float16`. Cargables desde `float16/`: float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (int16 para CPU Intel). Desde `int8_float16/`: tipos int8 |
| Idiomas soportados | no disponible (el modelo base es multilingüe; la cobertura efectiva tras el fine-tuning médico no se documenta) |
| Licencia | apache-2.0 |
| Formato de pesos | CTranslate2 (modelos binarios del motor, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La ficha corresponde a una conversión, no a un entrenamiento. El modelo base Na0s/Medical-Whisper-Large-v3 es un fine-tuning de Whisper Large v3, un transformer encoder-decoder con atención multi-cabeza estándar que procesa espectrogramas Mel de audio en ventanas de 30 segundos y genera tokens de texto de forma autorregresiva, con tokens especiales para detección de idioma, transcripción, traducción y marcas de tiempo. La conversión a CTranslate2 reescribe los pesos y el grafo para inferencia optimizada, con soporte de cuantización en carga y ejecución en CPU y CUDA.

No se dispone de información sobre el corpus médico empleado en el fine-tuning, el número de horas de audio, la composición del dataset ni si se aplicaron técnicas de ajuste adicionales como LoRA o RLHF. Tampoco se documentan innovaciones técnicas propias más allá de las del motor CTranslate2 (cuantización dinámica y estática, ejecución en CPU con instrucciones vectoriales y soporte de GPU CUDA).

## Capacidades

- Transcripción de voz a texto en dominio médico, heredada del fine-tuning del modelo base.
- Traducción de voz a texto entre idiomas, capacidad nativa de Whisper Large v3.
- Detección automática de idioma en el audio de entrada.
- Generación de marcas de tiempo a nivel de segmento.
- Procesamiento por ventanas de 30 segundos con posibilidad de encadenar segmentos para audios más largos.
- Inferencia en CPU y GPU con selección del tipo de cómputo en la carga del modelo.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento extendido; no aplica a un modelo de reconocimiento de voz.

## Casos de uso

- Transcripción de consultas clínicas: el modelo convierte grabaciones de voz de visitas médicas en texto estructurado, aprovechando el fine-tuning en dominio sanitario del modelo base y la ventana de 30 segundos por segmento para audios de duración arbitraria mediante encadenamiento.
- Dictado de informes médicos: integrado en un flujo de escritorio o servidor, el modelo transcribe dictados de profesionales sanitarios y reduce el tiempo de documentación clínica; la variante `int8_float16` permite ejecución en portátiles sin GPU.
- Generación de subtítulos para telemedicina: transcripción en tiempo casi real de videoconsultas con marcas de tiempo, desplegando el modelo en CTranslate2 sobre CPU de servidor para evitar costes de GPU.
- Archivado y búsqueda de audio clínico: transcripción por lotes de grabaciones históricas para indexación y búsqueda textual; el formato CTranslate2 con cuantización int8 reduce el coste por hora de audio procesada.
- Investigación clínica: transcripción de entrevistas y grupos focales con participantes, con la ventaja de que el modelo base está ajustado a vocabulario médico y la licencia Apache 2.0 permite uso académico y comercial sin restricciones adicionales.
- Despliegue en entornos con recursos limitados: la variante `int8_float16` (1.554 MB) permite servir el modelo en dispositivos edge o contenedores pequeños, útil para clínicas sin infraestructura GPU.
- Traducción de audio médico multilingüe: para documentación de pacientes en distintos idiomas, usando la capacidad de traducción de voz nativa de Whisper Large v3, aunque la cobertura idiomática tras el fine-tuning no está documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la variante `float16/` ocupa 3.090 MB en disco y requiere aproximadamente 3-4 GB de memoria al cargar; la variante `int8_float16/` ocupa 1.554 MB y requiere aproximadamente 1,5-2 GB.
- GPU recomendadas: cualquier GPU CUDA con al menos 4 GB de VRAM para `float16` (GTX 1650, RTX 3050, T4) y al menos 2 GB para `int8_float16`; para lotes grandes o mayor throughput, A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 4 GB o más; la variante int8 cabe incluso en iGPU y en CPU.
- Opciones de despliegue: CTranslate2 (librería Python `ctranslate2`), servidor de inferencia de CTranslate2, y frameworks que lo integren (por ejemplo, faster-whisper). No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware y del tipo de cómputo elegido en la carga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Medical-Whisper-Large-v3-CT2 (este) | aprox. 1.550 M (heredados) | ventanas de 30 s de audio | CTranslate2 | Apache 2.0 | Conversión optimizada para CPU/GPU, dos variantes de precisión |
| Na0s/Medical-Whisper-Large-v3 | aprox. 1.550 M | ventanas de 30 s de audio | safetensors (transformers) | no disponible en la información | Modelo base sin convertir; requiere transformers y más memoria |
| openai/whisper-large-v3 | aprox. 1.550 M | ventanas de 30 s de audio | safetensors, GGUF (comunidad) | Apache 2.0 | Referencia generalista sin fine-tuning médico |
| faster-whisper (implementación) | según modelo | ventanas de 30 s de audio | CTranslate2 | MIT (código) | Motor que consume conversiones como esta; no es un modelo |

## Limitaciones y advertencias

- Es una conversión de formato: no aporta mejoras de precisión respecto al modelo base Na0s/Medical-Whisper-Large-v3; cualquier error de transcripción del base se hereda.
- No se documenta el corpus médico de fine-tuning ni la cobertura idiomática efectiva; el rendimiento en idiomas distintos del inglés o del español puede degradarse sin que haya métricas públicas.
- Riesgo de alucinación en audio con ruido, silencios largos o solapamiento de hablantes, comportamiento conocido en la familia Whisper; en contexto clínico esto puede generar texto plausible pero incorrecto.
- No apto como dispositivo médico ni para diagnóstico autónomo sin revisión humana; la licencia Apache 2.0 permite uso comercial, pero no exime de las obligaciones regulatorias sanitarias (MDR, HIPAA, RGPD) aplicables.
- La ventana de 30 segundos obliga a segmentar audios largos, lo que puede introducir errores en las fronteras de segmento.
- El formato CTranslate2 limita el ecosistema de herramientas: no se puede cargar con transformers, vLLM ni llama.cpp, y requiere convertir de nuevo si se necesita otro runtime.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria ni issues reportados.
- La fecha de creación indicada (2026-12-12) es futura respecto a la información habitual de publicación; conviene verificar la integridad del repositorio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/Medical-Whisper-Large-v3-CT2
- Modelo base: https://huggingface.co/Na0s/Medical-Whisper-Large-v3
- Whisper Large v3 original: https://huggingface.co/openai/whisper-large-v3
- CTranslate2 (repositorio): https://github.com/OpenNMT/CTranslate2
- faster-whisper (motor compatible): https://github.com/SYSTRAN/faster-whisper
