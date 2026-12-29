# ramanprasad/perla-qwen3-tts-0.6b-hinglish

## Resumen

Perla Qwen3-TTS 0.6B Hinglish (v4) es un ajuste fino (fine-tune) del modelo TTS base Qwen/Qwen3-TTS-12Hz-0.6B-Base, orientado a síntesis de voz en Hinglish (hindi-inglés) con una voz femenina india joven, cálida y expresiva identificada como "perla". Lo publica el usuario ramanprasad en Hugging Face y está pensado para asistentes offline de baja latencia y para explicaciones técnicas de formato largo.

El modelo resuelve el problema de producir habla natural en contextos bilingües hindi-inglés donde conviven dos escrituras (devanagari y latina), homógrafos ambiguos y léxico técnico en inglés (acrónimos, notación Big-O, cifras y unidades), manteniendo al mismo tiempo una identidad de voz consistente. La versión v4 se centra en cinco modos emocionales (conversacional cálido, alegre/emocionado, calmado/empático, curioso/interrogativo y mentor senior paciente) y en una dicción inglesa nítida destilada a partir de referencias de voz clonadas.

La relevancia actual radica en que se publica junto con el dataset de entrenamiento y con una validación abierta de problemas upstream corregidos, lo que permite reproducir y auditar el proceso de afinado, algo poco habitual en modelos TTS ajustados de forma comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (12 Hz, base 0.6B) con adaptadores LoRA; libreria mlx |
| Parametros totales | 0.6B en el modelo base (conteo del identificador, no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hi, en (hindi e ingles; Hinglish como registro mixto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (arquitectura MLX); tamano de repo 7.9 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-TTS-12Hz-0.6B-Base, un modelo de texto a voz a 12 Hz de frecuencia de trama, y añade un ajuste fino mediante LoRA sobre el speaker "perla". El ajuste se ha realizado sobre el dataset ramanprasad/perla-hinglish-cute-swara-tts-v4, que combina voz nativa india hindi/Hinglish (referencia hi-IN-SwaraNeural) con dicción inglesa destilada a partir de zero-shot de Qwen3-TTS-12Hz-1.7B-Base con voz Swara clonada; según la model card, los 814 clips de inglés superaron un filtro de similitud de hablante con coseno medio de 0.984 (umbral 0.78).

Entre las prácticas de entrenamiento declaradas figuran: selección automática de la mejor época de validación (época 2, val_loss 2.0105 sobre 95 clips estratificados retenidos) para evitar sobreajuste metálico; corrección de tres errores de doble desplazamiento del proceso upstream reportados en el issue QwenLM/Qwen3-TTS #371; y construcción de corpus reales dispares (cfilt/iitb-english-hindi) más homógrafos Hinglish escritos a mano (use/usse, to/toh, me/mein, the, do, is, or, log), cifras, moneda, unidades, notación Big-O y acrónimos técnicos. No se detalla el número total de tokens de entrenamiento, la composición porcentual del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Sincronizacion voz a partir de texto con un hablante fijo (`speaker="perla"`).
- Sintesis en Hinglish con soporte de doble escritura (devanagari y alfabeto latino).
- Cinco prosodias emocionales: conversacional calida, alegre o emocionada, calmada o empatica, curiosa o interrogativa y mentor senior paciente.
- Muletillas discursivas naturales del hindi (fillers).
- Pronunciacion de lexico tecnico en ingles: acronimos, notacion Big-O, cifras, moneda y unidades.
- Generacion de habla de formato largo, con tramos de 10 a 16 segundos de docencia tecnica.
- No consta soporte de tool calling, ni de razonamiento agente, ni vision, ni audio de entrada.

## Casos de uso

- Asistente de voz offline en hindi-inglés: el modelo está diseñado expresamente para asistentes locales de baja latencia, de modo que integra respuestas habladas en dispositivos sin depender de servicios en la nube.
- Mentor técnico en formato largo: la época entrenada incluye tramos de 10 a 16 segundos con prosodia de mentor senior paciente, adecuada para explicar conceptos de programación y matemáticas en inglés técnico dentro de una frase hindi.
- Atención al cliente con registro Hinglish: los cinco modos emocionales permiten pasar de saludo alegre a respuesta empática calmada en una misma conversación sin cambiar de identidad vocal.
- Narración de contenido educativo con homógrafos: el ajuste sobre homógrafos como use/usse, to/toh o me/mein reduce la ambigüedad de pronunciación cuando el texto mezcla escrituras.
- Locución de documentación técnica y tutoriales: la destilación inglesa con coseno medio de 0.984 persigue dicción inglesa nítida en cifras, unidades y acrónimos, útil para material de formación.
- Aplicaciones de accesibilidad en dispositivos Apple: el repositorio publica pesos MLX, por lo que el despliegue natural es en hardware de Apple con el stack de MLX.
- Evaluación de una cadena de TTS ajustable: al publicarse el dataset perla-hinglish-cute-swara-tts-v4 y los pesos, el modelo sirve de base reproducible para ajustes en otros hablantes o emociones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta métricas internas de entrenamiento y validación:

| Metrica declarada | Valor |
|---|---|
| val_loss (epoca 2, 95 clips retenidos) | 2.0105 |
| Clips de ingles que pasan el filtro de hablante | 814/814 con umbral >= 0.78 |
| Similitud media de hablante (coseno) | 0.984 |

No hay comparaciones con otros modelos TTS en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parámetros (0.6B) no está verificado y el tamaño del repositorio (7.9 GB) incluye el conjunto de archivos completos, no un único peso de inferencia; el dato fiable es el del modelo base del que se deriva.
- GPU recomendadas: no disponibles en la información proporcionada. El repositorio usa MLX, orientado a silicio de Apple (Apple Silicon), no a GPU NVIDIA.
- Encaje en GPU de consumo: no confirmado. No hay datos para afirmar que quepa en RTX 4090 u otras GPUs de consumo.
- Opciones de despliegue: MLX (librería declarada en el repositorio); el resto de servidores (vLLM, llama.cpp, Ollama, TGI) no se mencionan ni se confirman compatibles.
- Latencia y throughput estimados: no disponibles; la model card solo describe el objetivo de baja latencia offline sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento comparado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Perla Qwen3-TTS 0.6B Hinglish v4 | 0.6B (base, no verificado) | no disponible | no disponible | apache-2.0 | Hugging Face, pesos MLX |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base (modelo base) | 0.6B | no disponible | no disponible | apache-2.0 (según el campo de licencia del ajuste) | Hugging Face |
| Qwen/Qwen3-TTS-12Hz-1.7B-Base | 1.7B | no disponible | no disponible | no disponible | Hugging Face |

El ajuste mantiene la licencia del modelo base y añade una voz concreta y corpus Hinglish propio; frente a los originales, la diferencia declarada es cualitativa (identidad vocal, emociones y dicción inglesa), sin datos numéricos comparativos.

## Limitaciones y advertencias

- Es un ajuste comunitario con 0 descargas en el momento de la ficha y sin resultados de benchmarks externos; su calidad fuera del aforo speaker="perla" no está acreditada.
- El modelo está entrenado para un único hablante; no se documenta control de locutor ni clonación en inferencia.
- Alcance lingüístico limitado a hindi e inglés en registro Hinglish; otros idiomas no están soportados por el repositorio.
- Longitud de contexto no documentada, lo que impide saber el máximo de texto que se puede sintetizar por pasada para mantener coherencia prosódica.
- El repositorio usa MLX; aunque la licencia apache-2.0 no restringe el uso comercial, la portabilidad fuera del ecosistema Apple no está documentada.
- El aviso de la tarjeta sobre sobreajuste metálico en épocas tardías indica fragilidad del pipeline de entrenamiento; se recomienda fijarse en la época 2 si se reentrena.
- No hay información sobre sesgos de género u origen asociados a la voz sintética, ni sobre evaluación de naturalidad por oyentes.
- La model card fija issue #371 sobre errores de doble desplazamiento; si se reproduce con otras versiones del código upstream sin ese parche, el resultado puede degradarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ramanprasad/perla-qwen3-tts-0.6b-hinglish
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/ramanprasad/perla-hinglish-cute-swara-tts-v4
- Issue upstream citado: https://github.com/QwenLM/Qwen3-TTS/issues/371
- Corpus de referencia mencionado: cfilt/iitb-english-hindi (sin URL en la información disponible)
- Referencia de voz externa: hi-IN-SwaraNeural (sin URL en la información disponible)
