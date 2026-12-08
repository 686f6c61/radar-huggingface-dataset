# qwen-slopper/ShapeScout-32

## Resumen

ShapeScout-32 es una red neuronal completamente conectada de 67.845 parámetros publicada por el usuario qwen-slopper en Hugging Face. Su tarea es la clasificación de imágenes en escala de grises de 32 × 32 píxeles en cinco clases de formas geométricas: círculo, triángulo, cuadrado, estrella de cinco puntas y cruz. No es un modelo de lenguaje ni un transformer: es un clasificador de visión por computador de escala "tiny-ml", entrenado desde cero con datos sintéticos generados proceduralmente con Pillow.

El modelo resuelve un problema deliberadamente acotado: servir como ejemplo reproducible y didáctico de un pipeline completo de visión (generación de datos, entrenamiento, exportación de pesos y inferencia local sin dependencias pesadas). Su relevancia es educativa, no de producción: el autor lo presenta explícitamente como una pieza de aprendizaje para entender el ciclo de vida de un modelo pequeño que cabe en cualquier máquina y cuyos pesos pueden ejecutarse incluso con NumPy o JavaScript.

La arquitectura es una MLP de tres capas (1024 → 64 → 32 → 5) sobre una imagen de entrada de 32 × 32 píxeles aplanada. El contexto de "entrada" es fijo (1024 valores de intensidad) y no existe ventana de contexto textual; los idiomas soportados no están definidos porque el modelo no procesa texto. La licencia es MIT y los pesos se distribuyen en SafeTensors y JSON.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal totalmente conectada (MLP), 1024 → 64 → 32 → 5 |
| Parametros totales | 67.845 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 32 × 32 píxeles en escala de grises (1024 valores) |
| Tipos de cuantizacion | no disponible (pesos en float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de visión, no procesa texto) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (`model.safetensors`) y JSON (`weights.json`) |

## Arquitectura y entrenamiento

ShapeScout-32 es una red neuronal feedforward de tres capas densas con dimensiones 1024 → 64 → 32 → 5, sin mecanismos de atención ni componentes convolucionales. La entrada es una imagen de 32 × 32 píxeles en escala de grises que representa la intensidad de la "tinta" de la forma, aplanada a un vector de 1024 valores. La salida son cinco logits que se convierten en puntuaciones softmax por clase.

El entrenamiento se realizó desde cero con PyTorch, optimizador AdamW y pérdida de entropía cruzada durante 30 épocas, con selección de checkpoint según la precisión de validación. Los datos son 6.000 imágenes sintéticas de entrenamiento, 500 de validación y 1.000 de test, generadas proceduralmente con Pillow variando posición, rotación, escala, relación de aspecto, grosor del contorno, estilo de relleno, oscuridad y una ligera perturbación de vértices. Cada split usa una semilla aleatoria distinta (819, 820 y 821). No se usó ningún dataset externo, checkpoint preentrenado ni datos personales. No se documenta RLHF, DPO ni ninguna técnica de alineación, algo esperable en un clasificador de este tipo.

## Capacidades

- Clasificación de imágenes en cinco clases: círculo, triángulo, cuadrado, estrella de cinco puntas y cruz.
- Procesamiento de imágenes de entrada de 32 × 32 píxeles en escala de grises con una única forma centrada.
- Preprocesado incluido: composición de transparencia sobre fondo blanco, recorte del primer plano y escalado preservando la relación de aspecto.
- Salida de puntuaciones softmax por clase (no calibradas).
- Inferencia sin PyTorch mediante los pesos JSON y el código NumPy proporcionado.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No soporta visión general: no reconoce objetos arbitrarios, múltiples formas por imagen ni clases fuera de las cinco definidas.

## Casos de uso

- Docencia de pipelines de visión por computador: el modelo y su script `train.py` permiten reproducir de principio a fin la generación de datos sintéticos, el entrenamiento y la evaluación en una sola sesión, sin infraestructura GPU.
- Pruebas de integración de inferencia ligera: los pesos JSON y el código NumPy permiten validar el despliegue de un clasificador en entornos sin PyTorch, útil para prototipos de edge computing.
- Validación de preprocesado de imágenes: el pipeline de recorte, composición de transparencia y escalado sirve como referencia para comprobar implementaciones propias de preprocesado.
- Benchmark educativo de reproducibilidad: `fixture.json` incluye una entrada de test y logits de referencia para verificar que una implementación propia produce los mismos resultados.
- Demostración de exportación de pesos: sirve para ilustrar la conversión entre SafeTensors y JSON y la portabilidad de un modelo entre lenguajes (Python, JavaScript).
- Prototipado de clasificadores de formas en entornos controlados: por ejemplo, experimentos de laboratorio con figuras geométricas impresas sobre fondo claro y capturadas de forma centrada, siempre que se acepte la baja resolución y la ausencia de garantías en imágenes reales.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre el conjunto de test sintético de 1.000 imágenes (200 por clase), generado con la misma familia de generador que el entrenamiento:

| Clase | Correctas / 200 | Precision |
|---|---:|---:|
| Círculo | 199 | 99,5% |
| Triángulo | 199 | 99,5% |
| Cuadrado | 197 | 98,5% |
| Estrella | 200 | 100,0% |
| Cruz | 197 | 98,5% |
| **Total** | **992 / 1.000** | **99,2%** |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con modelos de referencia. El autor advierte que estas cifras corresponden a ejemplos sintéticos de la misma familia de generador y no constituyen evidencia de rendimiento sobre fotografías reales ni sobre un benchmark independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos en float32 (67.845 parámetros ≈ 271 KB); cualquier GPU, incluso integrada, es suficiente.
- GPU recomendadas: no se requiere GPU; el modelo se ejecuta en CPU sin problema.
- Cabe en cualquier GPU de consumo y en dispositivos de recursos muy limitados; también funciona en CPU pura y en entornos JavaScript con los pesos JSON.
- Opciones de despliegue: script `inference.py` con PyTorch, código NumPy con `weights.json`, o port a JavaScript. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se trata de un clasificador educativo de cinco clases con 67.845 parámetros y datos sintéticos; las alternativas habituales serían una CNN pequeña (por ejemplo, LeNet o una CNN de 2-3 capas convolucionales) o un clasificador lineal, pero no se aportan datos de rendimiento de esas alternativas en esta ficha.

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShapeScout-32 | 67.845 | 32 × 32 px escala de grises | 99,2% en test sintético | MIT | Hugging Face |
| Alternativas CNN pequeñas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor indica que el modelo es un ejemplo educativo y no debe usarse en inspección crítica para seguridad, reconocimiento de identidad, imagen médica ni sistemas de decisión reales.
- El rendimiento del 99,2% se midió sobre datos sintéticos de la misma familia de generador; no hay evidencia de rendimiento sobre fotografías reales ni sobre un benchmark independiente.
- Las puntuaciones softmax no están calibradas, por lo que no deben interpretarse como probabilidades fiables.
- El modelo solo reconoce cinco clases y una única forma centrada por imagen; no maneja objetos arbitrarios, múltiples formas ni formas fuera de su vocabulario.
- La entrada está restringida a 32 × 32 píxeles en escala de grises; imágenes de mayor resolución o en color requieren un preprocesado que puede degradar la precisión.
- No se documentan sesgos específicos, pero al entrenarse solo con datos sintéticos no se ha evaluado su comportamiento ante distribuciones visuales del mundo real.
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza fuera de la distribución de entrenamiento; el autor no aporta análisis de calibración ni de detección de out-of-distribution.
- Licencia MIT: permite uso comercial y modificación con atribución, pero no hay garantías de idoneidad para producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB; no hay evidencia de uso o validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/qwen-slopper/ShapeScout-32
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
