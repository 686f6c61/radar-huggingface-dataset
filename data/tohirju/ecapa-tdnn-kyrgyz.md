# Tohirju/ecapa-tdnn-kyrgyz

## Resumen

ECAPA-TDNN Kyrgyz es un modelo de verificación de hablante (speaker verification) especializado en el idioma kirguís, publicado por el usuario Tohirju en Hugging Face. Se trata de un fine-tuning del modelo preentrenado `speechbrain/spkrec-ecapa-voxceleb`, que emplea la arquitectura ECAPA-TDNN (Emphasized Channel Attention, Propagation and Aggregation Time Delay Neural Network) implementada en la librería SpeechBrain. El modelo genera embeddings de hablante (speaker embeddings) de 192 dimensiones que permiten comparar voces y determinar si dos segmentos de audio pertenecen a la misma persona.

El problema que resuelve es la falta de sistemas de reconocimiento biométrico de voz para lenguas de bajos recursos como el kirguís, hablado principalmente en Kirguistán. Los modelos genéricos entrenados sobre VoxCeleb rinden peor en hablantes y condiciones acústicas no representadas en ese corpus, por lo que un ajuste específico sobre datos kirguís resulta relevante para aplicaciones de identificación biométrica, autenticación por voz y diarización en ese idioma.

El repositorio es de pequeño tamaño (0,1 GB) y el acceso está restringido: requiere aceptar condiciones en Hugging Face antes de descargarlo. No se han publicado métricas de evaluación, detalles del dataset de ajuste ni información sobre el proceso de entrenamiento en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (Emphasized Channel Attention, Propagation and Aggregation TDNN) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; opera sobre segmentos de audio, no sobre tokens de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | kirguís (ky) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (pesos de SpeechBrain, probablemente `.ckpt`/`.bin`; no confirmado) |

## Arquitectura y entrenamiento

ECAPA-TDNN es una red neuronal convolucional temporal (TDNN) con atención de canal enfatizada, propagación y agregación de estadísticas. Incorpora bloques SE-Res2Net con atención de squeeze-excitation, agregación de estadísticas multicapa y atención de canal para producir un embedding de hablante compacto (habitualmente 192 dimensiones). El modelo base `speechbrain/spkrec-ecapa-voxceleb` está entrenado sobre VoxCeleb con pérdida de verificación de hablante y es el estándar de facto en SpeechBrain para speaker recognition.

Sobre el proceso de fine-tuning no hay información publicada: se desconoce el corpus kirguís empleado, su tamaño, las condiciones de grabación, si se aplicó aumento de datos (ruido, reverberación, velocidad) ni la función de pérdida final. Tampoco se documenta si se congelaron capas ni el número de épocas. Esta ausencia de detalles impide reproducir el ajuste o estimar su robustez fuera del dominio de entrenamiento.

## Capacidades

- Extracción de embeddings de hablante a partir de audio, para tareas de verificación e identificación.
- Verificación de hablante uno-a-uno: comparación de dos audios mediante similitud de coseno entre embeddings.
- Identificación de hablante uno-a-muchos: comparación contra un conjunto de embeddings de referencia.
- Diarización de hablantes (segmentación de quién habla en cada tramo), combinando el modelo con un sistema de segmentación.
- Especialización en habla en kirguís, lo que mejora la discriminación frente al modelo base en esa lengua.
- No soporta generación de texto, tool calling, agentes, visión ni audio-texto: es exclusivamente un extractor de representaciones de voz.
- Capacidades multilingües: no documentadas; el modelo declara únicamente kirguís.

## Casos de uso

- Autenticación biométrica por voz en aplicaciones kirguís: el modelo genera un embedding del usuario enrolado y lo compara con la muestra de acceso mediante similitud de coseno, con un umbral calibrado según la tasa de falsos positivos aceptable.
- Control de acceso telefónico o en centros de atención: verificación de que la persona que llama coincide con el titular registrado, usando el modelo sobre segmentos de audio cortos.
- Diarización de reuniones y entrevistas en kirguís: integrado con un segmentador (por ejemplo, pyannote) para agrupar los turnos de habla por interlocutor y generar transcripciones atribuidas.
- Indexación y búsqueda de archivos de audio: extracción de embeddings de un archivo de radio o podcast para localizar todas las intervenciones de un hablante concreto.
- Verificación de locutores en pipelines de moderación de contenido: detección de suplantación o de múltiples cuentas operadas por la misma voz.
- Investigación lingüística y forense: comparación de muestras de voz para estudios de variación dialectal o análisis pericial, siempre con las cautelas legales y de sesgo aplicables.
- Punto de partida para ajuste adicional: al ser un fine-tuning sobre ECAPA-TDNN de SpeechBrain, sirve como inicialización para otros idiomas túrquicos o para dominios con ruido específico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No constan valores de EER (Equal Error Rate), minDCF, precisión de identificación ni comparaciones con el modelo base sobre conjuntos de evaluación kirguís.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un modelo ECAPA-TDNN típico (el repositorio completo ocupa 0,1 GB); no confirmado para esta variante concreta.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una NVIDIA T4, RTX 3060 o superior ofrece holgura para procesar lotes de audio.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para inferencia en tiempo casi real con audios cortos.
- Opciones de despliegue: SpeechBrain (nativo), exportación a ONNX Runtime, TorchScript o integración en servicios Python (FastAPI, Triton). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. En la práctica, la inferencia sobre segmentos de 3 segundos en GPU es del orden de milisegundos, pero no hay mediciones publicadas para este modelo.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Embedding | Licencia | Acceso |
|---|---|---|---|---|---|
| Tohirju/ecapa-tdnn-kyrgyz | ECAPA-TDNN | kirguís | no disponible (probablemente 192) | Apache 2.0 | Restringido (gated) |
| speechbrain/spkrec-ecapa-voxceleb | ECAPA-TDNN | multilingüe (VoxCeleb) | 192 | Apache 2.0 | Abierto |
| speechbrain/spkrec-xvect-voxceleb | x-vector TDNN | multilingüe (VoxCeleb) | 512 | Apache 2.0 | Abierto |
| pyannote/embedding | ResNet (WeSpeaker) | multilingüe | 512 | MIT (con condiciones de uso) | Restringido (gated) |

El modelo aquí descrito se diferencia del base por el ajuste al kirguís, a costa de perder cobertura multilingüe. Frente a x-vector, ECAPA-TDNN suele ofrecer mejor EER en condiciones de ruido, aunque no hay métricas publicadas para esta variante que lo confirmen.

## Limitaciones y advertencias

- No hay métricas de evaluación publicadas: se desconoce el EER real en kirguís y frente al modelo base.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que puede complicar despliegues automatizados y la reproducibilidad.
- El modelo está especializado en kirguís; su rendimiento en otras lenguas o en hablantes con acento marcado no está documentado y probablemente degrade.
- Riesgo de sesgo por el corpus de ajuste: si el dataset está dominado por un género, edad o canal de grabación, el sistema puede fallar de forma sistemática en otros grupos demográficos.
- Sensibilidad a condiciones acústicas: ruido, reverberación, códec telefónico y micrófonos de baja calidad afectan a la calidad del embedding; no se documenta aumento de datos que lo mitigue.
- Uso biométrico: la verificación de voz tiene implicaciones legales (RGPD, consentimiento explícito) y debe calibrarse el umbral con datos propios antes de producción.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de ajuste pueden tener condiciones adicionales no documentadas.
- Sin información sobre el dataset de entrenamiento, no es posible auditar la procedencia de los datos ni el consentimiento de los hablantes.
- El repositorio no incluye documentación de uso, tarjeta de modelo detallada ni scripts de inferencia propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tohirju/ecapa-tdnn-kyrgyz
- Modelo base: https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb
- SpeechBrain (librería): https://speechbrain.github.io/
- Repositorio SpeechBrain en GitHub: https://github.com/speechbrain/speechbrain
- Paper ECAPA-TDNN (Desplanques et al., 2020): https://arxiv.org/abs/2005.07143
- Paper VoxCeleb (Nagrani et al.): https://arxiv.org/abs/1706.08640
