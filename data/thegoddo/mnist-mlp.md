# thegoddo/mnist-mlp

## Resumen

`thegoddo/mnist-mlp` es un perceptrón multicapa (MLP) mínimo implementado en PyTorch para clasificación de dígitos manuscritos del dataset MNIST. Lo publica el usuario `thegoddo` en Hugging Face y consta de una única capa oculta de 128 neuronas con activación ReLU que proyecta las 784 entradas (imágenes de 28×28 píxeles en escala de grises) sobre 10 logits, uno por dígito del 0 al 9. El modelo completo tiene 101.770 parámetros y se entrenó durante 10 épocas con el optimizador Adam (lr 1e-3, batch 64) sobre CPU.

Su relevancia es estrictamente didáctica: se trata de un ejemplo reproducible y legible de entrenamiento e inferencia de un clasificador de imágenes, con código de entrenamiento (`train.py`) e inferencia (`predict.py`) incluidos en el repositorio. Alcanza un 97,81 % de exactitud en el conjunto de test de MNIST (10.000 imágenes), un resultado coherente con un MLP simple pero por debajo del 99 % que consiguen redes convolucionales. El autor indica explícitamente que no está pensado para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptrón multicapa (MLP) totalmente conectado: 784 → 128 → ReLU → 10 |
| Parametros totales | 101.770 (fc1: 784×128 + 128; fc2: 128×10 + 10) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada fija de 784 valores) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch (`mnist_mlp.pt`), diccionario con `model` (state dict), `mean` y `std` |
| Entrada | Imagen 28×28 en escala de grises, aplanada a 784 valores, dígito blanco sobre fondo negro |
| Salida | 10 logits (aplicar softmax para probabilidades) |
| Framework | PyTorch (Python 3, Pillow opcional para predicción sobre imágenes propias) |

## Arquitectura y entrenamiento

La arquitectura es un MLP de una sola capa oculta: 784 entradas, 128 unidades con ReLU y 10 neuronas de salida con pérdida de entropía cruzada sobre logits sin normalizar. Los pesos de la capa oculta se inicializan con Kaiming-normal. El entrenamiento usa Adam con tasa de aprendizaje 1e-3, tamaño de lote 64, 10 épocas con mezcla por época y semilla fija (`torch.manual_seed(0)`), todo sobre CPU (el autor indica que entrena en uno o dos minutos).

Los datos de entrenamiento son las 60.000 imágenes de entrenamiento de MNIST (28×28 en grises). Los píxeles se escalan al rango 0–1 y a continuación se normalizan con la media y la desviación estándar del conjunto de entrenamiento, que se guardan dentro del checkpoint para reproducir el preprocesado en inferencia. No se emplea RLHF, DPO ni técnicas de ajuste adicionales.

## Capacidades

- Clasificación de dígitos manuscritos del 0 al 9 en imágenes de 28×28 en escala de grises con formato MNIST (dígito claro sobre fondo oscuro, centrado).
- Inferencia sobre imágenes propias mediante el script `predict.py`, que aplica un preprocesado específico: conversión a grises e inversión si el dígito es oscuro sobre fondo claro, recorte al dígito, engrosado de trazos, redimensionado a 20×20 manteniendo proporción y centrado por centro de masas sobre un lienzo de 28×28.
- Salida de probabilidades por clase (softmax sobre los 10 logits), con utilidades de top-3 en el script de predicción.
- Evaluación integrada sobre el conjunto de test de MNIST (10.000 imágenes).
- No soporta tool calling, ni agentes, ni razonamiento multi-paso, ni capacidades multilingües, ni visión general: es un clasificador de una sola tarea.

## Casos de uso

- Aprendizaje y docencia de visión por computador: el repositorio incluye `train.py` y `predict.py` completos, por lo que sirve como ejemplo mínimo y reproducible de entrenamiento e inferencia de un clasificador en PyTorch, ejecutable en CPU en uno o dos minutos.
- Validación de pipelines de preprocesado de imágenes: el script de predicción implementa un flujo concreto (grises, inversión, recorte, engrosado, redimensionado y centrado), útil para probar y depurar etapas de preprocesado antes de migrar a un modelo mayor.
- Prototipado de interfaces de reconocimiento de un solo dígito: para demos interactivas donde el usuario dibuja un dígito en un lienzo de 28×28 y se muestra la predicción con su confianza.
- Pruebas de integración con Hugging Face Hub: el flujo `hf download thegoddo/mnist-mlp` y la carga del checkpoint con `torch.load` sirven para verificar que un pipeline de descarga y carga de pesos funciona correctamente.
- Generación de conjuntos de datos sintéticos o aumento de datos: el modelo puede usarse como filtro rápido para etiquetar imágenes de dígitos generadas o aumentadas que cumplan el formato MNIST.
- Referencia base (baseline) en experimentos: al ser un MLP de 101.770 parámetros con exactitud conocida del 97,81 %, permite comparar arquitecturas más complejas (por ejemplo, CNN) sobre el mismo conjunto de test.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| MNIST (`ylecun/mnist`) | test (10.000 imágenes) | Exactitud | 97,81 % (0,9781) |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 MB para los pesos (101.770 parámetros en float32 ≈ 0,4 MB), más el overhead del runtime de PyTorch; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; el autor entrena y ejecuta en CPU. Cualquier GPU con soporte CUDA (por ejemplo, GTX 1650, RTX 3060, RTX 4090, A100, H100) puede ejecutarlo sin limitaciones de memoria.
- Cabe en GPU consumer: sí, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: PyTorch nativo (scripts `train.py` y `predict.py` del repositorio) y descarga vía `huggingface_hub` (`hf download thegoddo/mnist-mlp`). No se documentan exportaciones a ONNX, GGUF ni despliegues con vLLM, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor solo indica que el entrenamiento completo (10 épocas) tarda uno o dos minutos en CPU.

## Comparativa con modelos similares

No se han publicado en la información disponible modelos comparables concretos con parámetros, contexto y licencia verificables. Como referencia cualitativa, el propio autor señala que las redes convolucionales alcanzan más del 99 % de exactitud en MNIST, frente al 97,81 % de este MLP.

| Modelo | Parametros | Contexto | Exactitud MNIST (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thegoddo/mnist-mlp | 101.770 | no aplica (entrada 28×28) | 97,81 % | MIT | Hugging Face |
| CNN típica para MNIST (referencia del autor) | no disponible | no aplica | >99 % (según el autor) | no disponible | no disponible |

## Limitaciones y advertencias

- Espera entradas con formato MNIST: dígitos centrados, de aproximadamente 20×20 dentro de un marco de 28×28 y claros sobre fondo oscuro. Las fotos sin el preprocesado de `predict.py` se clasifican mal.
- Solo un dígito por imagen: no localiza ni separa varios dígitos en una misma imagen.
- Sin conciencia espacial: al ser un MLP trata los píxeles de forma independiente, por lo que es menos robusto que una CNN a desplazamientos, rotaciones, escalados y grosor de trazo.
- Siempre responde: no existe una clase "no es un dígito"; letras, símbolos o imágenes casi en blanco reciben igualmente una etiqueta del 0 al 9, a veces con confianza alta.
- Sesgo de datos: MNIST fue escrito mayoritariamente por empleados del Census Bureau estadounidense y estudiantes de secundaria; estilos de escritura distintos (por ejemplo, los 1 y 7 continentales) pueden obtener menor exactitud.
- Restricciones de licencia: MIT permite uso comercial, pero el autor indica explícitamente que el modelo no está pensado para producción (lectura de códigos postales, cheques o formularios).
- Caveat de producción: la métrica del 97,81 % está declarada por el autor y marcada como no verificada en el model-index.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thegoddo/mnist-mlp
- Dataset MNIST: https://huggingface.co/datasets/ylecun/mnist
