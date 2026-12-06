# Sameer0313/kashmiri-whisper-lora

## Resumen

kashmiri-whisper-lora es un adaptador LoRA de PEFT sobre el modelo de reconocimiento automatico del habla openai/whisper-large-v3-turbo, desarrollado por Sameer0313 para la transcripcion de kashmiri en ortografia perso-arabe. El objetivo es cubrir una lengua de bajos recursos para la que los modelos ASR multilingues genericos rinden de forma deficiente, preservando las vocales nativas del kashmiri (grafemas como `ـٕ`, `ٲ`, `ۄ`, `ۆ` y `ؠ`) que los tokenizadores de Whisper no representan de forma fiable.

El adaptador se entrena sobre dos conjuntos de datos abiertos de voz kashmiri (uno de sintesis de alta calidad y otro de habla conversacional) y se distribuye como pesos PEFT en safetensors, con un tamano de repositorio de 0,3 GB. El modelo base aporta 809 millones de parametros y una ventana de audio de 30 segundos, mientras que el adaptador anade matrices de bajo rango en las proyecciones de atencion y en las capas fully connected del encoder y del decoder.

La relevancia actual es doble: por un lado, demuestra un flujo de trabajo reproducible de ajuste fino parametrizado eficiente (PEFT) para lenguas de bajos recursos con hardware modesto (una unica Tesla P100 de 16 GB); por otro, publica metricas explicitas de error (CER 22,42 %, WER 63,29 %) que permiten evaluar con honestidad su viabilidad en produccion, donde el WER sigue siendo alto para uso sin supervision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (transformer encoder-decoder) con adaptadores LoRA de PEFT |
| Parametros totales | 809 millones (modelo base); adaptador LoRA de bajo rango sobre q_proj, k_proj, v_proj, out_proj, fc1 y fc2 |
| Parametros activos | no disponible (no es MoE; el adaptador LoRA es denso y de rango 64) |
| Longitud de contexto | 30 segundos de audio por ventana (limite nativo de Whisper); no disponible el contexto textual maximo |
| Tipos de cuantizacion | no disponible (el repositorio solo publica pesos safetensors en fp16/fp32) |
| Idiomas soportados | ks (kashmiri), ur (urdu, como idioma de control del tokenizador) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base openai/whisper-large-v3-turbo |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA de Whisper large-v3-turbo, un transformer encoder-decoder con atencion completa en el encoder y decodificacion autorregresiva. El adaptador emplea rango r=64, alpha=128 y dropout=0,05, aplicado a las proyecciones de query, key, value y salida de la atencion, asi como a las dos capas fully connected del bloque feed-forward, tanto en encoder como en decoder. El entrenamiento se realizo durante 8 epocas con AdamW y decaimiento coseno, tasa de aprendizaje 1,5e-4, tamano de lote efectivo 16 (4 por dispositivo con acumulacion de gradiente 4), sobre una NVIDIA Tesla P100 de 16 GB durante 26.356 segundos (aproximadamente 7,32 horas).

Los datos de entrenamiento proceden de dos fuentes: gopikrishnan2005/kashmiri-text-to-speech, con grabaciones de voz kashmiri nativa foneticamente equilibradas y calidad de estudio, y umar1103/converteddatanew, con enunciados de habla conversacional natural. No se documenta el numero total de horas de audio ni la composicion exacta del dataset, ni si se aplicaron etapas de RLHF o DPO (no aplicables en un modelo ASR). La innovacion principal es la adaptacion de bajo coste de un backbone multilingue de 809 M de parametros a una ortografia perso-arabe especifica, sin reentrenar el modelo completo.

## Capacidades

- Transcripcion de voz continua en kashmiri a ortografia perso-arabe, preservando las vocales nativas del idioma.
- Reconocimiento de habla leida y conversacional, gracias a la combinacion de un corpus de estudio y otro de habla natural.
- Generacion de transcripciones con decodificacion por haces (num_beams configurable, 2 en el ejemplo del autor) y max_new_tokens de hasta 225.
- Procesamiento de audio a 16 kHz con ventanas de 30 segundos, el limite nativo de Whisper.
- Soporte del idioma urdu como control del tokenizador del procesador, aunque el ajuste esta orientado a kashmiri.
- No soporta tool calling, function calling, razonamiento multi-paso ni agentes: es un modelo puramente ASR.
- No dispone de modo thinking, vision ni audio generation; la salida es unicamente texto transcrito.

## Casos de uso

- Transcripcion de archivos de audio kashmiri para archivo y preservacion linguistica: el adaptador convierte grabaciones de 16 kHz en texto perso-arabe con las vocales nativas, adecuado para digitalizar material oral de comunidades kashmiri.
- Subtitulado de videos y emisiones en kashmiri: con ventanas de 30 segundos y decodificacion por haces, puede integrarse en pipelines de postproduccion para generar subtitulos que luego se revisan manualmente, dado el WER del 63 %.
- Investigacion en linguistica computacional de lenguas de bajos recursos: sirve como linea base reproducible para comparar tecnicas de adaptacion PEFT y para estudiar el impacto de la ortografia perso-arabe en el error de transcripcion.
- Generacion de corpus textuales a partir de entrevistas orales: transcripcion asistida de entrevistas etnograficas o historias orales, con correccion humana posterior para compensar los errores de caracter.
- Prototipado de asistentes de voz en kashmiri: el adaptador puede conectarse a un pipeline ASR + LLM + TTS para demostrar interfaces conversacionales en esta lengua, aceptando la latencia y el error actuales como limitaciones de prototipo.
- Evaluacion comparativa de adaptadores LoRA para ASR: al publicar CER, WER y curvas de perdida, el modelo sirve como referencia en estudios que comparan rangos LoRA, tasas de aprendizaje o composicion de datasets en lenguas de bajos recursos.
- Docencia y formacion en PEFT: el repositorio documenta hiperparametros, hardware y tiempos de entrenamiento, lo que lo convierte en un ejemplo practico para ensenar ajuste fino eficiente de modelos de voz.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Character Error Rate (CER) | 22,42 % |
| Word Error Rate (WER) | 63,29 % |
| Perdida de evaluacion final | 0,5968 |
| Perdida de entrenamiento final | 0,6382 |
| Epocas | 8,0 |
| Tamano de lote efectivo | 16 (4 por dispositivo x 4 de acumulacion) |
| Optimizador y scheduler | AdamW con decaimiento coseno, LR 1,5e-4 |
| Hardware de entrenamiento | NVIDIA Tesla P100 (16 GB de VRAM) |
| Tiempo de entrenamiento | 26.356 segundos (aproximadamente 7,32 horas) |

No se han publicado resultados comparativos con otros modelos ASR para kashmiri en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en fp16 ocupa aproximadamente 1,6 GB de pesos; con el adaptador LoRA y los buffers de activacion, la inferencia cabe en torno a 3-4 GB de VRAM en fp16.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente. Para lotes grandes o mayor throughput, A100 o H100 no son necesarias pero aceleran el proceso.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, e incluso en GPUs integradas con suficiente memoria compartida, aunque con mayor latencia.
- Opciones de despliegue: transformers con peft (flujo documentado por el autor), vLLM no soporta adaptadores Whisper de forma nativa, llama.cpp y Ollama no soportan Whisper large-v3-turbo con adaptadores PEFT; la opcion practica es un servidor Python con transformers + peft o un wrapper tipo FastAPI.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la longitud del audio. En una P100, el entrenamiento de 8 epocas tardo 7,32 horas, lo que da una idea del orden de magnitud del coste por epoca, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | CER / WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sameer0313/kashmiri-whisper-lora | 809 M (base) + LoRA | 30 s | 22,42 % / 63,29 % | apache-2.0 | Hugging Face |
| openai/whisper-large-v3-turbo (base) | 809 M | 30 s | no disponible para kashmiri | apache-2.0 | Hugging Face |
| Whisper large-v3 (original) | 1.550 M | 30 s | no disponible para kashmiri | apache-2.0 | Hugging Face |
| MMS (Meta) para kashmiri | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con alternativas especificas para kashmiri no esta disponible en la informacion proporcionada; el modelo base Whisper large-v3-turbo no publica metricas desagregadas por lengua para kashmiri.

## Limitaciones y advertencias

- WER del 63,29 %: un tercio o mas de las palabras se transcriben incorrectamente, lo que hace inviable el uso sin revision humana en la mayoria de escenarios de produccion.
- CER del 22,42 %: incluso a nivel de caracter, el error es elevado; la ortografia perso-arabe y las vocales nativas pueden verse afectadas.
- Sesgos conocidos: el entrenamiento se limita a dos datasets abiertos, por lo que el modelo puede fallar con acentos regionales, habla ruidosa o registros no representados en el corpus.
- Riesgo de alucinacion: como todo modelo generativo de Whisper, puede producir texto plausible que no corresponde al audio, especialmente en segmentos silenciosos o con ruido.
- Limitacion de contexto: ventana fija de 30 segundos; audios mas largos requieren segmentacion manual o automatica, con riesgo de cortes en fronteras de frase.
- Limitacion de idioma: solo kashmiri (y urdu como control del tokenizador); no debe usarse para otras lenguas sin reentrenamiento.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo base Whisper large-v3-turbo tambien es apache-2.0, por lo que no hay restricciones adicionales conocidas; aun asi, conviene verificar la procedencia de los datasets de entrenamiento.
- Caveat para produccion: el repositorio no documenta el numero de horas de audio ni la composicion exacta del dataset, lo que dificulta estimar la cobertura y la robustez del modelo.
- No soporta cuantizacion documentada ni despliegue en llama.cpp u Ollama, lo que limita las opciones de inferencia en entornos sin Python.

## Enlaces

- Hugging Face: https://huggingface.co/Sameer0313/kashmiri-whisper-lora
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de sintesis: https://huggingface.co/datasets/gopikrishnan2005/kashmiri-text-to-speech
- Dataset conversacional: https://huggingface.co/datasets/umar1103/converteddatanew
- Repositorio del proyecto: https://github.com/sameerahmad86232/cipher
