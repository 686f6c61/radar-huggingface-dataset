# shanaka95/sinhala-tts-small

## Resumen

`shanaka95/sinhala-tts-small` es un modelo de síntesis de voz (text-to-speech) en cingalés, desarrollado por el usuario de Hugging Face shanaka95 como un ajuste fino (fine-tune) del modelo base `eminduperera/tiny-voca-sinhala`. Con tan solo 4,5 millones de parámetros y un tamaño de repositorio de 0,1 GB (18 MB de pesos), el modelo está diseñado para ejecutarse en CPU en un ordenador convencional sin necesidad de GPU.

La relevancia del modelo radica en su enfoque en un idioma de bajos recursos como el cingalés (sinhala), con soporte para mezcla de palabras en inglés, algo frecuente en el habla cotidiana de Sri Lanka. La versión v3 está entrenada con una única voz femenina llamada "dinithi" en estilo conversacional casual, mientras que la versión anterior (v2) soporta dos voces. El modelo se distribuye bajo licencia GPL-3.0 y está marcado explícitamente como "solo para investigación".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS de tipo tiny, base: tiny-voca-sinhala) |
| Parametros totales | 4,5M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | cingalés (si), inglés (en) |
| Licencia | GPL-3.0 |
| Formato de pesos | checkpoints PyTorch (`.pt`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de red, mecanismo de atención, vocoder, etc.). Se sabe que es un ajuste fino del modelo `eminduperera/tiny-voca-sinhala`, un modelo TTS de tipo "tiny" con 4,5 millones de parámetros. El ajuste fino se realizó sobre una voz femenina concreta ("dinithi") en estilo de conversación casual y estado de ánimo normal.

El repositorio incluye dos versiones de checkpoint: `v3-35k-dinithi-talk.pt` (la más reciente, entrenada solo con la voz Dinithi) y `v2-20k-two-voices.pt` (versión anterior con dos voces, incluyendo "yasindu"). El número de pasos de entrenamiento parece ser 35.000 para v3 y 20.000 para v2, según los nombres de los ficheros. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si se emplearon técnicas como RLHF o DPO.

## Capacidades

- Síntesis de voz en cingalés con una voz femenina ("dinithi") en estilo conversacional casual.
- Manejo de texto mixto cingalés-inglés (palabras en inglés insertadas en frases en cingalés).
- Pausas naturales en puntos y comas en pasajes largos.
- Pronunciación de números y fechas en contexto (según los ejemplos de la model card).
- Soporte de dos voces en la versión v2 (dinithi y yasindu); la v3 solo soporta dinithi.
- Ejecución en CPU sin GPU.
- No se menciona soporte de tool calling, agentes, visión, audio de entrada ni modo de razonamiento (no aplica a un modelo TTS).

## Casos de uso

- **Locución de podcast en cingalés**: el modelo puede generar introducciones y segmentos hablados de podcast con pausas naturales en puntuación, adecuado para creadores de contenido que necesitan voz sintética en cingalés sin infraestructura GPU.
- **Narración de vlogs con mezcla de inglés**: al soportar palabras en inglés insertadas en frases en cingalés, es útil para vlogs y contenido informal donde el hablante alterna idiomas, como se muestra en los ejemplos de la model card.
- **Locución de noticias y avisos**: puede leer textos informativos con números y fechas (por ejemplo, cifras de tráfico o horarios de reuniones), adecuado para boletines de noticias locales o avisos automatizados.
- **Prototipado de asistentes de voz en cingalés**: al ejecutarse en CPU con solo 18 MB de pesos, permite integrar TTS en prototipos de asistentes o chatbots sin depender de servicios en la nube.
- **Accesibilidad y lectura de textos**: puede convertir texto en cingalés a audio para personas con discapacidad visual o para lectura de artículos y documentos en dispositivos de bajos recursos.
- **Generación de audio para contenido educativo**: útil para crear materiales de aprendizaje de cingalés o para narrar lecciones cortas con pausas naturales en comas y puntos.
- **Pruebas de investigación en TTS de bajos recursos**: al ser un modelo tiny para un idioma de bajos recursos, sirve como base para experimentos de fine-tuning, evaluación de naturalidad (UTMOS) y comparación con el modelo original.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados de pruebas automáticas sobre 62 frases con la voz Dinithi, con columnas de letras mal pronunciadas (dos reconocedores), palabras en inglés, naturalidad (UTMOS sobre 5) y melodía. Sin embargo, los valores numéricos de esa tabla no están disponibles en la información proporcionada.

No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: no aplica para ejecución en CPU; con 4,5M de parámetros y 18 MB de pesos, la huella de memoria es mínima (inferior a 1 GB en RAM).
- **GPU recomendadas**: no se requiere GPU; el modelo está diseñado para CPU. Cualquier GPU consumer (por ejemplo, RTX 4090) podría ejecutarlo, pero no es necesario.
- **Consumer GPU**: sí, cabe en cualquier GPU consumer e incluso en CPU sin GPU.
- **Opciones de despliegue**: el repositorio proporciona un script `speak.py` con `requirements.txt` para ejecución local en Python. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS de este tipo).
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shanaka95/sinhala-tts-small | 4,5M | no disponible | si, en | GPL-3.0 | Hugging Face |
| eminduperera/tiny-voca-sinhala (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos TTS en cingalés | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible solo permite comparar con el modelo base `eminduperera/tiny-voca-sinhala`, del que no se detallan parámetros, licencia ni contexto. No se dispone de datos de otros modelos TTS comparables en cingalés.

## Limitaciones y advertencias

- **Uso solo para investigación**: la model card indica explícitamente "For research use only", lo que restringe su uso en producción.
- **Licencia GPL-3.0**: licencia copyleft que impone obligaciones de distribución del código fuente derivado; puede ser restrictiva para uso comercial propietario.
- **Una sola voz en v3**: la versión más reciente solo soporta la voz "dinithi"; para la voz "yasindu" hay que usar la versión anterior v2.
- **Estado de ánimo limitado**: solo se soporta el estado de ánimo "normal"; no hay control de emociones.
- **Riesgo de alucinación en pronunciación**: como todo modelo TTS, puede pronunciar mal letras o palabras, especialmente en inglés o números; la model card reporta métricas de letras mal pronunciadas, pero no se dispone de los valores.
- **Idiomas limitados**: solo cingalés e inglés; no soporta otros idiomas.
- **Sin datos de sesgos**: no se dispone de información sobre sesgos de género, acento o dialecto.
- **Modelo de bajos recursos**: al ser un modelo tiny de 4,5M de parámetros, la naturalidad y expresividad pueden ser inferiores a modelos TTS más grandes.
- **Sin información de contexto**: no se especifica la longitud máxima de texto que puede sintetizar de una vez.

## Enlaces

- Hugging Face: https://huggingface.co/shanaka95/sinhala-tts-small
- Modelo base: https://huggingface.co/eminduperera/tiny-voca-sinhala
- Ejemplos de audio (fine-tuned): https://huggingface.co/shanaka95/sinhala-tts-small/resolve/main/samples/showcase/01_hello.wav
- Ejemplos de audio (original): https://huggingface.co/shanaka95/sinhala-tts-small/resolve/main/samples/showcase_original/01_hello.wav
