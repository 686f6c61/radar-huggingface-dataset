# zihuv/kurisu-qwen3-tts-v4

## Resumen

Kurisu-Qwen3-TTS-v4 es un modelo de síntesis de voz (text-to-speech) en japonés, especializado en la clonación y actuación expresiva de la voz del personaje Makise Kurisu (牧濑红莉栖), de la franquicia *Steins;Gate*. Lo publica el usuario zihuv en Hugging Face como un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice, desarrollado por Alibaba Qwen.

El modelo resuelve un problema muy concreto: generar voz en japonés con control expresivo por etiquetas de emoción en lenguaje natural (instrucciones de tipo `instruct`), manteniendo el timbre y la personalidad del personaje en intervenciones de alta energía como arrebatos tsundere, negaciones incrédulas, explicaciones científicas calmadas o susurros. Incorpora además un conjunto de datos auditado y filtrado (3.668 clips, 5,20 horas) y un sobremuestreo de las locuciones más energéticas para mejorar la actuación.

Es relevante ahora porque el ecosistema de TTS open source está migrando a modelos con control expresivo y streaming en tiempo real; este ajuste demuestra que es posible especializar un modelo de 1,7B de parámetros con LoRA y desplegarlo en una GPU consumer o en una NVIDIA L4 con un factor de tiempo real (RTF) de ~0,47x.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo TTS neuronal basado en Qwen3-TTS (representación de audio a 12 Hz); ajuste fino LoRA fusionado sobre el checkpoint base |
| Parametros totales | 1.916.676.352 (~1,92B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo distribuye safetensors en bfloat16) |
| Idiomas soportados | Japonés (ja) |
| Licencia | other (uso estrictamente no comercial: investigación, estudio académico y proyectos de fans personales) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice, un sistema de síntesis de voz de 1,7B de parámetros con representación de audio a 12 Hz y capacidad de voces personalizadas. Sobre él se aplicó un ajuste fino con LoRA (r=64, alpha=128) durante 3 épocas con annealing coseno completo de la tasa de aprendizaje, y el adaptador se fusionó en un checkpoint independiente.

El conjunto de entrenamiento está compuesto por 3.624 clips base de estudio limpios más 397 clips de alta energía/rapidez sobremuestreados 2x, sumando 4.021 filas de entrenamiento (se excluyeron 30 clips de test). La fuente original de audio es el dataset starrydark/Makise_Kurisu_Voice. Los clips fueron auditados y etiquetados directamente desde el audio bruto, filtrando ecualizaciones de banda telefónica, reverberación y discrepancias de transcripción. La innovación destacable es el etiquetado nativo de emociones y el sobremuestreo de locuciones energéticas, que permite controlar la actuación mediante instrucciones en lenguaje natural; además, el modelo está preparado para streaming en tiempo real con FasterQwen3TTS (CUDA Graphs).

## Capacidades

- Síntesis de voz en japonés con control expresivo mediante instrucciones en lenguaje natural (`instruct`): tsundere, negación incrédula, explicación científica calmada, susurro.
- Clonación de voz y personalización de hablante (speaker="kurisu").
- Etiquetado nativo de emociones entrenado sobre audio limpio.
- Generación de audio en streaming: verificado con FasterQwen3TTS y CUDA Graphs en NVIDIA L4 con RTF ~0,47x.
- Parámetros de muestreo ajustables (temperature, top_p) y control de longitud (max_new_tokens).
- Capacidad de alta energía: sobremuestreo 2x de locuciones rápidas y crispadas.
- No se documentan capacidades de visión, tool calling, agentes ni multilingüismo más allá del japonés.

## Casos de uso

- Doblaje y fan-dubbing de contenido de *Steins;Gate*: el modelo reproduce el timbre y la actuación de Makise Kurisu con control emocional por instrucciones, adecuado para proyectos de fans no comerciales.
- Prototipado de personajes virtuales en japonés: permite generar diálogos expresivos para VTubers o avatares con una sola voz consistente y parámetros de energía ajustables.
- Investigación en TTS expresivo: sirve como caso de estudio de ajuste fino LoRA con etiquetado de emociones y sobremuestreo de locuciones energéticas.
- Evaluación de pipelines de streaming: con FasterQwen3TTS se obtiene TTFP de ~375 ms y audio completo de 1,6–3,9 s, útil para medir latencia en aplicaciones de voz en tiempo real.
- Docencia y estudio académico de síntesis de voz: el conjunto de datos auditado y el diseño de entrenamiento documentado facilitan la reproducibilidad.
- Experimentos de prompting de voz: permite comparar el efecto de instrucciones de estilo (`smooth continuous flow, natural full sentence ending`, etc.) en la calidad prosódica.
- Generación de audiolibros o narraciones en japonés con estilo tsundere/científico, siempre en el marco no comercial de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Sí se documentan métricas de eficiencia de inferencia en NVIDIA L4 con FasterQwen3TTS: RTF ~0,47x, TTFP ~375 ms, duración de audio completo de 1,6–3,9 s y ~6 GB de VRAM.

## Requisitos de hardware

- VRAM estimada para inferencia: ~6 GB en NVIDIA L4 con FasterQwen3TTS en bfloat16 (dato del autor); no se publican cifras para otras precisiones.
- GPU recomendadas: NVIDIA L4 (verificada); por tamaño (~1,9B de parámetros) es probable que también funcione en A100, H100, RTX 4090, aunque no hay datos verificados.
- Cabe en GPU consumer: sí, con ~6 GB de VRAM verificados en L4; en RTX 4090 o GPUs con 8–16 GB debería ser viable, si bien no está confirmado por el autor.
- Opciones de despliegue: FasterQwen3TTS (CUDA Graphs, recomendado por el autor). No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: TTFP ~375 ms y RTF ~0,47x en L4; duración de utterance completa ~1,6–3,9 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kurisu-Qwen3-TTS-v4 | ~1,92B | no disponible | ja | other (no comercial) | Hugging Face (0 descargas) |
| Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice | 1,7B | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Alternativas TTS japonesas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: uso estrictamente no comercial (investigación, estudio académico y proyectos de fans personales). Los derechos del personaje pertenecen a MAGES. / 5pb. / Nitroplus.
- Solo japonés: no hay soporte multilingüe documentado.
- Especialización extrema: el modelo solo genera la voz de Makise Kurisu; no es un TTS genérico.
- Riesgo de alucinación/artefactos de audio: no se documentan métricas de MOS ni evaluaciones subjetivas; el autor advierte de problemas de pronunciación de kanji en gritos de alta energía (recomienda escribir nombres propios en hiragana).
- No colocar oclusivas glotales (`っ`) al final de la frase; puede degradar el cierre natural.
- Se descartaron 30 clips de test y se filtraron problemas de calidad del audio fuente, pero no se publican resultados de evaluación cuantitativa.
- 0 descargas y 0 likes en el momento de la ficha: modelo muy reciente y sin validación comunitaria.
- No se documentan restricciones de contexto ni límites de longitud de texto más allá de max_new_tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zihuv/kurisu-qwen3-tts-v4
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Dataset fuente: https://huggingface.co/datasets/starrydark/Makise_Kurisu_Voice
- Repositorio de inferencia FasterQwen3TTS: https://github.com/andimarafioti/faster-qwen3-tts
