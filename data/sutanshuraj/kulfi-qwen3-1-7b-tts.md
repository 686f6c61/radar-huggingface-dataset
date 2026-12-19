# SutanshuRaj/Kulfi-Qwen3-1.7B-TTS

## Resumen

Kulfi-Qwen3-1.7B-TTS es un modelo de síntesis de voz (text-to-speech) desarrollado por SutanshuRaj, consistente en un ajuste fino de Qwen/Qwen3-TTS-12Hz-1.7B-Base (unos 1,9B parámetros) para sintetizar habla en once idiomas índicos: hindi, bengalí, tamil, telugu, maratí, guyaratí, kannada, malayalam, odia, panyabí y urdu. El modelo se entrena en dos fases: un calentamiento supervisado de 3 épocas sobre unas 210.000 locuciones y, después, un ajuste con aprendizaje por refuerzo (GRPO) cuyo objetivo es la inteligibilidad del habla generada, evaluada mediante un reconocedor automático (IndicConformer).

Es relevante porque publica una comparación controlada entre ajuste supervisado y ajuste con refuerzo sobre el mismo modelo base y los mismos datos, con una mejora medida de 0,0185 en tasa de error de caracteres (0,0803 frente a 0,0988 del control supervisado) en el promedio de seis idiomas. Todos los datos de entrenamiento son públicos (IndicVoices-R, IndicVoices y LibriTTS-R, bajo CC BY 4.0) y los pesos se liberan con licencia Apache 2.0.

El contexto de uso es investigación: no se ha realizado ninguna prueba de escucha humana, todas las métricas son automáticas y solo se publica un checkpoint de los dos semillas evaluadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de síntesis de voz basado en Qwen3-TTS-12Hz-1.7B-Base (arquitectura del base no detallada en la información disponible; incluye códec en `speech_tokenizer/`) |
| Parametros totales | 1.928.677.440 (aproximadamente 1,9B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hindi (hi), bengalí (bn), tamil (ta), telugu (te), maratí (mr), guyaratí (gu), kannada (kn), malayalam (ml), odia (or), panyabí (pa), urdu (ur) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tamaño del repositorio: 4,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-TTS-12Hz-1.7B-Base, con aproximadamente 1,9B parámetros, y mantiene su disposición de archivos, incluido el códec en `speech_tokenizer/`. El entrenamiento consta de dos etapas. Primero, un calentamiento supervisado de 3 épocas sobre unas 210.000 locuciones, con tasa de aprendizaje 1e-5 y tamaño de lote 256. Segundo, un ajuste con GRPO: en cada paso se muestrean 32 prompts con 8 locuciones por prompt, top-k 50 y una penalización KL de 0,02 hacia el modelo de calentamiento. El checkpoint publicado corresponde al paso 100 de una ejecución de 800 pasos.

La recompensa de GRPO combina la inteligibilidad medida por un reconocedor IndicConformer, un término de longitud y mínimos en similitud de hablante y variación de tono; se anula para habla que no termina, silencio o un 4-grama repetido. Los datos son exclusivamente públicos: unas 413 horas de IndicVoices-R en diez idiomas (entre 24,5 y 75,2 horas por idioma), 91 horas de guyaratí de IndicVoices y 50 horas de inglés de LibriTTS-R, reproducidas para preservar el inglés del modelo base. IndicVoices-R e IndicVoices son de AI4Bharat; los tres corpus se distribuyen bajo CC BY 4.0 y no se usaron datos internos.

## Capacidades

- Síntesis de voz (text-to-speech) en once idiomas índicos: hindi, bengalí, tamil, telugu, maratí, guyaratí, kannada, malayalam, odia, panyabí y urdu.
- Preservación parcial del inglés gracias a la reproducción de 50 horas de LibriTTS-R durante el ajuste.
- Clonación de voz a partir de unos segundos de audio de referencia (capacidad heredada del modelo base; el autor advierte explícitamente de no usarla para imitar a personas reales).
- Salida de habla con variación de tono controlada mediante el término de recompensa del entrenamiento.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada más allá de la referencia de voz.

## Casos de uso

- Síntesis de voz para asistentes en hindi y otras lenguas índicas: el modelo genera habla inteligible en once idiomas con una tasa de error de caracteres de 0,0803 en el promedio de seis de ellos, adecuado para respuestas habladas en aplicaciones de asistencia.
- Audiolibros y contenido hablado en lenguas índicas: permite convertir texto en voz con variación de tono, útil para narración de documentos largos en hindi, bengalí, tamil, telugu, panyabí o urdu.
- Accesibilidad para personas con discapacidad visual: lectura en voz alta de interfaces y documentos en lenguas regionales de la India, aprovechando la cobertura de once idiomas.
- Locución para medios y vídeo en idiomas minoritarios: generación de pistas de voz para contenido educativo o informativo en odia, malayalam, kannada o guyaratí, donde hay menos oferta de TTS.
- Investigación en aprendizaje por refuerzo aplicado a TTS: el modelo sirve como referencia reproducible de un ajuste GRPO con recompensa de inteligibilidad sobre un modelo base público.
- Evaluación comparativa de métodos de ajuste: útil para estudios que comparen ajuste supervisado frente a refuerzo en síntesis de voz, aunque el control supervisado no está publicado.
- Prototipado de sistemas de atención telefónica en lenguas índicas: integrable en pipelines de TTS para mensajes pregrabados o respuestas dinámicas en los once idiomas soportados.

## Benchmarks y rendimiento

Tasa de error de caracteres del habla generada, transcrita por reconocedores independientes, promediada sobre hindi, bengalí, tamil, telugu, panyabí y urdu (1.015 prompts):

| Metrica | Este modelo | Control supervisado |
|---|---|---|
| Tasa de error de caracteres | 0,0803 | 0,0988 |
| Naturalidad predicha (UTMOS) | 3,67 | 3,48 |
| Similitud de hablante con el clip de referencia | 0,701 | 0,694 |

La reducción de error es de 0,0185 respecto al control supervisado (intervalo del 95 %: 0,0118 a 0,0254), y se mantuvo en ambas semillas. Maratí, guyaratí, kannada, malayalam y odia también mejoraron, pero solo se reportan, no se reclaman como resultado principal. El hindi no mejoró (0,051 frente a 0,049). No hay pruebas de escucha humana: naturalidad y similitud son predicciones de modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 1,9B parámetros en safetensors el repositorio ocupa 4,5 GB, por lo que en precisión completa se requerirían del orden de 4-6 GB de VRAM más el códec, aunque no se documentan cifras oficiales.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por tamaño de parámetros es plausible en GPU de consumo con 8 GB o más, pero no está verificado en la documentación.
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama, TGI no aparecen en la información disponible); la carga se describe siguiendo la model card del modelo base Qwen/Qwen3-TTS-12Hz-1.7B-Base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kulfi-Qwen3-1.7B-TTS | 1,9B | No disponible | CER 0,0803 (6 idiomas índicos) | Apache 2.0 | Pesos publicados en Hugging Face |
| Qwen/Qwen3-TTS-12Hz-1.7B-Base | 1,9B | No disponible | No disponible | Apache 2.0 | Pesos publicados en Hugging Face |
| Control supervisado del autor | 1,9B | No disponible | CER 0,0988 (6 idiomas índicos) | No disponible | No publicado (los checkpoints ya no existen) |

No se dispone de datos de otros modelos TTS comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo se publica un checkpoint: el de menor error de las dos semillas evaluadas (0,0803 frente a 0,0867); la otra semilla tenía mayor similitud de hablante (0,723).
- No se ha realizado ninguna prueba de escucha humana; naturalidad y similitud son estimaciones de modelos (UTMOS y similitud de hablante).
- La afirmación principal cubre solo el promedio de seis idiomas; no hay afirmación específica para tamil, cuyos 168 prompts son insuficientes para decidir su comprobación de salida corrupta.
- El hindi no mejoró respecto al control supervisado (0,051 frente a 0,049).
- Se eligió un checkpoint temprano para mantener la similitud de hablante en rango; checkpoints posteriores con menor error no se evaluaron.
- Los checkpoints del control supervisado ya no existen, por lo que la comparación no puede reproducirse desde pesos publicados.
- El modelo base puede copiar una voz a partir de unos segundos de audio: no debe usarse para imitar a personas reales.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los datos de entrenamiento (IndicVoices-R, IndicVoices, LibriTTS-R) son CC BY 4.0 y requieren atribución.
- Es un modelo de investigación; no se documenta su robustez en producción ni su comportamiento fuera de los once idiomas índicos y el inglés.

## Enlaces

- Hugging Face: https://huggingface.co/SutanshuRaj/Kulfi-Qwen3-1.7B-TTS
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- IndicVoices-R (AI4Bharat, CC BY 4.0): no se proporciona URL en la información disponible
- IndicVoices (AI4Bharat, CC BY 4.0): no se proporciona URL en la información disponible
- LibriTTS-R (CC BY 4.0): no se proporciona URL en la información disponible
