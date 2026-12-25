# reddesert/coherence_detection

## Resumen

Coherence Detection es un clasificador de imágenes desarrollado por Tom Hall (bajo el usuario reddesert) que asigna a cada imagen una de tres categorías de coherencia: `coherent`, `incoherent` o `semi-incoherent`. El modelo está pensado exclusivamente para evaluar la coherencia de imágenes generadas por IA, no de fotografías reales, y se distribuye como un fine-tuning del encoder visual SigLIP2 (`google/siglip2-so400m-patch16-512`) con una cabeza de clasificación de tres clases.

La versión 2.0 supone un cambio rupturista respecto a la 1.0: sustituye la arquitectura ResNet-34 por SigLIP2 so400m, amplía el conjunto de entrenamiento de unas 44.000 a unas 173.000 imágenes y eleva la resolución de entrada de 224×224 a 512×512 píxeles. El resultado es un modelo de 428,78 millones de parámetros (unos 1,7 GB de pesos en safetensors) que alcanza un 94,6 % de precisión en validación sobre 3.000 imágenes balanceadas, a costa de ser aproximadamente 20 veces más grande y más lento que la versión anterior.

Su relevancia práctica radica en cubrir un hueco poco atendido: la revisión automatizada a gran volumen de salidas de generadores de imágenes, donde el autor señala que no encontró un modelo específico para esta tarea. El modelo se carga directamente con la librería `transformers` mediante el pipeline `image-classification`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SigLIP2 so400m (encoder visual ViT-so400m, patch 16) con cabeza de clasificación de 3 clases |
| Parámetros totales | 428.776.259 (según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de clasificación de imagen; entrada de 512×512 píxeles) |
| Tipos de cuantización | No disponible (pesos en safetensors; no se documentan versiones cuantizadas) |
| Idiomas soportados | `en` (etiquetas del modelo en inglés) |
| Licencia | openmdw-1.0 (modelo base Apache-2.0) |
| Formato de pesos | safetensors (PyTorch / `transformers`) |

## Arquitectura y entrenamiento

El modelo parte del encoder visual SigLIP2 so400m con patch de 16 píxeles a resolución 512×512, sobre el que se añade una cabeza de clasificación que produce tres logits correspondientes, en este orden, a `coherent`, `incoherent` y `semi-incoherent`. No se documenta en la información disponible el proceso exacto de fine-tuning (Learning rate, número de épocas, congelación de capas o si se usó alguna técnica de regularización).

El conjunto de entrenamiento está compuesto por aproximadamente 173.000 imágenes curadas manualmente por el autor y no se hará público. La distribución de clases es muy desequilibrada: 145.493 imágenes `coherent`, 16.523 `semi-incoherent` y 10.753 `incoherent`, compensada mediante ponderación de la función de pérdida. El conjunto de validación consta de 3.000 imágenes (1.000 por categoría). El autor advierte que la mejor época se seleccionó sobre esas mismas imágenes de validación, por lo que el 94,6 % reportado puede ser ligeramente optimista. Para preprocesamiento propio es obligatorio redimensionar a 512×512 y normalizar con media 0,5 y desviación estándar 0,5 (no los valores de ImageNet), sin que valores incorrectos produzcan error alguno, solo peores predicciones.

## Capacidades

- Clasificación de imágenes en tres categorías de coherencia, devolviendo puntuaciones por clase ordenadas de mayor a menor.
- Evaluación orientada a imágenes generadas por IA, con foco en detectar fallos evidentes de generación.
- Integración directa con `transformers` mediante `pipeline("image-classification")`.
- Incluye un wrapper de conveniencia (`CoherenceClassifier` en `model_architecture.py`) con método `predict()` y opción `return_probs=True`.
- No soporta generación de texto, tool calling, agentes, visión conversacional ni capacidades multimodales más allá de la clasificación.

## Casos de uso

- Revisión a gran volumen de salidas de generadores de imágenes: el modelo puede puntuar automáticamente lotes de imágenes generadas para separar las coherentes de las que requieren revisión humana, que es el escenario declarado por el autor.
- Filtrado previo en pipelines de curación de datasets sintéticos: al clasificar imágenes generadas antes de incorporarlas a un dataset de entrenamiento, permite descartar o marcar las etiquetadas como `incoherent` o `semi-incoherent` y reducir la contaminación del conjunto.
- Control de calidad en plataformas de generación de imágenes: integrado como paso posterior al generador, puede marcar resultados dudosos para que el usuario o un moderador los revise antes de publicarlos.
- Monitorización de deriva de un generador: al ejecutar el clasificador sobre muestras periódicas de un modelo de difusión, la proporción de categorías sirve como métrica aproximada de la calidad de generación a lo largo del tiempo o entre versiones del generador.
- Priorización de colas de moderación humana: en lugar de revisar todas las imágenes manualmente, el modelo permite ordenar la cola poniendo primero las clasificadas como `semi-incoherent` o `incoherent`, optimizando el tiempo de los revisores.
- Investigación sobre calidad de generación: al disponer de un clasificador reproducible con licencia abierta, permite comparar la tasa de coherencia entre distintos generadores, prompts o configuraciones de muestreo en estudios comparativos.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto |
|---|---|---|
| Precisión de validación | 94,6 % | 3.000 imágenes (1.000 por categoría) |

El autor advierte que la cifra puede ser ligeramente optimista porque la mejor época se eligió sobre el mismo conjunto de validación, y que en colecciones reales la proporción de imágenes coherentes suele ser mucho mayor que en este conjunto balanceado, por lo que la precisión en producción diferirá. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparativas numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 428,78 millones de parámetros en fp32 (unos 1,7 GB de pesos) se estima un consumo en torno a 2-3 GB de VRAM en fp32, o aproximadamente 1 GB en fp16/bf16, aunque estos valores son estimaciones y no aparecen en la documentación del modelo.
- GPU recomendadas: no disponible; el modelo se puede ejecutar en CPU (el README incluye instrucciones para instalar PyTorch solo para CPU) y en GPU compatibles con PyTorch.
- Cabe en GPU de consumo: sí, por tamaño (428,78 M de parámetros) debería caber en GPUs de consumo como RTX 3060, RTX 4060 o superiores, aunque no se documenta un requisito mínimo oficial.
- Opciones de despliegue: `transformers` (pipeline `image-classification`), con PyTorch como backend; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput: no disponibles; el autor solo indica que la versión 2.0 es aproximadamente 20 veces más grande y más lenta que la 1.0.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| reddesert/coherence_detection v2.0 | 428,78 M | 512×512 | Clasificación de coherencia (3 clases) | openmdw-1.0 | Hugging Face |
| reddesert/coherence_detection v1.0.1 | No disponible (ResNet-34, ~20 veces menor) | 224×224 | Clasificación de coherencia (3 clases) | No disponible en la ficha | Hugging Face (tag `v1.0.1`) |
| google/siglip2-so400m-patch16-512 | 428,78 M (modelo base) | 512×512 | Visión-lenguaje (encoder base, no clasificador de coherencia) | Apache-2.0 | Hugging Face |

No se han identificado en la información disponible otros modelos comparables específicos para detección de coherencia en imágenes generadas por IA.

## Limitaciones y advertencias

- El modelo está destinado únicamente a evaluar la coherencia de imágenes generadas por IA. El autor advierte explícitamente de que no debe usarse para clasificar ni moderar fotografías reales, ya que puede producir clasificaciones sin sentido y perjudiciales.
- No detecta de forma fiable fallos sutiles, especialmente los que afectan a una parte pequeña de la imagen: extremidades, dedos o rasgos faciales extra o ausentes, proporciones corporales anómalas o articulaciones anatómicamente imposibles. Aunque este tipo de fallos abunda más en `semi-incoherent`, el modelo no los comprueba específicamente.
- Un resultado `semi-incoherent` o `incoherent` debe tratarse como una señal para revisión humana, no como base automática de censura.
- El conjunto de entrenamiento está muy desequilibrado hacia la clase `coherent`, lo que puede sesgar la precisión en producción respecto al 94,6 % reportado en un conjunto balanceado.
- El 94,6 % de validación puede ser ligeramente optimista porque la mejor época se eligió sobre el mismo conjunto de validación.
- El dataset de entrenamiento no es público y fue curado manualmente por un único autor, por lo que no se puede auditar su composición ni sus sesgos.
- Riesgo de alucinación: no aplica en el sentido habitual (es un clasificador), pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación.
- La licencia openmdw-1.0 condiciona el uso comercial; conviene revisar sus términos antes de desplegarlo en producción. El modelo base SigLIP2 se distribuye bajo Apache-2.0.
- La actualización desde la versión 1.0 es rupturista: cambia el formato de pesos (`model.safetensors`), elimina `load_coherence_model` de `model_architecture.py`, exige redimensionar a 512×512 y normalizar con media y desviación estándar de 0,5 en lugar de los valores de ImageNet.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reddesert/coherence_detection
- Versión 1.0.1: https://huggingface.co/reddesert/coherence_detection/tree/v1.0.1
- Historial de versiones (commits): https://huggingface.co/reddesert/coherence_detection/commits/main
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Instalación de PyTorch: https://pytorch.org/get-started/locally/
- Contacto del autor: tomhall.main@gmail.com
