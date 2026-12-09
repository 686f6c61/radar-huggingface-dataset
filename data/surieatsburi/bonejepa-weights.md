# surieatsburi/BoneJEPA-weights

## Resumen

BoneJEPA es un prototipo de investigación auto-supervisado orientado a la localización zero-shot de anomalías en radiografías óseas. Lo desarrolla el usuario surieatsburi y se publica bajo el identificador `surieatsburi/BoneJEPA-weights`. El modelo se entrena exclusivamente con 2.710 radiografías sanas, sin ejemplos patológicos ni etiquetas, y aprende un mapa de varianza de lo "normal" que luego se contrasta con la imagen de entrada para detectar desviaciones. Según la model card, alcanza un AUROC de píxel de 0,905 en el conjunto FracAtlas en evaluación zero-shot.

El interés técnico reside en dos componentes: un escáner de sorpresa que genera mapas de calor calibrados de sorpresa latente, y un modelo de mundo de sacadas ("virtual eye") que simula un ojo foveado que da miradas borrosas de 112 px y localiza regiones sospechosas en 6-8 saltos foveales. Todo el entrenamiento se realizó en una única GPU RTX 3050 de 4 GB, lo que lo convierte en un ejemplo de pipeline auto-supervisado de bajo coste.

El repositorio pesa 0,1 GB y la model card no documenta arquitectura exacta, número de parámetros, licencia ni idiomas. Es un prototipo de investigación explícitamente no apto para uso médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (JEPA auto-supervisado, detalles no documentados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 0,1 GB, formato no especificado) |

## Arquitectura y entrenamiento

La model card describe un enfoque de self-supervised learning del tipo JEPA (Joint Embedding Predictive Architecture) aplicado a radiografías óseas. El modelo se entrena solo con 2.710 radiografías sanas, sin supervisión de patologías, y aprende la distribución de la variación "normal" del hueso. A partir de esa distribución se calcula un mapa de sorpresa latente calibrado que señala regiones que se desvían de lo esperado. No se documentan el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de ajuste fino supervisado.

El segundo componente es un modelo de mundo de sacadas ("saccade world model") que emula un ojo foveado: recibe una mirada borrosa de 112 px y planifica 6-8 saltos foveales para localizar regiones sospechosas. El entrenamiento completo se ejecutó en una RTX 3050 de 4 GB, lo que sugiere un diseño deliberadamente ligero. No se detallan innovaciones como atención lineal, decodificación especulativa ni mecanismos de RLHF/DPO, que no aplican a este tipo de modelo.

## Capacidades

- Localización zero-shot de anomalías en radiografías óseas mediante mapas de sorpresa latente.
- Generación de mapas de calor de varianza "sana" aprendida para inspección visual.
- Simulación de búsqueda visual foveada con saltos sacádicos (6-8 pasos) sobre imágenes de baja resolución (112 px).
- Evaluación de calibración de sorpresa (AUROC de píxel reportado de 0,905 en FracAtlas).
- Inferencia en hardware de consumo (GPU de 4 GB).
- No se documenta soporte de tool calling, agentes, texto, audio ni capacidades multilingües.

## Casos de uso

- Investigación en detección de anomalías médicas: servir como línea base auto-supervisada para experimentos de localización zero-shot en radiografías, comparando mapas de sorpresa con anotaciones de fractura.
- Prototipado de sistemas de triaje visual: usar el escáner de sorpresa para resaltar regiones candidatas en un visor de radiografías y priorizar la revisión humana.
- Estudio de mecanismos de atención foveada: emplear el simulador de sacadas para investigar cómo un modelo de mundo visual dirige la búsqueda en imágenes médicas de baja resolución.
- Docencia y divulgación: demostrar un pipeline JEPA completo entrenado en una GPU de 4 GB, útil para cursos de aprendizaje auto-supervisado.
- Benchmarking de calibración: evaluar la calidad de mapas de calor de sorpresa frente a métodos supervisados en conjuntos como FracAtlas.
- Desarrollo de demos interactivas: la Space de Gradio permite probar el escáner y el simulador sin infraestructura propia.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| FracAtlas (zero-shot) | AUROC de píxel | 0,905 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Entrenamiento realizado en una RTX 3050 de 4 GB según la model card.
- VRAM estimada para inferencia: no disponible con precisión; el tamaño del repo (0,1 GB) sugiere que cabe holgadamente en GPUs de consumo de 4-8 GB.
- GPU recomendadas: RTX 3050 o superior para reproducir el entorno original; cualquier GPU con al menos 4 GB de VRAM debería bastar.
- Cabe en GPU de consumo: sí, según el autor.
- Opciones de despliegue: la Space usa Gradio 6.33.0 con `app.py`; ejecución local con `python app.py` en `http://localhost:7860`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de localización zero-shot de anomalías en radiografías ni datos suficientes para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Prototipo de investigación: la model card indica explícitamente "Research prototype only. Not for medical use."
- Entrenado solo con radiografías sanas; el rendimiento en poblaciones o equipos de rayos X distintos no está validado.
- Dataset de entrenamiento pequeño (2.710 imágenes), lo que limita la generalización.
- No se documentan sesgos demográficos, de sexo, edad ni de tipo de hueso.
- Riesgo de falsos positivos y negativos en el mapa de sorpresa; no hay validación clínica.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Idiomas y formatos de pesos no documentados; la integración en pipelines de producción requeriría inspección del repositorio.
- El simulador de sacadas trabaja con miradas de 112 px, lo que limita la resolución efectiva de la búsqueda.

## Enlaces

- Hugging Face: https://huggingface.co/surieatsburi/BoneJEPA-weights
- Space (Gradio): no disponible como URL directa en la información proporcionada
- Paper, blog o repositorio adicional: no disponible
