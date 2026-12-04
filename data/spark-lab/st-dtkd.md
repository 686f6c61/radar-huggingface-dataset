# SPARK-LAB/ST-DTKD

## Resumen

ST-DTKD es un conjunto de modelos de visión por computador para el pronóstico binario de erupciones solares de clase M1.0 o superior, desarrollado por SPARK-LAB y publicado bajo licencia MIT. No es un modelo de lenguaje: se trata de una colección de redes neuronales convolucionales (CNN) entrenadas sobre imágenes del instrumento HMI (magnetogramas) y del instrumento AIA (canales 94, 193 y 304 Å) del observatorio solar SDO de la NASA. La tarea consiste en predecir si al menos una erupción M1.0+ se iniciará en la ventana temporal (t, t+24 h].

El interés técnico del repositorio reside en su enfoque de destilación de conocimiento (knowledge distillation) con profesores multimodales y temporales. Se publican ocho archivos de pesos (cuatro métodos por cada uno de los dos ajustes cronológicos A y B), incluyendo un profesor espacial AIA/HMI (MDT2D), un profesor temporal HMI3D-CTL entrenado con aprendizaje contrastivo supervisado, y un estudiante destilado (dual_selected_logit_KD) que en inferencia solo necesita el magnetograma HMI actual. El repositorio ocupa 0,1 GB y se distribuye con código de entrenamiento, evaluación e inferencia en PyTorch 2.5.1 con CUDA 12.1.

La relevancia actual radica en la creciente demanda de sistemas de alerta temprana de meteorología espacial que operen con entradas mínimas (un solo canal HMI) manteniendo el rendimiento de modelos que requieren datos multimodales más costosos. El modelo está etiquetado únicamente para inglés y su pipeline no está declarado en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (redes convolucionales 2D y 3D) con destilación de conocimiento multi-profesor; variantes HMI2D, MDT2D, HMI3D-CTL y dual_selected_logit_KD |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); ventana temporal de pronóstico de 24 h y entradas de 5 fotogramas horarios en HMI3D-CTL |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch; inferencia en CPU o GPU sin cuantización documentada) |
| Idiomas soportados | en (etiqueta del repositorio) |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch (.pt/.pth) con metadatos JSON; no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El repositorio agrupa cuatro métodos por ajuste cronológico. HMI2D es una CNN 2D supervisada que consume el magnetograma HMI actual con forma (batch, 1, 512, 512). MDT2D es un profesor espacial que combina el magnetograma HMI con tres canales AIA (94, 193 y 304 Å) y utiliza una pérdida de ortogonalidad cuadrática corregida (MDT). HMI3D_CTL es un profesor temporal 3D que procesa cinco magnetogramas horarios ordenados de t-4 h a t, entrenado con aprendizaje contrastivo supervisado (CTL). dual_selected_logit_KD es el estudiante HMI2D destilado simultáneamente de ambos profesores mediante destilación de logits con selección dual.

Los datos provienen de NASA SDO (AIA y HMI) y el catálogo de eventos GOES de Surya-Bench. La etiqueta es positiva si una erupción M1.0+ comienza en (t, t+24 h]. Se definen dos ajustes: A con 20.192/4.050/7.672 muestras de entrenamiento/validación/prueba (2011-2015) y B con 24.342/7.600/15.884 (2011-2017). Se excluyen las últimas 96 horas de los intervalos de entrenamiento y validación y se filtran muestras inválidas. Todas las variantes comparten las mismas muestras elegibles de cinco fotogramas; los modelos 2D leen solo la imagen actual. El alineamiento usa observaciones HMI más cercanas dentro de 30 minutos. Se emplean pérdidas focales, MDT, CTL y KD según la variante.

## Capacidades

- Pronóstico binario de erupciones solares M1.0+ en una ventana de 24 horas.
- Procesamiento de magnetogramas HMI de 512x512 píxeles (un canal).
- Procesamiento multimodal opcional de imágenes AIA en longitudes de onda 94, 193 y 304 Å (tres canales) para el profesor MDT2D.
- Modelado temporal mediante secuencias de cinco magnetogramas horarios (HMI3D-CTL).
- Inferencia con un único magnetograma HMI en el estudiante destilado dual_selected_logit_KD.
- Salida de logits y probabilidades calibradas mediante softmax para la clase positiva.
- Ejecución en CPU para los checkpoints publicados, además de GPU CUDA.
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües.

## Casos de uso

- Alerta temprana de meteorología espacial: el estudiante dual_selected_logit_KD permite generar una probabilidad de erupción M1.0+ a 24 horas vista usando solo el magnetograma HMI actual, lo que reduce la dependencia de datos AIA y simplifica la operación en centros de pronóstico.
- Monitorización operativa con recursos limitados: al poder ejecutarse en CPU, el modelo puede integrarse en pipelines de ingestión continua de magnetogramas sin requerir GPU dedicada.
- Investigación en destilación de conocimiento: los profesores MDT2D y HMI3D_CTL sirven como referencia para estudiar la transferencia de señales multimodales y temporales a un estudiante 2D.
- Validación retrospectiva de catálogos: los manifiestos publicados (ajustes A y B) permiten reproducir experimentos cronológicos y comparar con líneas base HMI2D.
- Prototipado de sistemas de aviso para infraestructuras sensibles: satélites, redes eléctricas y comunicaciones pueden usar la probabilidad M1.0+ como señal de entrada en sistemas de decisión.
- Análisis de ablación de canales: MDT2D permite evaluar la contribución de cada canal AIA (94, 193, 304 Å) frente al magnetograma HMI en la predicción de erupciones.
- Educación y divulgación: el código y los manifiestos facilitan la reproducción de experimentos de meteorología espacial con datos públicos de NASA SDO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,1 GB y los checkpoints pueden cargarse en CPU.
- GPU recomendadas: no disponibles de forma específica; el entorno de entrenamiento documentado usa PyTorch 2.5.1 con CUDA 12.1.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repositorio y la naturaleza CNN de las entradas de 512x512, aunque no se documentan requisitos exactos.
- Opciones de despliegue: scripts propios `scripts/predict.py` y API `load_model`/`artifact` del paquete `binaryforecast`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de benchmarks ni de modelos comparables de pronóstico de erupciones solares en la información suministrada.

## Limitaciones y advertencias

- Modelo especializado en visión solar; no es un modelo de lenguaje ni admite tareas generales de NLP.
- Entrenado y validado con datos de 2011-2017; el rendimiento fuera de ese rango temporal (incluyendo el ciclo solar actual) no está documentado.
- La tarea es binaria (M1.0+ en 24 h); no predice clase exacta, magnitud ni localización de la erupción.
- El alineamiento depende de observaciones HMI dentro de 30 minutos; huecos de datos pueden invalidar muestras.
- No se garantiza acuerdo numérico exacto entre hardware y versiones de dependencias distintas.
- Riesgo de falsos positivos y negativos en un dominio de eventos raros; no se publican métricas de calibración ni matrices de confusión.
- Licencia MIT permite uso comercial, pero no se ofrece garantía ni soporte; el autor no documenta sesgos específicos.
- Etiquetado únicamente en inglés; la documentación y los mensajes del código están en ese idioma.
- El pipeline de Hugging Face no está declarado, por lo que la integración con `transformers` no está soportada.

## Enlaces

- Hugging Face: https://huggingface.co/SPARK-LAB/ST-DTKD
- NASA SDO (datos AIA y HMI): https://sdo.gsfc.nasa.gov/data/dataaccess.php
- Surya-Bench (metadatos GOES): https://huggingface.co/datasets/nasa-ibm-ai4science/surya-bench-flare-forecasting
- Catálogo de eventos SuryaBench: https://github.com/NASA-IMPACT/SuryaBench/blob/main/flare/flare_catalog_2010-2024.csv
