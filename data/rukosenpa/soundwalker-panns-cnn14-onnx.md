# Rukosenpa/soundwalker-panns-cnn14-onnx

## Resumen

SoundWalker PANNs Cnn14 ONNX es una exportación a formato ONNX del modelo de etiquetado de audio PANNs Cnn14, originalmente publicado por Qiuqiang Kong y colaboradores en 2019 (arXiv:1912.10211). El modelo resultante se ha recortado para conservar únicamente la salida de embedding de 2048 dimensiones (capa `fc1` más ReLU), eliminando la cabeza de clasificación de AudioSet. El autor de la conversión es Rukosenpa, y el artefacto está pensado para ser usado por el reproductor de música SoundWalker, que calcula similitud entre pistas localmente en el dispositivo del usuario.

Se trata de una red neuronal convolucional (CNN) de 14 capas con front-end log-mel integrado en el propio grafo (STFT y banco de filtros mel de torchlibrosa), lo que simplifica la integración: la entrada es directamente la forma de onda de audio. El modelo acepta ventanas de 10 segundos de audio mono a 32 kHz y devuelve un vector de 2048 dimensiones por ventana. Su relevancia práctica radica en que permite generar embeddings de audio ligeros y ejecutables en CPU mediante ONNX Runtime, sin necesidad de infraestructura de GPU ni de dependencias de PyTorch en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (PANNs Cnn14, 14 capas convolucionales con front-end log-mel integrado) |
| Parametros totales | No disponible (el repositorio ocupa 0,3 GB; el archivo ONNX pesa 323.011.726 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana fija de 10 s de audio a 32 kHz (320.000 muestras) |
| Tipos de cuantizacion | No disponible (el artefacto publicado es fp32) |
| Idiomas soportados | No aplica (modelo de audio, no de texto) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (opset 17, exportado con TorchScript exporter, torch 2.15.0) |

## Arquitectura y entrenamiento

El modelo original es PANNs Cnn14, una red convolucional de 14 capas entrenada para reconocimiento de patrones de audio a gran escala sobre AudioSet (Google), un conjunto de audio extraído de vídeos de YouTube. La arquitectura procesa la señal mediante un front-end log-mel (frecuencia de muestreo 32.000 Hz, ventana de 1024, hop de 320, 64 bandas mel, fmin 50 Hz, fmax 14.000 Hz) seguido de bloques convolucionales con BatchNorm. En esta exportación, las capas BatchNorm se han plegado en las convoluciones precedentes mediante constant folding durante la exportación, de modo que el resultado numérico es equivalente dentro del redondeo en float32.

La conversión conserva únicamente la salida de embedding de 2048 dimensiones (salida de `fc1` más ReLU) y descarta la cabeza de clasificación de AudioSet. No se realizó entrenamiento adicional alguno sobre los pesos originales; el checkpoint de partida es `Cnn14_mAP=0.431.pth` (Zenodo, DOI 10.5281/zenodo.3987831). El front-end STFT y el banco de filtros mel forman parte del grafo ONNX, por lo que la interfaz de entrada es directamente la forma de onda.

## Capacidades

- Extracción de embeddings de audio de 2048 dimensiones a partir de ventanas de 10 s de audio mono a 32 kHz.
- Búsqueda de similitud entre pistas musicales mediante comparación de embeddings (el caso de uso declarado por SoundWalker: media de embeddings por ventana seguida de normalización L2).
- Procesamiento de audio en CPU mediante ONNX Runtime, sin dependencias de PyTorch en inferencia.
- Front-end log-mel integrado en el grafo, lo que elimina la necesidad de preprocesado externo.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni tool calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües (es un modelo de audio).

## Casos de uso

- Búsqueda de música similar en dispositivos locales: SoundWalker calcula la media de embeddings por ventana de 10 s y aplica normalización L2 para comparar pistas del usuario sin enviar audio a la nube, gracias a que el modelo se ejecuta en ONNX Runtime sobre CPU.
- Clasificación de audio por similitud (zero-shot): usando los embeddings como características y un clasificador ligero (k-NN, regresión logística) entrenado sobre las etiquetas del usuario, se pueden agrupar sonidos por similitud sin reentrenar la CNN.
- Indexación y deduplicación de archivos de audio: generar un embedding por pista para detectar duplicados o versiones casi idénticas en bibliotecas grandes, aprovechando la ventana fija de 10 s.
- Detección de eventos acústicos en entornos con recursos limitados: al ejecutarse en CPU vía ONNX, es adecuado para dispositivos embebidos o Raspberry Pi que monitoricen sonidos con un clasificador posterior.
- Segmentación y etiquetado de podcasts o grabaciones largas: dividir el audio en ventanas de 10 s (con relleno de ceros para la última ventana parcial de al menos 5 s) y obtener un embedding por segmento para búsqueda o clustering.
- Prototipado de sistemas de recomendación de audio: usar los embeddings como entrada de un modelo de ranking o de un motor de recomendación basado en contenido, sin necesidad de infraestructura GPU.
- Análisis de similitud en catálogos musicales para sellos o plataformas: comparar catálogos completos mediante distancia coseno entre embeddings normalizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El checkpoint original `Cnn14_mAP=0.431.pth` indica un mAP de 0,431 en AudioSet, pero no se aportan métricas adicionales en la información proporcionada ni mediciones de latencia o throughput para esta exportación ONNX.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, el archivo ONNX de 323 MB en fp32 requiere aproximadamente 0,3 GB de memoria para los pesos, más memoria de activaciones para el lote y la ventana de 320.000 muestras.
- GPU recomendadas: no se especifican; al ser un modelo de 0,3 GB en fp32, es ejecutable en cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) y también en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de memoria libre.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), con optimizaciones de grafo; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. El autor advierte que, con optimizaciones de grafo activadas en ONNX Runtime, algunos hosts devuelven valores incorrectos para ventanas que terminan en secuencias largas de ceros exactos, por lo que recomienda validar la salida en la plataforma propia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SoundWalker PANNs Cnn14 ONNX | No disponible (archivo 323 MB fp32) | 10 s de audio a 32 kHz | Embedding 2048-d | CC BY 4.0 | Hugging Face (Rukosenpa) |
| PANNs Cnn14 original (PyTorch) | No disponible | 10 s de audio a 32 kHz | Embedding 2048-d + clasificación AudioSet | CC BY 4.0 | Zenodo (DOI 10.5281/zenodo.3987831) |
| Otros modelos de audio embedding (p. ej. YAMNet, CLAP) | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para comparar métricas de rendimiento con alternativas.

## Limitaciones y advertencias

- El modelo es una exportación de un checkpoint de 2019 entrenado sobre AudioSet (audio de YouTube); puede heredar sesgos del dataset original.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero los embeddings pueden producir similitudes engañosas en audio fuera de la distribución de AudioSet.
- Limitación de entrada: solo acepta ventanas de 10 s a 32 kHz; el audio debe remuestrearse y trocearse antes de la inferencia.
- Advertencia técnica del autor: con optimizaciones de grafo de ONNX Runtime activadas, algunos hosts devuelven valores incorrectos para ventanas que terminan en secuencias largas de ceros exactos; es necesario validar la salida en la plataforma de destino.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución; es obligatorio citar a los autores originales (Kong et al., 2019) y la licencia.
- Los autores originales no han revisado ni respaldado esta conversión.
- El modelo se proporciona "as-is", sin garantías de ningún tipo (CC BY 4.0 §5).
- No se ha realizado entrenamiento adicional; el rendimiento depende íntegramente del checkpoint original.

## Enlaces

- Hugging Face: https://huggingface.co/Rukosenpa/soundwalker-panns-cnn14-onnx
- Paper original: https://arxiv.org/abs/1912.10211
- Pesos originales (Zenodo): https://doi.org/10.5281/zenodo.3987831
- Código original: https://github.com/qiuqiangkong/audioset_tagging_cnn
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/legalcode
