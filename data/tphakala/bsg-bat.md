# tphakala/BSG-BAT

## Resumen

BSG-BAT es una red neuronal convolucional (CNN) disenada para identificar 21 especies de murcielagos europeos a partir de grabaciones de audio ultrasonico. Lo desarrolla el autor tphakala, que publica en Hugging Face conversiones ONNX de los checkpoints originales PyTorch de BSG-BAT v0.21 (depositados en Zenodo). A diferencia de otros clasificadores de murcielagos basados en embeddings, BSG-BAT es un clasificador end-to-end autonomo: no depende de un backbone tipo BirdNET ni reinterpreta la frecuencia de muestreo, sino que procesa espectrogramas log-mel de audio ultrasonico real (banda de 9 a 150 kHz) muestreado a 384 kHz.

El modelo resuelve un problema concreto de bioacustica y monitorizacion de fauna: la identificacion automatica de especies de murcielago en grabaciones de campo, una tarea tradicionalmente manual y costosa. La salida es multi-etiqueta (21 especies mas una clase Background), lo que permite detectar varias especies simultaneamente en una misma ventana de audio. Esta relevancia practica lo hace util para estudios de biodiversidad, evaluaciones de impacto ambiental y monitorizacion continua con sensores.

El repositorio contiene seis checkpoints ONNX independientes (FP32, ~83 MB cada uno) pensados para usarse como ensemble, junto con el codigo original de preprocesado y el script de exportacion. La licencia es CC-BY-4.0 y los pesos estan verificados numericamente contra los originales (diferencia maxima absoluta inferior a 3e-6).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (6x Conv2d + max-pool, 3x capas fully connected) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (ventana deslizante de 512 frames, ~1,024 s por segmento) |
| Tipos de cuantizacion | no disponible (pesos FP32 en los ONNX publicados) |
| Idiomas soportados | en (etiquetas y documentacion en ingles) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (FP32, ~83 MB por checkpoint); checkpoints originales en PyTorch (.pt) |
| Entrada | espectrograma `[batch, 1, 512, 128]` float32 |
| Salida | logits `[batch, 22]` float32 (21 especies + Background) |
| Frecuencia de muestreo | 384 kHz mono |
| Banda de frecuencias | 9-150 kHz (n_fft=1024, hop=768, n_mels=128) |
| Funcion de activacion | sigmoid por clase (multi-etiqueta, entrenado con BCEWithLogits) |

## Arquitectura y entrenamiento

BSG-BAT es una CNN supervisada que opera directamente sobre espectrogramas log-mel. El pipeline de preprocesado es fijo y debe reproducirse exactamente: se parte de un WAV mono a 384 kHz, se calcula un espectrograma mel con n_fft=1024, hop=768, 128 bandas mel entre 9 kHz y 150 kHz, se aplica log10, se normaliza por segmento (media/desviacion tipica, resta de la mediana por bin y recorte a 0-6) y se trocea en ventanas deslizantes de 512 frames con salto de 250 frames (aproximadamente 1,024 s de ventana y 0,5 s de salto). La red recibe tensores `[1, 1, 512, 128]` y produce 22 logits.

El backbone son seis capas convolucionales con max-pooling seguidas de tres capas fully connected. La salida se interpreta con sigmoid por clase, coherente con un entrenamiento multi-etiqueta mediante BCEWithLogits. El autor no detalla en la model card el volumen de datos de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o ajuste fino; esos datos no estan disponibles en la informacion proporcionada. La innovacion destacable es el enfoque end-to-end sobre audio ultrasonico real sin reinterpretacion de la tasa de muestreo, junto con la estrategia de ensemble de seis checkpoints entrenados de forma independiente.

## Capacidades

- Clasificacion multi-etiqueta de 21 especies de murcielagos europeos mas una clase Background.
- Procesamiento de audio ultrasonico real en la banda de 9 a 150 kHz a 384 kHz de muestreo.
- Deteccion simultanea de varias especies en una misma ventana de audio (sigmoid por clase).
- Segmentacion mediante ventana deslizante con solapamiento (512 frames de ventana, 250 de salto).
- Ensemble de seis checkpoints con agregacion configurable (min, max, media o mediana de logits o probabilidades).
- Inferencia via ONNX Runtime en CPU o GPU (proveedores de ejecucion estandar de ONNX).
- No soporta tool calling, function calling, agentes, vision ni audio de voz; es un clasificador de audio especializado.

## Casos de uso

- Monitorizacion de biodiversidad en campo: el modelo clasifica grabaciones continuas de detectores de murcielagos a 384 kHz y permite inventariar especies presentes en un entorno concreto a lo largo del tiempo, sustituyendo la revision manual de horas de audio.
- Evaluacion de impacto ambiental: en estudios previos a instalaciones eolicas o de infraestructura, se procesan grabaciones nocturnas para identificar especies sensibles (por ejemplo, `Rhinolophus` o `Nyctalus`) y fundamentar medidas correctoras.
- Investigacion cientifica en quiropterologia: el ensemble de seis checkpoints y la salida de logits por segmento permiten aplicar umbrales especificos por especie y analizar la incertidumbre, algo util para estudios poblacionales.
- Vigilancia de refugios y colonias: con sensores fijos que graban de forma periodica, el modelo detecta actividad y composicion de especies en cuevas, puentes o edificios, apoyando la conservacion.
- Educacion y divulgacion: aplicaciones que graban audio ultrasonico con hardware asequible y muestran al usuario que especies se han detectado, acercando la bioacustica al publico general.
- Automatizacion de pipelines de analisis acustico: integracion del modelo ONNX en flujos de procesamiento por lotes (por ejemplo, con ONNX Runtime en servidores) para clasificar grandes volumenes de grabaciones de forma reproducible, con checksums SHA256 para verificar la integridad de los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; cada checkpoint FP32 ocupa ~83 MB y la entrada es un tensor pequeno `[batch, 1, 512, 128]`. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 3060, RTX 4090, A100, H100); el modelo no requiere GPU de gama alta.
- Cabe en GPU consumer: si, en practicamente todas; tambien funciona en CPU.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider o proveedores CUDA/TensorRT), con los seis checkpoints cargados en paralelo para el ensemble; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del hardware y del numero de segmentos a procesar.

## Comparativa con modelos similares

| Modelo | Tipo | Especies | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BSG-BAT (este) | CNN end-to-end | 21 especies europeas + Background | Espectrograma log-mel de audio a 384 kHz (9-150 kHz) | CC-BY-4.0 | ONNX en Hugging Face, PyTorch en Zenodo |
| Clasificadores basados en BirdNET | Embeddings + clasificador | Variable | Audio reinterpretado / slow-down | Depende del proyecto | No disponible en la informacion proporcionada |
| Otros clasificadores de murcielagos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento (precision, recall, F1) entre BSG-BAT y alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo cubre 21 especies europeas concretas; las especies fuera de esa lista se clasificaran probablemente como Background o con baja confianza.
- Requiere audio a 384 kHz en formato sin perdida (WAV/FLAC); los codecs con perdida (AAC, MP3, Opus) descartan el contenido ultrasonico y hacen inutil la entrada.
- El remuestreo de grabaciones de menor frecuencia de muestreo a 384 kHz no recupera contenido por encima del Nyquist original, por lo que la deteccion de especies con frecuencias altas puede degradarse.
- El preprocesado debe reproducirse exactamente (parametros de espectrograma, normalizacion y recorte); desviaciones del pipeline original alteran las predicciones.
- Riesgo de falsos positivos y negativos: el umbral por defecto es 0,5 (logit mayor que 0), pero el autor sugiere umbrales especificos por especie usando los logits por segmento.
- No se documentan sesgos de entrenamiento, composicion del dataset ni metricas de validacion en la model card; esos datos no estan disponibles.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; es necesario citar el trabajo original y respetar los terminos de la licencia.
- El rendimiento del ensemble puede variar segun la estrategia de agregacion (min, max, media, mediana); conviene validar la eleccion en el dominio de aplicacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tphakala/BSG-BAT
- Deposito original BSG-BAT v0.21 en Zenodo: https://doi.org/10.5281/zenodo.15495676
