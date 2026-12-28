# prj-beatrice/japanese-hubert-base-phoneme-ctc-v6

## Resumen

`japanese-hubert-base-phoneme-ctc-v6` es un modelo de reconocimiento automático del habla (ASR) para japones, publicado por el usuario prj-beatrice en Hugging Face. Es un ajuste fino de `rinna/japanese-hubert-base`, un modelo HuBERT base preentrenado sobre corpus japoneses, al que se le ha añadido una cabeza de clasificacion CTC para tareas de reconocimiento de fonemas en estilo "phone recognition" (es decir, decodifica al inventario de fonemas japoneses, no a texto ortografico). Tiene 94.407.086 parametros y una licencia Apache 2.0 permisiva.

La version v6 sustituye el generador de transcripciones foneticas de v5 (basado en `pyopenjtalk-plus`) por uno basado en Yomogi, elimina segmentos de audio que no corresponden a la transcripcion, deduplica el conjunto de entrenamiento, excluye del calculo de loss las etiquetas potencialmente incorrectas, fusiona las vocales sordas `I` y `U` dentro de `i` y `u`, amplia la duracion maxima de audio por muestra de 15,625 s a 30 s y corrige el tratamiento del padding de batch en GroupNorm y SpecAugment.

Respecto al contexto de releases anteriores, se trata de un modelo pequeno (base, ~94 M de parametros) destinado a tareas de fonetizacion y analisis acustico del japones, con entrenamiento sobre reazon-research/reazonspeech y anotaciones propias del autor. El repo ocupa 30,2 GB, lo que indica que contiene multiples checkpoints y artefactos de entrenamiento ademas de los pesos finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HuBERT base (encoder Transformer + cabeza CTC) |
| Parametros totales | 94.407.086 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; audio de entrenamiento hasta 30 s |
| Tipos de cuantizacion | no disponible (no se especifican) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (+ tensorboard en el repo) |

## Arquitectura y entrenamiento

El modelo parte de `rinna/japanese-hubert-base`, un checkpoint HuBERT base preentrenado mediante aprendizaje autosupervisado sobre audio japones. Sobre esa representacion se ha añadido y entrenado una cabeza de decodificacion CTC para clasificar fonemas japoneses. El pipeline declarado en el Hub es `automatic-speech-recognition` y la libreria `transformers`.

Los datos de entrenamiento proceden de `reazon-research/reazonspeech` (corpus de habla japonesa de reazon research) y de las anotaciones foneticas publicadas por el propio autor en `prj-beatrice/japanese-hubert-base-phoneme-ctc-v6-training-annotations`. En v6 se ha cambiado el pipeline de generacion de transcripciones foneticas de `pyopenjtalk-plus` a `Yomogi`, se eliminaron regiones de audio sin correspondencia en la transcripcion, se deduplicaron muestras, se excluyo del calculo de CTC loss cualquier segmento con etiquetas de baja fiabilidad, se fusionaron las categorias de vocal sorda `I` y `U` dentro de `i` y `u`, y se amplio el limite de duracion de audio por muestra a 30 segundos. Tambien se corrigieron problemas de manejo de padding en grupos dentro de GroupNorm y SpecAugment. No se documentan en la model card las tecnicas de RLHF, DPO ni detalles adicionales del preentrenamiento original.

## Capacidades

- Reconocimiento automatico del habla en japones a nivel de fonemas (salida CTC sobre un inventario de fonemas japoneses), no salida de texto limpio sin un decodificador adicional.
- Especificamente entrenado para transcripciones foneticas derivadas de texto via `Yomogi`, con fusion de vocales sordas en `i`/`u`.
- Manejo de audio hasta 30 segundos por segmento en inferencia (limite con el que se entreno).
- Capacidad de extraccion de caracteristicas acusticas reutilizable (el backbone HuBERT puede emplearse en tareas posteriores de clasificacion o embedding acustico).
- Compatible con la clase `AutoModelForCTC`/`AutoProcessor` de `transformers`.
- No hay evidencia en la model card de soporte de tool calling, agentes, vision, audio generativo ni modo de razonamiento.
- Un solo idioma (japones).

## Casos de uso

- Fonetizacion automatica de audio japones: transcribir discurso a fonemas para alimentar un sistema TTS o un sistema de correccion de pronunciacion, empleando la cabeza CTC directamente sobre espectrogramas Mel de 30 s o menos.
- Evaluacion de pronunciacion en herramientas de aprendizaje de japones: comparar la secuencia de fonemas predicha con la esperada y derivar puntuaciones a nivel fonetico (tasas de sustitucion, insercion y borrado).
- Investigacion acustica y analisis linguistico: obtener segmentaciones forzadas o transcripciones foneticas alineadas para estudios de fonetica comparada o prosodia.
- Data pipeline para entrenar modelos TTS: generar etiquetas foneticas de forma automatica sobre corpus japoneses (por ejemplo, reazon-speech) reduciendo la dependencia de pipelines basados en reglas como OpenJTalk.
- Reconocimiento de voz por comandos o dominios cerrados: combinar la salida CTC con un finite-state decoder o un modelo de lenguaje fonetico para entrenar un ASR restringido de baja latencia.
- Preentrenamiento o inicializacion para tareas descendentes: usar el backbone para escenarios de spoken language understanding (emocion, intencion, idioma) donde se necesita un encoder acustico japones pequeno y con licencia permisiva.
- Deteccion de problemas de calidad acustica: por el uso realista en corpus de laboratorio o evaluacion de datasets, aunque este caso es menos directo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Parametros: ~94 M. En float32, el peso ocupa aproximadamente 360 MB; en float16/bfloat16, ~180-190 MB; en int8, ~95 MB.
- Inferencia en GPU consumer: cabe comodamente en GPU con >=4 GB de VRAM (por ejemplo RTX 3060, RTX 4060, RTX 4090). Para audio de 30 s, el pico de VRAM del encoder puede ser mayor por los mapas de atencion, pero sigue siendo modesto.
- GPU recomendadas: RTX 4090 / RTX 3090 para produccion de baja latencia; A100/H100 no son necesarias y probablemente esten sobredimensionadas; L4 o T4 son buenas opciones para servicio 24/7.
- Despliegue: compatible con `transformers`, Hugging Face Inference Endpoints (el tag `endpoints_compatible` esta presente), y en teoria exportable a ONNX o a formato CTranslate2 si se desea. No hay conversion GGUF/llama.cpp documentada; la arquitectura HuBERT no es soportada por llama.cpp.
- Latencia/throughput: no disponible. Con ~94 M de parametros y segmentos de hasta 30 s, se espera decenas de ms por segmento en GPU consumer, pero no hay numeros publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `prj-beatrice/japanese-hubert-base-phoneme-ctc-v6` | 94,4 M | ASR fonetico japones (CTC) | hasta 30 s | Apache-2.0 | Hugging Face |
| `rinna/japanese-hubert-base` | similar (~94 M) | HuBERT preentrenado japones (encoder) | variable | Apache-2.0 | Hugging Face |
| Modelos ASR japoneses tipo Whisper (`openai/whisper-large-v3`) | 1.55 B | ASR texto japones | 30 s | MIT-like | Amplio |
| `kotoba-tech/kotoba-whisper` | 0,76 B (distil) | ASR texto japones | 30 s | Apache-2.0 | Hugging Face |

Nota: los modelos Whisper y kotoba-whisper se incluyen como referencia de la misma tarea general (ASR japones), pero no son equivalentes: trabajan a nivel de texto y no de fonemas. El modelo v6 se distingue por su salida fonetica y su tamano muy pequeno (94 M).

## Limitaciones y advertencias

- Modelo unicamente para japones; no soporta otros idiomas.
- Salida en fonemas, no en texto ortografico: requiere un decodificador o un lexicon para convertir a texto.
- Al ser un ajuste sobre reazon-speech, hereda los sesgos demograficos y de dominio de ese corpus (audio tipo laboratorio/conversacional de reazon). Puede degradarse en dominios muy diferentes (ruido ambiente intenso, habla infantil, dialectos regionales).
- La model card no reporta metricas (CER, PER, etc.), por lo que no hay evidencia cuantitativa de precision.
- Riesgo de alucinacion/acumulacion de errores en CTC: producira secuencias de fonemas plausibles aunque la señal no sea clara.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar la licencia del modelo base (`rinna/japanese-hubert-base`, tambien Apache-2.0) y del dataset `reazon-research/reazonspeech` antes de redistribuir produccion.
- Tamanos de audio superiores a 30 s no han sido validados; habria que segmentar.
- No es un modelo conversacional ni de comprension de lenguaje; no se debe esperar calidad en tareas de razonamiento o generacion textual.
- Etiquetas de vocal sorda `I`/`U` han sido fusionadas en `i`/`u`; si el caso de uso requiere sordera vocal, hay que tenerlo en cuenta.
- Repositorio de 30,2 GB: el modelo puede descargarse desde `transformers` pero conviene seleccionar solo el checkpoint final para evitar consumir disco innecesario.

## Enlaces

- Hugging Face: https://huggingface.co/prj-beatrice/japanese-hubert-base-phoneme-ctc-v6
- Dataset de anotaciones: https://huggingface.co/datasets/prj-beatrice/japanese-hubert-base-phoneme-ctc-v6-training-annotations
- Modelo base: https://huggingface.co/rinna/japanese-hubert-base
- Dataset reazon-speech: https://huggingface.co/datasets/reazon-research/reazonspeech
- No se proporcionan enlaces a papers, blog posts, repositorios de codigo ni demos en la informacion disponible.
