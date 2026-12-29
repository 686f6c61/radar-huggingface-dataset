# wq2012/ls_ecapa_tdnn_tiny_ge2e

## Resumen
`ls_ecapa_tdnn_tiny_ge2e` es un modelo de extracción de embeddings de hablante (speaker embeddings) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker, una reimplementación desde cero en JAX/Flax de algoritmos de reconocimiento de hablante publicados en la literatura (GE2E, Dr-Vectors, ATP y PFAS). El modelo emplea una arquitectura ECAPA-TDNN en su variante "tiny" y genera vectores de 128 dimensiones que permiten comparar voces mediante similitud coseno para tareas de verificación e identificación de hablante.

Con 626.722 parámetros de inferencia y entrenado sobre un subconjunto controlado de LibriSpeech (5.788 enunciados de 232 hablantes, 2.400 pasos, aproximadamente 13,27 épocas), este checkpoint no busca competir con sistemas de producción entrenados sobre VoxCeleb2-dev, sino servir como referencia reproducible para tablas de ablación del artículo asociado al proyecto. Es relevante ahora porque ofrece un punto de comparación ligero, totalmente abierto (licencia Apache 2.0) y ejecutable en CPU, útil para investigadores que quieren reproducir experimentos de verificación de hablante sin depender de infraestructura a gran escala.

La ficha se publica en el contexto de la colección FlaxSpeaker Ablation Zoo (55 modelos), donde este checkpoint corresponde al Tier 1 (subconjunto pequeño y controlado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (backbone), pooling temporal ASP (attentive statistics pooling) |
| Parametros totales | 629.600 (metadatos del Hub); 626.722 de inferencia (encoder + cabecera de scoring, excluye pesos de clasificador solo de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio; entrenado con recortes variables de 90 a 180 frames) |
| Tipos de cuantizacion | No disponible (se distribuye en safetensors y msgpack; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (entrenado solo con LibriSpeech, que es inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`) y nativo Flax (`flax_model.msgpack`) |

Detalles adicionales de configuración: dimensión de embedding de 128, objetivo de entrenamiento GE2E softmax (Wan et al. 2018, Eq. 6, con centroides exactos leave-one-out), scoring por similitud coseno, frontend de audio con 80 dimensiones de Mel natural-log a 16 kHz, VAD por energía a nivel de frame y CMVN (implementado en `flaxspeaker.AudioFrontend`, no como `AutoFeatureExtractor` de Hugging Face).

## Arquitectura y entrenamiento
El backbone es una ECAPA-TDNN (tipo `ecapa_tdnn`, variante `tiny`) con pooling temporal ASP (attentive statistics pooling), una cabecera de embedding de 128 dimensiones y una función de pérdida GE2E softmax con centroides leave-one-out exactos. El componente de pooling atencional ATP está adaptado de un artículo de identificación de idioma (arXiv:2202.12163), y el scoring de verificación sigue el enfoque PFAS (arXiv:2203.05642). La implementación completa en JAX/Flax se apoya en las publicaciones originales de GE2E (arXiv:1710.10467) y Dr-Vectors (arXiv:2104.01989).

El entrenamiento se realizó sobre LibriSpeech exclusivamente (232 hablantes, 5.788 enunciados, máximo 25 enunciados por hablante) durante 2.400 pasos con lotes de 32 enunciados (8 hablantes x 4 enunciados), lo que supone aproximadamente 13,27 épocas, con warmup de 240 pasos, semilla 42 y en una estación de trabajo con CPU. Se usó un margen de seguridad `S_safe = X + 2 épocas` y recortes variables de 90 a 180 frames con máscara de validez exacta (`variable_length_training: true`). La EER en dominio sobre LibriSpeech evolucionó desde 17,57% (1 enunciado) / 14,40% (3 enunciados) en el paso 400 hasta 11,37% / 7,00% en el paso 2000 y 11,63% / 6,60% en el paso 2400 (pool universal final: 20,55% / 16,13%).

## Capacidades
- Extracción de embeddings de hablante de 128 dimensiones a partir de audio a 16 kHz.
- Verificación de hablante (1:1) mediante similitud coseno entre embeddings.
- Identificación de hablante (1:N) mediante comparación contra una galería de embeddings.
- Detección de voz por energía a nivel de frame (VAD) y normalización CMVN integradas en el frontend.
- Entrada de longitud variable (recortes de 90 a 180 frames en entrenamiento).
- Ejecución en JAX/Flax, lo que permite inferencia en CPU y diferenciación automática si se requiere ajuste fino.
- No soporta generación de texto, razonamiento, código, tool calling, agentes ni capacidades multimodales de texto; es un modelo exclusivamente de audio.

## Casos de uso
- Investigación académica en reconocimiento de hablante: usar el checkpoint como referencia reproducible en tablas de ablación de arquitecturas ECAPA-TDNN y funciones de pérdida, gracias a su configuración documentada (semilla, presupuesto de pasos, huella de pérdida en paso 0).
- Prototipado de verificación biométrica en CPU: el modelo se ejecuta en estaciones sin GPU y permite validar pipelines completos de extracción de embeddings y scoring coseno antes de migrar a modelos entrenados con mayor diversidad de hablantes.
- Sistemas de control de acceso de baja exigencia: para aplicaciones internas o demos donde el margen de error tolerado es amplio, el modelo puede comparar la voz del usuario contra una plantilla precalculada con su embedding de 128 dimensiones.
- Indexado y clustering de grabaciones de reuniones: generar embeddings por segmento de voz y agruparlos para separar hablantes en grabaciones cortas de LibriSpeech o audio limpio en inglés.
- Validación de librerías y compatibilidad: servir como caso de prueba para el ecosistema `flaxspeaker` (frontend de audio, carga de safetensors y msgpack, scoring GE2E) y para la integración con frameworks JAX.
- Benchmark de inferioridad controlada: al haber sido entrenado sobre 232 hablantes, permite establecer la cota inferior de rendimiento frente a los seis checkpoints completos de la colección principal de FlaxSpeaker y medir la ganancia por diversidad de datos.
- Análisis de sensibilidad a recortes: el soporte de recortes variables de 90 a 180 frames permite medir cómo afecta la duración del audio a la EER en un entorno controlado.

## Benchmarks y rendimiento
El autor publica resultados de EER en dominio (LibriSpeech) a lo largo del entrenamiento:

| Metrica | Paso 400 | Paso 2000 | Paso 2400 (final) |
|---|---|---|---|
| EER 1-utt | 17,57% | 11,37% | 11,63% |
| EER 3-utt | 14,40% | 7,00% | 6,60% |
| EER pooled universal 1-utt | No disponible | No disponible | 20,55% |
| EER pooled universal 3-utt | No disponible | No disponible | 16,13% |

Referencias externas citadas por el autor para orientación (no medidas con este modelo): sistemas ECAPA-TDNN entrenados sobre VoxCeleb2-dev alcanzan aproximadamente 0,9% EER en VoxCeleb1-O (Desplanques et al., 2020), y sistemas por debajo de un millón de parámetros aproximadamente 2% (Wang et al., EfficientTDNN, 2022). La desviación estándar entre semillas 0-2 para EER pooled 1-utt es de 0,08-0,41% absoluto, y el intervalo de confianza bootstrap al 95% con 8.000 ensayos tiene una semianchura de aproximadamente 0,8%.

## Requisitos de hardware
- VRAM: el modelo tiene 626.722 parámetros de inferencia; los pesos en safetensors ocupan el orden de unos pocos MB (tamaño del repo 0,0 GB), por lo que cabe holgadamente en memoria en CPU y en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; cualquier RTX 4090, A100 o H100 puede alojarlo sin limitaciones, pero el checkpoint fue entrenado en CPU.
- Cabe en GPU consumer: sí, en todas las disponibles, e incluso en CPU.
- Opciones de despliegue: JAX/Flax mediante la librería `flaxspeaker`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de generación de texto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Objetivo de entrenamiento | Datos de entrenamiento | EER reportada | Licencia |
|---|---|---|---|---|---|---|
| `ls_ecapa_tdnn_tiny_ge2e` | ECAPA-TDNN tiny + ASP | 626.722 (inferencia) | GE2E softmax | LibriSpeech (232 hablantes, 5.788 enunciados) | 11,63% (1-utt) / 6,60% (3-utt) en dominio | Apache 2.0 |
| ECAPA-TDNN de Desplanques et al. (2020) | ECAPA-TDNN | No disponible en la información | No disponible | VoxCeleb2-dev | ~0,9% en VoxCeleb1-O | No disponible |
| EfficientTDNN de Wang et al. (2022) | TDNN eficiente | < 1 millón | No disponible | No disponible | ~2% | No disponible |
| Modelos de la colección principal FlaxSpeaker (6 checkpoints completos) | ECAPA-TDNN y similares | No disponible | GE2E y otros | Mayor diversidad de usuarios | No disponible | Apache 2.0 (según la colección) |

La comparativa debe interpretarse con cautela: las cifras de VoxCeleb1-O no son directamente comparables con las EER en dominio de LibriSpeech, que es un conjunto más reducido y limpio.

## Limitaciones y advertencias
- Checkpoint de ablación: diseñado para tablas controladas, no para producción. El propio autor recomienda los seis checkpoints completos de la colección principal para uso real.
- Diversidad de hablantes limitada: solo 232 hablantes en entrenamiento (frente a 5.994 hablantes y ~1,1M enunciados en VoxCeleb2-dev), lo que acota la calidad absoluta de los embeddings.
- Idioma: entrenamiento solo sobre LibriSpeech, que es inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Sesgos: no se documentan análisis de sesgo por acento, género o edad; debe asumirse el sesgo del corpus de entrenamiento.
- Riesgo de falsos positivos en verificación: la EER de 11,63% (1-utt) es alta para aplicaciones biométricas; requiere evaluar en el dominio de destino antes de cualquier despliegue.
- Sin cuantizaciones publicadas: no se ofrecen variantes GGUF, ONNX u otras; el despliegue fuera de JAX/Flax puede requerir conversión manual.
- No es un producto oficial de Google, aunque reimplementa artículos publicados por investigadores de Google; el aviso de la model card lo indica explícitamente.
- Frontend no estándar: `flaxspeaker.AudioFrontend` no es un `AutoFeatureExtractor` de Hugging Face, por lo que los pipelines automáticos del Hub no funcionan sin código específico.
- Validación acotada al dominio: los resultados pooled universales empeoran notablemente (20,55% 1-utt), lo que indica una generalización limitada a hablantes fuera del conjunto de entrenamiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/wq2012/ls_ecapa_tdnn_tiny_ge2e
- Colección FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Colección principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E (arXiv:1710.10467): https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors (arXiv:2104.01989): https://arxiv.org/abs/2104.01989
- Paper ATP (arXiv:2202.12163): https://arxiv.org/abs/2202.12163
- Paper PFAS (arXiv:2203.05642): https://arxiv.org/abs/2203.05642
