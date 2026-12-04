# shri171981/whisper-medium-hi-disfluency-nppe2

## Resumen

whisper-medium-hi-disfluency-nppe2 es un ajuste fino completo del modelo openai/whisper-medium (763.857.920 parametros) sobre habla en hindi para producir transcripciones verbatim, es decir, conservando las disfluencias del hablante (muletillas como हम्म, अ, हां). Lo desarrolla el usuario shri171981 y se publica con licencia Apache 2.0. El problema que aborda es concreto: los sistemas ASR convencionales tienden a normalizar y eliminar las pausas y muletillas, lo que impide recuperar la forma literal de lo dicho.

El modelo se creo para la competicion de Kaggle "Automatic Disfluency Restoration" del curso IITM BS Deep Learning Practice NPPE-2. Su uso previsto no es la transcripcion directa, sino la puntuacion de candidatos de muletilla: dado un audio y una transcripcion limpia, se evalua log p(texto | audio) para decidir que rellenos insertar y donde. Es, por tanto, un componente de un pipeline de restauracion de disfluencias, no un ASR de proposito general.

Por su tamano (medium de Whisper) y su especializacion en hindi, resulta relevante para quien trabaje en transcripcion fiel de entrevistas, corpus orales o evaluacion de sistemas de reconocimiento de habla en hindi. El contexto de audio es el estandar de Whisper (ventanas de 30 segundos), y el repo ocupa unos 1,5 GB en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium de OpenAI) |
| Parametros totales | 763.857.920 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (ventana de audio estandar de Whisper, 30 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se parte de openai/whisper-medium, un transformer encoder-decoder con atencion completa entrenado originalmente para ASR multilingue y traduccion de habla. El ajuste fino es completo (no LoRA ni adaptadores), y se realizo con los siguientes hiperparametros declarados por el autor: 5 epocas, optimizador Adafactor, learning rate 1e-5, precision fp16 y gradient checkpointing. Los datos de entrenamiento se limitan al split de entrenamiento de la competicion, aproximadamente 720 clips de audio en hindi.

La innovacion no esta en la arquitectura sino en el objetivo: el modelo aprende a reproducir el habla tal cual se pronuncia, incluyendo rellenos y vacilaciones, en lugar de generar una transcripcion limpia. En inferencia se emplea como modelo de puntuacion: para cada posible candidato de muletilla en una posicion dada, se calcula la log-probabilidad condicionada al audio y se elige la mejor insercion. No se documentan en la informacion disponible detalles sobre composicion del dataset, duracion total de audio ni si hubo etapas de RLHF o DPO.

## Capacidades

- Reconocimiento de habla en hindi con salida verbatim, preservando muletillas y vacilaciones.
- Puntuacion de secuencias: calculo de log p(texto | audio) para comparar transcripciones candidatas.
- Restauracion de disfluencias: insercion de rellenos (हम्म, अ, हां) sobre una transcripcion limpia dada.
- Modelo especializado en un unico idioma (hindi); no se declara soporte multilingue.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico.
- No se documenta modo de razonamiento explicito ni capacidades de vision o audio mas alla del ASR.
- Capacidad de transcripcion de audio de hasta 30 segundos por ventana, segun el diseno de Whisper.

## Casos de uso

- Restauracion de disfluencias en corpus orales: dado un audio y su transcripcion limpia, usar el modelo para puntuar candidatos de muletilla y reconstruir la forma literal del habla, util en linguistica de corpus.
- Transcripcion fiel de entrevistas en hindi: conservar pausas y rellenos permite analizar patrones de duda, fluidez y estilo oral en estudios cualitativos.
- Evaluacion de sistemas ASR: servir como referencia de puntuacion para medir cuanto se desvian otros transcriptores de la forma verbatim en hindi.
- Investigacion en reconocimiento de habla: banco de pruebas para estudiar el equilibrio entre transcripcion limpia y verbatim en un idioma de bajos recursos como el hindi.
- Generacion de datos de entrenamiento: producir transcripciones con disfluencias para entrenar o aumentar modelos de restauracion de texto oral.
- Analisis de fluidez en logopedia o ensenanza de idiomas: detectar densidad y posicion de muletillas en grabaciones de estudiantes de hindi, siempre con supervision humana.
- Prototipos de subtitulado verbatim para hindi: en entornos controlados, generar subtitulos que reflejen el habla real para produccion audiovisual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 1,5-2 GB para los pesos (763,8 M de parametros) mas memoria de activaciones y buffers de audio.
- Cabe en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o mas; tambien puede ejecutarse en CPU, con mayor latencia.
- GPU recomendadas para lotes grandes o puntuacion masiva de candidatos: A100, H100 o L40S.
- Despliegue: transformers con PyTorch, o conversion a otros formatos (ONNX, CTranslate2) para servir; no se documenta soporte nativo en vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Objetivo | Licencia |
|---|---|---|---|---|---|
| whisper-medium-hi-disfluency-nppe2 | 763,8 M | ventana de 30 s | hindi | ASR verbatim y puntuacion de disfluencias | Apache 2.0 |
| openai/whisper-medium | 769 M | ventana de 30 s | multilingue | ASR y traduccion | Apache 2.0 |
| openai/whisper-small | 244 M | ventana de 30 s | multilingue | ASR y traduccion | Apache 2.0 |

Frente a whisper-medium original, este ajuste sacrifica cobertura multilingue y salida normalizada a cambio de fidelidad verbatim en hindi. Frente a whisper-small, ofrece mayor capacidad pero un coste de inferencia superior. No se dispone de datos de rendimiento comparativo en la informacion disponible.

## Limitaciones y advertencias

- Entrenado con un conjunto muy reducido (unas 720 clips) y solo 5 epocas, lo que limita la generalizacion a dominios y acentos no vistos.
- Especializado exclusivamente en hindi; su uso con otros idiomas producira resultados degradados.
- Disenado para puntuar candidatos sobre una transcripcion limpia, no como ASR autonomo de proposito general.
- Riesgo de alucinacion inherente a los modelos generativos de Whisper, especialmente en audio ruidoso o con silencios largos.
- No se documentan sesgos demograficos ni de acento; al entrenarse con datos de competicion, puede reflejar los sesgos de esa muestra.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden imponer condiciones adicionales que deben verificarse.
- No hay benchmarks publicados que respalden su calidad en produccion; conviene evaluarlo en el dominio objetivo antes de desplegarlo.
- La fecha de creacion registrada (2026-11-29) debe tratarse con cautela; no se dispone de informacion adicional sobre el autor ni mantenimiento posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shri171981/whisper-medium-hi-disfluency-nppe2
- Modelo base: https://huggingface.co/openai/whisper-medium
- Paper de Whisper (Radford et al.): https://arxiv.org/abs/2212.04356
- Repositorio oficial de Whisper: https://github.com/openai/whisper
