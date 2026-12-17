# showf/hebstt-he-v11-ct2

## Resumen

HebSTT Hebrew telephone model (v11, CTranslate2) es un modelo de reconocimiento automático del habla (ASR) en hebreo, desarrollado por el usuario showf, especializado en audio telefónico real: dictados de buzón de voz grabados a 8 kHz y comandos de voz cortos. Se trata de un fine-tuning de `ivrit-ai/whisper-large-v3-turbo`, la variante turbo de Whisper large-v3 adaptada al hebreo por ivrit.ai, convertida posteriormente a formato CTranslate2 en float16 para su uso con faster-whisper.

El modelo resuelve un problema concreto: el rendimiento degradado de los modelos Whisper genéricos sobre audio telefónico de baja calidad (8 kHz, ruido de línea, locuciones cortas). Según las mediciones del autor, reduce el error de caracteres (CER) un 28 % en dictados telefónicos reales y un 56 % en dictados de menos de 5 segundos respecto al modelo base oficial, manteniendo un rendimiento equivalente en el conjunto de evaluación general de ivrit.ai.

Es relevante porque está en producción diaria desde el 12 de diciembre de 2026 en un servicio de buzón de voz telefónico, se distribuye con licencia Apache-2.0 y cabe en una GPU de 12 GB (RTX 3060) con margen sobrado, lo que lo hace accesible para despliegues autoalojados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3 turbo (encoder-decoder transformer con atención, fine-tuned) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper; no especificada en la información) |
| Tipos de cuantizacion | float16 (CTranslate2); el formato CTranslate2 permite otras cuantizaciones (int8, int8_float16) no documentadas en la ficha |
| Idiomas soportados | hebreo (he) |
| Licencia | Apache-2.0 |
| Formato de pesos | CTranslate2 (float16, ~1.6 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Whisper large-v3 turbo: un transformer encoder-decoder con atención estándar, orientado a transcripción de voz a texto. Sobre el checkpoint `ivrit-ai/whisper-large-v3-turbo` (ya adaptado al hebreo), el autor realizó un fine-tuning específico para audio telefónico y lo convirtió a CTranslate2 en float16.

Los datos de entrenamiento consisten en aproximadamente 75 horas de audio telefónico en hebreo: 14.669 dictados y 7.500 comandos de voz, con transcripciones verificadas dos veces, más 1.173 muestras de silencio para que el modelo permanezca callado ante ruido de línea. El audio y las transcripciones son privados y no se han publicado; solo se distribuye el modelo. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Transcripción de voz a texto en hebreo, optimizada para audio telefónico de 8 kHz.
- Manejo de dictados cortos (menos de 5 segundos) con mejora notable de precisión.
- Reconocimiento de comandos de voz en menús telefónicos (10 menús evaluados).
- Resistencia al ruido de línea: cero transcripciones inventadas en 200 muestras de ruido puro sin habla.
- Integración con faster-whisper mediante la librería CTranslate2.
- Detección de incertidumbre mediante el log-probability medio de la transcripción (umbral recomendado de -0.30 en producción).
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Buzón de voz telefónico automatizado: transcripción de mensajes de voz entrantes a 8 kHz con un CER del 5,31 % en dictados reales, lo que permite generar transcripciones fiables para notificaciones o correo electrónico.
- Atención al cliente por voz: reconocimiento de comandos en menús telefónicos (CER del 5,37 % en 10 menús evaluados), adecuado para enrutar llamadas o activar opciones sin intervención humana.
- Sistema de dictado telefónico para profesionales: transcripción de notas de voz cortas (menos de 5 segundos) con un CER del 2,18 %, útil para registrar incidencias o recordatorios desde el móvil.
- Despliegue autoalojado con HebSTT: el modelo es el predeterminado del servidor HebSTT, que se puede arrancar en una GPU alquilada en un clic, pensado para organizaciones que no quieren enviar audio a servicios en la nube.
- Filtrado de llamadas y detección de voz: las 200 muestras de ruido puro sin transcripciones inventadas lo hacen apto para distinguir llamadas con habla real de ruido de línea.
- Control de calidad con doble motor: el umbral de log-probability inferior a -0.30 permite marcar transcripciones dudosas y derivarlas a un segundo motor o pedir repetición, útil en pipelines de producción con requisitos de precisión.
- Investigación en ASR hebreo: punto de partida para experimentos de fine-tuning sobre audio telefónico con licencia permisiva Apache-2.0.

## Benchmarks y rendimiento

CER (menor es mejor), mismo audio para ambos modelos, `beam_size=5, vad_filter=True`, medido el 2026-12-11:

| Conjunto de prueba | Clips | ivrit.ai turbo oficial | Este modelo (v11) | Cambio |
|---|---:|---:|---:|---:|
| Dictados telefónicos reales, todos | 1.374 | 7,33 % | 5,31 % | -28 % |
| Dictados cortos (< 5 s) | 63 | 4,96 % | 2,18 % | -56 % |
| Dictados largos (>= 5 s) | 558 | 7,51 % | 5,37 % | -28 % |
| Comandos de voz (10 menús) | 753 | 6,80 % | 5,37 % | -21 % |
| Evaluación humana de ivrit.ai, 8 kHz | 71 | 3,53 % | 3,46 % | aproximadamente igual |
| Ruido de línea puro (sin habla) | 200 | 0 inventadas | 0 inventadas | - |

El autor señala que las mejoras principales se dan en audio telefónico real (llamadas de prueba propias nunca usadas en entrenamiento) y que en el conjunto de referencia general de ivrit.ai ambos modelos están a la par.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,6 GB de pesos en float16; el autor indica que funciona en una GPU de 12 GB (RTX 3060) con margen sobrado.
- GPU recomendadas: RTX 3060 (12 GB) como mínimo práctico documentado; GPUs superiores (RTX 4090, A100, H100) funcionan sin problema.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB y superiores; no se documenta el comportamiento en GPUs de 8 GB o menos.
- Opciones de despliegue: faster-whisper con CTranslate2 (documentado), servidor HebSTT (autoalojado, arranque en un clic en Vast.ai), demo en Google Colab con GPU gratuita.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Rendimiento (CER telefónico) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| showf/hebstt-he-v11-ct2 | no disponible | no disponible | 5,31 % (dictados reales) | Apache-2.0 | Hugging Face, CTranslate2 |
| ivrit-ai/whisper-large-v3-turbo | no disponible | no disponible | 7,33 % (mismo conjunto) | Apache-2.0 (según modelo base) | Hugging Face |
| Whisper large-v3 turbo original (OpenAI) | no disponible | no disponible | no disponible para hebreo telefónico | MIT (según información pública) | Hugging Face |

La comparación directa disponible es con el modelo base `ivrit-ai/whisper-large-v3-turbo`, sobre el que se mide una reducción del 28 % del CER en dictados telefónicos reales. No se han publicado comparativas con otros modelos ASR en hebreo en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; el entrenamiento con audio telefónico privado puede introducir sesgos de dominio (acentos, vocabulario o calidad de línea específicos del conjunto de datos).
- Riesgo de alucinación: el autor reporta cero transcripciones inventadas en 200 muestras de ruido puro, pero no hay garantía fuera de ese conjunto; se recomienda el umbral de log-probability de -0.30 para marcar resultados inciertos.
- Limitaciones de idioma: solo hebreo (he); no se documenta soporte multilingüe.
- Limitaciones de contexto: no se especifica la ventana de audio máxima; el modelo está optimizado para dictados y comandos cortos, no para grabaciones largas.
- Restricciones de licencia: Apache-2.0, permite uso comercial; el modelo base es de ivrit.ai y el fine-tuning es de showf.
- Caveats para producción: el audio y las transcripciones de entrenamiento no son públicos, lo que dificulta la reproducibilidad; el rendimiento en el conjunto general de ivrit.ai es aproximadamente igual al modelo base, por lo que la mejora se limita al dominio telefónico; el modelo se distribuye en CTranslate2 float16, no en safetensors ni GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/showf/hebstt-he-v11-ct2
- Modelo base: https://huggingface.co/ivrit-ai/whisper-large-v3-turbo
- Repositorio del servidor HebSTT: https://github.com/showf68/hebstt
- Demo en Google Colab: https://colab.research.google.com/github/showf68/hebstt/blob/main/colab/HebSTT_demo.ipynb
- Página en hebreo (Space): https://huggingface.co/spaces/showf/hebstt
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
