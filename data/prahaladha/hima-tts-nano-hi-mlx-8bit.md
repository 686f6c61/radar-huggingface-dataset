# Prahaladha/hima-tts-nano-hi-mlx-8bit

## Resumen

hima-tts-nano-hi-mlx-8bit es una conversión a MLX con pesos cuantizados a 8 bits del modelo de síntesis de voz hima-tts-nano-hi, un TTS en hindi desarrollado por el usuario Prahaladha. El objetivo de esta variante es ejecutar la síntesis de voz de forma local sobre la GPU de un Mac con Apple Silicon, sin depender de PyTorch y con una descarga notablemente menor que la versión original. El modelo conserva las mismas voces y la misma calidad sonora que el original, pero se distribuye en un repositorio de 0,2 GB.

El modelo cuenta con aproximadamente 21 millones de parámetros según los pesos en safetensors (la model card del modelo base menciona 62M, una discrepancia que conviene tener en cuenta). Genera audio en float32 a 24 kHz y está pensado para texto en hindi, con soporte declarado también para inglés. Incluye seis voces predefinidas (Meera, Sneha, Nandini, Siddharth, Ishaan y Nikhil) y permite generar una voz aleatoria si no se especifica ninguna.

Su relevancia actual radica en que ofrece inferencia TTS rápida y ligera en hardware de consumo Apple, con una velocidad declarada de 50 veces tiempo real al procesar lotes de 48 textos simultáneamente en un Apple M4 Pro. Es una opción interesante para prototipos, aplicaciones de accesibilidad o generación de audiolibros en hindi sin infraestructura GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS; la model card no detalla la arquitectura interna) |
| Parametros totales | 20.998.017 (según safetensors); la model card del base indica 62M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (esta variante); existe variante float16 |
| Idiomas soportados | hindi (hi), inglés (en) |
| Licencia | other (no especificada en detalle) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de red, mecanismo de atención, diseño del decoder acústico o del codec). Se sabe que el pipeline incluye un codec separado (`codec.safetensors`) que transforma la salida del modelo en audio, y un tokenizador de texto (`tokenizer.model`) junto con un módulo de normalización textual (`text/`) que convierte números, fechas y cantidades en palabras. La variante aquí descrita es una conversión de pesos a 8 bits para el framework MLX, no un reentrenamiento.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. La model card del modelo base remite a una sección de precisión medida sobre 1.202 frases, pero no se incluyen esos resultados en la información proporcionada.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en hindi, con salida de audio float32 a 24 kHz.
- Seis voces integradas: Meera, Sneha y Nandini (femeninas), Siddharth, Ishaan y Nikhil (masculinas).
- Generación de voz aleatoria cuando no se especifica ninguna.
- Clonación de voz a partir de una grabación (requiere ejecutar una utilidad del repositorio base con PyTorch para extraer el archivo de voz).
- Generación por lotes mediante `say_many`, que procesa varios textos a la vez con mayor eficiencia total.
- Control de reproducibilidad mediante semilla (`seed=`) para obtener la misma toma en cada ejecución.
- Normalización de números, fechas y cantidades a palabras antes de la síntesis.
- Ejecución en la GPU de Apple Silicon mediante MLX, sin necesidad de PyTorch en inferencia.

## Casos de uso

- Audiolibros y contenido largo en hindi: el modo `say_many` permite procesar lotes de decenas de textos con un rendimiento declarado de 50x tiempo real en un M4 Pro, lo que hace viable convertir capítulos completos en minutos.
- Aplicaciones de accesibilidad: lectura en voz alta de texto en hindi para usuarios con discapacidad visual, ejecutándose localmente en un Mac sin enviar datos a servicios externos.
- Asistentes de voz para prototipos: integración en aplicaciones de escritorio macOS que necesiten respuestas habladas en hindi con baja latencia y sin dependencia de la nube.
- Generación de voces personalizadas: creación de una voz a partir de una grabación propia y reutilización posterior mediante el archivo `.safetensors` generado, útil para narradores o marcas.
- Dooblaje y previsualización de contenido: generación rápida de pistas de voz en hindi para vídeos, tutoriales o demos de producto antes de una grabación profesional.
- Pruebas de calidad de TTS en investigación: al ser un modelo pequeño (unos 21M de parámetros) y ejecutable en hardware de consumo, sirve como banco de pruebas para experimentos de síntesis y evaluación comparativa.
- Aplicaciones educativas de idiomas: reproducción de frases en hindi con distintas voces para prácticas de escucha, aprovechando el control de semilla para repetir exactamente la misma locución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta una cifra de velocidad: 50x tiempo real con `say_many` sobre 48 textos simultáneos en un Apple M4 Pro (70x en la variante float16). La precisión se remite al repositorio del modelo base, medida sobre 1.202 frases, pero no se incluyen los valores.

## Requisitos de hardware

- Inferencia exclusivamente sobre Apple Silicon mediante MLX; no se indica soporte para CUDA ni CPU genérica.
- VRAM/unified memory estimada: muy baja, coherente con un repositorio de 0,2 GB y unos 21M de parámetros en 8 bits; no se proporciona una cifra oficial.
- GPU recomendadas: Apple M4 Pro (única referencia medida, 50x tiempo real en lote). Cualquier chip Apple Silicon con soporte MLX debería poder ejecutarlo.
- No aplica a GPU de consumo tipo RTX 4090 ni a A100/H100, al estar empaquetado para MLX.
- Despliegue: instalación vía `huggingface_hub` y el paquete `hima_mlx` incluido en el repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 50x tiempo real en lote de 48 textos (M4 Pro); no se aportan cifras para inferencia de un solo texto.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos TTS comparables con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- La licencia es "other" y no se detalla su contenido; antes de un uso comercial es imprescindible revisar los términos exactos del modelo base y de esta conversión.
- Existe una discrepancia entre los parámetros reportados por safetensors (unos 21M) y los 62M que menciona la model card del modelo base; conviene verificar cuál corresponde al modelo efectivo.
- El modelo está orientado principalmente al hindi; el soporte de inglés aparece declarado pero no se documenta su calidad.
- No se dispone de información sobre sesgos, tasas de alucinación o errores de pronunciación más allá de la referencia genérica a una evaluación sobre 1.202 frases.
- La clonación de voz requiere ejecutar una utilidad del repositorio base con PyTorch, lo que rompe la promesa de "sin PyTorch" para ese flujo concreto.
- El uso de clonación de voz plantea riesgos éticos y legales (suplantación, derechos de imagen y voz); debe emplearse solo con consentimiento.
- Al ser una conversión a 8 bits, puede existir una ligera pérdida de calidad frente a la variante float16, aunque la model card afirma que el sonido es el mismo.
- La ejecución está limitada al ecosistema MLX y Apple Silicon; no es portable a otras plataformas sin reconversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Prahaladha/hima-tts-nano-hi-mlx-8bit
- Modelo base: https://huggingface.co/Prahaladha/hima-tts-nano-hi
- Variante float16: https://huggingface.co/Prahaladha/hima-tts-nano-hi-mlx-fp16
