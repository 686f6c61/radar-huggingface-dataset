# wq2012/univ_full_conformer_large_pfas

## Resumen
`univ_full_conformer_large_pfas` es un modelo de extraccion de embeddings de locutor (speaker recognition y speaker verification) desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos de reconocimiento de locutor publicados en articulos (GE2E, Dr-Vectors, ATP y PFAS). El modelo combina un backbone Conformer de tamano "large" con pooling temporal PFAS-SN y produce representaciones de 1280 dimensiones a partir de audio a 16 kHz, con un total de 22.582.159 parametros de inferencia.

Resuelve el problema de obtener embeddings de voz discriminativos y robustos entre dominios (ingles y chino, lectura y conversacion espontanea) sin depender de codigo ni datos propietarios: se ha entrenado con un pool abierto de 12.193 locutores y 464.557 enunciados limpios procedentes de VoxCeleb1/2, CN-Celeb 1+2 y LibriSpeech 960h, con aumento de datos MUSAN, RIR y perturbacion de velocidad en tres vias. Su relevancia actual es de tipo metodologico y de reproducibilidad: forma parte del "FlaxSpeaker Ablation Zoo" como checkpoint legado o de referencia para comparaciones de ablacion en el articulo asociado (arXiv:2612.45261), y el propio autor recomienda usar otros checkpoints del proyecto para despliegues nuevos en produccion.

La licencia Apache 2.0 y los formatos abiertos (SafeTensors y Msgpack) facilitan su uso en investigacion, pero conviene tener presente que no es un producto oficial de Google y que la interfaz de audio es propia de la libreria `flaxspeaker`, no un `AutoFeatureExtractor` estandar de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (variante `large`), backbone de reconocimiento de locutor |
| Parametros totales | 22.582.159 (encoder + cabeza de scoring; excluye pesos de clasificador solo de entrenamiento) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible; se entrena con recortes variables de `U(140, 200)` frames con mascara de validez exacta |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en metadatos del Hub; el entrenamiento cubre corpus en ingles y chino (VoxCeleb, LibriSpeech, CN-Celeb) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` y `flax_model.msgpack` (nativo de Flax) |

Datos adicionales relevantes:

| Parametro | Valor |
|---|---|
| Pooling temporal | PFAS (`pfas`) |
| Objetivo de entrenamiento | Blended Extended-Set Softmax (variante FlaxSpeaker: 0.50 row-softmax + 0.50 extended-set con desplazamiento `-log N`) |
| Scorer de verificacion | PFAS-SN (atención de frames `shared_nonlinear` + ancla global ATP; 8 claves x (32 + 128)) |
| Dimension de salida | 1280 |
| Frontend de audio | Mel logaritmico natural de 80 dimensiones a 16.000 Hz + VAD por energia a nivel de frame + CMVN (`flaxspeaker.AudioFrontend`) |
| Pipeline | `feature-extraction` |
| Libreria | `flaxspeaker` |
| Tamano del repo | 0,6 GB |
| Pasos de entrenamiento | 24.000 pasos x batch 256 (warmup 1.000, semilla 42; ~13,23 epocas) |
| Metrica | EER, minDCF, ROC-AUC |

## Arquitectura y entrenamiento
El modelo usa un backbone Conformer de configuracion `large`, una arquitectura que combina bloques convolucionales y auto-atencion para modelar tanto patrones locales del espectrograma como dependencias temporales largas en la senal de voz. Sobre las representaciones del encoder se aplica un pooling temporal PFAS-SN, una extension de Parameter-Free Attentive Scoring que añade atencion de frames no lineal compartida y un ancla global ATP; la salida final es un vector de 1280 dimensiones por enunciado. El scorer emplea 8 cabezas de atencion con proyecciones de 32 y 128 dimensiones.

El entrenamiento se realizo durante 24.000 pasos con batch de 256 enunciados, semilla 42 y warmup de 1.000 pasos, sobre un pool universal multi-dominio de 12.193 locutores y 464.557 enunciados limpios (VoxCeleb2-dev, VoxCeleb1-dev, CN-Celeb 1+2 y LibriSpeech 960h), sin solapamiento de locutores con los conjuntos de evaluacion, y con aumento de datos mediante perturbacion de velocidad en tres vias, MUSAN y RIR. La funcion de perdida es una variante propia de Extended-Set Softmax que mezcla al 50 % una softmax por fila con una extended-set desplazada por `-log N`, distinta de la formulacion original del articulo. Un detalle de reproducibilidad importante es que el checkpoint se entreno con recortes variables `U(140, 200)` y mascara de validez exacta: la huella de perdida en el paso 0 es 2.4578, coincidente con la ejecucion en CPU float32 del pipeline actual (diferencia inferior a 0.0002 frente al valor archivado en TPU bfloat16), mientras que la variante con recortes fijos de 200 frames se aleja mas de 5 veces.

## Capacidades
- Extraccion de embeddings de locutor de 1280 dimensiones para verificacion e identificacion de hablante.
- Scoring de verificacion mediante la cabeza PFAS-SN, con atencion de frames y ancla global ATP.
- Speaker verification en modo one-to-one (comparacion de dos enunciados) y speaker recognition en modo one-to-many (busqueda contra una galeria).
- Evaluacion multi-dominio: el pool de entrenamiento mezcla ingles y chino, lectura y conversacion espontanea.
- Robusteza frente a ruido, reverberacion y cambios de velocidad gracias al aumento con MUSAN, RIR y perturbacion de velocidad.
- Uso como extractor de caracteristicas (`pipeline_tag: feature-extraction`) para alimentar sistemas posteriores de clustering, diarizacion o bases de datos de locutores.
- Infraestructura JAX/Flax con serializacion en SafeTensors y Msgpack, compatible con aceleracion en TPU y CPU/GPU mediante JAX.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni vision.

## Casos de uso
- Verificacion biométrica de voz en atencion telefonica: el modelo genera un embedding de 1280 dimensiones por llamada y compara con la plantilla del cliente mediante la cabeza PFAS-SN; su entrenamiento con MUSAN y RIR le da robustez frente a ruido de fondo y canal telefonico.
- Identificacion forense y busqueda en galerias de audio: al estar entrenado con VoxCeleb, CN-Celeb y LibriSpeech, permite indexar grabaciones en ingles y chino y recuperar los candidatos mas probables por similitud coseno sobre los embeddings.
- Diarizacion de reuniones y transcripciones: los embeddings por segmento pueden clusterizarse para asignar hablantes a cada turno en un pipeline de transcripcion, con la ventaja de una dimension de salida alta (1280) que separa mejor voces similares.
- Control de acceso en aplicaciones de banca o administracion publica: verificacion en dos pasos combinando el score PFAS-SN con umbrales de EER y minDCF calibrados sobre el conjunto de evaluacion (`eval_results.json`).
- Deteccion de locutores sinteticos o fraudulentos en call centers: comparar el embedding de la llamada entrante con la voz registrada del titular para detectar suplantaciones.
- Investigacion en reconocimiento de locutor: el checkpoint actúa como linea base reproducible del FlaxSpeaker Ablation Zoo para comparar variantes de backbone, pooling y funcion de perdida bajo la misma configuracion de entrenamiento.
- Extraccion de caracteristicas para modelos downstream: usar el modelo como encoder congelado en tareas de segmentacion de hablante, analisis de emociones o reconocimiento de idioma.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la existencia de `eval_results.json` con metricas multi-dominio (EER de 1 y 3 enunciados, minDCF, ROC-AUC, intervalos de confianza bootstrap al 95 % y el subconjunto de 10 locutores de VoxCeleb1-O), pero no se incluyen los valores numericos. Si se documenta la variabilidad estadistica del entrenamiento: la desviacion estandar entre semillas 0-2 del EER agrupado de 1 enunciado es de 0,08-0,41 % absoluto, y el semiancho del intervalo bootstrap con 8.000 ensayos es de aproximadamente 0,8 %.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 22,58 millones de parametros, los pesos en float32 ocupan unos 90 MB y en bfloat16 unos 45 MB, mas el estado del entorno JAX.
- GPU recomendadas: no hay recomendaciones especificas del autor; por tamano, cualquier GPU con al menos 2 GB de VRAM es suficiente, incluidas RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM; el checkpoint se entreno en TPU con precision bfloat16.
- Opciones de despliegue: la libreria nativa es `flaxspeaker` (JAX/Flax) desde PyPI o GitHub; existen pesos en `model.safetensors` y `flax_model.msgpack`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo de audio.
- Latencia y throughput estimados: no disponibles. El frontend Mel de 80 dimensiones a 16 kHz y los recortes de 140 a 200 frames dan una idea del coste, pero no hay cifras publicadas.

## Comparativa con modelos similares
No se dispone de resultados numericos de este checkpoint ni de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad | Datos de rendimiento |
|---|---|---|---|---|---|
| `wq2012/univ_full_conformer_large_pfas` | 22,58 M | Recortes de 140-200 frames a 16 kHz | Apache 2.0 | Hugging Face Hub, PyPI `flaxspeaker`, GitHub | `eval_results.json` mencionado, valores no disponibles |
| `wq2012/univ_full_eres2conformer_xl_diar_adapt` | no disponible | no disponible | no disponible en la informacion | Hugging Face Hub | no disponible |
| `wq2012/univ_full_eres2conformer_xl_vox2_diar` | no disponible | no disponible | no disponible en la informacion | Hugging Face Hub | no disponible |
| `wq2012/univ_full_eres2conformer_base_diar` | no disponible | no disponible | no disponible en la informacion | Hugging Face Hub | no disponible |

Los tres modelos de la coleccion FlaxSpeaker citados en la model card son las alternativas recomendadas por el autor para despliegues nuevos; se basan en backbones ERes2Conformer y estan adaptados a diarizacion, mientras que el modelo de esta ficha es un checkpoint legado del Ablation Zoo.

## Limitaciones y advertencias
- Es un checkpoint legado o de linea base: el autor indica explicitamente que, para despliegues nuevos en produccion, se usen los flagships recomendados de la coleccion principal de FlaxSpeaker en lugar de este modelo.
- No es un producto oficial de Google: el checkpoint y la libreria `flaxspeaker` son una reimplementacion independiente basada en articulos publicados, sin codigo ni datos propietarios.
- Experimento reproducible: el checkpoint solo reproduce las metricas archivadas si se usa exactamente el frontend de `flaxspeaker` (Mel logaritmico natural de 80 dimensiones, VAD por energia y CMVN). No es compatible con `AutoFeatureExtractor` de Hugging Face, por lo que integrarlo en pipelines estandar de transformers requiere trabajo adicional.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existen riesgos de falsos positivos o falsos negativos en verificacion si no se calibran los umbrales por dominio; los resultados dependen del dominio acustico (ingles o chino, lectura o conversacion).
- Sesgos conocidos: no hay datos publicados sobre sesgos de edad, genero o acento; el entrenamiento se limita a VoxCeleb, CN-Celeb y LibriSpeech, por lo que la generalizacion a otros idiomas, acentos o condiciones de grabacion no esta garantizada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un modelo de biometria de voz conviene revisar las normativas aplicables (por ejemplo, RGPD y AI Act) antes de usarlo en identificacion de personas.
- Idiomas soportados: no estan declarados en los metadatos del Hub; la cobertura conocida es ingles y chino por los corpus de entrenamiento.
- Incertidumbre estadistica: el semiancho del intervalo bootstrap al 95 % es de aproximadamente 0,8 % para el EER agrupado, por lo que diferencias menores entre checkpoints pueden no ser significativas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_full_conformer_large_pfas
- Coleccion FlaxSpeaker Ablation Zoo (55 modelos): https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Modelo recomendado `univ_full_eres2conformer_xl_diar_adapt`: https://huggingface.co/wq2012/univ_full_eres2conformer_xl_diar_adapt
- Modelo recomendado `univ_full_eres2conformer_xl_vox2_diar`: https://huggingface.co/wq2012/univ_full_eres2conformer_xl_vox2_diar
- Modelo recomendado `univ_full_eres2conformer_base_diar`: https://huggingface.co/wq2012/univ_full_eres2conformer_base_diar
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Articulo asociado (FlaxSpeaker): https://arxiv.org/abs/2612.45261
- GE2E: https://arxiv.org/abs/1710.10467
- Dr-Vectors: https://arxiv.org/abs/2104.01989
- ATP: https://arxiv.org/abs/2202.12163
- PFAS: https://arxiv.org/abs/2203.05642
