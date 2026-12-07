# notaneimu/titanet-b3-speaker-student-onnx

## Resumen

Fast B3 Speaker Student (ONNX) es un modelo convolucional de extraccion de embeddings de hablante desarrollado por el usuario notaneimu y publicado bajo licencia Apache-2.0. Su funcion es convertir un clip corto de voz (entre 1 y 5 segundos) en un vector de 192 dimensiones que representa la identidad del hablante, de forma que pueda compararse por similitud coseno contra enrollments existentes. La particularidad tecnica es que ha sido destilado para alinearse con el espacio de embeddings de ReDimNet2-B3, lo que permite reutilizar matriculas (enrollments) ya generadas con B3 sin reindexar el sistema.

El modelo parte del encoder convolucional 1D depthwise de NVIDIA TitaNet-S, al que se anaden tres modificaciones: un promediado temporal por areas que limita la entrada a 160 frames, ocho mapas de atencion compartidos en lugar del pooling por canal y una proyeccion aprendida de 192 dimensiones hacia el espacio B3, entrenada mediante destilacion de embeddings. El resultado se exporta a ONNX (opset 17, 22,3 MB en FP32) y se ejecuta con ONNX Runtime en CPU sin necesidad de PyTorch ni NeMo.

Su relevancia practica es el coste: segun las mediciones del autor en un Ryzen 9 5950X con ONNX Runtime 1.31.1, procesa 3 segundos de audio en torno a 4,6 ms incluyendo el frontend de caracteristicas, aproximadamente 11 veces mas rapido que B3 original en ese mismo host. El precio es una perdida de precision frente a B3, especialmente en clips de 1 segundo. El modelo esta pensado para audio de un solo hablante y para escenarios donde la latencia de codificacion de consultas es critica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 1D depthwise (base TitaNet-S) con atencion temporal compartida y proyeccion a espacio B3 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 160 frames de entrada (clip de 1 a 5 segundos a 16 kHz) |
| Tipos de cuantizacion | FP32 (unico formato publicado); no se documentan otras cuantizaciones |
| Idiomas soportados | en, ru (segun metadatos); el modelo es agnostico al idioma en la practica al operar sobre caracteristicas acusticas |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17, 22,3 MB) y checkpoint PyTorch `clip_only_best.pt` |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder convolucional 1D depthwise de TitaNet-S y lo modifica en tres puntos. Primero, un promediado temporal por areas restringe la entrada del encoder a 160 frames conservando la contribucion de todo el clip. Segundo, sustituye el pooling por atencion por canal por ocho mapas de atencion compartidos. Tercero, reemplaza el mapeo nativo de embeddings por una proyeccion aprendida de 192 dimensiones hacia el espacio de ReDimNet2-B3, entrenada junto con el encoder mediante destilacion de embeddings.

El entrenamiento se realizo con VoxCeleb, Common Voice y LibriSpeech, destilando hacia las representaciones de ReDimNet2-B3 en la configuracion `lm`, `vb2+vox2+cnc2_v0`. El checkpoint publicado corresponde a la actualizacion 4000 e incluye pesos, configuracion de entrenamiento y metricas de desarrollo, pero no estado del optimizador ni datos de entrenamiento. La exportacion a ONNX pliega la normalizacion, fusiona las convoluciones finales y reescribe las operaciones squeeze-excitation de forma algebraicamente equivalente.

## Capacidades

- Extraccion de embeddings de hablante: produce un vector float32 de 192 dimensiones por clip, con normalizacion L2 aplicada por el wrapper de Python.
- Verificacion de hablante: calcula similitud coseno entre un vector de consulta y un enrollment B3 guardado como array NumPy de forma `(192,)`.
- Compatibilidad con enrollments ReDimNet2-B3 existentes, siempre que procedan de la revision y hash de pesos indicados en `config.json`.
- Entrada de audio mono a 16 kHz en float32 con rango aproximado `[-1, 1]`; el VAD, el downmix y el resampleo deben hacerse aguas arriba.
- Inferencia en CPU con ONNX Runtime, sin dependencia de PyTorch ni NeMo.
- API programatica mediante la clase `SpeakerEmbedder`, con control del numero de hilos intra-op.
- No soporta tool calling, agentes, vision, audio generativo ni razonamiento multi-paso; es un extractor de caracteristicas, no un modelo generativo.

## Casos de uso

- Verificacion de locutor en autenticacion por voz: el modelo codifica una frase corta del usuario y la compara por similitud coseno contra el enrollment B3 almacenado, con umbral calibrado sobre audio de validacion propio. La latencia de 4,6 ms por clip de 3 segundos permite integrarlo en un flujo de login sincrono.
- Deduplicacion y diarizacion ligera de reuniones: al ser rapido en CPU, puede codificar turnos de habla cortos generados por un VAD y agruparlos por similitud para separar interlocutores en grabaciones de YouTube o llamadas.
- Reindexado incremental de un sistema basado en B3: si ya existe una base de enrollments ReDimNet2-B3, este estudiante permite codificar nuevas consultas sin reentrenar ni recalcular la base, reduciendo el coste de computo del pipeline de consulta.
- Filtrado previo en pipelines de transcripcion: descartar segmentos de audio que no corresponden al hablante objetivo antes de enviarlos a un ASR, ahorrando coste de inferencia en modelos grandes.
- Control de acceso en dispositivos de borde: el modelo ONNX de 22,3 MB y la inferencia en CPU lo hacen viable en mini-PC o servidores sin GPU para verificacion de identidad en kioscos o terminales.
- Analisis forense de audio a gran escala: procesar lotes de grabaciones para agrupar locutores desconocidos por similitud y priorizar la revision manual, asumiendo las limitaciones de precision del modelo.
- Prototipado rapido de sistemas de speaker verification: al no requerir NeMo ni PyTorch en produccion, sirve para validar umbrales y flujos antes de invertir en un modelo de mayor precision como B3 original.

## Benchmarks y rendimiento

Resultados de EER (%) publicados por el autor; menor es mejor. Las matriculas de este modelo y de B3 usan enrollments B3 originales; B0 usa sus propios embeddings y no es compatible con B3. Los conjuntos son subconjuntos pequenos, no listas oficiales de evaluacion.

| Dataset | Modelo | 1 s | 2 s | 3 s | 4 s | 5 s |
|---|---|---:|---:|---:|---:|---:|
| VoxCeleb subset | Este modelo | 9,92 | 4,06 | 4,00 | 4,00 | 4,00 |
| VoxCeleb subset | B0 | 12,00 | 5,61 | 4,00 | 4,00 | 3,73 |
| VoxCeleb subset | B3 | 6,00 | 2,00 | 2,00 | 2,00 | 2,00 |
| Common Voice subset | Este modelo | 4,00 | 2,25 | 2,10 | 2,00 | 2,08 |
| Common Voice subset | B0 | 6,00 | 3,19 | 3,00 | 2,00 | 2,00 |
| Common Voice subset | B3 | 2,98 | 2,05 | 2,00 | 2,00 | 2,00 |
| LibriSpeech | Este modelo | 1,60 | 0,40 | 0,40 | 0,40 | 0,40 |
| LibriSpeech | B0 | 1,60 | 0,43 | 0,34 | 0,09 | 0,10 |
| LibriSpeech | B3 | 0,32 | 0,01 | 0,00 | 0,00 | 0,00 |
| YouTube meetings | Este modelo | 9,08 | 4,08 | 3,11 | 3,00 | 2,97 |
| YouTube meetings | B0 | 8,67 | 3,45 | 2,12 | 2,00 | 1,60 |
| YouTube meetings | B3 | 5,19 | 1,72 | 0,97 | 0,79 | 0,67 |

Tiempos de CPU (ms, mediana en caliente, Ryzen 9 5950X, WSL2, ONNX Runtime 1.31.1 CPU, 4 hilos intra-op, batch 1, incluyendo frontend y normalizacion):

| Modelo | 1 s | 2 s | 3 s | 4 s | 5 s |
|---|---:|---:|---:|---:|---:|
| Este modelo | 2,82–3,17 | 4,32–4,35 | 4,59–4,61 | 4,84–4,87 | 5,11 |
| B0 original | 5,82–7,58 | 7,94–7,97 | 10,83–10,84 | 13,81–13,90 | 16,72–16,76 |
| B3 original | 18,08–18,18 | 33,85–33,90 | 50,60–50,83 | 69,41–70,00 | 92,26–92,52 |

Con un solo hilo el mismo clip de 3 segundos tarda unos 13,0 ms; con dos hilos, unos 7,4 ms.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo corre en CPU con ONNX Runtime. En GPU el consumo de memoria seria minimo (modelo de 22,3 MB en FP32), pero no se documentan mediciones.
- GPU recomendadas: no aplica para el flujo publicado. Cualquier GPU compatible con ONNX Runtime CUDA serviria, pero el autor solo reporta tiempos de CPU.
- Cabe en cualquier CPU moderna; los tiempos reportados usan un Ryzen 9 5950X con 4 hilos intra-op.
- Despliegue: ONNX Runtime (CPU o CUDA) mediante el wrapper `SpeakerEmbedder` incluido; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia: 4,6 ms para 3 segundos de audio en el host medido; throughput no publicado, pero escalable en paralelo por ser stateless.
- Almacenamiento: 22,3 MB para el ONNX y un checkpoint PyTorch adicional en el repositorio.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension del embedding | Contexto de audio | Precision (EER, 3 s, VoxCeleb) | Licencia | Compatibilidad |
|---|---|---|---|---|---|---|
| Este modelo | CNN destilada a B3 | 192 | 1–5 s (160 frames) | 4,00 | Apache-2.0 | Enrollments B3 |
| ReDimNet2-B3 | Red de referencia | 192 | 1–5 s | 2,00 | no disponible en la informacion | Nativa |
| TitaNet-S (B0) | CNN original | 192 | 1–5 s | 4,00 | no disponible en la informacion | Propia, no B3 |
| TitaNet-Large | CNN mayor | no disponible | no disponible | no disponible | no disponible en la informacion | Propia |

El modelo se posiciona como alternativa de baja latencia y compatible con B3, sacrificando entre 2 y 3 puntos de EER frente a B3 original en clips cortos de VoxCeleb y con diferencias mayores en reuniones de YouTube (3,11 frente a 0,97 a 3 s).

## Limitaciones y advertencias

- Intercambio explicito de precision por velocidad: el EER es notablemente peor que B3, sobre todo en clips de 1 segundo (9,92 frente a 6,00 en VoxCeleb).
- Solo es compatible con enrollments de ReDimNet2-B3 en la configuracion `lm`, `vb2+vox2+cnc2_v0` y revision exacta indicada en `config.json`; una dimension de vector coincidente no garantiza compatibilidad con otros encoders.
- Uso previsto para voz de un solo hablante; no se ha establecido el comportamiento con hablantes solapados, salida natural de VAD o reconocimiento a partir de una o dos palabras.
- Las evaluaciones se hicieron sobre subconjuntos pequenos (50 consultas de VoxCeleb, 100 de Common Voice, 250 de LibriSpeech, 25 hablantes matriculados; tres grabaciones y 35 hablantes en reuniones) y con etiquetas automaticas en el caso de las reuniones, por lo que deben interpretarse como acuerdo con dichas etiquetas.
- El umbral de similitud coseno debe calibrarse con audio de validacion propio para cada aplicacion; no se publica un umbral recomendado.
- Riesgo de sesgo por composicion del dataset de entrenamiento (VoxCeleb, Common Voice, LibriSpeech) en cuanto a acentos, idiomas y condiciones acusticas; los metadatos solo declaran en y ru.
- No se documentan riesgos de alucinacion en el sentido generativo, pero si falsos positivos y falsos negativos en verificacion, con impacto directo en seguridad si se usa como unico factor de autenticacion.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso de atribucion a NVIDIA TitaNet-S y a ReDimNet2-B3 segun `NOTICE`.
- El checkpoint PyTorch publicado no incluye estado del optimizador ni datos de entrenamiento; el flujo recomendado es ONNX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/notaneimu/titanet-b3-speaker-student-onnx
- Repositorio de ReDimNet2: https://github.com/PalabraAI/redimnet2
- TitaNet-S en NVIDIA NGC: https://catalog.ngc.nvidia.com/orgs/nvidia/nemo/models/titanet_small/-
- Resultados completos de calidad (evaluation.json): https://huggingface.co/notaneimu/titanet-b3-speaker-student-onnx/blob/main/evaluation.json
- Comparativas CSV (evaluation.csv): https://huggingface.co/notaneimu/titanet-b3-speaker-student-onnx/blob/main/evaluation.csv
- Detalles de tiempos en CPU (benchmark_results.json): https://huggingface.co/notaneimu/titanet-b3-speaker-student-onnx/blob/main/benchmark_results.json
- Checkpoint PyTorch (clip_only_best.pt): https://huggingface.co/notaneimu/titanet-b3-speaker-student-onnx/blob/main/pytorch/clip_only_best.pt
- Sumas de verificacion (SHA256SUMS): https://huggingface.co/notaneimu/titanet-b3-speaker-student-onnx/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/notaneimu/titanet-b3-speaker-student-onnx/blob/main/LICENSE
- Aviso de atribucion: https://huggingface.co/notaneimu/titanet-b3-speaker-student-onnx/blob/main/NOTICE
