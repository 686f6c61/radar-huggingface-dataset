# Scicom-intl/SOTA-MOS

## Resumen

SOTA-MOS es un modelo de evaluación automática de calidad de voz (MOS, *mean opinion score*) desarrollado por Scicom-intl, diseñado para predecir la puntuación subjetiva (escala 1–5) que darían oyentes humanos a muestras de audio sintético. Su particularidad es que opera sobre un escenario de test de escucha con tasas de muestreo mixtas (16, 24 y 48 kHz), un caso que los evaluadores MOS convencionales no cubren bien. Fue construido para la pista 3 del AudioMOS Challenge 2025.

El modelo es un ensemble de backbones congelados con cabeceras de regresión por *fold* (3 modelos × 5 folds), distribuido en formato ONNX y PyTorch. El repositorio ocupa 5,2 GB, lo que sugiere backbones de tamaño medio-alto. No es un modelo generativo ni un LLM: es un predictor de calidad, por lo que no tiene contexto textual, capacidades multilingües ni tool calling.

Su relevancia radica en que supera a todos los sistemas de la pista 3 del reto, incluido el ganador HighRateMOS, en 7 de las 8 métricas oficiales, y además ofrece un servidor FastAPI con *batching* dinámico que lo hace desplegable en producción con latencias de decenas de milisegundos por clip.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ensemble de backbones congelados (3 modelos × 5 folds) con cabeceras de regresión MOS; no disponible el detalle exacto del backbone |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de audio, puntúa el clip completo) |
| Tipos de cuantización | fp32 (PyTorch y ONNX), int8 (ONNX) |
| Idiomas soportados | no disponible (evaluación de calidad de voz, independiente del idioma en principio) |
| Licencia | MIT |
| Formato de pesos | PyTorch (model/system.json) y ONNX (model/onnx/) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del backbone. Lo que sí se documenta es la estructura de ensemble: 3 modelos con 5 folds cada uno, con un backbone congelado que se ejecuta una vez y alimenta las 5 cabeceras de fold. La selección de miembros se hizo mediante *greedy forward selection* sobre predicciones *out-of-fold* del conjunto de desarrollo, con una regla fijada antes de evaluar en el conjunto de test, y el test se puntuó una única vez. Las etiquetas de evaluación nunca se usaron para construir ni seleccionar el modelo.

El modelo puntúa el clip completo (no recortes de 3 segundos como faster-UTMOSv2) y normaliza cualquier tasa de muestreo de entrada a la más cercana de 16, 24 o 48 kHz. Los datos de entrenamiento, número de tokens o composición del dataset no están disponibles en la información proporcionada.

## Capacidades

- Predicción de MOS (1–5) sobre voz sintética en un test de escucha con tasas de muestreo mixtas.
- Puntuación del clip completo, preservando el orden relativo de las 20 condiciones de evaluación a través de las distintas tasas de muestreo.
- Distingue correctamente el efecto de la tasa de muestreo: asigna puntuaciones más bajas a 16 kHz que a 24 o 48 kHz para el mismo sistema, como hicieron los oyentes.
- Inferencia en CPU sin PyTorch mediante ONNX (solo requiere `onnxruntime`, `numpy` y `soundfile`).
- Cuantización int8 en ONNX con pérdida mínima (MAE 1,5e-02 frente a fp32).
- Servidor FastAPI con *batching* dinámico, compatible como *drop-in replacement* del servidor de faster-UTMOSv2 (mismas rutas, mismo campo `file`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un regresor de calidad de audio.

## Casos de uso

- Evaluación de pipelines TTS en producción: puntuar automáticamente cada muestra generada por un sistema de síntesis de voz y detectar regresiones de calidad antes de desplegar un cambio, usando el servidor FastAPI con *batching*.
- Control de calidad en datasets de voz sintética: filtrar clips con MOS bajo antes de usarlos para entrenar otros modelos, aprovechando que puntúa el clip completo y no recortes.
- Comparación de sistemas de vocoder o codec: el modelo distingue el efecto de la tasa de muestreo y de la codificación (por ejemplo, una copia WORLD-vocoded a 48 kHz obtiene 2,34 frente a 3,82 del original), lo que permite comparar variantes de codificación.
- Monitorización en tiempo real de servicios de voz: con un *throughput* de hasta 63 req/s y RTF de 238× a concurrencia 64, puede integrarse en un servicio de telemetría que puntúe llamadas o respuestas generadas.
- Investigación en evaluación de calidad de voz: servir como referencia o *baseline* en experimentos de MOS automático, dado que supera a faster-UTMOSv2 y a HighRateMOS en la mayoría de métricas.
- Despliegue en entornos sin GPU: la variante ONNX int8 corre en CPU con 8 hilos a 557 ms por clip (RTF 6,5×), adecuada para lotes offline o servidores sin acelerador.
- Validación de contenido generado por modelos de audio: detectar artefactos o degradaciones en audio sintético antes de publicarlo.

## Benchmarks y rendimiento

Evaluación sobre 400 clips y 20 condiciones (pista 3 del AudioMOS Challenge 2025):

| Sistema | utt MSE | utt LCC | utt SRCC | utt KTAU | sys MSE | sys LCC | sys SRCC | sys KTAU |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| SOTA-MOS | 0,208 | 0,888 | 0,803 | 0,623 | 0,101 | 0,989 | 0,968 | 0,884 |
| SOTA-MOS, solo etiquetas de train | 0,252 | 0,846 | 0,718 | 0,534 | 0,114 | 0,970 | 0,910 | 0,779 |
| HighRateMOS (ganador, paper) | 0,303 | 0,847 | 0,742 | 0,556 | 0,116 | 0,982 | 0,955 | 0,842 |
| HighRateMOS, replicación (3 semillas) | 0,264 | 0,838 | 0,686 | 0,492 | 0,130 | 0,960 | 0,959 | 0,842 |
| faster-UTMOSv2, off the shelf | 0,328 | 0,785 | 0,753 | 0,576 | 0,153 | 0,952 | 0,893 | 0,758 |
| Mejor sistema publicado de la pista 3, por métrica | 0,238 | 0,847 | 0,742 | 0,589 | 0,056 | 0,982 | 0,955 | 0,842 |

Rendimiento en CPU (400 clips de evaluación, batch 1, 8 hilos):

| Configuración | MAE vs PyTorch | Diferencia máx. | Pearson r | p50 por clip | RTF |
|---|---:|---:|---:|---:|---:|
| PyTorch fp32 | – | – | – | 715 ms | 4,7× |
| ONNX fp32 | 5,9e-06 | 9,0e-06 | 1,00000 | 850 ms | 4,3× |
| ONNX int8 | 1,5e-02 | 4,9e-02 | 0,99989 | 557 ms | 6,5× |

Rendimiento del servidor en GPU (400 clips, 1.506 s de audio):

| Concurrencia | SOTA-MOS req/s | RTF | p50 | p95 |
|---:|---:|---:|---:|---:|
| 1 | 9,7 | 37× | 101 ms | 126 ms |
| 4 | 30,1 | 113× | 128 ms | 155 ms |
| 8 | 38,9 | 147× | 205 ms | 299 ms |
| 16 | 44,9 | 169× | 339 ms | 469 ms |
| 32 | 54,1 | 204× | 596 ms | 657 ms |
| 64 | 63,3 | 238× | 866 ms | 1.663 ms |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio pesa 5,2 GB, por lo que el ensemble completo en fp32 requiere del orden de esa cifra de memoria, aunque el backbone congelado se ejecuta una sola vez.
- GPU recomendadas: no se especifican modelos concretos; los datos de servidor se obtuvieron en una sola GPU sin identificar el modelo.
- Cabe en GPU de consumo: probablemente sí para la variante ONNX int8, aunque no se confirma; la variante CPU no requiere GPU.
- Opciones de despliegue: PyTorch (script `sotamos.predict`), ONNX Runtime (CPU, fp32 o int8), servidor FastAPI con *batching* dinámico (`serving/run_serve.sh`, variables `SYSTEM`, `MAX_BATCH`, `PP_WORKERS`).
- Latencia: 715 ms por clip en CPU con PyTorch fp32; 557 ms con ONNX int8; 101 ms p50 en GPU a concurrencia 1.
- *Throughput*: hasta 63,3 req/s en GPU a concurrencia 64; 6,5× de RTF en CPU con int8.

## Comparativa con modelos similares

| Modelo | utt MSE | utt SRCC | sys LCC | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| SOTA-MOS | 0,208 | 0,803 | 0,989 | MIT | Hugging Face + GitHub |
| HighRateMOS (ganador pista 3) | 0,303 | 0,742 | 0,982 | no disponible | paper del reto |
| faster-UTMOSv2 | 0,328 | 0,753 | 0,952 | no disponible | off the shelf |

SOTA-MOS mejora a ambos en MSE de utt y en correlaciones de sistema, y ofrece además cuantización ONNX int8 y un servidor compatible con el de faster-UTMOSv2. La comparación de licencias de los competidores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un regresor de calidad, no un modelo generativo: no produce texto, código ni razonamiento.
- Entrenado y evaluado en el contexto del AudioMOS Challenge 2025 (pista 3); su generalización a otros dominios, idiomas o tipos de degradación no está documentada.
- Solo puntúa de forma nativa a 16, 24 y 48 kHz; otras tasas se remuestrean a la más cercana, lo que puede introducir desviaciones en casos límite.
- El rendimiento en int8 presenta una diferencia máxima de 0,049 MOS frente a fp32, aceptable para la mayoría de usos pero no despreciable en umbrales estrictos.
- No hay información publicada sobre sesgos demográficos, de género o de acento en las puntuaciones.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí de sobreconfianza: el modelo puede puntuar con alta correlación agregada y fallar en clips atípicos.
- La licencia MIT permite uso comercial, pero conviene verificar las licencias de los backbones subyacentes, no detalladas.
- El repositorio tiene 0 descargas y 0 *likes* en el momento de la consulta, lo que indica poca validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Scicom-intl/SOTA-MOS
- Repositorio de código, entrenamiento y experimentos: https://github.com/Scicom-AI-Enterprise-Organization/SOTA-MOS
- Servidor de referencia faster-UTMOSv2: https://github.com/Scicom-AI-Enterprise-Organization/faster-UTMOSv2/tree/main/serving
- AudioMOS Challenge 2025: https://sites.google.com/view/voicemos-challenge/past-challenges/audiomos-challenge-2025
- Paper referenciado (arXiv:2506.21951): https://arxiv.org/abs/2506.21951
- Paper referenciado (arXiv:2509.01336): https://arxiv.org/abs/2509.01336
- Paper referenciado (arXiv:2409.09305): https://arxiv.org/abs/2409.09305
