# Trinityslide/trinityslide-naija-small

## Resumen
`Trinityslide/trinityslide-naija-small` es un modelo de reconocimiento automático del habla (ASR) derivado de Whisper small de OpenAI, ajustado para inglés con acento nigeriano y convertido al formato ggml para su uso con whisper.cpp. Lo publica Trinityslide como módulo opcional de voz con acento nigeriano, y su origen es el fine-tune `AllehellA/whisper-small-nigerian-en`, sobre el que únicamente se ha aplicado cuantización a q5_1 sin modificar los pesos más allá de esa reducción.

El modelo resuelve un problema concreto: el reconocimiento de habla nigeriana ingiriés, que el Whisper base en inglés reconoce con tasas de error elevadas por las particularidades fonéticas y léxicas del acento. Según el autor, en una prueba rápida con 47 clips con acento nigeriano el word error rate (WER) baja al 5,1 % frente al 28,2 % de `base.en`, aunque se advierte de que esos clips podrían solaparse con los datos de entrenamiento originales.

Es relevante ahora por su despliegue ligero (repositorio de 0,2 GB en ggml q5_1) y su compatibilidad directa con whisper.cpp, lo que permite ejecutarlo en CPU o GPU modestas sin infraestructura de inferencia compleja, dentro de un marco de licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper small (encoder-decoder transformer de ASR) |
| Parametros totales | no disponible (nombre "small"; el tamaño exacto no se declara en la información disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper small usa ventanas de audio de 30 segundos, según la arquitectura base; dato no declarado en la ficha) |
| Tipos de cuantizacion | q5_1 (ggml) |
| Idiomas soportados | Inglés (en), con especialización en inglés nigeriano |
| Licencia | Apache-2.0 |
| Formato de pesos | ggml (formato heredado de whisper.cpp) |

## Arquitectura y entrenamiento
El modelo es un Whisper small, es decir, una arquitectura transformer de tipo encoder-decoder entrenada para transcripción de audio (ASR). Parte de `AllehellA/whisper-small-nigerian-en`, un fine-tune de OpenAI Whisper small (MIT) sobre datos de inglés nigeriano; la model card no detalla el número de tokens, la composición del dataset ni el uso de técnicas de alineación como RLHF o DPO.

Trinityslide realizó exclusivamente la conversión a ggml mediante `convert-h5-to-ggml.py` de whisper.cpp y la cuantización a q5_1 con `whisper-quantize`. No se modificó ningún peso más allá de esa cuantización. La innovación práctica, por tanto, no está en la arquitectura (semántica Whisper estándar) sino en la especialización del habla nigeriana y en el empaquetado ggml listo para whisper.cpp.

## Capacidades
- Transcripción de voz a texto en inglés con acento nigeriano.
- Inferencia local con whisper.cpp (CPU/GPU) en formato ggml cuantizado.
- Uso como módulo opcional de voz ("Nigerian Accent") dentro de Trinityslide.
- Reconocimiento de habla de uso general en inglés, heredado del Whisper small base.
- No se declara soporte de tool calling, agentes, visión ni modos de razonamiento en la información disponible.
- No se declara capacidad multilingüe más allá del inglés.

## Casos de uso
- **Transcripción de llamadas de atención al cliente con acento nigeriano**: permite convertir grabaciones con elevado acento local a texto con un WER medido del 5,1 % en la prueba del autor, útil para centros de soporte que atienden a usuarios nigerianos.
- **Subtitulado de contenido audiovisual local**: integración en pipelines con whisper.cpp para generar subtítulos en inglés de vídeos y podcasts grabados por hablantes nigerianos.
- **Análisis de reuniones y entrevistas**: transcripción offline en entornos con privacidad estricta, ejecutando el modelo ggml en CPU sin subir el audio a la nube.
- **Módulo de voz para asistentes internos**: alojado como "Nigerian Accent" dentro de Trinityslide, sirve para alimentar interfaces de voz que necesiten reconocer hablantes nigerianos.
- **Generación de datasets de ASR**: transcripción masiva de audio nigeriano para construir corpus etiquetados o realizar anotaciones a bajo coste.
- **Procesamiento en dispositivos de borde**: su tamaño cuantizado (repositorio de 0,2 GB en q5_1) permite desplegarlo en portátiles, Raspberry Pi o mini-PCs sin GPU dedicada para tareas de transcripción puntual.

## Benchmarks y rendimiento
Datos publicados por el autor en la model card para una prueba rápida con 47 clips con acento nigeriano:

| Metrica | trinityslide-naija-small (q5_1) | Whisper base.en | Mejora relativa |
|---|---|---|---|
| Word error rate (WER) | 5,1 % | 28,2 % | −23,1 puntos (~82 % de reducción) |

Nota: el propio autor advierte de que los clips de prueba podrían solaparse con los datos de entrenamiento originales, por lo que la cifra debe interpretarse con cautela. No se han publicado otros resultados (MMLU, HumanEval, GSM8K u otros) en la información disponible; tampoco se aportan datos numéricos de comparación frente a `AllehellA/whisper-small-nigerian-en` sin cuantizar.

## Requisitos de hardware
- **VRAM estimada**: no declarada explícitamente; por el tamaño del repositorio (0,2 GB en q5_1) se trata de un modelo apto para tarjetas de baja capacidad. El tamaño exacto de memoria en ejecución no está disponible en la ficha.
- **GPU recomendadas**: el autor no indica ninguna; por su volumen (hasta cientos de MB en ggml) funciona en GPU consumer como RTX 3050, RTX 4060 o superiores, y también en CPU.
- **Cabe en GPU consumer**: sí, por tamaño del repositorio y formato ggml; las GPU concretas no aparecen en la ficha.
- **Opciones de despliegue**: whisper.cpp (formato nativo ggml, con `whisper-quantize`), y cualquier herramienta compatible con modelos ggml/Whisper, como `whisper.cpp` CLI o bindings. No se mencionan vLLM, TGI ni Ollama (no aplican o no se han probado).
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Rendimiento (WER prueba nigeriana) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `trinityslide-naija-small` (q5_1) | no disponible ("small") | ventana estándar Whisper small | 5,1 % | Apache-2.0 | Hugging Face (ggml) |
| `AllehellA/whisper-small-nigerian-en` | no disponible ("small") | ventana estándar Whisper small | no disponible | Apache-2.0 | Hugging Face |
| Whisper base.en (OpenAI) | no disponible ("base") | ventana estándar Whisper base | 28,2 % | MIT | Hugging Face / OpenAI |

Limitaciones de la comparativa: la información disponible no aporta métricas de `AllehellA/whisper-small-nigerian-en` sin cuantizar ni de otros fine-tunes nigerianos, por lo que solo puede establecerse la comparación de WER frente a `base.en` documentada por el autor.

## Limitaciones y advertencias
- El WER del 5,1 % proviene de solo 47 clips y podría estar sesgado por solapamiento con los datos de entrenamiento; no es un benchmark independiente.
- Es un modelo ajustado al inglés nigeriano; los resultados en otros acentos del inglés o en otros idiomas podrían degradarse.
- Al ser un Whisper small cuantizado a q5_1, se espera una pérdida leve de precisión respecto a la versión sin cuantizar, aunque el autor no cuantifica la diferencia.
- Licencia Apache-2.0: permite uso comercial con atribución y aviso de cambios; el fine-tune base hereda además la licencia MIT de Whisper de OpenAI, que debe respetarse.
- El modelo no ofrece verificación de extremo a extremo de extremo (no hay datos de calibración o dominios de uso). No se documentan sesgos específicos, pero Whisper puede alucinar texto en audios con ruido o silencios prolongados.
- Repositorio recién creado y actualizado (2026-12-26) con 0 descargas y 0 likes: escasa validación comunitaria.
- No se declara pipeline en los metadatos de Hugging Face, lo que puede complicar la carga automática mediante `transformers`.

## Enlaces
- Hugging Face: https://huggingface.co/Trinityslide/trinityslide-naija-small
- Modelo base: `AllehellA/whisper-small-nigerian-en` (referenciado en la model card; enlace directo no disponible en la información proporcionada)
- whisper.cpp (repositorio de referencia implicado por herramientas `convert-h5-to-ggml.py` y `whisper-quantize`): no se proporciona enlace en la información disponible
