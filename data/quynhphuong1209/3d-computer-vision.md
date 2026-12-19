# quynhphuong1209/3D-Computer-Vision

## Resumen

`quynhphuong1209/3D-Computer-Vision` es un adaptador de clasificación de movimiento construido sobre MotionBERT-Lite, un transformer DSTformer preentrenado para estimación de pose humana en 3D. El repositorio no contiene un modelo de lenguaje ni un modelo generativo: afina la última capa del backbone DSTformer y añade una cabeza de tres clases que lee una ventana de 16 poses 2D consecutivas de una misma persona y devuelve la etiqueta `FAIL`, `NEAR` o `PASS` para toda la ventana. El dominio de aplicación declarado es la rehabilitación de hombro (ejercicios de péndulo de Codman y de palo/polea).

El interés técnico del adaptador reside en que reutiliza una representación interna entrenada para reconstruir geometría corporal en 3D, en lugar de operar solo sobre coordenadas 2D de keypoints. El autor documenta además que el beneficio del preentrenamiento no queda firmemente establecido con estos datos: una representación congelada con cabeza logística obtuvo 69,4 de balanced accuracy frente a 61,4 del adaptador afinado, y una red inicializada aleatoriamente de la misma arquitectura alcanzó 63,6 en el ejercicio de palo/polea.

El repositorio es muy pequeño (0,0 GB, 0 descargas, 0 likes en el momento de la consulta) y solo almacena las capas afinadas y la cabeza (3.302.917 parámetros en `adapter.safetensors`). El checkpoint preentrenado de MotionBERT no se incluye y debe descargarse aparte; el cargador verifica el SHA-256 de ambos ficheros antes de combinarlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DSTformer (MotionBERT-Lite), transformer para pose 3D; última capa afinada más cabeza de clasificación de 3 clases |
| Parametros totales | 3.302.917 parámetros en el adaptador (`adapter.safetensors`); el backbone preentrenado no se incluye |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada fija de 16 poses 2D consecutivas de una persona, 33 keypoints MediaPipe por pose) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en` en la model card); la tarea es de visión, no de texto |
| Licencia | Apache-2.0 (el backbone upstream MotionBERT también es Apache-2.0; la model card incluye la etiqueta `research-only`) |
| Formato de pesos | `adapter.safetensors` (safetensors, PyTorch); backbone en `MB_lite.bin` descargado aparte |

## Arquitectura y entrenamiento

El backbone es MotionBERT-Lite, un DSTformer (Dual-Stream Spatio-Temporal Transformer) preentrenado para estimación de pose 3D (Zhu et al., ICCV 2023). El adaptador congela el backbone y afina únicamente su última capa, a la que añade una cabeza de clasificación de tres clases (`FAIL`, `NEAR`, `PASS`). La entrada es una secuencia de 16 poses 2D de una misma persona, con 33 landmarks de MediaPipe normalizados a la imagen: `x*2-1`, `(y*2-1)*height/width`, confianza como tercer canal, y articulaciones con confianza inferior a 0,5 puestas a cero. Las poses deben tomarse con seis frames de vídeo de separación, sin huecos, cambios de persona ni frames rechazados.

El entrenamiento usó AdamW, entropía cruzada ponderada por clase, 8 épocas, semilla 0, dropout 0,5 y learning rate de 0,001 para la cabeza y 0,0001 para el backbone; la configuración completa está en `config.json`. El modelo no produce coordenadas 3D ni mide ángulos articulares: emplea la representación 3D-aware del backbone para clasificar la calidad del movimiento. El cargador comprueba el SHA-256 del checkpoint preentrenado (`6a6ad0055c7ad50da083af0549a24c52ec1c21f89e440912645054d74be0a461`) y del adaptador antes de combinarlos.

## Capacidades

- Clasificación de calidad de movimiento en ventanas de 16 poses 2D consecutivas, con salida de tres clases (`FAIL`, `NEAR`, `PASS`) y probabilidades vía softmax.
- Extracción de características de pose 2D a partir de landmarks de MediaPipe, con normalización de aspecto y filtrado por confianza.
- Representación interna con conciencia geométrica 3D heredada de MotionBERT, pese a no emitir coordenadas 3D.
- Evaluación específica de ejercicios de rehabilitación de hombro (péndulo de Codman y palo/polea).
- Inferencia en CPU con `numpy`, `torch` y `safetensors`; incluye una función `smoke_test` de comprobación numérica sobre entrada sintética.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto.

## Casos de uso

- Investigación en reconocimiento de acciones basado en esqueleto: el adaptador sirve como punto de partida reproducible para clasificar secuencias de poses 2D con un backbone preentrenado en 3D, y el repositorio documenta tanto la línea base 2D como la comparación con representaciones congeladas.
- Prototipado de evaluación de ejercicios de rehabilitación de hombro en entorno de laboratorio: con 16 poses muestreadas cada 6 frames (unos 3 segundos de ventana), el modelo asigna una etiqueta de calidad por ventana, útil para estudios exploratorios con datos anonimizados.
- Comparación de estrategias de transferencia: el adaptador permite medir el efecto de afinar solo la última capa frente a una cabeza logística sobre representación congelada o una red inicializada aleatoriamente, un experimento relevante para decidir cómo reutilizar backbones de pose.
- Integración en pipelines de análisis de vídeo offline: el código de carga (`load_adapter`, `from_mediapipe`) procesa landmarks ya extraídos con MediaPipe, por lo que encaja en un flujo por lotes que separa la extracción de keypoints de la clasificación.
- Validación metodológica de etiquetas proxy: el repositorio documenta métricas de balanced accuracy y macro-F1 frente a líneas base de ángulos articulares y clase mayoritaria, útil como referencia para diseñar evaluaciones con etiquetas no clínicas.
- Docencia y reproducción de experimentos: al ser un adaptador de 3,3 M de parámetros con configuración fijada y comprobación de SHA-256, resulta adecuado para prácticas sobre transferencia de aprendizaje en visión por computador.

## Benchmarks y rendimiento

Evaluación leave-one-patient-out sobre 1028 ventanas de 4 pacientes anonimizados, con hiperparámetros fijados de antemano y etiquetas proxy:

| Método | Accuracy % | Balanced accuracy % | Macro-F1 |
|---|---:|---:|---:|
| MotionBERT-Lite, última capa afinada (este adaptador) | 80,5 | 61,4 ± 0,1 | 0,619 |
| Línea base: estadísticas de ángulos de hombro/codo | 70,7 | 49,0 | 0,497 |
| Línea base: clase mayoritaria constante | 65,2 | 33,3 | 0,263 |
| MotionBERT congelado + cabeza logística | No disponible (accuracy) | 69,4 | No disponible |
| Red inicializada aleatoriamente, misma arquitectura, cabeza congelada | No disponible (accuracy) | 63,6 | No disponible |

Nota del autor: los pesos publicados están ajustados sobre los 4 pacientes (863 ventanas tras eliminar 2 grabaciones duplicadas: 217 `FAIL`, 79 `NEAR`, 567 `PASS`), por lo que no existe una puntuación en conjunto reservado para estos pesos exactos. En el ejercicio de palo/polea aislado, la red aleatoria igualó o superó a la preentrenada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el adaptador ocupa 3,3 M de parámetros y la model card indica uso en CPU.
- GPU recomendadas: no disponible; no se especifican requisitos de GPU.
- Cabe en GPU de consumo: previsiblemente sí por el tamaño del adaptador, aunque no se documenta ninguna medición.
- Opciones de despliegue: inferencia directa en PyTorch con `numpy`, `torch` y `safetensors` mediante `load_adapter`, `smoke_test` y `from_mediapipe`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `quynhphuong1209/3D-Computer-Vision` (este adaptador) | Adaptador de clasificación sobre DSTformer | 3,3 M (adaptador) | 16 poses 2D, 33 keypoints | Balanced accuracy 61,4 % (LOPO, etiquetas proxy) | Apache-2.0 (etiqueta `research-only`) | Hugging Face, requiere `MB_lite.bin` aparte |
| MotionBERT / MotionBERT-Lite (`walterzhu/MotionBERT`) | Backbone de estimación de pose 3D | No disponible | Secuencias de poses 2D | No disponible en la información proporcionada | Apache-2.0 | Hugging Face y GitHub |
| Línea base 2D de machine learning (`2D-Machine-Learning-Computer-Vision`, repo hermano) | Clasificador 2D | No disponible | Poses 2D | No disponible en la información proporcionada | No disponible | Repositorio hermano del autor |
| Línea base de estadísticas de ángulos de hombro/codo | Reglas sobre ángulos | No aplica | Ventana de poses | Balanced accuracy 49,0 %, macro-F1 0,497 | No aplica | Implementación del estudio |

## Limitaciones y advertencias

- Uso exclusivamente de investigación. No es un dispositivo médico; no debe emplearse para diagnóstico, retroalimentación al paciente ni decisiones de tratamiento.
- Datos muy limitados: 4 pacientes, 2 ejercicios, una única configuración de cámara y etiquetas proxy en lugar de valoraciones clínicas.
- Desbalance de clases: `PASS` domina (567 de 863 ventanas) y `NEAR` es raro (79), lo que explica el macro-F1 moderado (0,619) pese al 80,5 % de accuracy.
- Una etiqueta por ventana de 16 poses (unos 3 segundos con muestreo cada 6 frames), no por frame; no hay resolución temporal fina.
- El beneficio del preentrenamiento no está firmemente establecido: la representación congelada con cabeza logística obtuvo mejor balanced accuracy (69,4 frente a 61,4) y la red aleatoria igualó o superó a la preentrenada en palo/polea.
- Los pesos liberados están ajustados sobre los 4 pacientes, por lo que no hay métrica en conjunto reservado para ellos.
- La calidad de entrada depende de MediaPipe: desenfoque y oclusión degradan las poses; se requieren 16 poses válidas sin huecos, cambios de persona ni frames rechazados.
- El backbone preentrenado no se distribuye en este repositorio y debe descargarse por separado; el cargador valida hashes SHA-256.
- La model card incluye simultáneamente la licencia Apache-2.0 y la etiqueta `research-only`, lo que introduce ambigüedad sobre el uso comercial.
- No se documentan sesgos demográficos ni evaluación con poblaciones distintas de los 4 pacientes del estudio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/quynhphuong1209/3D-Computer-Vision
- Checkpoint base MotionBERT-Lite (`MB_lite.bin`): https://huggingface.co/walterzhu/MotionBERT/resolve/main/checkpoint/pretrain/MB_lite/latest_epoch.bin
- Repositorio MotionBERT en GitHub: https://github.com/Walter0807/MotionBERT
- Repositorio base en Hugging Face: https://huggingface.co/walterzhu/MotionBERT
- Repositorio hermano de línea base 2D: `2D-Machine-Learning-Computer-Vision` (referenciado en la model card; URL no disponible)
