# ShinSeungJ/behavert

## Resumen

BehaVERT es una familia de modelos transformer preentrenados que decodifican comportamiento animal a partir de secuencias de keypoints de pose 2D. El modelo trata los keypoints como tokens y aplica atención para clasificar comportamiento a nivel de fotograma o de ventana temporal. Lo desarrolla el grupo de Seung Jae Shin (con Junesu Lee, Chang Ko y Daesoo Kim) y se publicó en el *International Journal of Computer Vision* (2026, volumen 134, artículo 303).

El repositorio `ShinSeungJ/behavert` contiene tres checkpoints especializados: `calms21-task1` (clasificación de ataque/investigación/montaje/otro en pares de ratones residente-intruso), `mabe22-strain` (predicción de cepa WT/TG en tríos de ratones) y `oft-behavior` (siete comportamientos en campo abierto con un solo ratón). Cada checkpoint ocupa unos 86M de parámetros en formato safetensors.

Su relevancia radica en que sustituye pipelines ad hoc de extracción de características por un modelo de lenguaje de movimiento entrenado con enmascaramiento de keypoints y ajuste fino supervisado, con utilidades de inferencia que generan vídeo con esqueleto, comportamientos, embeddings t-SNE y mapas de atención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sobre secuencias de keypoints (tokens) con atención y cabeceras de clasificación (token head y sequence head) |
| Parametros totales | ~86M por checkpoint |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de 128 fotogramas (calms21-task1) o 64 fotogramas (mabe22-strain, oft-behavior) a 30 fps, con solapamiento (step 64 o 32) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (entrada numérica de keypoints, no texto) |
| Licencia | MIT |
| Formato de pesos | `model.safetensors` + `config.json` por carpeta de checkpoint |

## Arquitectura y entrenamiento

BehaVERT es un transformer que recibe como entrada una secuencia de keypoints 2D por fotograma (coordenadas x, y por cada ratón y punto anatómico) y los procesa como tokens. Según el checkpoint, la salida es por fotograma (token head, que etiqueta cada frame) o por ventana (sequence head, que etiqueta cada ventana a partir de su token `[CLS]`). Las predicciones solapadas se promedian.

El preentrenamiento se realiza mediante modelado enmascarado de keypoints (masked keypoint modeling) sobre todos los keypoints de CalMS21, seguido de ajuste fino supervisado en la tarea concreta. `calms21-task1` se entrena sobre CalMS21 (Sun et al., NeurIPS 2021) y `mabe22-strain` sobre MABe22 (Sun et al., ICML 2023). `oft-behavior` se entrena con grabaciones de campo abierto de ratones individuales anotadas a nivel de fotograma en el laboratorio de los autores. No se indica en la información disponible el número de tokens de entrenamiento ni si hubo RLHF/DPO (no aplica a este dominio).

## Capacidades

- Clasificación de comportamiento a nivel de fotograma y de ventana temporal a partir de keypoints 2D.
- `calms21-task1`: ataque, investigación, montaje y "otro" en interacciones residente-intruso.
- `mabe22-strain`: predicción de cepa (WT/TG) por ventana de 64 fotogramas, agregada por vídeo.
- `oft-behavior`: siete comportamientos (supported rearing, unsupported rearing, grooming, freezing, jumping, backwards walking y otros) en campo abierto con un ratón.
- Análisis de atención y embeddings (t-SNE) mediante las utilidades `behavert attention` y `behavert embed`.
- Generación de vídeo anotado con esqueleto, comportamiento y panel sincronizado de embeddings, atención y confianza.
- No es un modelo de texto ni de visión general: no soporta tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Fenotipado conductual en neurociencia: clasificar automáticamente interacciones sociales residente-intruso con `calms21-task1` a partir de keypoints extraídos con un modelo de pose, reduciendo la anotación manual de horas de vídeo.
- Predicción de cepa en estudios genéticos: usar `mabe22-strain` para inferir WT/TG en tríos de ratones y agregar probabilidades por vídeo como cribado preliminar.
- Evaluación de pruebas de campo abierto: aplicar `oft-behavior` a grabaciones cenitales de un ratón para cuantificar rearing, grooming, freezing, jumping y locomoción inversa.
- Control de calidad de experimentos: combinar la salida por fotograma con el panel de confianza y atención para detectar segmentos mal anotados o con pose defectuosa.
- Análisis de representaciones: usar `behavert embed` para obtener embeddings de ventana y visualizar con t-SNE la estructura de comportamientos en un conjunto de grabaciones.
- Integración en pipelines de laboratorio: el comando `behavert decode --video … --model oft-behavior` encadena vídeo, pose y comportamiento en un solo paso para procesado por lotes.
- Investigación sobre atención: `behavert attention` permite estudiar qué keypoints y fotogramas influyen en cada predicción, útil para validar hipótesis conductuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con ~86M de parámetros por checkpoint, el modelo es pequeño y debería caber holgadamente en GPU de consumo, aunque no se especifica cifra.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente sí por tamaño (86M de parámetros), pero no se confirma en la información disponible.
- Opciones de despliegue: el paquete `behavert` (instalable con `pip install "behavert[pose] @ git+https://github.com/ShinSeungJ/BehaVERT"`) y la API `BehaVERT.from_pretrained(...)` con `predict_recording`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este dominio).
- Latencia y throughput: no disponible. El tamaño del repositorio es de 1.0 GB, que incluye los tres checkpoints y sus configuraciones.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. Como referencia del mismo dominio, el propio autor publica los modelos de pose asociados en `ShinSeungJ/behavert-pose`, pero no se ofrecen datos comparativos de rendimiento.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BehaVERT (`calms21-task1`, `mabe22-strain`, `oft-behavior`) | ~86M por checkpoint | Ventanas de 64 o 128 fotogramas a 30 fps | MIT | Hugging Face + GitHub |
| Alternativas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los resultados de `oft-behavior` dependen de un montaje similar al de entrenamiento (cámara cenital sobre campo abierto cuadrado, un solo ratón); el autor recomienda comprobar las predicciones en vídeos propios antes de confiar en ellas.
- El modelo consume keypoints, no píxeles: la calidad depende del modelo de pose previo y de la interpolación de fotogramas sin detección.
- Las coordenadas de entrada siguen convenciones específicas por checkpoint (coordenadas de píxel de MARS para `calms21-task1`, coordenadas MABe22 con keypoints ausentes a 0 para `mabe22-strain`, normalización [0, 1] por ancho y alto para `oft-behavior`); usar otra convención degrada la salida.
- `oft-behavior` ignora el centro torácico del modelo `oft-pose` (usa los keypoints 0, 1, 2 y 4–11).
- El modelo está entrenado para ratones en dominios concretos (interacción social, cepa, campo abierto); no se garantiza generalización a otras especies, condiciones de iluminación o configuraciones de cámara.
- Riesgo de alucinación en el sentido de clasificaciones erróneas en segmentos ambiguos o con pose ruidosa; no se reportan métricas de calibración.
- No se especifican sesgos demográficos ni de otro tipo en la información disponible.
- Licencia MIT: permite uso comercial, pero se solicita citar también los datasets CalMS21 y MABe22 al usar los modelos correspondientes.
- No se indica soporte multilingüe ni de texto; no es un modelo de propósito general.

## Enlaces

- Hugging Face: https://huggingface.co/ShinSeungJ/behavert
- Modelos de pose asociados: https://huggingface.co/ShinSeungJ/behavert-pose
- Dataset: https://huggingface.co/datasets/ShinSeungJ/behavert-data
- Código: https://github.com/ShinSeungJ/BehaVERT
- Artículo (IJCV 2026): https://doi.org/10.1007/s11263-026-02834-y
- Checkpoints: https://huggingface.co/ShinSeungJ/behavert/tree/main/calms21-task1, https://huggingface.co/ShinSeungJ/behavert/tree/main/mabe22-strain, https://huggingface.co/ShinSeungJ/behavert/tree/main/oft-behavior
