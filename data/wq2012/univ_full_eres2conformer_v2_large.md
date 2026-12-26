# wq2012/univ_full_eres2conformer_v2_large

## Resumen

`univ_full_eres2conformer_v2_large` es un extractor de embeddings de locutor (speaker verification/recognition) desarrollado por el usuario `wq2012` y publicado en Hugging Face bajo el identificador `wq2012/univ_full_eres2conformer_v2_large`. Se trata de una reimplementación desde cero en JAX/Flax, integrada en la librería `FlaxSpeaker`, de los algoritmos descritos en los papers GE2E, Dr-Vectors, ATP y PFAS, aplicados sobre una arquitectura backbone ERes2Conformer en variante `large`. No es un producto oficial de Google.

El modelo genera embeddings de locutor de 256 dimensiones a partir de audio de 16 kHz, usando un frontend de 80 bandas Mel en escala logarítmica natural con VAD por energía y CMVN. Con 36,3 millones de parámetros de inferencia (encoder más cabeza de scoring) y entrenamiento sobre 12.193 locutores y 1.708.852 utterances de VoxCeleb1/2, CN-Celeb 1+2 y LibriSpeech 960h, está orientado a sistemas de verificación biométrica de voz y agrupación de hablantes.

Su relevancia actual radica en combinar una arquitectura SOTA de speaker verification (ERes2Conformer) con un stack completamente abierto en JAX/Flax, incluyendo exportaciones TFLite FP32 e INT8 para despliegue en dispositivos y calibración de scores AS-Norm incluida en el repositorio. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales destacables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ERes2Conformer (`large`) con pooling temporal CAtP y cabeza de scoring coseno |
| Parámetros totales | 36.402.318 (metadatos Hub); 36.324.302 parámetros de inferencia (encoder + cabeza de scoring, excluye clasificador de entrenamiento) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Inferencia JAX con máscara hasta 3000 frames (30 s); exportaciones TFLite con ventana fija sin máscara de 180 frames (1,8 s) |
| Tipos de cuantización | FP32, INT8 (TFLite vía `jax2tf`) |
| Idiomas soportados | No disponibles (modelo de audio independiente del idioma; entrenado con datos en inglés y chino, principalmente) |
| Licencia | Apache-2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`), Flax Msgpack (`flax_model.msgpack`), TFLite (FP32 e INT8) |

## Arquitectura y entrenamiento

El backbone es un ERes2Conformer en tamaño `large`, un modelo híbrido que combina bloques conformer con módulos de procesamiento de características tipo Res2Net. Sobre la salida del encoder se aplica un pooling temporal atencional (`catp`, repurposed de un paper de identificación de idioma) que produce un embedding de locutor de 256 dimensiones. La función de pérdida de entrenamiento es Sub-Center ArcFace (Deng et al. 2020) con K=3 subcentros, escala 32 y margen 0,32. La verificación se realiza por similitud coseno entre embeddings. El frontend de audio es un extractor de 80 bandas Mel en log natural a 16 kHz con VAD a nivel de frame y CMVN, implementado en `flaxspeaker.AudioFrontend` y no como un `AutoFeatureExtractor` de Hugging Face.

El entrenamiento se realizó durante 162.000 pasos con batch de 512 utterances (aproximadamente 46,74 épocas), warmup de 2500 pasos y semilla 42, sobre un pool de 12.193 locutores base y 1.708.852 utterances limpios de VoxCeleb2-dev, VoxCeleb1-dev, CN-Celeb 1+2 y LibriSpeech 960h, con aumento de datos mediante perturbación de velocidad en tres vías, MUSAN y RIR, sin solapamiento de locutores con los conjuntos de evaluación. Se emplearon crops variables de longitud `U(140, 200)` frames con máscara de validez exacta. La huella de pérdida en el paso 0 (11,7756 publicada frente a 11,7803 reproducida con crops variables) confirma la correspondencia de los pesos liberados. En el presupuesto convergido `S_safe`, la desviación estándar entre semillas del EER agrupado (1-utt) por semilla es de 0,08 a 0,41 puntos porcentuales absolutos, frente a un intervalo de confianza bootstrap del 95 % de ~0,8 puntos para 8000 ensayos.

## Capacidades

- Extracción de embeddings de locutor de 256 dimensiones para verificación y reconocimiento.
- Verificación de locutor por similitud coseno (scorer `cosine`).
- Puntuación de locutor calibrada mediante AS-Norm con cohorte de impostores multi-dominio sin VoxCeleb1 (incluida en el repo como `cohort_centroids.npz`) más un calibrador QMF en NumPy puro (`model.verify(..., calibrate=True)`).
- Inferencia de longitud variable con máscara en JAX hasta 30 segundos.
- Exportaciones TFLite FP32 e INT8 del encoder con ventana fija de 180 frames para despliegue en dispositivos.
- Soporte de embeddings con diferentes protocolos de evaluación: 1-utt y 3-utt (agregación por utterance).
- No dispone de capacidades de transcripción de voz, diarización completa ni generación de texto: es exclusivamente un extractor de características de audio orientadas a identidad de locutor.

## Casos de uso

- Verificación biométrica de acceso por voz: comparar el embedding de la muestra presentada contra el embedding enroleado del usuario usando similitud coseno calibrada; el modelo está entrenado sobre corpus multi-dominio, lo que reduce la deriva entre condiciones de captura.
- Control de calidad en call centers: comparar la voz de un operador o de un cliente en distintas llamadas para detectar suplantaciones o cambios de locutor en una conversación, usando las capacidades de agregación 3-utt.
- Agrupación de hablantes en grabaciones largas: extraer embeddings por segmento de hasta 30 segundos y aplicar clustering sobre ellos para agrupar intervenciones del mismo locutor en reuniones, entrevistas o podcasts.
- Autenticación adicional en aplicaciones móviles o dispositivos empotrados: desplegar las exportaciones TFLite INT8 con ventana fija de 180 frames y obtener embeddings en el propio dispositivo sin acceso a la nube, con pérdida de EER moderada (2,14 % frente a 2,11 % en FP32 en VoxCeleb1-O con crop de 180 frames).
- Detección de locutor en pipelines de investigación: integrar la extracción de embeddings como etapa de un sistema mayor de identificación o análisis forense de audio, usando la calibración AS-Norm incluida para comparar scores entre dominios.
- Monitorización de medios: verificar si una voz contenida en un archivo coincide con la de personas conocidas, usando `cohort_centroids.npz` para normalizar la puntuación entre grabaciones de distintas calidades.
- Generación de embeddings para datasets de audio: transformar corpus de voz en representaciones vectoriales de 256 dimensiones para búsqueda por locutor o análisis estadístico de diversidad vocal.

## Benchmarks y rendimiento

La model card aporta métricas de evaluación en `eval_results.json`, con resultados TFLite específicos publicados en el texto:

| Conjunto / configuración | EER 1-utt | Notas |
|---|---|---|
| VoxCeleb1-O oficial (37.611 trials, 180-frame center crop, TFLite FP32) | 2,11 % | Export TFLite con ventana fija |
| VoxCeleb1-O oficial (37.611 trials, 180-frame center crop, TFLite INT8) | 2,14 % | `cos(FP32, INT8)` medio = 0,999355 |
| VoxCeleb1-O oficial (secuencia completa con máscara, JAX) | 0,66 % | Inferencia full-sequence, hasta 3000 frames |

Las métricas agregadas 1-utt y 3-utt EER, minDCF y ROC-AUC para todos los conjuntos multi-dominio (VoxCeleb1-O completo, subconjunto de 10 locutores de VoxCeleb1-O, CN-Celeb y otros) están en `eval_results.json` del repositorio y no se han incluido numéricamente en la model card; por tanto, esos valores adicionales no están disponibles en la información proporcionada. El intervalo de confianza bootstrap del 95 % para 8000 ensayos es de ~0,8 puntos porcentuales, y la desviación estándar entre semillas 0-2 es de 0,08 a 0,41 puntos absolutos en el presupuesto convergido.

## Requisitos de hardware

- VRAM estimada para inferencia: con 36,3 M de parámetros, los pesos en FP32 ocupan ~145 MB y en INT8 ~36 MB; la VRAM total depende del tamaño de la secuencia de entrada. Se espera holgura por debajo de 2 GB en FP32 con secuencias de hasta 30 segundos.
- GPU recomendadas: cualquier GPU moderna con al menos 2-4 GB de VRAM para inferencia JAX; no se especifican modelos concretos (A100, H100, RTX 4090) en la información proporcionada.
- Compatibilidad con GPU de consumo: sí, cabe en prácticamente cualquier GPU de consumo actual, e incluso en CPU para inferencia por lotes pequeños. El frontend de audio y la inferencia TFLite INT8 permiten ejecución en dispositivos sin GPU.
- Opciones de despliegue: JAX/Flax vía `flaxspeaker` (instalación con `pip install -U flaxspeaker`, requiere versión >= 0.9.0), SafeTensors, Flax Msgpack y TFLite (FP32 e INT8) con `jax2tf` para dispositivos empotrados o móviles.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Se documenta únicamente que las exportaciones TFLite usan ventana fija de 180 frames (1,8 s) con entrada `[1, 180, 80]` y salida `[1, 256]`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | EER (VoxCeleb1-O) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/univ_full_eres2conformer_v2_large` | 36,3 M (encoder + scoring) | Hasta 3000 frames con máscara (JAX); 180 frames fijos (TFLite) | 0,66 % (JAX full-sequence); 2,11 % (TFLite FP32, 180 frames) | Apache-2.0 | Hugging Face + PyPI (`flaxspeaker`) |
| Alternativas ECAPA-TDNN o ERes2Net públicas | No disponibles en la información proporcionada | No disponible | No disponible | No disponible | No disponible |
| Alternativas WavLM / HuBERT como extractores de locutor | No disponibles | No disponible | No disponible | No disponible | No disponible |

No se han incluido en la información proporcionada tablas comparativas con otros modelos de speaker verification; los datos de alternativas no están disponibles.

## Limitaciones y advertencias

- El checkpoint es una reimplementación independiente a partir de papers publicados, no un producto oficial de Google; no está respaldado por Google.
- Los resultados de referencia (0,66 % EER) corresponden a inferencia JAX con secuencia completa y máscara; las exportaciones TFLite con recorte central de 180 frames degradan el EER a ~2,11 % (FP32) y ~2,14 % (INT8). No debe esperarse el rendimiento SOTA en despliegues TFLite con ventana fija.
- Limita la longitud de entrada a 30 segundos (3000 frames) en inferencia JAX con máscara; las exportaciones TFLite están fijadas a 1,8 segundos (180 frames) sin máscara.
- El modelo no proporciona transcripción ni identificación semántica: solo verifica identidad de locutor a partir de la voz.
- La evaluación está dominada por VoxCeleb (inglés) y CN-Celeb (chino); el comportamiento en otros idiomas o en condiciones acústicas muy alejadas de los conjuntos de entrenamiento no está cuantificado en la información disponible.
- El intervalo de confianza bootstrap del 95 % para 8000 ensayos es de ~0,8 puntos porcentuales, y la variación entre semillas puede alcanzar hasta 0,41 puntos absolutos, lo que debe tenerse en cuenta al comparar modelos por fracciones de punto.
- Licencia Apache-2.0: permite uso comercial, modificación y redistribución siempre que se conserve el aviso de licencia y el disclaimer; no se imponen restricciones adicionales específicas más allá de las del propio texto Apache-2.0.
- Riesgo de sesgo no cuantificado en la información disponible: como todo sistema biométrico de voz, puede presentar diferencias de rendimiento entre grupos demográficos o condiciones de canal; no se aportan análisis de sesgo en la model card.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y negativos en la verificación; la calibración AS-Norm incluida es el mecanismo previsto para umbralizar scores en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_full_eres2conformer_v2_large
- Colección FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
