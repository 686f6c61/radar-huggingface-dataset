# zealerx/emotion2vec_plus_large-mlx

## Resumen

emotion2vec_plus_large-mlx es una conversión al framework MLX de Apple Silicon del modelo emotion2vec+ large, un sistema de reconocimiento de emociones en el habla (speech emotion recognition) desarrollado originalmente por Ziyang Ma et al. y distribuido a través de FunASR (Alibaba). El modelo clasifica audio de voz en 9 categorías emocionales y está pensado para tareas de clasificación de audio, no para generación de texto. La conversión, realizada por el usuario zealerx mediante su herramienta speech-mlx, permite ejecutar la inferencia sin PyTorch, aprovechando la aceleración nativa de los chips Apple M-series.

La relevancia de esta ficha radica en que se trata de un artefacto de conversión de formato más que de un modelo nuevo: mantiene los pesos, la arquitectura y el comportamiento del original, pero cambia el runtime. El autor reporta una paridad numérica muy alta con la implementación de referencia de FunASR (diferencias de hasta 5,5e-7 en las puntuaciones y la misma etiqueta top-1 sobre el mismo audio a 16 kHz), lo que lo convierte en una alternativa práctica para desarrolladores que trabajan en macOS y quieren evitar la dependencia de PyTorch.

El repositorio ocupa 0,6 GB y está bajo la licencia funasr-model-license del modelo original. La información pública disponible es escasa: no se detallan parámetros, contexto, datasets de entrenamiento ni benchmarks más allá de la mencionada prueba de paridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | emotion2vec+ large (data2vec 2.0), convertido a MLX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación de audio, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasificación de emoción, potencialmente independiente del idioma) |
| Licencia | funasr-model-license (other) |
| Formato de pesos | MLX (repositorio de 0,6 GB); el modelo base usa safetensors/PyTorch |
| Tarea | Clasificación de audio: reconocimiento de emoción en habla (9 clases) |
| Entrada | Audio a 16 kHz |
| Framework | MLX (Apple Silicon) |
| Modelo base | emotion2vec/emotion2vec_plus_large |

## Arquitectura y entrenamiento

El modelo base emotion2vec+ large se construye sobre la arquitectura data2vec 2.0, un enfoque de aprendizaje autosupervisado que predice representaciones latentes enmascaradas en lugar de tokens discretos, aplicado aquí al dominio del audio de habla. La variante "plus" y el tamaño "large" corresponden a la configuración de mayor capacidad de la familia emotion2vec, orientada a la clasificación de emociones a nivel de utterance. La conversión a MLX replica la topología de la red en el framework de Apple, de modo que la inferencia se ejecuta íntegramente sobre Metal sin intervención de PyTorch.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de ajuste fino supervisado o preferencias. El autor únicamente documenta una prueba de paridad frente a FunASR sobre audio a 16 kHz, con desviaciones máximas de 5,5e-7 en las puntuaciones y coincidencia en la etiqueta top-1, lo que sugiere una fidelidad numérica prácticamente exacta respecto al modelo original.

## Capacidades

- Reconocimiento de emociones en el habla con 9 clases de salida (clasificación de audio).
- Devuelve puntuaciones por clase mediante el método `scores()` de la API de speech-mlx.
- Inferencia nativa en Apple Silicon a través de MLX, sin dependencia de PyTorch.
- Ejecución sobre audio a 16 kHz.
- No es un modelo generativo: no produce texto, código ni razonamiento.
- No soporta tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- Capacidades multilingües: no documentadas (la clasificación emocional puede ser relativamente independiente del idioma, pero no hay confirmación en la información disponible).
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Análisis de sentimiento en centros de llamadas: procesar grabaciones de atención al cliente a 16 kHz y clasificar la emoción del interlocutor para detectar insatisfacción o escalado de conflictos, ejecutando la inferencia localmente en un Mac.
- Investigación en interacción humano-computadora: etiquetar corpus de voz con categorías emocionales para estudios de prosodia y afecto, aprovechando la paridad numérica con FunASR para reproducir resultados de referencia.
- Moderación de contenido en audio: filtrar fragmentos de voz con carga emocional elevada (enfado, agresividad) en plataformas que suben audio generado por usuarios.
- Prototipado rápido en macOS: validar pipelines de clasificación emocional en un MacBook con Apple Silicon sin instalar CUDA ni PyTorch, usando el paquete speech-mlx.
- Telemedicina y salud mental asistida: extraer señales emocionales objetivas de entrevistas de voz como variable auxiliar en estudios clínicos, siempre con supervisión humana.
- Análisis de podcasts y medios: segmentar episodios largos y etiquetar tramos según la emoción predominante para indexación y búsqueda.
- Evaluación de locuciones sintéticas: comprobar si voces TTS transmiten la emoción pretendida comparando las puntuaciones del modelo con la etiqueta objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento documentado es la prueba de paridad frente a FunASR: diferencias de hasta 5,5e-7 en las puntuaciones y coincidencia en la etiqueta top-1 sobre el mismo audio a 16 kHz.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 0,6 GB, por lo que la huella en memoria unificada debería ser del orden de 1 GB o inferior en inferencia.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con soporte MLX; no requiere GPU NVIDIA.
- Cabe en cualquier Mac con Apple Silicon; no está pensado para GPUs de consumo x86 ni para CUDA.
- Opciones de despliegue: paquete speech-mlx (`pip install "speech-mlx[indextts,dots] @ git+https://github.com/xiaozealer/speech-mlx"`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| emotion2vec_plus_large-mlx (este) | no disponible | SER, 9 clases | MLX (Apple Silicon) | funasr-model-license | Hugging Face, 16 descargas |
| emotion2vec/emotion2vec_plus_large | no disponible | SER, 9 clases | PyTorch / FunASR | funasr-model-license | Hugging Face (modelo base) |
| Otros modelos SER de la familia emotion2vec | no disponible | SER | PyTorch / FunASR | funasr-model-license | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo de clasificación de audio, no generativo: no sirve para texto, código ni razonamiento.
- Solo se documenta una prueba de paridad frente a FunASR; no hay evaluación independiente publicada.
- La licencia funasr-model-license impone condiciones adicionales al uso comercial; es necesario revisar el archivo LICENSE del repositorio antes de desplegar en producción.
- Dependencia del ecosistema MLX y de Apple Silicon: no es portable a CUDA ni a CPU x86 sin reconversión.
- El paquete speech-mlx se instala desde un repositorio Git, no desde PyPI estable, lo que añade riesgo de reproducibilidad.
- No se documentan sesgos, cobertura idiomática ni comportamiento en audio con ruido o dominios distintos al de entrenamiento.
- Riesgo de clasificación errónea en habla con ironía, emociones mixtas o audio de baja calidad; las puntuaciones deben tratarse como señales probabilísticas, no como verdades absolutas.
- Repositorio con muy poca tracción (16 descargas, 0 likes) y creado recientemente: menor garantía de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zealerx/emotion2vec_plus_large-mlx
- Modelo base: https://huggingface.co/emotion2vec/emotion2vec_plus_large
- Herramienta de conversión speech-mlx: https://github.com/xiaozealer/speech-mlx
- Documentación de paridad: https://github.com/xiaozealer/speech-mlx/blob/main/docs/PARITY.md
