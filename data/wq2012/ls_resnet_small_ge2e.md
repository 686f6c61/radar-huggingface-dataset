# wq2012/ls_resnet_small_ge2e

## Resumen

`ls_resnet_small_ge2e` es un extractor de embeddings de voz para verificación e identificación de hablante, publicado por el usuario `wq2012` dentro del proyecto FlaxSpeaker. Se trata de una reimplementación desde cero en JAX/Flax de algoritmos clásicos de speaker recognition (GE2E, Dr-Vectors, pooling atencional ATP y scoring PFAS), entrenada exclusivamente con LibriSpeech (232 hablantes, 5.788 enunciados). El modelo no genera texto: su salida es un vector de 192 dimensiones por audio, pensado para calcular similitud coseno entre locuciones.

La relevancia de este checkpoint es metodológica más que de rendimiento: es un banco de pruebas pequeño, convergido y reproducible en CPU, útil para validar pipelines de extracción de características de audio en JAX o para comparar variantes de pooling y funciones de pérdida bajo condiciones controladas. Sus EER en LibriSpeech (9,53 % con 1 enunciado y 6,00 % con 3) están muy lejos del estado del arte en VoxCeleb, por lo que no debe confundirse con un sistema de producción.

El repositorio pesa 0,1 GB, expone 2.243.904 parámetros en el Hub (la model card reporta 2.239.922 parámetros de inferencia, excluyendo el clasificador de entrenamiento) y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet (variante `small`) con pooling temporal atencional (`asp`) y cabeza de scoring coseno |
| Parametros totales | 2.243.904 (metadatos del Hub); 2.239.922 de inferencia segun la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa ventanas de audio de 90 a 180 frames de Mel; no hay ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y Flax msgpack; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (entrada de audio; entrenado con LibriSpeech, que es lectura en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y Flax msgpack (`flax_model.msgpack`) |
| Dimension de embedding | 192 |
| Frontend de audio | Mel log-natural de 80 dimensiones a 16.000 Hz, VAD por energia y CMVN (`flaxspeaker.AudioFrontend`) |
| Funcion de perdida | GE2E softmax (Wan et al. 2018, Eq. 6, centroides leave-one-out exactos) |
| Scorer de verificacion | similitud coseno |
| Libreria | flaxspeaker (>= 0.9.0) |
| Pipeline Hub | feature-extraction |

## Arquitectura y entrenamiento

El encoder es una ResNet pequeña que opera sobre espectrogramas Mel de 80 bandas a 16.000 Hz, con detección de actividad de voz a nivel de frame y normalización CMVN como preprocesado. Antes de la cabeza de embedding se aplica un pooling temporal atencional (`asp`, repurposed de la literatura de identificación de idioma, arXiv:2202.12163), que produce un vector de 192 dimensiones. La verificación se resuelve con similitud coseno, y durante el entrenamiento se empleó la pérdida GE2E softmax con centroides leave-one-out exactos; el repositorio incluye además pesos de cabezas Dr-Vector y PFAS.

El entrenamiento se realizó íntegramente sobre LibriSpeech, con 5.788 enunciados y 232 hablantes, durante 2.600 pasos de gradiente con lotes de 32 enunciados (8 hablantes × 4 enunciados), es decir, unas 14,37 épocas, semilla 42, sobre una estación de trabajo con CPU. Se usaron recortes de longitud variable U(90, 180) frames con máscara de validez exacta, y hay un margen de seguridad de 2 épocas sobre el presupuesto nominal. La EER en dominio pasó de 13,60 % (1 enunciado, paso 400) a 9,53 % (paso 2.600), y de 11,60 % a 6,00 % en el escenario de 3 enunciados. El autor advierte de que se trata de un checkpoint convergido sobre un corpus pequeño y no de una reproducción a gran escala de los resultados de los papers; la desviación estándar entre semillas 0-2 en EER pooled 1-utt es de 0,08-0,41 % absoluto y el intervalo bootstrap del 95 % (8.000 ensayos) tiene una semianchura de unos 0,8 %.

## Capacidades

- Extracción de embeddings de hablante de 192 dimensiones a partir de audio.
- Verificación de hablante uno contra uno mediante similitud coseno.
- Identificación de hablante uno contra N comparando el embedding contra una galería de locuciones de referencia.
- Modalidad de evaluación agrupada: reporta métricas en escenarios de 1 enunciado y 3 enunciados de registro.
- Soporte nativo de frontend de audio con VAD por energía y CMVN integrados en la librería.
- Ejecución en JAX/Flax, con pesos disponibles tanto en safetensors como en msgpack.
- No es un modelo de generación de texto ni soporta tool calling, agentes ni vision.

## Casos de uso

- Verificación en dispositivos de baja potencia: con bucket de seguridad embebido (autenticación biométrica local en Raspberry Pi o similar), el modelo ocupa pocos megabytes en pesos y produce un embedding de 192 dimensiones que se compara por coseno contra el vector de referencia enrolado; el tamaño (unos 2,2 M de parámetros) lo hace adecuado para CPU.
- Investigación reproducible de loss functions: investigadores que quieran comparar GE2E softmax frente a Dr-Vectors o PFAS pueden usar este checkpoint como línea base convergida y repetible (semilla fijada, métricas publicadas) sin depender de corpus censurados ni de infraestructura interna.
- Prototipos de diarización: como componente de embedding, puede alimentar un algoritmo de clustering (agglomerative o spectral) para segmentar quién habla en grabaciones cortas, con la advertencia de que el EER es alto y se requiere validación del umbral.
- Detección de reutilización de locuciones en motores de búsqueda de audio: comparar contra una galería indexada por similitud coseno para encontrar coincidencias de voz en archivos de pequeño volumen.
- Validación de pipelines en JAX: sirve como ejemplo extremo a extremo de cómo cargar un checkpoint FlaxSpeech, aplicar el frontend, construir el encoder y computar score coseno en una app JAX/Flax sin salir del ecosistema.
- Enseñanza de speaker recognition: el repositorio incluye un script de reproducción de métricas (`eval_results.json`) y fingerprints de paso 0 para verificar que el entorno reproduce los resultados publicados, lo que lo convierte en material didáctico para asignaturas de reconocimiento de voz.
- Investigación de robustez con VAD/CMVN: como el frontend expone configuración de VAD y CMVN, el modelo permite estudiar la sensibilidad de los embeddings a cambios de preprocesado.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| LibriSpeech EER, 1 enunciado (final, paso 2.600) | 9,53 % |
| LibriSpeech EER, 3 enunciados (final, paso 2.600) | 6,00 % |
| LibriSpeech EER, 1 enunciado (paso 2.200, knee) | 9,83 % |
| LibriSpeech EER, 3 enunciados (paso 2.200, knee) | 6,30 % |
| LibriSpeech EER, 1 enunciado (paso 400) | 13,60 % |
| LibriSpeech EER, 3 enunciados (paso 400) | 11,60 % |
| Universal Pooled, 1 enunciado (final) | 20,12 % |
| Universal Pooled, 3 enunciados (final) | 15,87 % |
| minDCF, ROC-AUC | reportados en `eval_results.json`; valores concretos no disponibles en la informacion proporcionada |
| VoxCeleb1-O (subconjunto de 10 hablantes) | reportado en `eval_results.json`; valor concreto no disponible |

La model card cita como referencia orientativa EER de ~0,9 % en VoxCeleb1-O completo para ECAPA-TDNN entrenado con VoxCeleb2-dev y ~2 % para sistemas de menos de 1 M de parámetros; el checkpoint aquí descrito no es comparable directamente porque se entrenó con 232 hablantes frente a 5.994 hablantes de VoxCeleb2-dev.

## Requisitos de hardware

- VRAM estimada: no disponible; con unos 2,24 M de parámetros, los pesos ocupan menos de 10 MB en fp32, por lo que la inferencia puede ejecutarse en CPU sin problema.
- GPU recomendadas: no se requieren; la model card indica que el entrenamiento se hizo en una estación de CPU (2.600 pasos, ~14,37 épocas).
- Compatibilidad con GPU consumer: cabe en cualquier GPU consumer, e incluso en CPU; no se han publicado mediciones de latencia ni throughput.
- Opciones de despliegue: la librería `flaxspeaker` (>= 0.9.0) es la vía natural, con frontend y checkpoint compatibles. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (son stacks de generación de texto y no aplican a este tipo de modelo).
- Latencia y suministro de datos: no disponible; depende del hardware y del número de consultas por verificación (el embedding se calcula por locución y la comparación es un producto escalar de 192 dimensiones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/ls_resnet_small_ge2e` | ~2,24 M | Ventanas (90-180 frames Mel), 16 kHz | LibriSpeech EER 9,53 % (1 utt) / 6,00 % (3 utt) | Apache 2.0 | Hugging Face |
| ECAPA-TDNN (Desplanques et al., 2020) | no disponible en la informacion proporcionada (tipicamente ~20 M) | VoxCeleb2-dev, VoxCeleb1-O | ~0,9 % EER en VoxCeleb1-O completo | no disponible | Referencia de paper; checkpoints de terceros |
| EfficientTDNN (Wang et al., 2022) | < 1 M | VoxCeleb2-dev, VoxCeleb1-O | ~2 % EER en VoxCeleb1-O completo | no disponible | Referencia de paper |

La comparativa es orientativa: los dos sistemas de referencia se entrenaron con corpus industrial de miles de hablantes, mientras que este checkpoint lo hizo con 232 hablantes, de modo que la diferencia de EER refleja el presupuesto de entrenamiento tanto como la arquitectura.

## Limitaciones y advertencias

- Checkpoint de corpus pequeño: el autor advierte explícitamente de que no es una reproducción a gran escala de los papers ni un sistema de producción; el EER absoluto está limitado por la diversidad de hablantes del entrenamiento.
- Alucinación: no aplica como tal, pero un score coseno alto no garantiza quedos locuciones provengan del mismo hablante; se recomienda fijar umbrales validando con datos propios.
- Dominio y sesgo: entrenado solo con LibriSpeech (lectura en inglés), con probable sesgo hacia ese dominio y menos rendimiento con habla espontánea, ruido de fondo, micrófonos lejanos o acentos no representados.
- Comportamiento fuera de dominio: el propio autor reporta Universal Pooled EER de 20,12 % (1 utt) / 15,87 % (3 utt), mucho peor que en dominio.
- Licencia: Apache 2.0 permite uso comercial y redistribución, con las obligaciones habituales de atribución y aviso de cambios.
- No es un producto oficial de Google: la model card incluye un descargo explícito en ese sentido.
- La variabilidad entre semillas (0,08-0,41 % absoluto) y el intervalo bootstrap (±0,8 %) implican que diferencias pequeñas de EER entre variantes no son concluyentes con este banco.
- La entrada no es texto: la ventana de longitud en frames (no tokens) y el frontend específico de la librería impiden usar estimadores estándar de Hugging Face sin adaptaciones.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/ls_resnet_small_ge2e
- Collection FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- GitHub FlaxSpeaker: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI `flaxspeaker`: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP (Attentive Temporal Pooling): https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
