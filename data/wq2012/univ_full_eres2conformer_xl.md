# wq2012/univ_full_eres2conformer_xl

## Resumen

`univ_full_eres2conformer_xl` es un modelo de extracción de embeddings de voz (reconocimiento y verificación de hablante) desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker, una reimplementación en JAX/Flax escrita desde cero a partir de artículos publicados, sin código ni datos propietarios. El checkpoint es un modelo universal entrenado con corpus abiertos y multilingües (VoxCeleb1/2, CN-Celeb 1+2 y LibriSpeech 960h) y no está respaldado oficialmente por Google, aunque reproduce algoritmos publicados por esa empresa (GE2E, Dr-Vectors, ATP, PFAS).

El backbone es un Eres2Conformer de configuración `xl` con 64,3 millones de parámetros de inferencia, pooling temporal CATP y una cabeza de Sub-Center ArcFace (K=3, escalas 32, margen 0,32), que produce embeddings de 256 dimensiones comparados mediante similitud coseno. El entrenamiento cubre 12.193 hablantes y 1.708.852 enunciados limpios, ampliados con perturbación de velocidad y MUSAN/RIR, durante 145.000 pasos con lote de 512 (semilla 42).

Su relevancia práctica reside en que publica pesos en SafeTensors, Msgpack, TFLite (fp32/int8, ventana fija de 180 frames) y ONNX (longitud dinámica), junto con centroides de cohorte AS-Norm y un calibrador de puntuaciones en NumPy, lo que permite despliegue calibrado fuera del ecosistema JAX. La licencia es Apache 2.0 y el repositorio ocupa 1,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Eres2Conformer (`xl`) con pooling temporal CATP y cabeza Sub-Center ArcFace; scorer por similitud coseno |
| Parametros totales | 64.376.300 de inferencia (encoder + cabeza de scoring). Metadatos del Hub: 64.485.852 (pesos completos). Excluye el clasificador de entrenamiento |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como contexto textual; en inferencia JAX admite secuencias de hasta 3000 frames (30 s). Exportaciones TFLite: ventana fija sin máscara de 180 frames (1,8 s). ONNX: longitud dinámica `(B, T, 80)` |
| Tipos de cuantizacion | float32 y int8 (TFLite y ONNX); pesos nativos en SafeTensors y msgpack (precisión de entrenamiento bfloat16 en TPU, según el fingerprint del paso 0) |
| Idiomas soportados | no disponible de forma explícita; los datos de entrenamiento incluyen corpus en inglés (VoxCeleb, LibriSpeech) y chino (CN-Celeb) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, flax msgpack, tflite (fp32/int8), onnx (fp32/int8) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Eres2Conformer (familia Conformer para embeddings de hablante), con un frontend de audio específico que no es un `AutoFeatureExtractor` de Hugging Face: 80 dimensiones de Mel en escala logarítmica natural a 16 kHz, VAD por energía a nivel de frame y CMVN, implementado en `flaxspeaker.AudioFrontend`. El pooling temporal es CATP (pooling atencional de la línea de trabajo ATP, tomado de un artículo de identificación de idioma) y la salida es un embedding de 256 dimensiones comparado con coseno. La función de pérdida es Sub-Center ArcFace con K=3 subcentros, escala 32 y margen 0,32.

El entrenamiento se realizó sobre el pool universal completo de VoxCeleb2-dev, VoxCeleb1-dev, CN-Celeb 1+2 y LibriSpeech 960h, con 12.193 hablantes base y 1.708.852 enunciados limpios, sin solapamiento de hablantes con los conjuntos de evaluación. Se aplicaron perturbaciones de velocidad en tres vías y aumentación con MUSAN y RIR. La configuración final fue de 145.000 pasos, warmup de 3000 pasos, lote de 512 enunciados (aproximadamente 41,95 épocas) y semilla 42, con recortes de longitud variable U(140, 200) frames y máscara de validez exacta. La reproducibilidad se documenta con fingerprint de pérdida en el paso 0 (11,7048 archivado; 11,7055 con el código actual y recortes variables, coincidencia `variable_approx`), y la variabilidad entre semillas en EER de 0,08–0,41 % absoluto, frente a un intervalo de confianza bootstrap del 95 % de aproximadamente ±0,8 % con 8000 ensayos.

## Capacidades

- Extracción de embeddings de hablante de 256 dimensiones para verificación e identificación (pipeline `feature-extraction`).
- Verificación de locutor uno a uno mediante similitud coseno, con calibración opcional integrada (`model.verify(..., calibrate=True)`), centroides de cohorte AS-Norm sin VoxCeleb1 y calibrador de puntuaciones QMF en NumPy puro.
- Evaluación con métricas EER (1-utt y 3-utt), minDCF y ROC-AUC, con intervalos bootstrap del 95 %.
- Exportación para despliegue sin JAX: ONNX de longitud dinámica (`flaxspeaker.ONNXSpeakerRunner`) y TFLite fp32/int8 para dispositivos con ventana fija de 1,8 s.
- Inferencia en secuencias largas con máscara de validez en JAX: hasta 30 s (3000 frames).
- Multilingüe de facto por corpus de entrenamiento (inglés y chino), sin declaración oficial de idiomas.
- No dispone de generación de texto, tool calling, agentes, visión, razonamiento, matemáticas ni modo de pensamiento: es un encoder de audio para reconocimiento biométrico.

## Casos de uso

- Verificación biométrica de acceso: comparar el embedding de 256 dimensiones de una frase de audio contra el template registrado del usuario aplicando similitud coseno y umbral calibrado con QMF; el modelo está entrenado para este fin y expone el calibrador ya calibrado.
- Autenticación en banca telefónica o soporte vocal: el pipeline de audio (VAD por energía + CMVN) permite procesar grabaciones reales con silencios y ruido y decisiones trazables mediante minDCF.
- Diarización y atribución de hablantes en reuniones: extraer embeddings por ventana y agruparlos por coseno; la inferencia JAX con máscara admite hasta 30 s por segmento, suficiente para turnos de habla extendidos.
- Detección de fraude por suplantación en llamadas: comparar la puntuación de verificación del hablante con el patrón históricamente validado del titular y marcar desviaciones usando el cohorte AS-Norm incluido.
- Clasificación y partición de archivos de audio como paso previo a transcripción: usar el embedding como característica de hablante para asociar pistas en un corpus antes de pasar a un modelo ASR.
- Despliegue en dispositivos móviles o embebidos: exportar a TFLite int8 (180 frames, 1,8 s) con fidelidad coseno de 0,999556 respecto a fp32 y EER de 1,70 % en el conjunto oficial de VoxCeleb1-O, sin runtime JAX.
- Servicio de verificación en contenedores Python sin JAX: ejecutar el ONNX de longitud dinámica mediante `flaxspeaker.ONNXSpeakerRunner` en un servicio HTTP con lotes.

## Benchmarks y rendimiento

Los resultados disponibles en la model card son mediciones de EER (no se mencionan MMLU, HumanEval ni GSM8K, que no aplican a un modelo de hablante):

| Medicion | Valor |
|---|---|
| EER 1-utt en VoxCeleb1-O con inferencia JAX completa con máscara | 0,44 % |
| EER 1-utt en VoxCeleb1-O con TFLite fp32 (37.611 ensayos, recorte central de 180 frames) | 1,67 % |
| EER 1-utt en VoxCeleb1-O con TFLite int8 (37.611 ensayos, recorte central de 180 frames) | 1,70 % |
| Fidelidad coseno media entre FP32 e INT8 (entradas de 180 frames) | 0,999556 (>= 0,9999 frente a JAX) |
| Desviación típica entre semillas del EER 1-utt agrupado (semillas 0–2) | 0,08–0,41 % absoluto |
| Semi-anchura del intervalo bootstrap del 95 % (8000 ensayos) | ~0,8 % |

Advertencia de la propia model card: los EER principales provienen de inferencia JAX con máscara sobre secuencia completa; los modelos TFLite ven un recorte central de 180 frames y, por tanto, no son comparables directamente.

## Requisitos de hardware

- El modelo (64,4 M de parámetros de inferencia) es pequeño: en float32 ocupa del orden de 260 MB de pesos; en int8, alrededor de 65 MB. Los tamaños exactos de VRAM en activaciones dependen de la longitud de entrada y no están publicados (no disponible).
- En CPU es viable: la model card documenta una sonda en CPU float32 dentro de 0,0007 de la pérdida archivada en TPU bfloat16, lo que indica inferencia CPU fiel.
- No se especifican GPU recomendadas en la documentación disponible (no disponible).
- Cabe en cualquier GPU de consumo actual, incluso en rutas integradas para la variante TFLite int8; las cifras de latencia y throughput no están publicadas (no disponible).
- Opciones de despliegue documentadas: JAX/Flax nativo; ONNX con `flaxspeaker[onnx]` y `ONNXSpeakerRunner`; TFLite fp32/int8 (encoder con ventana fija de 180 frames). No se mencionan vLLM, llama.cpp ni Ollama, que no son aplicables a este tipo de modelo.
- Paquete de distribución: `flaxspeaker` en PyPI; el repositorio pesa 1,2 GB por incluir múltiples formatos.

## Comparativa con modelos similares

La información disponible no incluye cifras de modelos competidores (ECAPA-TDNN, WavLM-Large, ERes2Net original de Alibaba, CAM++), por lo que la comparación cuantitativa no está disponible.

| Modelo | Parametros | Contexto / entrada | Rendimiento publicado en la informacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/univ_full_eres2conformer_xl` | 64,4 M de inferencia | Hasta 30 s en JAX; 1,8 s en TFLite fijo; dinámico en ONNX | EER VoxCeleb1-O 0,44 % (JAX, secuencia completa); 1,67 % fp32 / 1,70 % int8 en TFLite 180 frames | Apache 2.0 | Hugging Face, GitHub, PyPI |
| Alternativas (ECAPA-TDNN, CAM++, ERes2Net) | no disponible | no disponible | no disponible (no hay datos en la información proporcionada) | no disponible | no disponible |

## Limitaciones y advertencias

- No es un producto oficialmente soportado por Google; es una reimplementación independiente basada en artículos y datos abiertos.
- Los pesos TFLite (fp32 e int8) fijan la entrada a 180 frames sin máscara (1,8 s); usados con audios más largos ven solo un recorte central, con EER bastante peor (1,67–1,70 % frente a 0,44 % en JAX).
- El frontend no es un `AutoFeatureExtractor` de Hugging Face: es `flaxspeaker.AudioFrontend`, con VAD por energía y CMVN; usar el extractor de HF por defecto daría embeddings incorrectos.
- La comparación de métricas entre semillas y bootstrap muestra incertidumbre relevante: ±0,8 % de semi-anchura en el intervalo del 95 % con 8000 ensayos, mayor que las diferencias típicas entre versiones.
- Los idiomas no están declarados oficialmente; el rendimiento fuera de inglés y chino no está documentado.
- Riesgo inherente a la biometría vocal: degradación con ruido, canales telefónicos, cambios de salud o edad, y riesgo de sesgo por desbalance de hablantes entre corpus; no se publican análisis de sesgo ni de equidad.
- La calibración incluida se basa en centroides de cohorte sin VoxCeleb1 y un calibrador QMF en NumPy; fuera del dominio del calibrador el umbral puede no ser fiable y debe recalibrarse con datos propios.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el autor no respalda la idoneidad del modelo para aplicaciones determinantes (acceso físico, banca) sin auditoría propia.
- La information disponible no incluye estudio de sesgo, auditoría de robustez adversarial ni evidencia de seguridad frente a ataques de reproducción o suplantación sintética.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/univ_full_eres2conformer_xl
- Colección FlaxSpeaker en Hugging Face: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub del proyecto: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E (arXiv:1710.10467): https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors (arXiv:2104.01989): https://arxiv.org/abs/2104.01989
- Paper ATP (arXiv:2202.12163): https://arxiv.org/abs/2202.12163
- Paper PFAS (arXiv:2203.05642): https://arxiv.org/abs/2203.05642
