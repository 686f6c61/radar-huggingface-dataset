# santiagortegasegura/emogol-2b

## Resumen

EmoGol-2B es un modelo de clasificación de emociones en comentarios de fútbol en español, desarrollado por el usuario santiagortegasegura. Se trata de un ajuste QLoRA del modelo base google/gemma-2-2b-it, entrenado sobre 100.000 comentarios de YouTube, y clasifica el texto en siete emociones: alegría, tristeza, enojo, miedo, sorpresa, desprecio (etiquetado como `burla` en los datos y el prompt) y neutral.

El repositorio no contiene pesos completos, sino un archivo `emogol.joblib` de 112 MiB (huella `901218559d5ff61d`) que empaqueta la configuración, las reglas y el adaptador LoRA. El modelo base se descarga de forma separada desde `google/gemma-2-2b-it` al cargarlo, por lo que es necesario aceptar la licencia de Gemma y disponer de un token de Hugging Face. El repositorio ocupa 0,1 GB y no registra descargas ni likes en el momento de la consulta.

Es relevante ahora porque demuestra un patrón de despliegue compacto para tareas de clasificación de emociones en un dominio vertical (fútbol, español, texto informal de redes sociales), con un adaptador pequeño sobre un modelo base de 2B parámetros y métricas publicadas sobre una prueba de 10.000 comentarios: accuracy 0,825 y F1 macro 0,776.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base transformer (google/gemma-2-2b-it) con adaptador LoRA ajustado mediante QLoRA; el repositorio entrega un artefacto `emogol.joblib` con configuración, reglas y adaptador |
| Parametros totales | No disponible (modelo base Gemma-2 2B; el adaptador LoRA empaquetado ocupa 112,0 MiB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el entrenamiento usa QLoRA; no se detallan cuantizaciones soportadas para inferencia) |
| Idiomas soportados | Español (`es`) |
| Licencia | Gemma (licencia del modelo base google/gemma-2-2b-it) |
| Formato de pesos | `emogol.joblib` (joblib) con adaptador LoRA; el modelo base se descarga de Hugging Face en formato safetensors |

## Arquitectura y entrenamiento

EmoGol-2B parte de google/gemma-2-2b-it, un transformer de 2B parámetros, y le aplica un ajuste QLoRA supervisado sobre 100.000 comentarios de YouTube en español. El resultado es un adaptador LoRA que se distribuye dentro de un archivo `emogol.joblib` junto con la configuración y las reglas de inferencia. La tarea es de clasificación en siete clases: alegría, tristeza, enojo, miedo, sorpresa, desprecio (etiqueta `burla`) y neutral.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset más allá de los 100.000 comentarios de YouTube, ni sobre el uso de RLHF o DPO. El entrenamiento se realizó con QLoRA y se probó en una GPU NVIDIA Tesla T4. La evaluación reportada se hizo sobre una prueba de 10.000 comentarios frente a etiquetas de referencia, con accuracy 0,825 y F1 macro 0,776.

## Capacidades

- Clasificación de emociones en comentarios de fútbol en español en siete clases (alegría, tristeza, enojo, miedo, sorpresa, desprecio/`burla` y neutral).
- Procesamiento de texto informal de redes sociales (comentarios de YouTube), incluyendo mayúsculas, jerga y expresiones coloquiales.
- Interfaz de inferencia mediante `emogol.predecir_nombres([...])` que devuelve nombres de emoción para una lista de textos.
- No se documentan capacidades de generación de texto libre, tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe: solo español (`es`).
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Moderación y análisis de sentimiento en comunidades de fútbol: el modelo clasifica comentarios de YouTube en siete emociones, lo que permite detectar enojo o desprecio (`burla`) en hilos masivos y priorizar revisiones humanas.
- Monitorización de reacciones en directo durante partidos: integrado en un pipeline que consume comentarios en tiempo real, el clasificador etiqueta la emoción dominante por minuto para alimentar paneles de audiencia.
- Investigación en ciencias sociales y deportivas: el modelo sirve para etiquetar corpus de comentarios de fútbol en español con siete categorías emocionales y estudiar polarización o rivalidad entre aficiones.
- Análisis de reputación de clubes y jugadores: se aplica sobre menciones públicas en redes para cuantificar la proporción de emociones negativas (enojo, desprecio) frente a positivas (alegría, sorpresa) tras un partido o un fichaje.
- Etiquetado asistido para construcción de datasets: el modelo puede preetiquetar grandes volúmenes de comentarios que después se revisan manualmente, reduciendo el coste de anotación en proyectos de análisis emocional.
- Detección temprana de toxicidad en foros deportivos: la clase de desprecio (`burla`) y enojo actúa como señal para activar filtros o alertas en plataformas de comentarios.
- Clasificación por lotes en entornos con GPU modesta: al ser un adaptador LoRA sobre un modelo de 2B parámetros, puede ejecutarse en GPUs de gama media como la Tesla T4 usada en las pruebas del autor.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| Accuracy | 0,825 | Prueba de 10.000 comentarios frente a etiquetas de referencia |
| F1 macro | 0,776 | Prueba de 10.000 comentarios frente a etiquetas de referencia |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el autor indica que requiere una GPU NVIDIA y que se probó en una Tesla T4 (16 GB de VRAM).
- GPU recomendadas: Tesla T4 (probada por el autor); cualquier GPU NVIDIA con VRAM suficiente para el modelo base Gemma-2 2B más el adaptador LoRA.
- Cabe en GPU de consumo: no confirmado en la información disponible; por el tamaño del modelo base (2B parámetros) es plausible en GPUs de consumo con VRAM suficiente, pero el autor no lo documenta.
- Opciones de despliegue: carga mediante `joblib` y `huggingface_hub.hf_hub_download`, con el paquete `emogol_app` instalado desde el repositorio o desde GitHub. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el modelo se apoya en google/gemma-2-2b-it (2B parámetros, licencia Gemma, multilingüe) y lo especializa mediante un adaptador LoRA de 112,0 MiB para clasificación emocional en español futbolístico. No hay datos de rendimiento de alternativas en la información disponible para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado sobre 100.000 comentarios de YouTube de fútbol en español; su rendimiento fuera de ese dominio (otros deportes, otros registros, otros idiomas) no está validado.
- Sesgos potenciales heredados del corpus de YouTube y del modelo base Gemma-2, no analizados en la documentación.
- Riesgo de alucinación y de clasificación errónea en comentarios ambiguos, irónicos o con mezcla de emociones; el F1 macro de 0,776 indica margen de error relevante en clases minoritarias.
- Solo español: no se documenta soporte para otros idiomas.
- Restricciones de licencia: hereda la licencia Gemma del modelo base, con las condiciones de uso comercial y aceptación de licencia que esta impone; es necesario aceptar la licencia y usar un token de Hugging Face para descargar el modelo base.
- Dependencia de un artefacto `joblib` ejecutable: cargar `emogol.joblib` implica ejecutar código serializado, por lo que conviene verificar la huella (`901218559d5ff61d`) y la procedencia antes de usarlo en producción.
- Requiere GPU NVIDIA; no se documenta funcionamiento en CPU.
- El repositorio no registra descargas ni likes, y no hay pipeline declarado en Hugging Face, lo que limita la validación externa del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/santiagortegasegura/emogol-2b
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Código: https://github.com/santiagortegasegura/emotion_futbol (DOI 10.5281/zenodo.24374734)
- Datos: https://huggingface.co/datasets/santiagortegasegura/emotion-futbol-data (DOI 10.57967/hf/11269)
