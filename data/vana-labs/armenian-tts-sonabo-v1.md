# Vana-Labs/armenian-tts-sonabo-v1

## Resumen

Sonabo v1 es un modelo de síntesis de voz (text-to-speech) especializado en armenio oriental, desarrollado originalmente por Davit Ghazaryan y distribuido en este repositorio por Vana Labs como espejo sin modificaciones de los pesos. El modelo parte de Qwen3-TTS-12Hz-0.6B-Base, un modelo base de TTS de Alibaba Qwen, y ha sido afinado para convertir texto en armenio escrito a voz en armenio oriental (hy). Resuelve un problema de cobertura lingüística: la mayoría de sistemas TTS comerciales y abiertos tienen un soporte muy limitado o nulo para el armenio, por lo que este modelo ofrece una alternativa abierta y ejecutable localmente.

El repositorio contiene 914.643.008 parámetros en formato safetensors (unos 2,5 GB), lo que lo sitúa en la gama de modelos de voz compactos que pueden ejecutarse en hardware de consumo, incluidos equipos Apple silicon mediante MLX. La licencia Apache 2.0 permite uso comercial, y el modelo admite clonación de voz con grabaciones de referencia de entre 3 y 30 segundos, además de generación en streaming y salida de audio WAV mono a 24 kHz.

Es relevante ahora porque demuestra que la adaptación de modelos TTS base multilingües a lenguas de bajos recursos es viable con recursos limitados, y porque ofrece una ruta práctica para desarrolladores que necesitan integrar voz en armenio en aplicaciones de accesibilidad, contenido o asistentes, sin depender de APIs propietarias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo TTS basado en Qwen3-TTS-12Hz-0.6B-Base (transformer de síntesis de voz; detalles internos no disponibles) |
| Parámetros totales | 914.643.008 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el helper MLX acepta pasajes de hasta 220 caracteres normalizados |
| Tipos de cuantización | No disponible (pesos en safetensors sin cuantización publicada) |
| Idiomas soportados | Armenio oriental (hy / hy-am) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen3-TTS-12Hz-0.6B-Base, un sistema de síntesis de voz de la familia Qwen3-TTS que opera con una frecuencia de muestreo interna de 12 Hz y genera audio a 24 kHz mono. No se dispone de detalles sobre la arquitectura interna exacta (tipo de decoder, mecanismo de atención, tokenizador de audio) más allá de la referencia al modelo base. El autor original, Davit Ghazaryan, documenta los detalles de entrenamiento y evaluación en la model card de origen, que este espejo no reproduce.

Según la información disponible, el entrenamiento consistió en un ajuste fino supervisado sobre el modelo base para adaptarlo al armenio oriental. No se especifican el número de tokens de audio, la composición del dataset ni si hubo etapas de RLHF o DPO. Vana Labs indica explícitamente que no realizó entrenamiento adicional: solo verificó los archivos originales contra la revisión fijada, añadió la model card bilingüe, el texto de la licencia Apache, un script auxiliar para Apple silicon y dos ejemplos sintéticos. Entre las capacidades técnicas destacables están la clonación de voz mediante audio de referencia (modo x_vector_only) y la generación no streaming para el texto completo, ajustes que la model card recomienda mantener para el armenio.

## Capacidades

- Síntesis de voz a partir de texto en armenio oriental, con salida en WAV mono a 24 kHz.
- Clonación de voz: acepta una grabación de referencia limpia de 3 a 30 segundos de un único hablante para fijar la voz generada.
- Generación en streaming (el modelo base lo soporta; la model card recomienda el modo no streaming para armenio).
- Normalización de texto en armenio: incluye el script `hy_norm.py`, que expande números, abreviaturas y otras formas escritas antes de la síntesis.
- Ejecución local sin conexión tras la descarga inicial.
- Soporte de inferencia en Apple silicon mediante MLX (`speak_mlx.py`) y en PyTorch (`inference.py`), con opción de CPU (`--device cpu`).
- Procesamiento de texto largo mediante `--file passage.txt` en el script de PyTorch, o generación frase a frase para pasajes que superen el límite del helper MLX.
- No se documentan capacidades de tool calling, razonamiento multi-paso ni otros idiomas distintos del armenio.

## Casos de uso

- Accesibilidad para personas con discapacidad visual: lectura de contenido web, documentos o interfaces en armenio con una voz sintética clara, ejecutable localmente para preservar la privacidad del texto procesado.
- Audiolibros y contenido editorial en armenio: generación frase a frase de pasajes largos con `--file passage.txt`, revisando las uniones entre oraciones y usando una voz de referencia autorizada para mantener consistencia.
- Asistentes de voz y chatbots en armenio: integración del modelo como capa TTS en un pipeline de atención al cliente, con clonación de una voz corporativa autorizada y salida WAV de 24 kHz lista para reproducir.
- Localización de vídeo y pódcast: doblaje de guiones traducidos al armenio oriental, generando cada frase por separado y montando el audio en el editor; el modo de clonación permite mantener la identidad de voz entre segmentos.
- Aprendizaje de idiomas: generación de pronunciaciones de referencia para estudiantes de armenio, con la advertencia de revisar nombres, números y abreviaturas, que son los puntos donde el modelo comete más errores según la model card.
- Prototipado en Apple silicon: uso del helper MLX en un Mac para iterar rápidamente sobre guiones cortos (hasta 220 caracteres normalizados) sin GPU dedicada, gracias a los 2,5 GB de pesos.
- Sistemas de anuncios y señalética sonora: generación de avisos pregrabados en armenio para transporte, comercio o administración pública, con licencia Apache 2.0 que permite uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 914,6 millones de parámetros en safetensors (aproximadamente 2,5 GB de pesos en el repositorio), la inferencia en precisión completa requiere del orden de 2 a 4 GB de memoria, y menos si se aplica cuantización (no se publican recetas de cuantización).
- GPU recomendadas: no se especifican en la model card. Por tamaño, el modelo es apto para GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090, y para GPUs de datacenter como A100 o H100 si se requiere throughput alto; estas recomendaciones son estimaciones por tamaño, no datos del autor.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM; también en Apple silicon mediante MLX, que es la ruta documentada.
- Opciones de despliegue: `mlx-audio` (versión 0.6.10) en Apple silicon, y `qwen-tts` con PyTorch en el resto de plataformas, con opción de CPU. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card solo indica que la voz generada puede variar según el texto, la semilla y el entorno de ejecución, y que el helper MLX acepta pasajes de hasta 220 caracteres normalizados.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto / límite | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sonabo v1 (este modelo) | 914,6 M | Armenio oriental | 220 caracteres en helper MLX; sin límite documentado en PyTorch | Apache 2.0 | Hugging Face (espejo de Vana Labs y original de Davit Ghazaryan) |
| Qwen3-TTS-12Hz-0.6B-Base | 0,6 B (aproximado) | Multilingüe (según model card del base) | No disponible | No disponible en la información proporcionada | Hugging Face (Qwen) |
| Alternativas TTS abiertas de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada, por lo que la comparativa se limita a parámetros, idioma y licencia.

## Limitaciones y advertencias

- El modelo está diseñado exclusivamente para armenio oriental; no se documenta soporte para armenio occidental ni para otros idiomas.
- La model card advierte de que la pronunciación de nombres propios, números y abreviaturas es especialmente propensa a errores; se recomienda revisar estos casos y dividir los textos largos en oraciones.
- El helper MLX limita los pasajes a 220 caracteres normalizados; para textos más largos hay que generar oración a oración y revisar las uniones.
- La voz generada puede variar según el texto, la semilla y el entorno de ejecución, lo que complica la consistencia en producciones largas sin una referencia de voz fija.
- Riesgo de alucinación acústica: como todo modelo generativo de audio, puede producir artefactos o pronunciaciones inventadas en texto ambiguo o fuera de distribución; no se documentan tasas de error.
- Uso ético de la clonación: la model card exige permiso explícito del hablante cuya voz se use como referencia, etiquetar el audio como sintético y evitar la suplantación de identidad.
- No se publican datos de sesgos, evaluación de calidad perceptual (MOS) ni resultados de benchmarks; la evaluación queda en manos del usuario.
- La licencia Apache 2.0 permite uso comercial, pero se pide atribuir a Davit Ghazaryan al citar el modelo.
- Este repositorio es un espejo sin entrenamiento adicional; cualquier corrección o mejora debe contrastarse con la model card del modelo original.

## Enlaces

- Repositorio Hugging Face (espejo de Vana Labs): https://huggingface.co/Vana-Labs/armenian-tts-sonabo-v1
- Modelo original de Davit Ghazaryan: https://huggingface.co/davitlive5/sonabo-v1
- Revisión fijada del modelo original: https://huggingface.co/davitlive5/sonabo-v1/tree/67e25372ab178d533b096745c4a747a4a8f81b3e
- Modelo base Qwen3-TTS-12Hz-0.6B-Base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Ejemplo de audio 1 (Yerevan): https://huggingface.co/Vana-Labs/armenian-tts-sonabo-v1/resolve/main/samples/yerevan.wav
- Ejemplo de audio 2 (Barev): https://huggingface.co/Vana-Labs/armenian-tts-sonabo-v1/resolve/main/samples/hello.wav
- Texto de la licencia Apache 2.0: https://huggingface.co/Vana-Labs/armenian-tts-sonabo-v1/blob/main/LICENSE
