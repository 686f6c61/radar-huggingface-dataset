# TitanTiwari/media-forensics-audio-detector

## Resumen

Media-Forensics audio detector es un clasificador binario de audio orientado a la deteccion de voz sintetica o manipulada (deepfake de audio y ataques de spoofing). Lo desarrolla TitanTiwari como proyecto de fin de grado (B.E.) y se publica en Hugging Face bajo el identificador `TitanTiwari/media-forensics-audio-detector`. El modelo no entrena un backbone completo: parte de `facebook/wav2vec2-xls-r-300m` congelado y truncado a sus 6 primeras capas de transformer, y sobre el entrena una cabeza de pooling atencional de 149.890 parametros que emite un logit por ventana de 4 segundos a 16 kHz.

La relevancia del proyecto esta en su enfoque metodologico: compara tres variantes entrenadas con datos distintos para medir como la diversidad del conjunto de entrenamiento afecta a la generalizacion frente a generadores de voz nunca vistos. La variante recomendada, `p2_v2_plus_resynth`, combina corpus de deteccion de deepfake con datos de re-sintesis mediante codecs neuronales (EnCodec, Mimi, X-Codec, SpeechT5-HiFiGAN), lo que fuerza a la cabeza a aprender artefactos de decodificador en lugar de atajos de canal o contenido.

Se trata, segun el propio autor, de un proyecto de investigacion y no de un detector listo para produccion. El repositorio no tiene descargas ni likes en el momento de la consulta y, en la version documentada, los pesos de la cabeza no estaban subidos al repositorio de Hugging Face: solo existian localmente como `head.pt` de unos 600 KB por variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone wav2vec2-xls-r-300m congelado y truncado a 6 de 24 capas + cabeza de atencion con pooling atencional sobre fotogramas |
| Parametros totales | No disponible de forma explicita; backbone truncado: 88,7 M; cabeza entrenada: 149.890 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 4 s a 16 kHz (64.000 muestras; 199 fotogramas tras el encoder) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el backbone XLS-R es multilingue, pero el modelo card no documenta idiomas de la cabeza) |
| Licencia | other |
| Formato de pesos | PyTorch (`head.pt`, ~600 KB); el modelo card indica que los pesos no estaban subidos al repositorio en el momento de la documentacion |

## Arquitectura y entrenamiento

El pipeline es el siguiente: la forma de onda de 64.000 muestras a 16 kHz pasa por una normalizacion por ventana de media cero y varianza unitaria; despues atraviesa `facebook/wav2vec2-xls-r-300m` truncado a sus 6 primeras capas de transformer (24 en el original), congelado y ejecutado bajo `torch.no_grad()`, lo que produce 199 fotogramas de 1024 dimensiones. Sobre esos fotogramas se aplica `LayerNorm(1024)`, `Linear(1024, 128)` con GELU y dropout 0,1; un pooling atencional con `Linear(128, 1)` y softmax temporal que calcula media ponderada y desviacion tipica (vector de 256 dimensiones); y una cabeza final `Linear(256, 64)` con GELU, dropout 0,1 y `Linear(64, 1)` que devuelve un logit, seguido de sigmoide para obtener P(fake).

El entrenamiento usa perdida de entropia cruzada binaria sobre el logit, optimizador AdamW con tasa de aprendizaje 1e-3, weight decay 1e-4, planificador coseno, tamano de lote 32 y 4 epocas. Las variantes `p1_resynth_only` y `p2_v2_plus_resynth` emplean muestreo balanceado por familia (cada familia de ataque y cada corpus de voz genuina se muestrean con igual frecuencia dentro de su clase) y aumento por codec (MP3 64k, Opus 16k, G.711, aplicado tanto a clips reales como falsos con probabilidad 0,3). Se intento tambien un experimento de mezcla aprendida con softmax de las capas 1 a 12 de XLS-R en lugar de la capa 6, pero fallo a mitad de entrenamiento por un error de subproceso de `ffmpeg` en el pipeline de aumento y no se incluyo en la publicacion.

Los datos de entrenamiento se organizan en tres variantes: `xlsr_v2` usa CD-ADD, CVoiceFake y LibriSeVoc (9 familias TTS/vocoder) y deja fuera VALL-E, Seamless, Style-MelGAN y DiffWave; `p1_resynth_only` usa unos 63.000 clips de voz real re-sintetizada a traves de EnCodec (2 tasas de bits), Mimi, X-Codec y SpeechT5-HiFiGAN, dejando UnivNet solo para seleccion de modelo y calibracion; `p2_v2_plus_resynth` (recomendada) combina ambos conjuntos. La re-sintesis empareja cada falso con un gemelo real del mismo hablante, palabras, microfono y sala, de modo que la unica diferencia sea la huella del decodificador. Los corpus usados solo en evaluacion son SONAR (licencia CC-BY-NC, nunca usada en entrenamiento), DFADD, In-the-Wild, CodecFake y EmoSpoofTTS.

## Capacidades

- Clasificacion binaria de audio: devuelve una probabilidad de que una ventana de 4 s de habla sea sintetica o manipulada (spoofing/deepfake).
- Deteccion de artefactos de decodificador: al entrenarse sobre re-sintesis con codecs neuronales, aprende huellas de vocoders y codecs en lugar de caracteristicas de canal o contenido.
- Puntuacion por ventana: el pipeline de demostracion desliza ventanas y promedia; la evaluacion documentada usa un unico recorte central de 4 s.
- Calibracion en tres vias: cada variante incluye `calibration.json` con ajuste Platt (`a`, `b`) y umbrales `real_cut` (percentil 90) y `fake_cut` (percentil 99) sobre la distribucion de puntuaciones genuinas, permitiendo etiquetas AUTHENTIC, LIKELY_FAKE o INCONCLUSIVE.
- No es un modelo generativo: no produce texto, codigo ni razonamiento, y no documenta tool calling, capacidades de agente ni modo de pensamiento.
- Capacidades multilingues: no documentadas para la cabeza; el backbone XLS-R es multilingue por diseno, pero el modelo card no especifica idiomas evaluados.
- No incluye vision ni otras modalidades: es estrictamente audio a etiqueta binaria.

## Casos de uso

- Triaje de contenidos en plataformas de audio: integrado como filtro previo con etiqueta AUTHENTIC / INCONCLUSIVE / LIKELY_FAKE, permitiendo escalar solo los clips marcados como sospechosos a revision humana, dado que el umbral `fake_cut` acota la tasa de falsos positivos y el estado INCONCLUSIVE evita decisiones automaticas con puntuaciones intermedias.
- Deteccion de fraude por voz en tareas de investigacion: analizar grabaciones recibidas en campanas de phishing telefonico o suplantacion de identidad, aprovechando que el detector se evalua en In-the-Wild (EER 3,3 % con `p2_v2_plus_resynth`) y en DFADD.
- Auditoria forense de material recogido como evidencia: usar la puntuacion calibrada como indicador exploratorio en el analisis de un peritaje, complementariamente a metodos de laboratorio, teniendo presente la advertencia del autor sobre la tasa de falsas alarmas (7 %-17 % sobre clips genuinos en DFADD y CodecFake).
- Validacion de pipelines de datos de voz: filtrar o etiquetar conjuntos de grabaciones antes de entrenar sistemas ASR o TTS, para detectar contaminacion por contenido sintetico; para ello basta ejecutar el modelo en modo inferencia bajo `torch.no_grad()` con GPU o CPU.
- Investigacion sobre generalizacion en anti-spoofing: replica de los experimentos con las tres variantes (`xlsr_v2`, `p1_resynth_only`, `p2_v2_plus_resynth`) y evaluacion leave-generator-out sobre SONAR, DFADD, CodecFake e In-the-Wild para estudiar el efecto de la diversidad de datos de entrenamiento.
- Monitorizacion experimental en la demo del proyecto: la variante recomendada se despliega como "experimental detector" junto al detector original entrenado en ASVspoof-5, sirviendo como comparativa en tiempo real.
- Evaluacion diferencial de codecs antes de despliegue: pasar clips reales por EnCodec, Mimi o X-Codec y medir como cambia la puntuacion del detector, lo que ayuda a estimar la sensibilidad del sistema a la re-codificacion habitual en plataformas de mensajeria.

## Benchmarks y rendimiento

Los resultados del proyecto se presentan como Equal Error Rate (EER %) en evaluacion leave-generator-out, es decir, sobre corpus que la variante nunca han visto durante el entrenamiento. Se usan recortes centrales de 4 s por clip.

| Corpus | `xlsr_v2` | `p1_resynth_only` | `p2_v2_plus_resynth` (recomendada) |
|---|---|---|---|
| In-the-Wild (deepfakes del mundo real) | 5,1 | 2,7 | 3,3 |
| SONAR (8 sistemas TTS/VC modernos, CC-BY-NC) | 3,3 | 9,6 | 3,0 |
| DFADD (TTS por difusion y flow-matching) | 6,4 | 12,3 | 11,0 |
| CodecFake (15 codecs neuronales) | 11,8 | 10,9 | 9,2 |

Parametros de calibracion publicados:

| Variante | Platt a | Platt b | real_cut | fake_cut |
|---|---|---|---|---|
| `xlsr_v2` | 0,829 | -0,429 | 0,0024 | 0,194 |
| `p1_resynth_only` | 0,667 | -0,976 | ver `calibration.json` | ver `calibration.json` |
| `p2_v2_plus_resynth` | 0,546 | -0,591 | 0,0028 | 0,218 |

No se han publicado resultados de MMLU, HumanEval ni GSM8K, dado que el modelo no es de lenguaje. La comparativa con modelos de terceros no esta disponible en la documentacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, el backbone XLS-R truncado a 6 capas suma 88,7 M de parametros y la cabeza 149.890; en precision FP32 los pesos del backbone rondarian los 355 MB, y en FP16 unos 177 MB, a los que se anaden activaciones para lotes pequenos de clips de 4 s.
- GPU recomendadas: no disponible. Cualquier GPU con suficiente memoria para el backbone truncado deberia ejecutar la inferencia; la documentacion no fija minimos.
- Cabe en GPU de consumo: previsiblemente si en tarjetas tipo RTX 3060 o superiores, aunque el modelo card no lo confirma ni aporta mediciones.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, TGI, Ollama) ni formato GGUF; el artefacto publicado es un state dict PyTorch (`head.pt`) que debe combinarse con el checkpoint congelado de `facebook/wav2vec2-xls-r-300m`.
- Latencia y throughput: no disponible. El modelo card solo indica que el detector desplegado aplica ventana deslizante y puntua ligeramente mejor que la evaluacion de un unico recorte de 4 s.

## Comparativa con modelos similares

La informacion proporcionada no incluye datos de terceros comparables, solo las tres variantes internas del propio proyecto. Comparativa interna disponible:

| Variante | Datos de entrenamiento | EER In-the-Wild | EER SONAR | EER DFADD | EER CodecFake | Licencia |
|---|---|---|---|---|---|---|
| `xlsr_v2` | CD-ADD, CVoiceFake, LibriSeVoc | 5,1 | 3,3 | 6,4 | 11,8 | other |
| `p1_resynth_only` | Re-sintesis con EnCodec, Mimi, X-Codec, SpeechT5-HiFiGAN (~63k clips) | 2,7 | 9,6 | 12,3 | 10,9 | other |
| `p2_v2_plus_resynth` | Combinacion de ambos | 3,3 | 3,0 | 11,0 | 9,2 | other |

Comparativa con otros detectores de deepfake de audio (por ejemplo, AASIST, RawNet2 o el detector original del proyecto entrenado en ASVspoof-5): no disponible en la informacion suministrada. El modelo card menciona la existencia del detector original entrenado en ASVspoof-5 en la demo, pero no aporta sus metricas.

## Limitaciones y advertencias

- Proyecto academico: el autor lo declara explicitamente como un trabajo de fin de grado, no apto para decisiones criticas ni uso en produccion.
- Pesos no subidos: la documentacion indica que los `head.pt` existian solo en local y que los pesos aun no estaban en el repositorio de Hugging Face; sin ellos el modelo no es directamente utilizable.
- Falsos positivos sobre habla genuina: en el umbral calibrado de "likely fake", la variante recomendada marca como sospechosos entre un 7 % (DFADD) y un 17 % (CodecFake) de clips genuinos de esos corpus. La tasa real de falsos positivos "no esta todavia donde el proyecto quiere".
- Debilidades por generador: el TTS estilo StyleTTS2 y el TTS por difusion se detectan correctamente menos de la mitad de las veces en varios cortes; el codec Descript de 24 kHz de CodecFake es practicamente invisible para `xlsr_v2`.
- Calibracion imprescindible: las salidas sigmoideas sin calibrar no son probabilidades usables; el entrenamiento empuja los logits de voz genuina a valores extremos y un clip real puede puntuar en torno a 0,003. Debe aplicarse el ajuste Platt y los umbrales de `calibration.json` de la variante correspondiente.
- Licencia `other`: no se detallan condiciones de uso comercial, por lo que debe consultarse el repositorio antes de cualquier explotacion.
- Corpus con licencia restrictiva: SONAR es CC-BY-NC y solo se uso en evaluacion; cualquier reutilizacion de sus datos con fines comerciales debe evitarse.
- Restricciones de contexto y de audio: la cabeza asume una ventana de 4 s a 16 kHz con normalizacion por ventana; los resultados documentados corresponden a recortes centrales unicos, no a una evaluacion exhaustiva con ventana deslizante.
- Experimentos no completados: la variante con mezcla de capas 1 a 12 de XLS-R no se evaluo por un fallo de entrenamiento, por lo que no hay evidencia de si habria mejorado la generalizacion.
- Sesgos y alucinacion: al ser un clasificador binario no genera texto y no alucina contenido, pero los sesgos en los corpus de voz (idiomas, microfonos, canales) no se han analizado en la documentacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TitanTiwari/media-forensics-audio-detector
- Modelo base: https://huggingface.co/facebook/wav2vec2-xls-r-300m
- Paper, blog, repositorio y demo: no disponible en la informacion suministrada.
