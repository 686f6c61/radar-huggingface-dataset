# pielambr/nb-eastern-phonemes

## Resumen

nb-eastern-phonemes es un modelo de reconocimiento fonético del noruego oriental (bokmål) desarrollado por el usuario pielambr. A diferencia de un sistema ASR convencional, no transcribe letras sino sonidos: recibe audio de voz y emite la secuencia de fonemas en notación NOFABET del léxico NB Uttale, con 56 símbolos que distinguen vocales largas y cortas (por ejemplo, `AA` en *tak* frente a `AH` en *takk*). El objetivo declarado es servir de base para retroalimentación de pronunciación, verificando cada sonido de un intento de un estudiante de noruego.

El modelo parte de NbAiLab/nb-wav2vec2-300m-bokmaal (Apache-2.0) y se afina con CTC sobre el corpus NST de Språkbanken, restringido a hablantes criados en el área de Oslo y el fiordo exterior de Oslo. Con 315 millones de parámetros, es un modelo compacto que cabe en hardware de consumo y se distribuye tanto en safetensors como en ONNX.

Es relevante porque aborda una tarea poco cubierta —la evaluación fonética fina del noruego— con métricas publicadas y un error fonético del 3,3 % sobre hablantes nativos no vistos. No obstante, el propio autor lo etiqueta como primera versión y advierte de que no se ha probado con aprendices con acento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 (Transformer encoder) con cabeza CTC |
| Parametros totales | 315.497.145 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada; entrenado con segmentos de ~12 s) |
| Tipos de cuantizacion | no disponible (pesos float32; exportación ONNX float32) |
| Idiomas soportados | noruego bokmål (no, nb), variante oriental |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un Wav2Vec2 de 300 millones de parámetros con cabeza de clasificación CTC, inicializado desde NbAiLab/nb-wav2vec2-300m-bokmaal. La innovación principal está en la definición de las etiquetas: cada uno de los 56 símbolos de salida corresponde a un sonido del léxico NB Uttale (NOFABET), y cada nueva salida fonética se inicializa a partir de la letra que habitualmente la representa. El decodificado es CTC voraz (greedy), con el id 0 como blank y un `vocab.json` que mapea símbolos a identificadores. El modelo no emite tono ni acento léxico; la melodía de la palabra se mide por separado a partir del tono.

El entrenamiento usó el corpus NST de Språkbanken (CC0, vía NbAiLab/NST), filtrando solo hablantes criados en Oslo-området o Ytre Oslofjord: 45.662 grabaciones de entrenamiento y 22.337 reservadas (un tercio fijo de hablantes apartado). Las etiquetas provienen de NB Uttale, con la pronunciación estándar cuando una palabra admite varias. Se realizaron 14.511 actualizaciones en 9,5 horas sobre una Apple M3 Pro (MPS), viendo unas 135 horas de audio, con lotes de ~12 s acumulados de tres en tres, learning rate 3e-5 con warm-up y decaimiento, codificador de características congelado y ruido añadido a la mitad de las grabaciones (SNR de 10–40 dB). La curva de error (`curve.csv`) desciende en cada medición horaria sin señales de sobreentrenamiento.

## Capacidades

- Reconocimiento fonético del noruego oriental: convierte audio en secuencias de sonidos NOFABET, distinguiendo vocales largas y cortas.
- Detección de errores de pronunciación por sonido: en pares objetivo-vs-error de hablantes nativos, 77 pares se separan con ≥ 85 % en ambos lados, incluidos vocal larga/corta, y frente a i, kj frente a sj y rt frente a t.
- Modo de verificación con banda de incertidumbre: con un margen de "no estoy seguro", marca el 0,5 % de sonidos correctos y detecta el 95 % de sonidos intercambiados.
- Salida alineable con un léxico de referencia para comparar sonido a sonido.
- Exportación ONNX con salida idéntica en 90 de 90 grabaciones de prueba.
- No soporta tool calling, agentes, visión ni audio más allá de la entrada de voz; no genera texto libre.

## Casos de uso

- Retroalimentación de pronunciación para estudiantes de noruego: el modelo transcribe los sonidos del intento del alumno y se comparan con los del léxico NB Uttale para señalar qué fonema concreto falla, gracias a la distinción explícita entre vocales largas y cortas.
- Herramientas de práctica de pares mínimos: permite construir ejercicios que verifiquen si el alumno produce `AA` frente a `AH`, o `kj` frente a `sj`, usando la separación ≥ 85 % medida en esos pares.
- Evaluación automática de lectura en voz alta: con audio de palabras y frases leídas en entorno silencioso, se alinea la salida fonética con la esperada para puntuar la precisión segmento a segmento.
- Investigación fonética y lingüística computacional: genera transcripciones fonéticas de corpus de habla leída noruego oriental para análisis de variación y estudio de convenciones del léxico.
- Prototipos de aplicaciones de aprendizaje de idiomas: al ser un modelo de 315 M de parámetros con exportación ONNX, puede desplegarse en servidores modestos o en el navegador para feedback en tiempo casi real.
- Control de calidad en doblaje o locución: verificar que una grabación leída produce la secuencia de sonidos esperada antes de publicarla.
- Pipeline de anotación fonética asistida: preetiquetar grabaciones NST u otros corpus de habla leída para revisión humana posterior.

## Benchmarks y rendimiento

Tasa de error fonético sobre 500 grabaciones de hablantes NST no vistos en entrenamiento (ediciones necesarias para convertir la salida en los sonidos del léxico, por sonido esperado):

| Configuracion | Error fonetico |
|---|---|
| Antes del fine-tuning (letras mapeadas a sonidos) | 50,2 % |
| Tras 1 h de entrenamiento | 9,2 % |
| Tras 9,5 h (modelo publicado) | 3,3 % |

En la prueba de verificación por sonido sobre hablantes reservados: 77 pares objetivo-vs-error separables con ≥ 85 % en ambos lados; con banda de incertidumbre, 0,5 % de sonidos correctos marcados y 95 % de sonidos intercambiados detectados. Pares no fiables: h/j frente a kj, o frente a u, rd frente a d y rl frente a l.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1,3 GB en float32 para los 315 M de parámetros, más el audio de entrada; cuantizaciones no publicadas.
- GPU recomendadas: cualquier GPU con ≥ 4 GB de VRAM; A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU para lotes pequeños.
- Opciones de despliegue: transformers (`Wav2Vec2ForCTC`), ONNX Runtime con `onnx/model.onnx`, o cualquier runtime compatible con wav2vec2.
- Latencia y throughput: no disponibles en la información proporcionada; el entrenamiento se realizó en una Apple M3 Pro (MPS), lo que sugiere viabilidad en hardware Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pielambr/nb-eastern-phonemes | 315 M | Reconocimiento fonético noruego oriental | Audio 16 kHz | Apache-2.0 | Hugging Face |
| NbAiLab/nb-wav2vec2-300m-bokmaal | ~300 M | ASR noruego bokmål (letras) | Audio 16 kHz | Apache-2.0 | Hugging Face |
| Wav2Vec2 base (facebook) | ~95 M | ASR multilingüe (letras) | Audio 16 kHz | Apache-2.0 | Hugging Face |

La comparación directa con sistemas fonéticos noruegos alternativos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre noruego oriental, habla leída (listas de palabras y frases), hablantes nativos adultos y salas silenciosas.
- No se ha probado con aprendices con acento, habla espontánea, niños ni otros dialectos; el autor lo señala explícitamente como primera versión.
- Aprende la convención del léxico: cuando una palabra admite varias pronunciaciones válidas, puede preferir la estándar y marcar como error una variante legítima.
- No emite tono ni acento léxico, por lo que no sirve para evaluar la melodía de la palabra.
- Pares de sonidos no fiables: h/j frente a kj, o frente a u, rd frente a d y rl frente a l.
- Riesgo de alucinación fonética en audio ruidoso, con acento o fuera de dominio; el entrenamiento añadió ruido de 10–40 dB SNR, pero no se documenta el comportamiento fuera de ese rango.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y el corpus NST tienen sus propias condiciones (NST es CC0; conviene verificar la cadena de licencias en producción).
- Solo 22 descargas y 0 likes en el momento de la consulta: ecosistema pequeño y poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pielambr/nb-eastern-phonemes
- Modelo base: https://huggingface.co/NbAiLab/nb-wav2vec2-300m-bokmaal
- Corpus NST: https://www.nb.no/sprakbanken/ (vía NbAiLab/NST en Hugging Face)
- Léxico NB Uttale: https://www.nb.no/sprakbanken/
