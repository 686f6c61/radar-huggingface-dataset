# OneScience-Group/LiNO

## Resumen
LiNO es un modelo neuronal de operadores (neural operator) desarrollado por OneScience-Group para la predicción del estado final de la ecuación de Burgers viscosa unidimensional. No se trata de un modelo de lenguaje: es un surrogate model de dinámica de fluidos que aprende el mapeo entre un campo inicial muestreado en una malla de 256 puntos, junto con sus coordenadas espaciales, y el campo final de Burgers tras la evolución temporal. Su relevancia radica en que sustituye la integración numérica de la PDE por una pasada directa de red, reduciendo el coste computacional en escenarios de simulación repetitiva.

El paquete reproduce el experimento de la publicación arXiv:2606.03262 e incluye código de modelo, configuración de entrenamiento, scripts de inferencia y visualización, resultados registrados y un checkpoint seleccionado (`weight/best_model.pth`). La arquitectura emplea ocho módulos de propagación inspirados en la propagación de la luz, con anchura 128 y scattering eficiente.

El modelo se distribuye con licencia Apache 2.0, está etiquetado únicamente en inglés y acumula 210 descargas en Hugging Face. Está pensado para investigadores que trabajen en operadores neuronales, fluidodinámica computacional y métodos de aprendizaje para PDEs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Operador neuronal con ocho modulos de propagacion inspirados en la luz, anchura 128 y scattering eficiente |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada: malla de 256 puntos con campo inicial y coordenadas espaciales) |
| Tipos de cuantizacion | no disponible (checkpoint en precision original `.pth`) |
| Idiomas soportados | en (etiqueta de la model card; el modelo no procesa lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (PyTorch) |

## Arquitectura y entrenamiento
LiNO implementa un operador neuronal que mapea la condición inicial de la ecuación de Burgers viscosa 1D, discretizada en una malla de 256 puntos, al campo final tras la evolución temporal. La arquitectura se compone de ocho módulos de propagación inspirados en la propagación de la luz, con anchura de 128 canales y un mecanismo de scattering eficiente. La entrada combina el campo inicial con las coordenadas espaciales de la malla.

El entrenamiento se realizó durante 500 épocas con el optimizador AdamW y un tamaño de lote de cuatro. El mejor checkpoint se seleccionó en la época 495 sobre 448 muestras de validación; la model card indica explícitamente que no se declara un conjunto de test independiente. Los datos provienen del dataset OneScience/fno, concretamente del fichero `burgers_data_R10.mat`, descargable desde ModelScope. No se especifica en la información disponible el número total de tokens ni la composición detallada del dataset, ni si se aplicaron técnicas de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades
- Predicción del estado final de la ecuación de Burgers viscosa 1D a partir de un campo inicial en malla de 256 puntos.
- Mapeo directo campo inicial + coordenadas espaciales → campo final, sin integración numérica explícita de la PDE.
- Inferencia mediante script (`scripts/inference.py`) y generación de visualizaciones (`scripts/result.py`).
- Reentrenamiento reproducible con `scripts/train.py` y configuración en `config/config.yaml`.
- Soporte de ejecución en GPU y DCU con builds compatibles de PyTorch.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: es un modelo específico de simulación física.

## Casos de uso
- Simulación rápida de flujos de Burgers: sustituir la integración numérica de la PDE por una pasada de red para obtener el estado final en milisegundos, útil en barridos paramétricos masivos.
- Generación de datasets sintéticos: producir pares condición inicial–estado final para entrenar o validar otros surrogate models sin coste de solver.
- Validación de métodos numéricos: comparar la salida del solver clásico con la predicción de LiNO para detectar regímenes donde el solver pierde precisión.
- Investigación en operadores neuronales: usar el paquete como baseline reproducible (código, configuración y checkpoint incluidos) para comparar arquitecturas alternativas tipo FNO.
- Docencia y divulgación: el paquete incluye scripts de visualización que permiten ilustrar la evolución de la PDE y el error del modelo de forma didáctica.
- Prototipado en dinámica de fluidos computacional: evaluar la viabilidad de surrogates neuronales antes de invertir en simulaciones de mayor dimensión.
- Reproducibilidad de publicaciones: replicar el resultado de la Tabla 1 del paper (L2 relativo 0.0109) con el checkpoint incluido, que reporta 0.00816638 en validación.

## Benchmarks y rendimiento

| Metrica | LiNO (checkpoint incluido) | Paper (Tabla 1) | Diferencia |
|---|---|---|---|
| L2 relativo en validación | 0.00816638 | 0.0109 | −25.1% |

El resultado corresponde a validación sobre 448 muestras, no a un test independiente. La model card advierte que el checkpoint proviene de una ejecución completada y que otra ejecución puede diferir. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) porque no aplican a este tipo de modelo.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el checkpoint es de tamaño reducido (repo de 0.0 GB según Hugging Face, lo que sugiere pesos ligeros), por lo que probablemente cabe en cualquier GPU consumer, aunque no se confirma en la información disponible.
- GPU recomendadas: no disponible; la model card menciona nodos con GPU/DCU compatibles con PyTorch para reentrenamiento.
- Cabe en GPU consumer: probablemente sí por el tamaño del repo, pero no confirmado explícitamente.
- Opciones de despliegue: PyTorch nativo mediante `scripts/inference.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LiNO | Operador neuronal (Burgers 1D) | no disponible | Malla de 256 puntos | Apache 2.0 | Hugging Face |
| FNO (referencia del dataset OneScience/fno) | Operador neuronal de Fourier | no disponible | Malla de 256 puntos | no disponible | Dataset en ModelScope |
| Otros surrogates de PDE | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo permite comparar con FNO como referencia del dataset de origen; no se dispone de datos de rendimiento de FNO en esta ficha para establecer una comparación cuantitativa.

## Limitaciones y advertencias
- Modelo específico para la ecuación de Burgers viscosa 1D con parámetro R=10; no generaliza a otras PDEs, dimensiones o regímenes sin reentrenamiento.
- El resultado reportado es de validación (448 muestras), no de test independiente; la model card lo advierte explícitamente.
- El checkpoint proviene de una única ejecución; la reproducibilidad exacta no está garantizada.
- Requiere descargar el dataset externo desde ModelScope (`burgers_data_R10.mat`) para ejecutar la inferencia.
- Los scripts Slurm específicos del clúster original requieren adaptación fuera de él.
- No se especifican sesgos, riesgos de alucinación en el sentido de modelos de lenguaje (no aplica), ni limitaciones idiomáticas más allá de la etiqueta "en".
- La licencia Apache 2.0 cubre el código y los pesos, pero los términos de redistribución del dataset no deben inferirse de la licencia del código.
- No apto para uso comercial como modelo de lenguaje: no procesa texto ni mantiene conversaciones.

## Enlaces
- Hugging Face: https://huggingface.co/OneScience-Group/LiNO
- Paper: https://arxiv.org/abs/2606.03262
- Dataset (ModelScope): https://www.modelscope.cn/datasets/OneScience/fno
