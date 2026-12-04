# truongvu2710/pix2repv2-camus-checkpoints

## Resumen

Pix2Rep-v2 — CAMUS checkpoints es una colección de pesos de PyTorch Lightning publicada por el usuario truongvu2710 en Hugging Face, orientada a la segmentación de imágenes médicas en ecocardiografía. No se trata de un modelo generativo ni de un modelo de lenguaje, sino de un conjunto de checkpoints resultantes de experimentos de aprendizaje autosupervisado denso (Barlow Twins) seguidos de distintos regímenes de ajuste fino sobre el conjunto de datos CAMUS, un corpus público de ecocardiogramas con anotaciones de las estructuras cardíacas ventrículo izquierdo (LV), miocardio (MYO) y aurícula izquierda (LA).

El repositorio documenta un experimento controlado de eficiencia de etiquetado: se entrena un backbone con preentrenamiento autosupervisado y luego se evalúa en tres configuraciones (full finetuning, linear probing y entrenamiento desde cero) con fracciones crecientes del conjunto etiquetado (1 %, 5 %, 10 %, 25 % y 100 % de los pacientes de entrenamiento), manteniendo un conjunto de test fijo de 200 imágenes en fase diástole final (ED) y sístole final (ES). El preentrenamiento se detuvo en la época 40 de 200, y la copia congelada de la época 27 (mejor pérdida de validación, 18,7) es el backbone utilizado en todas las ejecuciones posteriores.

Su relevancia es metodológica más que de producto: sirve como referencia reproducible para investigar cuánto preentrenamiento autosupervisado denso aporta en segmentación ecocardiográfica cuando hay pocas anotaciones, un escenario habitual en imagen médica. El tamaño del repositorio (195,4 GB) refleja que contiene todos los checkpoints intermedios y estados de optimizador, no un único modelo listo para inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de visión con preentrenamiento autosupervisado denso (Barlow Twins); arquitectura concreta del backbone no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen ecocardiográfica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | checkpoints de PyTorch Lightning (`.ckpt`) con estado de optimizador en los `last.ckpt` |
| Tarea | Segmentación semántica de LV, MYO y LA en ecocardiografía |
| Dataset de evaluación | CAMUS, test de 200 imágenes ED/ES |
| Tamaño del repositorio | 195,4 GB |
| Fecha de creación | 2026-11-23 |
| Última actualización | 2026-12-04 |

## Arquitectura y entrenamiento

El pipeline consta de dos fases. La primera es un preentrenamiento autosupervisado denso con el objetivo Barlow Twins, ejecutado sobre imágenes de CAMUS y pausado en la época 40 de 200 previstas. De ese run se conservan los checkpoints de las épocas 27, 31 y el último; la época 27 se seleccionó por mejor pérdida de validación (18,7) y se congeló como `backbone_ep27/best.ckpt`, que actúa como inicialización común para todas las ejecuciones de ajuste fino. La segunda fase compara tres regímenes sobre ese backbone: ajuste fino completo, linear probing con backbone congelado y entrenamiento desde cero con inicialización aleatoria, cada uno con el 1 %, 5 %, 10 %, 25 % y 100 % de los pacientes etiquetados de entrenamiento.

Cada carpeta de ejecución contiene los checkpoints originales con el formato `epoch=E-step=S.ckpt` (los dos mejores por Dice de validación), un `last.ckpt` con estado del optimizador, un `source.json` con la ruta original, el nombre local del run, el backbone utilizado, el fichero que actuó como `best.ckpt` y el Dice de test, y, cuando se evaluó, un `test_metrics.json` con la salida completa de la evaluación, incluido el Dice por imagen. La métrica reportada es el Dice global medio sobre LV, MYO y LA. No se especifican en la información disponible el número de tokens de entrenamiento (no aplica), la composición exacta del dataset más allá de CAMUS, ni si se aplicaron técnicas de aumento de datos o decodificación especulativa.

## Capacidades

- Segmentación semántica de tres estructuras cardíacas (ventrículo izquierdo, miocardio y aurícula izquierda) en imágenes de ecocardiografía 2D.
- Evaluación en dos fases del ciclo cardíaco: diástole final (ED) y sístole final (ES).
- Aprendizaje con pocas etiquetas: los checkpoints permiten reproducir curvas de rendimiento frente a fracciones de datos etiquetados (1 %, 5 %, 10 %, 25 %, 100 %).
- Comparación de regímenes de entrenamiento: ajuste fino completo, linear probing y entrenamiento desde cero.
- Extracción de representaciones densas del backbone preentrenado (época 27) reutilizable para otras tareas de imagen médica.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Reproducción de experimentos de aprendizaje autosupervisado en imagen médica: los checkpoints y los ficheros `source.json` y `test_metrics.json` permiten reconstruir exactamente las curvas de Dice frente al porcentaje de etiquetas y verificar los resultados publicados en las transparencias de CAMUS.
- Estudio de eficiencia de etiquetado: comparar full finetuning, linear probing y entrenamiento desde cero con el 1 % y el 5 % de los pacientes permite cuantificar la ganancia del preentrenamiento denso cuando el presupuesto de anotación es mínimo, un escenario habitual en hospitales.
- Inicialización de modelos de segmentación cardíaca en dominios cercanos: el backbone de la época 27 puede servir como punto de partida para ajustar sobre otros corpus de ecocardiografía con menos datos, siempre que se respete la licencia (no disponible).
- Docencia y formación en aprendizaje autosupervisado: el repositorio ofrece un caso completo y trazable de preentrenamiento con Barlow Twins, selección de checkpoint por pérdida de validación y evaluación con métrica Dice por estructura.
- Auditoría de metodología: la separación entre checkpoints de validación, `last.ckpt` con estado de optimizador y métricas por imagen facilita revisiones de reproducibilidad y análisis de varianza entre ejecuciones.
- Base para investigación en segmentación con pocas etiquetas: permite entrenar variantes (por ejemplo, destilación o ajuste con regularización) partiendo de un backbone ya preentrenado en lugar de inicializar desde cero.
- Referencia para el diseño de pipelines en PyTorch Lightning: la estructura de carpetas y metadatos sirve como plantilla para organizar experimentos con múltiples fracciones de datos y regímenes de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el Dice de test (media global sobre LV, MYO y LA) se calcula a partir del checkpoint señalado como `best_checkpoint` en `source.json` y en el manifiesto, y que dichos valores están en las transparencias de CAMUS, pero no se incluyen cifras numéricas en el texto proporcionado. Tampoco se detallan comparaciones con otros modelos de segmentación ecocardiográfica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del tamaño del backbone, que no se especifica en la información proporcionada.
- GPU recomendadas: no disponible. Al tratarse de un modelo de visión para segmentación, es probable que quepa en GPUs de consumo, pero no se puede confirmar sin conocer el número de parámetros.
- ¿Cabe en GPU de consumo? No disponible.
- Opciones de despliegue: los pesos están en formato PyTorch Lightning (`.ckpt`), por lo que el despliegue requiere cargar los checkpoints con PyTorch/Lightning y exportar el backbone a un formato de inferencia (por ejemplo, TorchScript u ONNX). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.
- Almacenamiento: el repositorio completo ocupa 195,4 GB, por lo que conviene descargar solo las carpetas necesarias mediante descarga selectiva de ficheros.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de segmentación ecocardiográfica con aprendizaje autosupervisado, ni datos de rendimiento de alternativas como nnU-Net, U-Net entrenada desde cero o variantes de SAM aplicadas a ecocardiografía, por lo que no es posible establecer una comparación rigurosa sin inventar cifras.

## Limitaciones y advertencias

- El repositorio está marcado como `private: true` en la model card, lo que puede condicionar su disponibilidad y descarga.
- La licencia no está indicada, por lo que no se puede confirmar el uso comercial; en ausencia de licencia explícita, debe asumirse que no está permitido sin autorización del autor.
- El preentrenamiento se detuvo en la época 40 de 200, de modo que el backbone no está completamente entrenado; los resultados reflejan un régimen parcial.
- El conjunto de evaluación es pequeño (200 imágenes ED/ES de CAMUS) y de un único corpus, lo que limita la generalización a otros equipos, protocolos de adquisición o poblaciones.
- No se especifican sesgos demográficos ni de adquisición; al ser un dataset clínico, pueden existir sesgos de centro, equipo y selección de pacientes.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de segmentaciones erróneas en imágenes fuera de distribución, sin que la model card documente umbrales de confianza ni calibración.
- No se documentan limitaciones idiomáticas porque no es un modelo de lenguaje.
- El tamaño del repositorio (195,4 GB) y la presencia de estados de optimizador complican el despliegue en producción; es necesario seleccionar y exportar únicamente los pesos del backbone.
- No se proporcionan métricas numéricas en la información disponible, por lo que no se puede verificar el rendimiento real sin ejecutar la evaluación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/truongvu2710/pix2repv2-camus-checkpoints
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios de código o demos.
