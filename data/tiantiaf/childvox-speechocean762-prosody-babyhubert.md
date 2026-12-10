# tiantiaf/childvox-speechocean762-prosody-babyhubert

## Resumen

ChildVox SpeechOcean762 Prosody BabyHuBERT es un clasificador de audio derivado de BabyHuBERT, un modelo auto-supervisado multilingue disenado especificamente para segmentar hablantes en grabaciones largas centradas en ninos. Este checkpoint concreto ha sido afinado por Tiantian Feng (University of Southern California) sobre el corpus SpeechOcean762 para una tarea de clasificacion de madurez prosodica en tres clases: entonacion deficiente, casi correcta y correcta, a partir de las puntuaciones originales de prosodia del corpus.

El modelo forma parte del benchmark ChildVox, aceptado en EMNLP 2026 Main, que evalua la capacidad de modelos de voz, audio y grandes modelos de audio-lenguaje para comprender y caracterizar el sonido durante la infancia. La relevancia actual reside en que la mayoria de sistemas de reconocimiento y evaluacion de habla estan entrenados con voz adulta y degradan su rendimiento con voz infantil; este checkpoint aborda esa brecha con un backbone preentrenado sobre habla centrada en ninos.

El repositorio ocupa 1,9 GB, se distribuye en formato safetensors con la libreria transformers y expone cinco particiones (folds) de validacion cruzada. La licencia es openrail, pero la model card restringe explicitamente el uso comercial y prohibe aplicaciones clinicas, de vigilancia o invasivas de la privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BabyHuBERT (encoder transformer auto-supervisado para habla infantil) con cabeza de clasificacion de prosodia |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | audio de entrada capado a 10 segundos (16 kHz, mono); el modelo base especifica 15 segundos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | multilingue (segun metadatos); el corpus de afinado SpeechOcean762 es ingles no nativo |
| Licencia | openrail (con restriccion de uso comercial indicada en la model card) |
| Formato de pesos | safetensors |
| Tarea (pipeline) | audio-classification |
| Clases de salida | 3: Poor intonation (<= 6), Nearly correct intonation (7-8), Correct intonation (> 8) |
| Frecuencia de muestreo | 16 kHz, mono |
| Folds disponibles | 1, 2, 3, 4, 5 |
| Metrica declarada | F1, accuracy |
| Modelo base | MarvinLvn/BabyHuBERT |
| Dataset de afinado | SpeechOcean762 |
| Tamano del repo | 1,9 GB |

## Arquitectura y entrenamiento

El backbone es BabyHuBERT, un modelo auto-supervisado multilingue presentado por Charlot et al. (2025) cuyo objetivo es la segmentacion de hablantes en grabaciones largas centradas en ninos. Sobre esa representacion se anade una cabeza de clasificacion que produce logits sobre tres categorias de prosodia, derivadas de las puntuaciones originales de SpeechOcean762: entonacion deficiente (puntuacion menor o igual a 6), casi correcta (7-8) y correcta (mayor que 8). El wrapper de inferencia (`BabyHuBERTWrapper`) devuelve tanto los logits como el embedding de la representacion, lo que permite reutilizar el modelo como extractor de caracteristicas.

El afinado se realiza sobre SpeechOcean762, un corpus abierto de ingles no nativo con evaluacion de pronunciacion a nivel de frase y de palabra, con aproximadamente la mitad de hablantes infantiles y la mitad adultos. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del split ni si se aplicaron tecnicas de RLHF o DPO; tampoco se documentan innovaciones de decodificacion. El entrenamiento se organiza en validacion cruzada de cinco folds, y el checkpoint permite seleccionar el fold en el momento de la carga mediante el argumento `fold_idx`.

## Capacidades

- Clasificacion de prosodia en tres niveles (deficiente, casi correcta, correcta) a partir de un segmento de audio de hasta 10 segundos.
- Extraccion de embeddings de audio mediante `return_feature=True`, util para tareas descendentes o analisis de representaciones.
- Procesamiento de habla infantil y adulta, gracias al preentrenamiento de BabyHuBERT en grabaciones centradas en ninos.
- Capacidad multilingue heredada del backbone, aunque el afinado se limita a ingles no nativo de SpeechOcean762.
- Seleccion de fold de validacion cruzada (1-5) para reproducir evaluaciones o promediar predicciones.
- No soporta tool calling, function calling, razonamiento multi-paso ni generacion de texto: es un clasificador de audio puro.
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Evaluacion de pronunciacion en herramientas de aprendizaje de idiomas: el modelo clasifica la calidad prosodica de la produccion del alumno y permite generar retroalimentacion centrada en entonacion, complementando evaluaciones segmentales.
- Investigacion en adquisicion del lenguaje: clasificar la prosodia de grabaciones infantiles para estudiar la evolucion de la entonacion en corpus longitudinales, usando el embedding devuelto para analisis cuantitativos.
- Control de calidad de corpus de habla infantil: filtrar automaticamente muestras con entonacion deficiente antes de usarlas en el entrenamiento de sistemas ASR o TTS infantiles.
- Desarrollo de sistemas de tutoria de lectura en voz alta: detectar frases con entonacion incorrecta para priorizar ejercicios, siempre con revision humana y sin fines diagnosticos.
- Evaluacion comparativa de modelos de voz: el checkpoint sirve como sonda del benchmark ChildVox para medir cuanto preserva un modelo de audio las propiedades prosodicas del habla infantil.
- Extraccion de caracteristicas para modelos descendentes: reutilizar los embeddings de BabyHuBERT afinados como entrada de clasificadores de emocion, edad o calidad de habla en dominios infantiles.
- Analisis de accesibilidad en entornos educativos: monitorizar la prosodia en sesiones de lectura guiada para adaptar la dificultad del material, con consentimiento explicito de las familias.

## Benchmarks y rendimiento

La model card declara las metricas F1 y accuracy en los metadatos, pero no publica valores numericos concretos por fold ni comparaciones con otros modelos en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio pesa 1,9 GB, por lo que en fp32 el checkpoint completo ronda los 2 GB y en fp16 aproximadamente 1 GB, mas el overhead de activaciones para segmentos de 10 segundos.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM es suficiente para inferencia en fp16; una NVIDIA T4, RTX 3060 o superior cubre el caso de uso sin problemas.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer moderna (RTX 2060 en adelante) puede ejecutar el modelo.
- Opciones de despliegue: la model card solo documenta la carga mediante `BabyHuBERTWrapper.from_pretrained` del repositorio childvox-release con PyTorch y transformers; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un clasificador de audio de este tipo.
- Latencia y throughput estimados: no disponibles. Al tratarse de un encoder sobre 10 segundos de audio, la latencia esperada es de decenas de milisegundos en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto de audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiantiaf/childvox-speechocean762-prosody-babyhubert | Clasificacion de prosodia infantil (3 clases) | no disponible | 10 s | openrail con restriccion comercial | Hugging Face |
| MarvinLvn/BabyHuBERT | Segmentacion de hablantes en habla centrada en ninos | no disponible | 15 s | no disponible en esta ficha | Hugging Face |
| Wav2Vec2 / HuBERT estandar | Representaciones auto-supervisadas de habla adulta | 95M-1B segun variante | variable | varía por checkpoint | Hugging Face |

La comparacion cuantitativa con alternativas no esta disponible: no se publican resultados numericos de este checkpoint ni de BabyHuBERT en la informacion proporcionada, y los modelos auto-supervisados genericos no estan afinados para la tarea de prosodia infantil, por lo que la comparacion directa requeriria evaluacion propia sobre SpeechOcean762.

## Limitaciones y advertencias

- Uso comercial restringido: la model card indica explicitamente "No commercial use" pese a la licencia openrail, lo que genera una ambiguedad juridica que conviene resolver con el autor antes de cualquier despliegue productivo.
- Fuera de alcance declarado: aplicaciones clinicas o diagnosticas (cribado de trastornos del desarrollo o del lenguaje), evaluacion individual del desarrollo sin revision de un experto, vigilancia y aplicaciones invasivas de la privacidad.
- Datos altamente sensibles: el habla infantil exige consentimiento de las familias, aprobacion de un comite de etica o IRB y cumplimiento de la normativa aplicable (por ejemplo, RGPD en la Union Europea).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea con alta confianza en audio ruidoso, con acentos no representados o con hablantes fuera del rango de edad del corpus.
- Sesgos de dominio: el afinado se limita a ingles no nativo de SpeechOcean762; el rendimiento en otros idiomas, en habla espontanea o en entornos ruidosos no esta caracterizado.
- Limitacion de contexto: la entrada se capa a 10 segundos, de modo que segmentos mas largos deben trocearse y agregarse manualmente, con posible perdida de informacion prosodica global.
- Ambiguedad de las etiquetas: los umbrales (<= 6, 7-8, > 8) agrupan puntuaciones originales continuas en tres clases, lo que colapsa informacion fina y puede ocultar diferencias relevantes.
- Variabilidad entre folds: al existir cinco particiones, los resultados pueden variar segun el fold seleccionado; no se documenta la varianza entre ellos.
- Sin garantias de calibracion: no se publican curvas de calibracion ni matrices de confusion, por lo que las probabilidades de softmax deben interpretarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tiantiaf/childvox-speechocean762-prosody-babyhubert
- Repositorio ChildVox: https://github.com/tiantiaf0627/childvox-release
- Paper ChildVox (arXiv 2605.29257): https://arxiv.org/abs/2605.29257
- Paper BabyHuBERT (arXiv 2509.15001): https://arxiv.org/abs/2509.15001
- Modelo base BabyHuBERT: https://huggingface.co/MarvinLvn/BabyHuBERT
- Paper SpeechOcean762 (Interspeech 2021): https://doi.org/10.21437/Interspeech.2021-1259
- Contacto del autor: tiantiaf@usc.edu
