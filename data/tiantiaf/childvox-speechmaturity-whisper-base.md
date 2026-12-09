# tiantiaf/childvox-speechmaturity-whisper-base

## Resumen

ChildVox SpeechMaturity Whisper-Base es un clasificador de audio derivado de openai/whisper-base, ajustado por Tiantian Feng y colaboradores (University of Southern California y otras instituciones) para clasificar la madurez del habla infantil. El modelo toma segmentos de audio de un segundo como maximo y asigna una de cinco categorias: Canonical (silabas maduras con transicion consonante-vocal), Non-Canonical (vocalizaciones inmaduras como vocales o consonantes aisladas), Crying, Laughing y Junk (ruido, habla adulta o audio no inteligible).

El modelo se presenta junto al benchmark ChildVox (aceptado en EMNLP 2026 Main), que evalua sistemas de audio y modelos de audio-lenguaje en la caracterizacion del sonido durante la infancia. Se entrena sobre el corpus SpeechMaturity y se distribuye con cinco particiones (folds) para validacion cruzada. Es relevante porque la clasificacion automatica de la madurez vocal infantil es un paso previo habitual en estudios de adquisicion del lenguaje y en la construccion de corpus de habla infantil a gran escala.

Arquitectura transformer encoder (Whisper base, unos 74 millones de parametros) con una cabeza de clasificacion de cinco clases. La licencia es openrail, pero la model card restringe explicitamente el uso comercial y prohibe aplicaciones clinicas, de vigilancia o invasivas de la privacidad. El repositorio es de 0,0 GB y acumula 22 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (Whisper base) con cabeza de clasificacion lineal |
| Parametros totales | Aproximadamente 74 millones (heredados de openai/whisper-base; no confirmado en la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Segmentos de audio de 1 segundo como maximo, 16 kHz, mono |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Multilingue (el modelo base Whisper es multilingue; el corpus SpeechMaturity es de habla infantil) |
| Licencia | openrail, con restriccion explicita de no uso comercial |
| Formato de pesos | safetensors (libreria transformers, con mixins model_hub_mixin y pytorch_model_hub_mixin) |

## Arquitectura y entrenamiento

El modelo parte del encoder de Whisper base y anade una cabeza de clasificacion para las cinco clases de madurez vocal. La envoltura de codigo (WhisperWrapper) permite cargar una de las cinco particiones mediante el argumento fold_idx y devuelve tanto los logits como el embedding de la representacion interna (return_feature=True), lo que facilita reutilizar el modelo como extractor de caracteristicas.

El ajuste fino se realiza sobre SpeechMaturity, un corpus a gran escala de vocalizaciones infantiles. La model card no detalla el numero de horas de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de aumento de datos o desbalanceo de clases. Tampoco se especifica si hubo entrenamiento con RLHF o DPO, algo poco habitual en tareas de clasificacion. La evaluacion se plantea con validacion cruzada de cinco particiones y las metricas declaradas son F1 y accuracy.

## Capacidades

- Clasificacion de audio en cinco clases: Canonical, Non-Canonical, Crying, Laughing y Junk.
- Extraccion de embeddings del encoder para tareas posteriores (retrieval, clustering, analisis exploratorio).
- Procesamiento de audio multilingue gracias a la base Whisper multilingue.
- Entrada de audio corta (1 segundo, 16 kHz, mono), optimizada para segmentos de vocalizacion infantil.
- Seleccion de particion (fold 1 a 5) para reproducir protocolos de validacion cruzada.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No dispone de modo thinking, vision ni audio-lenguaje generativo.

## Casos de uso

- Anotacion automatica de corpus de habla infantil: el modelo etiqueta segmentos de un segundo en categorias de madurez vocal, lo que acelera el preetiquetado de grabaciones antes de la revision humana en estudios de adquisicion del lenguaje.
- Filtrado de ruido y habla adulta en grabaciones domiciliarias: la clase Junk permite descartar segmentos no infantiles (television, conversacion adulta, silencio) antes de analisis posteriores.
- Analisis longitudinal de la transicion de vocalizaciones no canonicas a canonicas: la distincion explicita entre Canonical y Non-Canonical permite medir la evolucion de la madurez silabica a lo largo del tiempo en un mismo sujeto.
- Deteccion de episodios de llanto y risa: las clases Crying y Laughing habilitan estudios sobre correlatos acusticos del estado emocional y la interaccion cuidador-nino.
- Extraccion de caracteristicas para modelos posteriores: los embeddings devueltos por el encoder sirven como entrada a clasificadores de fenotipos del habla o a analisis de similitud entre segmentos.
- Construccion de pipelines de investigacion reproducibles: las cinco particiones permiten replicar protocolos de validacion cruzada y comparar resultados con otros sistemas de clasificacion de madurez vocal.
- Evaluacion comparativa de modelos de audio: el modelo actua como linea base dentro del benchmark ChildVox para medir la capacidad de sistemas SSL y de audio-lenguaje en la comprension del sonido infantil.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks (accuracy, F1 por clase) en la informacion disponible. La model card unicamente declara que las metricas evaluadas son F1 y accuracy, sin cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los aproximadamente 74 millones de parametros del encoder, mas el overhead de activaciones para lotes pequenos.
- GPU recomendadas: cualquier GPU moderna es suficiente; se ha disenado para ejecutarse en CPU o en GPU de consumo.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (GTX 1650, RTX 3060, RTX 4090), e incluso en CPU para lotes pequenos.
- Opciones de despliegue: la via documentada es el paquete childvox-release con PyTorch y la clase WhisperWrapper; tambien es compatible con transformers como modelo de audio-classification y con endpoints de Hugging Face (tag endpoints_compatible). No se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Al procesar segmentos de 1 segundo con un encoder base, la latencia esperada es de decenas de milisegundos por segmento en GPU, aunque no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiantiaf/childvox-speechmaturity-whisper-base | Aproximadamente 74 M | 1 s, 16 kHz mono | Clasificacion de madurez vocal infantil en 5 clases | openrail con restriccion de no uso comercial | Hugging Face, 22 descargas |
| openai/whisper-base | Aproximadamente 74 M | 30 s | Reconocimiento de voz y traduccion | MIT | Ampliamente disponible |
| Modelos SSL de habla infantil citados en el paper (p. ej., wav2vec 2.0, HuBERT ajustados) | No disponible | No disponible | Clasificacion de madurez vocal | Variable | Variable |

La comparativa cuantitativa con alternativas especificas de clasificacion de madurez vocal infantil no esta disponible en la informacion proporcionada; el paper ChildVox y el trabajo de Interspeech 2025 citado son las referencias para una comparacion rigurosa.

## Limitaciones y advertencias

- Uso comercial prohibido de forma explicita en la model card ("No commercial use"), pese a que la licencia declarada sea openrail.
- Uso fuera de alcance prohibido: aplicaciones clinicas o diagnosticas, evaluacion del desarrollo individual sin revision de expertos, vigilancia y aplicaciones invasivas de la privacidad.
- Datos altamente sensibles: las grabaciones de habla infantil exigen consentimiento, aprobacion de un comite de etica (IRB) y cumplimiento de la normativa aplicable.
- Ventana de audio muy corta (1 segundo): segmentos mas largos deben trocearse, lo que puede perder contexto prosodico relevante.
- Riesgo de confusion entre clases: la frontera entre Non-Canonical y Junk, o entre llanto y vocalizacion no canonica, puede ser ambigua en audio de baja calidad.
- Posible sesgo derivado de la composicion del corpus SpeechMaturity (idiomas, edades y condiciones de grabacion no detalladas en la model card).
- No es un modelo generativo: no admite tool calling, agentes ni razonamiento multi-paso; su uso esta acotado a clasificacion y extraccion de caracteristicas.
- Requiere el paquete childvox-release para la carga documentada; la integracion directa con transformers no esta ejemplificada en la model card.
- No se han publicado curvas de calibracion ni umbrales recomendados para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tiantiaf/childvox-speechmaturity-whisper-base
- Paper ChildVox (arXiv): https://arxiv.org/abs/2605.29257
- Repositorio GitHub: https://github.com/tiantiaf0627/childvox-release
- Modelo base: https://huggingface.co/openai/whisper-base
- Paper del dataset SpeechMaturity (Interspeech 2025): https://doi.org/10.21437/Interspeech.2025-1946
- Contacto del autor: tiantiaf@usc.edu
