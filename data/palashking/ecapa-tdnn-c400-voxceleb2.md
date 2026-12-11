# PalashKing/ecapa-tdnn-c400-voxceleb2

## Resumen

ECAPA-TDNN (C=400) es un modelo compacto de embeddings de hablante desarrollado por el usuario PalashKing y publicado en Hugging Face. Implementa la arquitectura ECAPA-TDNN descrita por Desplanques et al. (Interspeech 2020), siguiendo el layout `ECAPA_TDNN_GLOB` del toolkit WeSpeaker, pero reduciendo el ancho de canales de 1024 a 400 para facilitar el despliegue en dispositivos de borde. El modelo genera embeddings de 192 dimensiones a partir de características log-Mel de audio de 16 kHz y se utiliza para verificación de hablante mediante similitud coseno.

El modelo se entrenó desde cero sobre VoxCeleb2 con pérdida AAM-Softmax, alcanzando un EER del 3,30% en una partición de validación propia de VoxCeleb2 (5000 utterances, 20k trials). Con solo 4,83 millones de parámetros y un fichero de pesos de aproximadamente 19 MB en FP32, es un candidato realista para inferencia en CPU y dispositivos con recursos limitados.

Es relevante ahora porque demuestra que es posible obtener un rendimiento razonable en verificación de hablante con un modelo muy pequeño entrenado desde cero en un único RTX A6000, lo que abarata la experimentación y el despliegue en entornos de borde. No obstante, el entrenamiento se detuvo en la época 46 de 150 previstas y las métricas publicadas no son directamente comparables con los benchmarks estándar VoxCeleb1-O/E/H.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN, layout `ECAPA_TDNN_GLOB` de WeSpeaker |
| Parametros totales | 4.826.826 (~4,83 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio; ventana de inferencia por utterance) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32) |
| Idiomas soportados | no disponible (entrenado con VoxCeleb2, multilingue pero sesgado a ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (state_dict) |

Especificaciones adicionales: ancho de canales 400, dimension de embedding 192, canales de atencion 128, escala Res2Net 8, pooling de estadisticas atencional con contexto global, tamano de fichero ~19 MB en FP32, checkpoint de la epoca 46 de 150.

## Arquitectura y entrenamiento

La arquitectura es una ECAPA-TDNN con bloques Res2Net de escala 8, modulos SE-Res2Block y pooling de estadisticas atencional con contexto global. La entrada es un tensor `[batch, 80, frames]` con características Kaldi log-Mel de 80 dimensiones, ventana de 25 ms, desplazamiento de 10 ms, sin energia, dither 0 en inferencia y normalizacion de media por utterance (CMN). La salida es un embedding de 192 dimensiones; el modelo publicado es solo el backbone, sin cabeza de clasificacion.

El entrenamiento se realizo desde cero sobre VoxCeleb2 con una particion de validacion disjunta en hablantes (2% de los datos). Se uso perdida AAM-Softmax con margen escalado de 0 a 0,2 entre las epocas 20 y 40 y fijo despues, optimizador SGD con momentum 0,9 y Nesterov, weight decay 1e-4, LR pico de 0,1 con 6 epocas de warmup y decaimiento hasta 5e-5, batch de 256 y chunks aleatorios de 2 s. Como aumentacion se aplicaron ruido MUSAN, reverberacion RIR, SpecAugment (desde la epoca ~15) y perturbacion de velocidad. Todo el entrenamiento corrio en una unica RTX A6000.

## Capacidades

- Extraccion de embeddings de hablante de 192 dimensiones a partir de audio de 16 kHz mono.
- Verificacion de hablante mediante similitud coseno entre embeddings.
- Comparacion de identidad de voz para tareas de autenticacion y diarizacion (con post-procesado adicional).
- Entrada de audio en multiples idiomas por la composicion de VoxCeleb2, aunque el sesgo hacia ingles es notable.
- Inferencia en CPU y GPU con un coste computacional muy bajo (~4,83 M de parametros).
- No soporta tool calling, function calling, agentes, vision ni audio generativo: es exclusivamente un extractor de embeddings de voz.
- No dispone de modo de razonamiento ni de generacion de texto.

## Casos de uso

- Verificacion de hablante en autenticacion biomedica local: el modelo genera un embedding de 192 dimensiones por utterance y se compara con el template del usuario mediante similitud coseno; su tamano de 19 MB permite ejecutarlo en el propio dispositivo sin envio de audio a la nube.
- Control de acceso por voz en dispositivos de borde: al tener solo 4,83 M de parametros, cabe en Raspberry Pi o moviles con inferencia en CPU, y el coste de extraccion de caracteristicas Kaldi log-Mel es muy bajo.
- Diarizacion de reuniones (como extractor de embeddings): combinado con un clustering (por ejemplo, spectral clustering o AHC) sobre los embeddings por segmento, permite agrupar intervenciones por hablante en grabaciones de entrevistas o reuniones.
- Deteccion de locutor en pipelines de transcripcion: etiquetar segmentos de audio con el hablante antes de pasarlos a un ASR, usando el embedding como firma para separar voces en un audio largo.
- Investigacion en compresion de modelos: al ser una version reducida de ECAPA-TDNN (canales 400 frente a 1024), sirve como baseline para estudiar el impacto del ancho de canales en el EER y en la robustez al ruido.
- Prototipado de sistemas de verificacion en entornos con recursos limitados: util para validar pipelines de verificacion (extraccion, normalizacion, scoring coseno, calibracion de umbral) antes de invertir en modelos mas grandes.
- Filtrado de audio por hablante en conjuntos de datos: extraer embeddings de un corpus y agrupar o filtrar utterances por similitud para limpiar datasets de habla.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre una particion de validacion propia de VoxCeleb2 (5000 utterances, 20k trials), con scoring coseno:

| Checkpoint | EER |
|---|---|
| Epoca 34 | 3,92% |
| Epoca 38 | 3,77% |
| Epoca 46 (modelo publicado) | 3,30% |

Robustez (epoca 38): EER 4,18% en limpio y 6,07% con ruido MUSAN/RIR anadido.

Advertencia: estos resultados no son de VoxCeleb1-O/E/H y no son comparables con las cifras publicadas en esos benchmarks. No se han publicado resultados en VoxCeleb1-O en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el modelo (19 MB de pesos) mas el coste de las activaciones, que es minimo para utterances de pocos segundos.
- GPU recomendadas: cualquier GPU moderna; se entreno en una RTX A6000, pero para inferencia basta una GTX 1650, RTX 3060 o superior. Tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo e incluso en CPU y en dispositivos de borde.
- Opciones de despliegue: PyTorch nativo (script de ejemplo en la model card), exportacion a TorchScript u ONNX no documentada pero viable por la simplicidad del grafo; no se mencionan integraciones con vLLM, TGI o llama.cpp (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por utterance en GPU y de decenas de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Embedding | Entrenamiento | EER publicado | Licencia |
|---|---|---|---|---|---|
| PalashKing/ecapa-tdnn-c400-voxceleb2 | ~4,83 M | 192 | VoxCeleb2, 46/150 epocas | 3,30% en validacion propia de VoxCeleb2 | Apache 2.0 |
| ECAPA-TDNN original (Desplanques et al.) | ~20-22 M (canales 1024) | 192 | VoxCeleb2 completo | ~0,9-1,0% en VoxCeleb1-O (referencia) | Codigo de referencia |
| WeSpeaker ECAPA_TDNN_GLOB | ~20 M (canales 1024) | 192 | VoxCeleb2 | ~0,9-1,1% en VoxCeleb1-O (referencia) | Apache 2.0 (toolkit) |
| Modelos tipo x-vector reducidos | variable | 512 o menos | VoxCeleb2 | no disponible | variable |

Nota: las cifras de los modelos de referencia corresponden a la literatura publicada y no a una evaluacion directa con el mismo protocolo; la comparacion es orientativa. Este modelo no ha sido evaluado en VoxCeleb1-O, por lo que la comparacion de EER no es estrictamente equivalente.

## Limitaciones y advertencias

- Entrenado unicamente con VoxCeleb2 (entrevistas de famosos, multilingue pero sesgado a ingles); no se ha evaluado en telefono, campo lejano o voz infantil.
- Entrenamiento detenido en la epoca 46 de 150: el modelo no esta completamente convergido.
- No se proporciona umbral de decision; es necesario calibrarlo con datos propios.
- Robustez limitada al ruido: el EER sube de 4,18% a 6,07% con ruido MUSAN/RIR en el checkpoint de la epoca 38.
- Las metricas publicadas no son comparables con VoxCeleb1-O/E/H; no hay resultados oficiales en esos benchmarks.
- Riesgo de falsos positivos y negativos en verificacion si no se calibra el umbral por dominio.
- Uso previsto limitado a investigacion, extraccion de embeddings y despliegue en borde; el autor prohibe explicitamente el uso para vigilancia o identificacion de personas sin consentimiento.
- Licencia Apache 2.0 permite uso comercial, pero las consideraciones eticas y legales sobre biometria de voz (RGPD, consentimiento) recaen en el integrador.
- No hay informacion sobre sesgos por genero, edad o acento mas alla de la composicion de VoxCeleb2.

## Enlaces

- Hugging Face: https://huggingface.co/PalashKing/ecapa-tdnn-c400-voxceleb2
- Paper ECAPA-TDNN (Desplanques et al., Interspeech 2020): https://arxiv.org/abs/2005.07143
- WeSpeaker toolkit: https://github.com/wenet-e2e/wespeaker
- VoxCeleb2 (Chung et al., Interspeech 2018): https://www.robots.ox.ac.uk/~vgg/data/voxceleb/vox2.html
- Repositorio de codigo del modelo: no disponible como enlace separado (los ficheros `model.py`, `pooling_layers.py` y `config.yaml` estan en el propio repo de Hugging Face)
