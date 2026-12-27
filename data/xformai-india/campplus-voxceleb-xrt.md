# XformAI-india/campplus-voxceleb-xrt

## Resumen

`campplus-voxceleb-xrt` es una conversión al formato XRT del modelo CAM++ de reconocimiento de hablante de WeSpeaker, derivada de `voxceleb_CAM++_LM.onnx` perteneciente a `Wespeaker/wespeaker-voxceleb-campplus-LM`. El modelo transforma un fragmento de voz en un vector de embeddings de 512 dimensiones (una "firma" de voz) y compara firmas para determinar si dos fragmentos pertenecen a la misma persona. No realiza transcripción de audio a texto: su función es exclusivamente de verificación y diarización de hablantes.

El modelo original tiene 7,2 millones de pesos y se entrenó sobre VoxCeleb. La versión publicada por XformAI-india aplica cuantización de 8 bits, pliega las normalizaciones en las capas anteriores y empaqueta los pesos en XRT, con un tamaño final de 7,6 MB. Es relevante ahora porque ofrece un modelo de *speaker verification* de milisegundos de latencia (32 ms para 1,5 s de audio en un SoC Dimensity 1200 con CPU y 4 hilos) para despliegue en entornos modestos, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CAM++ (Context-Aware Masking), red neuronal de reconocimiento de hablante, 7.2 M parámetros |
| Parametros totales | 7,2 millones (según la model card, heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (procesa fragmentos de audio; la model card indica que fragmentos de menos de ~1,5 s son demasiado cortos) |
| Tipos de cuantizacion | 8 bits (fichero `campplus-voxceleb-q8.xrt`, 7,6 MB) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | XRT (`campplus-voxceleb-q8.xrt`); modelo base en ONNX |
| Dimension del embedding | 512 |
| Pipeline | no disponible |
| Tamano del repo | 0,0 GB (sin tree publicado) |
| Fichero y SHA-256 | `campplus-voxceleb-q8.xrt` — `5678358b0a88d4b7d23992fc046f0fb96ef09d4f34046b703d6bbfef8a124ab1` |

## Arquitectura y entrenamiento

La arquitectura es CAM++ (Context-Aware Masking), descrita en Wang et al., "CAM++: A Fast and Efficient Network for Speaker Verification Using Context-Aware Masking" (2023). Es una red neuronal de reconocimiento de hablante orientada a la extracción de embeddings de 512 dimensiones a partir de segmentos de voz, diseña­da para ser computacionalmente ligera. El modelo base procede de WeSpeaker y se entrenó sobre VoxCeleb con 7,2 millones de pesos.

La conversión realizada por XformAI-india no introduce cambios funcionales: redondea los pesos a 8 bits, pliega las capas de normalización en las capas previas y empaqueta todo en el formato XRT. Según la model card, la similitud coseno entre las firmas generadas por este modelo y las del modelo original es de 0,9959, 0,9950 y 0,9958 para clips de 1,5 s, 5,6 s y 10 s respectivamente. No hay información sobre datos de entrenamiento adicionales, fine-tuning posterior (RLHF/DPO) ni técnicas de entrenamiento específicas más allá de lo indicado.

## Capacidades

- Extracción de embeddings de hablante de 512 dimensiones a partir de WAV.
- Verificación de hablante: comparación de dos ficheros de audio (`speaker compare`).
- Enrollment de una voz: almacenamiento de la firma de un hablante (`speaker enrol`).
- Etiquetado de hablante en grabaciones: diarización por etiquetas (`speaker label`), asignando un hablante a cada segmento.
- Comparación por umbral de similitud coseno: por defecto 0,5 para "misma voz".
- Procesamiento offline en CPU; la model card reporta 32 ms para 1,5 s de audio y 163 ms para 10 s en un SoC Dimensity 1200 con 4 hilos.
- No dispone de transcripción, traducción, síntesis, razonamiento, tool calling ni capacidades multimodales de otro tipo.
- No soporta reconocimiento de hablante con solapamiento: cuando dos personas hablan a la vez, el fragmento recibe una única etiqueta.

## Casos de uso

- **Verificación de hablante en llamadas grabadas**: dado un audio de referencia mostrado por el usuario, el modelo compara su firma (embedding 512-d) con la del audio entrante y decide si la voz coincide. Adecuado por su latencia de milisegundos y tamaño reducido (7,6 MB).
- **Diarización básica de reuniones**: con `speaker label meeting.wav --enrol me.txt --name You`, es posible etiquetar qué tramos corresponden a cada altavoz enrolado, siempre que no haya solapamiento y la calidad sea buena.
- **Etiquetado automático de corpus de audio**: filtrar o agrupar grabaciones por hablante en conjuntos de entrenamiento; para ello se comparan los embeddings entre fragmentos (la model card reporta 0,615–0,872 de similitud para el mismo lector en tramos de 4 s).
- **Detección de locutores no autorizados en archivos históricos**: verificar que una narración o entrevista corresponde a la persona esperada antes de archivar o distribuir el material.
- **Auditoría de contenido con voz**: agrupar segmentos de podcasts o programas de radio por voz para estudio de participación o atribución documental, sin necesidad de transcripción.
- **Control de calidad de grabaciones**: detectar que la voz principal de una grabación coincide con la esperada, o que hay speakers adicionales no previstos en la sesión.
- **Detección de duplicados por hablante**: agrupar clips distintos del mismo hablante usando la similitud entre embeddings para construir listas de voces únicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de similitud interna y tiempos de ejecución:

| Comprobacion | Resultado |
|---|---|
| Similitud coseno con el modelo original (1,5 s) | 0,9959 |
| Similitud coseno con el modelo original (5,6 s) | 0,9950 |
| Similitud coseno con el modelo original (10 s) | 0,9958 |
| Mismos lectores, utterances completos (32 utterances de 4-14 s, 5 lectores LibriSpeech dev-clean) | 0,737 a 0,938 |
| Distintos lectores, utterances completos | máximo 0,493 |
| Mismos lectores, tramos de 4 s | 0,615 a 0,872 |
| Distintos lectores, tramos de 4 s | máximo 0,497 |
| Mismos lectores, tramos de 2 s | 0,456 a 0,805 |
| Distintos lectores, tramos de 2 s | máximo 0,516 |
| Latencia en CPU Dimensity 1200, 4 hilos (1,5 s de audio) | 32 ms |
| Latencia en CPU Dimensity 1200, 4 hilos (10 s de audio) | 163 ms |

No hay valores de EER, minDCF ni otros benchmarks estándar (por ejemplo, en VoxCeleb1 test) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica, es un modelo orientado a CPU; el artefacto pesa 7,6 MB en 8 bits.
- GPU recomendadas: no disponible en la información proporcionada. El modelo está empaquetado en XRT y probado sobre CPU (Dimensity 1200), lo que sugiere despliegue en dispositivos móviles/SoC.
- Cabe en cualquier GPU consumer (RTX, GTX) y en entornos embebidos, dado el tamaño (7,6 MB) y los 7,2 M de parámetros.
- Opciones de despliegue: runtime XRT (comandos `xrt`), con subcomandos `speaker compare`, `speaker enrol` y `speaker label`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no es un LLM.
- Latencia: 32 ms para 1,5 s de audio y 163 ms para 10 s en CPU Dimensity 1200 con 4 hilos; no se reporta throughput en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| `campplus-voxceleb-xrt` | 7,2 M | Embeddings de 512-d, formado XRT | Apache 2.0 | Hugging Face |
| `Wespeaker/wespeaker-voxceleb-campplus-LM` | 7,2 M | Embeddings de 512-d, formato ONNX | Apache 2.0 | Hugging Face |
| Otros modelos WeSpeaker (ej. ECAPA-TDNN) | no disponible | Recognimiento de hablante | Apache 2.0 | WeSpeaker GitHub |
| Otras alternativas para embebidos | no disponible | no disponible | no disponible | no disponible |

No hay datos de benchmarks comparativos publicados que permitan contrastar calidad (EER, minDCF) frente a alternativas.

## Limitaciones y advertencias

- **Calidad de audio**: las pruebas solo se realizaron con habla leída limpia de cinco personas (LibriSpeech dev-clean); no se han medido reuniones reales, ruido ni micrófonos lejanos, y el umbral por defecto de 0,5 podría requerir ajuste en esos entornos.
- **Duración mínima**: fragmentos de menos de ~1,5 s son demasiado cortos para decidir por sí solos; con 2 s la separación entre mismos y distintos hablantes es estrecha (0,456–0,805 frente a máximo 0,516).
- **Solapamiento de voces**: cuando dos personas hablan a la vez, el fragmento recibe una única etiqueta, de modo que la diarización falla en esas secciones.
- **No es un control de seguridad**: la model card avisa explícitamente de que no debe usarse para desbloquear nada (riesgo de falsificación de voz y suplantación).
- **Datos personales**: una firma de voz es dato personal; hay que obtener consentimiento antes de enrolar a alguien.
- **Sesgos**: no hay información publicada sobre sesgos de género, edad, acento o idioma; el entrenamiento procede de VoxCeleb.
- **Idiomas**: no se especifican idiomas soportados; el comportamiento fuera del dominio de habla inglesa de VoxCeleb no está medido.
- **Licencia**: Apache 2.0, permisiva para uso comercial, siempre que se conserven los avisos y la atribución a WeSpeaker y al paper de CAM++.
- **Alucinación**: no aplica como tal (no genera texto), pero la similitud de embeddings puede dar falsos positivos en condiciones degradadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XformAI-india/campplus-voxceleb-xrt
- Modelo base: https://huggingface.co/Wespeaker/wespeaker-voxceleb-campplus-LM
- Repositorio WeSpeaker: https://github.com/wenet-e2e/wespeaker
- Paper CAM++: Wang et al., "CAM++: A Fast and Efficient Network for Speaker Verification Using Context-Aware Masking" (2023)
