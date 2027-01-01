# wq2012/univ_mamba_small_ge2e

## Resumen

`univ_mamba_small_ge2e` es un modelo de extraccion de embeddings de hablante (speaker verification / speaker recognition) desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos clasicos de reconocimiento de hablante basada unicamente en articulos publicados. El modelo combina un backbone Mamba de tamano "small" con pooling temporal atencional (`asp`) y un objetivo de entrenamiento GE2E softmax con centroides leave-one-out exactos, produciendo embeddings de 192 dimensiones que se comparan mediante similitud coseno.

Su relevancia es fundamentalmente metodologica: se trata de un checkpoint de ablacion ("Tier 1 Controlled Zoo") entrenado sobre un subconjunto controlado de 381 hablantes y 9.447 enunciados procedentes de LibriSpeech, CN-Celeb2 y VoxCeleb1, con 1.028.674 parametros de inferencia. No esta pensado como modelo de produccion ni como estado del arte, sino como punto de referencia reproducible para comparaciones relativas dentro del benchmark de FlaxSpeaker.

La arquitectura Mamba (state space model) aplicada a reconocimiento de hablante es una alternativa poco frecuente frente a los esquemas TDNN/Conformer dominantes, lo que convierte a este checkpoint en un caso de estudio interesante para investigadores que evaluen backbones SSM en tareas de audio de hablante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (state space model) con pooling temporal atencional (`asp`) y cabeza GE2E softmax |
| Parametros totales | 1.028.674 (encoder + cabeza de scoring; excluye pesos del clasificador solo de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; durante el entrenamiento se usaron recortes variables de 90 a 180 frames |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo agnostico al idioma; entrenado con LibriSpeech, CN-Celeb2 y VoxCeleb1) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y Flax Msgpack (`flax_model.msgpack`) |

## Arquitectura y entrenamiento

El modelo usa un backbone Mamba (`small`) seguido de una cabecera de pooling temporal atencional (`asp`, repurposed del articulo de ATP para identificacion de idioma, arXiv:2202.12163) y una cabeza de entrenamiento GE2E softmax (Wan et al., 2018, Eq. 6) con centroides leave-one-out exactos. La verificacion en inferencia se realiza con similitud coseno (`cosine`) sobre embeddings de 192 dimensiones. El frontend de audio es un Mel log-natural de 80 dimensiones a 16.000 Hz con VAD por energia a nivel de frame y CMVN, implementado en `flaxspeaker.AudioFrontend` (no es un `AutoFeatureExtractor` de Hugging Face).

El entrenamiento se realizo con 4.600 pasos de gradiente, mini-batches de 32 enunciados (8 hablantes x 4 enunciados por hablante), aproximadamente 15,58 epocas sobre 9.447 enunciados de 381 hablantes en un corpus controlado de tres dominios, en una estacion de trabajo con CPU y semilla 42. Se aplico un margen de seguridad de `+2` epocas y un warmup de 460 pasos. La evolucion del EER agrupado universal fue de 26,36 % (1-utt) / 23,50 % (3-utt) en el paso 400 a 19,57 % (1-utt) / 16,57 % (3-utt) en el paso 4.600. La desviacion estandar entre semillas 0-2 para el EER 1-utt agrupado es de 0,08-0,41 % absoluto, y la semianchura del intervalo bootstrap al 95 % con 8.000 ensayos es de ~0,8 %. El checkpoint no reproduce los resultados a gran escala de los articulos originales.

## Capacidades

- Extraccion de embeddings de hablante de 192 dimensiones para verificacion (uno-a-uno) e identificacion (uno-a-muchos).
- Reconocimiento de hablante con pooling temporal atencional sobre secuencias de audio de longitud variable.
- Comparacion de embeddings por similitud coseno, con umbrales calibrables por EER, minDCF y ROC-AUC.
- Funciona como extractor de caracteristicas (`feature-extraction`) en el pipeline de Hugging Face.
- No dispone de capacidades de generacion de texto, razonamiento simbolico, codigo, matematicas ni vision.
- No soporta tool calling ni comportamiento de agente.
- No tiene modo thinking ni capacidades de audio mas alla del embedding de hablante.
- Multilingue de facto: al consistir en un extractor acustico de identidad de hablante entrenado sobre corpora en ingles y chino, no depende del idioma del contenido.

## Casos de uso

- Linea base academica para ablaciones de arquitectura: sirve como referencia controlada (misma semilla, mismo corpus de 381 hablantes) frente a otros backbones del zoo de FlaxSpeaker (TDNN, Conformer, etc.) para medir el efecto de cambiar Mamba por otra arquitectura.
- Experimentos de investigacion con modelos de estado (SSM): permite evaluar si un backbone Mamba ofrece ventajas frente a estructuras convolutionales o Transformer en tareas de audio estructuralmente secuenciales y de longitud variable.
- Prototipos de verificacion de hablante en entornos de bajo recurso: con 1,03 M de parametros se puede ejecutar en CPU, lo que resulta util para pruebas de concepto en dispositivos sin GPU o para experimentos docentes con presupuesto minimo.
- Validacion de pipelines de extraccion de caracteristicas: sirve para comprobar que un frontend Mel de 80 dimensiones con VAD y CMVN (implementado en `flaxspeaker.AudioFrontend`) produce embeddings activos y comparables.
- Reproduccion de resultados frente al paper de GE2E: el checkpoint permite contrastar la implementacion en JAX/Flax de la perdida GE2E con expectativas derivadas del articulo original sobre un corpus acotado.
- Base para fine-tuning controlado en dominios nuevos: dado su tamano y licencia Apache-2.0, puede usarse como inicializacion para adaptar el extractor a un dominio de audio especifico (audio medico o forense con datos propios) con presupuesto de entrenamiento reducido.

## Benchmarks y rendimiento

| Metrica | Valor reportado | Notas |
|---|---|---|
| EER agrupado 1-utterance (paso 4.600) | 19,57 % | Semilla 42, conjunto de validacion controlado |
| EER agrupado 3-utterance (paso 4.600) | 16,57 % | Mismo conjunto |
| EER agrupado 1-utterance (paso 4.000, knee) | 19,94 % | Punto de rodilla |
| EER agrupado 3-utterance (paso 4.000, knee) | 16,33 % | Punto de rodilla |
| EER agrupado 1-utterance (paso 400) | 26,36 % | Linea base temprana |
| EER agrupado 3-utterance (paso 400) | 23,50 % | Linea base temprana |
| Desviacion estandar entre semillas 0-2 (EER 1-utt) | 0,08-0,41 % absoluto | Semillas 0, 1 y 2 |
| IC bootstrap 95 % (8.000 ensayos) | ~0,8 % | Semianchura del intervalo |

Referencias de orientacion citadas en la model card (no son resultados de este modelo): ECAPA-TDNN entrenado sobre VoxCeleb2-dev alcanza ~0,9 % EER sobre la lista completa VoxCeleb1-O (Desplanques et al., 2020) y sistemas sub-1M como EfficientTDNN alrededor de 2 % (Wang et al., 2022). Este checkpoint esta muy por encima de esas cifras porque su corpus de entrenamiento es sustancialmente mas reducido (381 hablantes frente a 5.994 hablantes / ~1,1 M de enunciados en VoxCeleb2-dev). No se han publicado resultados de benchmarks en la informacion disponible para minDCF ni ROC-AUC con valores numericos concretos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene ~1,03 M de parametros; en fp32 ocupa aproximadamente 4 MB, por lo que cabe en cualquier dispositivo y puede ejecutarse en CPU.
- GPU recomendadas: no requiere GPU significativa; cualquier GPU de consumo moderna (RTX 3060 o superior) es sobradamente suficiente. No se necesita A100 ni H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con al menos unos cientos de MB libres; tambien en Raspberry Pi y moviles modernos.
- Opciones de despliegue: la libreria de referencia es `flaxspeaker` (JAX/Flax). El checkpoint safetensors puede cargarse con cualquier runtime que lea este formato; para despliegue en produccion no se han documentado integraciones concretas con vLLM, llama.cpp, Ollama o TGI, dado que no es un modelo de lenguaje y expone un frontend propio de audio.
- Latencia y throughput estimados: no disponibles como cifras publicadas. Dado el tamano (1,03 M de parametros), se espera inferencia en milisegundos por enunciado en CPU moderna, pero no hay datos oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento (EER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `univ_mamba_small_ge2e` (este) | 1,03 M | 90-180 frames de entrenamiento | 19,57 % 1-utt / 16,57 % 3-utt (corpus de 381 hablantes) | Apache-2.0 | Hugging Face, zoo de FlaxSpeaker |
| ECAPA-TDNN (Desplanques et al., 2020) | ~20 M | Variable | ~0,9 % EER en VoxCeleb1-O | Original de investigacion | Implementaciones en SpeechBrain, etc. |
| EfficientTDNN (Wang et al., 2022) | Sub-1 M | Variable | ~2 % EER en VoxCeleb1-O | Variable segun implementacion | Disponible en repos academicos |
| Otros modelos del zoo de FlaxSpeaker | Variable segun tier | Variable | Reportados en el propio zoo | Apache-2.0 en la mayoria | Coleccion FlaxSpeaker Ablation Zoo |

Nota: las cifras de ECAPA-TDNN y EfficientTDNN corresponden a entrenamientos con corpora de miles de hablantes y no son directamente comparables con este checkpoint, cuya referencia es el subconjunto controlado de FlaxSpeaker.

## Limitaciones y advertencias

- Entrenado sobre solo 381 hablantes y 9.447 enunciados: el EER absoluto (~19,6 % en 1-utt) es muy alto frente a sistemas industriales (~1 %), por lo que no debe usarse en produccion de verificacion real.
- La model card advierte explicitamente de que se trata de un checkpoint de ablacion para tablas comparativas del articulo, no de un modelo de proposito general.
- No es un producto oficial de Google: la libreria y el checkpoint son una reimplementacion independiente en JAX/Flax de los algoritmos de los articulos (GE2E, Dr-Vectors, ATP, PFAS) sin codigo ni datos propietarios.
- Los articulos originales se ejecutaron sobre infraestructura y datos internos de Google; este modelo no reproduce sus resultados a gran escala.
- El frontend de audio no es un `AutoFeatureExtractor` estandar de Hugging Face: requiere usar `flaxspeaker.AudioFrontend` (Mel log-natural de 80 dimensiones a 16 kHz, VAD por energia y CMVN), lo que anade una dependencia adicional.
- Riesgo de sesgo de dominio: la mezcla de LibriSpeech, CN-Celeb2 y VoxCeleb1 (ingles y chino) puede degradar el rendimiento sobre otros idiomas o entornos acusticos alejados de los de entrenamiento.
- El EER reportado depende del conjunto de validacion controlado del propio zoo; no se ha validado de forma independiente sobre VoxCeleb1-O completo ni sobre otros benchmarks publicos.
- No se proporcionan datos de cuantizacion publicados ni de interoperabilidad con runtimes de inferencia estandar, lo que complica su despliegue fuera de `flaxspeaker`.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion y aviso de licencia; no impone restricciones adicionales significativas, pero el modelo no debe presentarse como producto oficial de Google.
- La regla de "safety margin +2 epochs" y la convergencia en un corpus pequeno implican que ampliar el entrenamiento sobre el mismo conjunto no mejorara significativamente el EER.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_mamba_small_ge2e
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Articulo GE2E: https://arxiv.org/abs/1710.10467
- Articulo Dr-Vectors: https://arxiv.org/abs/2104.01989
- Articulo ATP: https://arxiv.org/abs/2202.12163
- Articulo PFAS: https://arxiv.org/abs/2203.05642
- Articulo de referencia del repositorio (arXiv:2612.45261): https://arxiv.org/abs/2612.45261
