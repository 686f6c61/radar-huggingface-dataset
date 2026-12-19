# VasilisAsim/wavlm-finetuned-cremad

## Resumen

VasilisAsim/wavlm-finetuned-cremad es un modelo de clasificacion de audio basado en la arquitectura WavLM, publicado en Hugging Face por el usuario VasilisAsim. El nombre indica que se trata de un ajuste fino (fine-tuning) de WavLM sobre el conjunto de datos CREMA-D (Crowd-sourced Emotional Multimodal Actors Dataset), orientado a la clasificacion de emociones en audio, aunque la model card no lo confirma de forma explicita al estar generada automaticamente y sin completar.

El modelo cuenta con 94.580.342 parametros y un repositorio de 0,8 GB en formato safetensors, con pipeline de audio-classification y compatibilidad con la libreria transformers. Su relevancia practica es limitada: apenas registra 24 descargas y 0 likes, la model card no aporta informacion tecnica sustantiva y no se declara licencia ni idiomas soportados, lo que lo convierte en un artefacto de investigacion o experimento personal mas que en un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WavLM (transformer para representaciones de voz auto-supervisadas) |
| Parametros totales | 94.580.342 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en WavLM, una arquitectura transformer disenada para representaciones de voz auto-supervisadas que combina enmascaramiento predictivo con modelado de mezcla de hablantes y denoising. El tamano de pesos (94,58 millones de parametros) corresponde a la variante base de WavLM. La cabecera de clasificacion de audio indica que se ha realizado un ajuste fino supervisado para una tarea de clasificacion de audio, presumiblemente reconocimiento de emociones dado el nombre "cremad".

No hay informacion disponible sobre el numero de tokens o horas de audio de entrenamiento, la composicion del dataset de ajuste fino, si se aplicaron tecnicas de RLHF o DPO (poco habituales en clasificacion de audio), ni sobre hiperparametros, regimen de precision o detalles de la cabecera de clasificacion. La model card esta generada automaticamente y todos los campos relevantes aparecen como "[More Information Needed]".

## Capacidades

- Clasificacion de audio: el pipeline declarado es audio-classification, por lo que la salida esperada es una distribucion de probabilidad sobre clases predefinidas.
- Reconocimiento de emociones en voz: por el nombre del modelo (cremad), cabe inferir que las clases corresponden a emociones del dataset CREMA-D (ira, asco, miedo, felicidad, neutral, tristeza), aunque no se confirma en la informacion disponible.
- Procesamiento de senal de voz: WavLM trabaja directamente sobre formas de onda de audio, sin necesidad de extraer caracteristicas manualmente.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, soporte de agentes ni capacidades multilingues, al ser un modelo discriminativo de audio.
- No se ha documentado ningun modo especial (thinking mode, audio generation, etc.).

## Casos de uso

- Analisis de emociones en grabaciones de call center: el modelo podria clasificar segmentos de audio de llamadas para detectar clientes frustrados o satisfechos, siempre que se valide su rendimiento real antes de usarlo en produccion, dado que no hay metricas publicadas.
- Anotacion asistida de corpus de voz: util como preetiquetador para acelerar el etiquetado manual de emociones en datasets propios de habla espanola o inglesa, revisando despues las predicciones.
- Investigacion academica en reconocimiento de emociones: sirve como punto de partida para comparar tecnicas de fine-tuning sobre WavLM frente a otros modelos como HuBERT o Wav2Vec2.
- Clasificacion de audios cortos en prototipos: integrable en pipelines de transformers para experimentos rapidos de clasificacion de clips de voz en notebooks o entornos de investigacion.
- Deteccion de tono en encuestas de satisfaccion: analisis de respuestas abiertas grabadas para agregar senales emocionales a estudios de experiencia de cliente, con validacion previa.
- Filtrado de contenido en plataformas de audio: como componente auxiliar para marcar clips con carga emocional elevada, aunque su fiabilidad no esta documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en fp32 (94,58 M de parametros x 4 bytes) y unos 0,2 GB en fp16/bf16, mas el overhead de activaciones y buffers de audio.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente, incluidas RTX 3060, RTX 4060, RTX 4090; tambien funciona en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (pipeline audio-classification), TorchServe, FastAPI con transformers, o exportacion a ONNX Runtime para inferencia optimizada. No hay versiones GGUF ni soporte documentado en llama.cpp u Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VasilisAsim/wavlm-finetuned-cremad | 94,58 M | no disponible | Clasificacion de audio (emociones) | no disponible | Hugging Face, 24 descargas |
| microsoft/wavlm-base | ~94,6 M | no disponible | Representaciones de voz auto-supervisadas | MIT | Hugging Face, ampliamente usado |
| facebook/hubert-base-ls960 | ~94,5 M | no disponible | Representaciones de voz | MIT | Hugging Face, ampliamente usado |
| superb/wav2vec2-base-superb-er | ~95 M | no disponible | Reconocimiento de emociones | Apache 2.0 | Hugging Face, benchmark SUPERB |

La comparativa muestra que el modelo es un fine-tuning de un backbone estandar (WavLM base), pero carece de la documentacion, licencia y metricas publicas que si acompanan a los modelos de referencia de Microsoft, Meta y los benchmarks SUPERB.

## Limitaciones y advertencias

- Model card vacia: todos los campos relevantes (licencia, datos de entrenamiento, evaluacion, uso previsto) aparecen como "[More Information Needed]", lo que impide evaluar su idoneidad.
- Sin licencia declarada: no se puede asumir permiso de uso comercial; en ausencia de licencia explicita, el uso en produccion es juridicamente arriesgado.
- Sin metricas publicadas: no hay evidencia de precision, recall, F1 ni matriz de confusion sobre CREMA-D ni sobre otros conjuntos.
- Sesgos desconocidos: al no documentarse la composicion del dataset de ajuste fino, no se puede evaluar el sesgo por idioma, genero, edad o acento.
- Riesgo de sobreajuste al dataset CREMA-D: el dataset original es de actores estadounidenses con emociones actuadas, por lo que la generalizacion a voz espontanea es dudosa.
- Idiomas no declarados: el dataset CREMA-D es en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Baja adopcion: 24 descargas y 0 likes sugieren que el modelo no ha sido validado por la comunidad.
- No apto para tareas generativas: es un clasificador, no un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/VasilisAsim/wavlm-finetuned-cremad
- Paper de WavLM: https://arxiv.org/abs/2110.13900
- Paper de Wav2Vec 2.0 (referencia en el tag arxiv:1910.09700): https://arxiv.org/abs/1910.09700
- Dataset CREMA-D: https://github.com/CheyneyComputerScience/CREMA-D
- Modelo base microsoft/wavlm-base: https://huggingface.co/microsoft/wavlm-base
