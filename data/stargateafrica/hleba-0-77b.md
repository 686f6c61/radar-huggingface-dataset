# StargateAfrica/Hleba-0.77B

## Resumen

Hleba-0.77B es un modelo de reconocimiento automático del habla (ASR) desarrollado por StargateAfrica, obtenido mediante ajuste fino supervisado de `openai/whisper-medium`. El identificador indica 0,77 mil millones de parámetros, pero el modelo base real es Whisper medium (769 M de parámetros, equivalente a los 0,77B nominales), lo que confirma que la nomenclatura hace referencia al tamaño del encoder-decoder heredado de Whisper. La fecha de creación del repositorio es julio de 2026 y la última actualización, diciembre de 2026.

El modelo resuelve transcripción de audio a texto con la robustez del esquema encoder-decoder de Whisper, pero orientado a un caso de uso regional africano (según se desprende del nombre del autor y la licencia específica "stargate-africa-research-academic-licence"). No obstante, la ficha del modelo en Hugging Face no publica detalles sobre el conjunto de idiomas o lenguas objetivo, ni sobre los datos de ajuste.

Su relevancia hoy radica en que es un ejemplo de ajuste fino de Whisper para lenguas de bajos recursos, con un repositorio de 4,6 GB que sugiere múltiples formatos de pesos o checkpoints, pero con acceso restringido y una licencia académica que limita su explotación comercial. Cualquier evaluación exige solicitar acceso en Hugging Face y leer la licencia completa, no disponible en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium) |
| Parametros totales | ~770 millones (0,77B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (Whisper medium trabaja por ventanas de audio de 30 s, pero el dato no se publica en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | stargate-africa-research-academic-licence |
| Formato de pesos | no disponible (el repositorio ocupa 4,6 GB; probablemente safetensors y/o checkpoints de entrenamiento, sin detalle publicado) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-medium`, un transformer encoder-decoder con 769 M de parámetros, entrenado originalmente para ASR multilingüe y traducción de voz. Hleba-0.77B es un ajuste fino (finetune) del checkpoint base, según los metadatos del repositorio ("base_model:openai/whisper-medium", "base_model:finetune:openai/whisper-medium").

No se ha publicado información sobre el volumen de datos de ajuste, la composición del dataset, el uso de RLHF/DPO ni técnicas de optimización concretas (LoRA, full fine-tuning, destilación, etc.). Tampoco se documenta en la información disponible si se empleó decodificación especulativa, atención lineal u otras innovaciones. El tamaño del repositorio (4,6 GB) es coherente con el peso de Whisper medium en varios formatos, pero no se detalla cuáles.

## Capacidades

- Reconocimiento automático del habla (ASR): transcripción de audio a texto, tarea declarada en la pipeline `automatic-speech-recognition`.
- Traducción de voz a texto (capacidad heredada de Whisper medium), aunque no se documenta si el ajuste la conserva o la degrada.
- Detección de idioma: capacidad nativa de Whisper, no verificada tras el ajuste.
- Manejo de audio con segmentación por ventanas de 30 segundos: característica estructural de Whisper.
- Posible orientación a lenguas africanas: inferida de la licencia y del autor, no confirmada en la ficha.
- Soporte de tool calling, function calling, agentes o razonamiento multi-paso: no aplica (modelo ASR).
- Modo de razonamiento (pensamiento): no aplica.

## Casos de uso

- Transcripción de reuniones y entrevistas en contexto de investigación: el modelo hereda la robustez de Whisper medium para audio de 30 s por segmento, lo que permite procesar grabaciones largas concatenando transcripciones.
- Generación de subtítulos para vídeo: integración con pipelines de ASR (faster-whisper, whisper.cpp) para emitir transcripciones sincronizadas, siempre que la licencia académica lo permita.
- Investigación lingüística sobre lenguas africanas de bajos recursos: el ajuste parece orientado a este ámbito, y su uso académico encaja con la licencia.
- Evaluación comparativa de modelos de habla: punto de referencia para medir la degradación o mejora de Whisper medium tras ajuste fino.
- Prototipos de asistentes de voz en universidades: se puede desplegar localmente con 4-8 GB de VRAM en models quantizados o en FP16, encajando en entornos de laboratorio.
- Archivo y accesibilidad de material audiovisual: transcripción de fondos de audio y podcasts para indexación, con la cautela de la licencia para uso comercial.
- Datos sintéticos para entrenamiento posterior: transcripciones como fuente de pares audio-texto, solo dentro del marco de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

No hay cifras de WER, BLEU, MMLU ni comparativas publicadas en la información proporcionada. Tampoco se indica el conjunto de evaluación ni el idioma o idiomas de prueba.

## Requisitos de hardware

- VRAM estimada: ~3,2 GB en FP16 para inferencia (769 M de parámetros × 2 bytes + activaciones), ~1,6 GB en 8 bits y ~0,8-1 GB en 4 bits, según cuantización estándar de modelos de 0,8B.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM para FP16, como RTX 3060, RTX 4060, RTX 4070 o superiores; A100/H100 si se busca alta concurrencia en batch.
- Cabe en GPU de consumo: sí, en GPUs con 4-8 GB (RTX 3050, RTX 1660, RTX 4060, etc.) en cuantizaciones de 8 y 4 bits.
- Opciones de despliegue: al ser Whisper medium, es compatible con los motores habituales para Whisper (faster-whisper/CT2, whisper.cpp, Hugging Face Transformers, TGI con soporte ASR, vLLM con soporte de modelos de audio según versión). La compatibilidad exacta de los pesos no se detalla en la información.
- Latencia y throughput: no disponible (depende del motor y la GPU; Whisper medium suele rondar 1-3 s para 30 s de audio en GPUs modernas, pero no hay dato publicado para esta versión).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hleba-0.77B (este) | ~769 M | 30 s de audio por ventana | stargate-africa-research-academic-licence | Acceso restringido (gated) |
| openai/whisper-medium | 769 M | 30 s de audio por ventana | MIT | Público |
| openai/whisper-large-v3 | 1,55 B | 30 s de audio por ventana | MIT | Público |
| openai/whisper-small | 244 M | 30 s de audio por ventana | MIT | Público |

Comparación: Hleba-0.77B es esencialmente Whisper medium ajustado. La diferencia principal frente al modelo base es la licencia (académica-restrictiva frente a MIT) y la disponibilidad (acceso restringido frente a descarga libre). Frente a Whisper large-v3 tiene menos parámetros (0,77B frente a 1,55B) y probablemente menor rendimiento general, aunque no hay benchmarks para cuantificarlo. Frente a Whisper small, tiene el triple de parámetros. No hay datos de rendimiento ni de idiomas que permitan comparar de forma justa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada. Whisper medium hereda los sesgos de su entrenamiento base; el ajuste podría amplificarlos o reducirlos, pero no hay datos.
- Riesgo de alucinación: Whisper es propenso a generar transcripciones plausibles en silencios o segmentos ininteligibles; al ser un finetune, el riesgo persiste y no está mitigado según la ficha.
- Restricción de licencia: stargate-africa-research-academic-licence es una licencia no comercial de tipo académico. El uso comercial está restringido, salvo permiso explícito del autor. Leer la licencia completa antes de desplegar.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face y, posiblemente, aprobación manual; esto complica automatizaciones y despliegues reproducibles.
- Idiomas no especificados: no hay información sobre qué lenguas soporta ni sobre su rendimiento en ellas, por lo que no se puede asumir la cobertura multilingüe de Whisper base.
- Sin benchmarks ni métricas de calidad: la ausencia de WER publicado impide validar la mejora respecto a Whisper medium.
- Repositorio con 4,6 GB no troceado explícitamente: conviene verificar formatos de pesos y si hay checkpoints de entrenamiento intermedios antes de integrarlo en producción.
- Riesgo de sobreajuste al dominio de ajuste: los finetunes de ASR suelen degradar el rendimiento en dominios fuera del dataset de entrenamiento, y no se ha publicado la composición del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StargateAfrica/Hleba-0.77B
- Modelo base: https://huggingface.co/openai/whisper-medium
- Perfil del autor: https://huggingface.co/StargateAfrica
- Paper de Whisper (referencia del modelo base): https://arxiv.org/abs/2212.04356
- Repositorio de Whisper (openai): https://github.com/openai/whisper
- Proyecto faster-whisper (motor de inferencia): https://github.com/SYSTRAN/faster-whisper
- Proyecto whisper.cpp: https://github.com/ggerganov/whisper.cpp
