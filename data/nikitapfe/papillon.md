# NikitaPFE/papillon

## Resumen

Papillon 144 es una red neuronal convolucional muy compacta (53.217 parámetros entrenables) desarrollada por NikitaPFE para una tarea muy concreta: seleccionar un único punto de enfoque automático sobre caras de personas, perros y gatos a partir de una vista previa RGB de 144 × 96 píxeles. El modelo devuelve coordenadas normalizadas que la cámara puede usar directamente para mover la lente, lo que lo convierte en un componente de visión embebida más que en un modelo generativo.

Su relevancia radica en la eficiencia extrema: el archivo cuantizado a INT8 ocupa 55.344 bytes y requiere 62.848 bytes de memoria de trabajo, lo que permite ejecutarlo en microcontroladores, cámaras compactas o entornos WebAssembly sin GPU. El modelo se entrenó desde cero sobre 50.000 imágenes y se afinó sobre 14.590 imágenes adicionales, alcanzando una tasa de acierto del 84,28% en el benchmark principal de 7.200 fotos con la versión C cuantizada.

La ficha se basa únicamente en la información publicada en la model card y el repositorio asociado; los datos no disponibles se indican explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con tres convoluciones (5×5 stride 4, 3×3 stride 1, 3×3 stride 2), cuatro bloques residuales a resolución 18 × 12 × 32 y proyección 1×1 |
| Parametros totales | 53.217 parámetros entrenables (53.873 valores en el checkpoint SafeTensors, que incluye 656 medias y varianzas de batch normalization) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada fija de 144 × 96 RGB) |
| Tipos de cuantizacion | INT8 por canal de salida (pesos); sumas residuales y decodificación del punto en punto flotante; checkpoint FP32 disponible |
| Idiomas soportados | No aplica (modelo de visión) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (FP32) y modelo C cuantizado a INT8 (55.344 bytes) |

## Arquitectura y entrenamiento

La red procesa una vista previa RGB de 144 × 96 píxeles y la reduce mediante tres convoluciones a una rejilla de 18 × 12 celdas. Cuatro bloques residuales mantienen esa resolución y una proyección 1×1 asigna una puntuación a cada una de las 216 ubicaciones. La decodificación resta una penalización cuadrática por distancia al centro, aplica softmax sobre los logits originales escalados por 1,3 y calcula una media ponderada de los centros de celda en la vecindad 3 × 3 ganadora. El preprocesador de referencia encaja la foto orientada en un marco gris de 720 × 480 con filtro Lanczos y la reduce con un filtro de caja.

El entrenamiento se realizó desde cero durante 10 épocas sobre 50.000 imágenes, seguido de un ajuste fino de cuatro épocas sobre 14.590 imágenes (con solapamiento de 7.341 imágenes entre ambas fases) duplicando el peso de la pérdida para cabezas de mascotas. Los objetivos combinan picos gaussianos en los centros de los targets en un mapa de probabilidad y se minimiza entropía cruzada. Se usó AdamW con batch size 64, schedules one-cycle y tasas de aprendizaje máximas de 0,003 y 0,00055. Las aumentaciones incluyeron volteos horizontales, reescalado, traslación, cambios de brillo y desplazamientos de canal. La validación ponderó 75% escenas generales y 25% cabezas de mascotas, y el mejor checkpoint FP32 alcanzó 83,99% en la segunda época de ajuste fino. Para la versión C se plegó batch normalization en las convoluciones y se cuantizaron los pesos a INT8 por canal de salida.

## Capacidades

- Selección de un único punto de enfoque automático sobre caras de personas, perros y gatos.
- Entrada de vista previa RGB de 144 × 96 píxeles con salida de coordenadas normalizadas (x, y) e indicador `in_frame`.
- Puntuación de 216 ubicaciones con preferencia por picos cercanos al centro y refinamiento mediante vecindad 3 × 3.
- Ejecución en C nativo cuantizado a INT8 con huella de memoria inferior a 64 KiB de workspace.
- Ejecución en PyTorch con checkpoint FP32 para validación e investigación.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Enfoque automático en cámaras compactas y de acción: el modelo cabe en 55 KiB de pesos y 62 KiB de workspace, por lo que puede integrarse en firmware de cámara para elegir el punto de enfoque en cada vista previa a 144 × 96 sin depender de un ISP complejo.
- Fotografía de mascotas en dispositivos de consumo: el ajuste fino con peso duplicado para cabezas de mascotas permite priorizar perros y gatos cuando el usuario dispara en ráfaga, reduciendo fotos desenfocadas.
- Retratos en webcam o videollamada: la salida normalizada (x, y) permite a un pipeline de seguimiento de sujeto reencuadrar o enfocar dinámicamente en la cara humana detectada.
- Visión embebida en microcontroladores: la versión C INT8 con menos de 64 KiB de memoria de trabajo es apta para MCU con SRAM limitada, donde modelos de detección genéricos no caben.
- Aplicaciones WebAssembly en navegador: el modelo puede ejecutarse en cliente para previsualizar el punto de enfoque antes de capturar, sin enviar la imagen a un servidor.
- Filtrado previo en pipelines de fotografía computacional: como primera etapa que propone una región de interés para modelos mayores de segmentación o reconocimiento, reduciendo el coste computacional total.
- Evaluación comparativa de arquitecturas tiny: el repositorio publica experimentos con cinco arquitecturas y tres tamaños de conjunto de entrenamiento sobre las mismas 7.200 fotos, útil como referencia para investigar redes de muy baja capacidad.

## Benchmarks y rendimiento

| Runtime | Precisión de pesos | Aciertos / 7.200 | Tasa de acierto |
|---|---:|---:|---:|
| PyTorch | FP32 | 6.082 | 84,47% |
| C nativo | INT8 | 6.068 | 84,28% |

La diferencia entre FP32 e INT8 es de 14 aciertos (0,19 puntos porcentuales). En el test separado de cabezas de mascotas de Oxford, el modelo seleccionado obtuvo 346 aciertos de 369 frente a 297 de la arquitectura Context. En los experimentos de arquitectura, Context alcanzó 85,06% con 70,0 KiB, mientras que duplicar el conjunto de entrenamiento de 50.000 a casi 100.000 imágenes en la red Overlap cambió el número de aciertos en solo tres.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MiB en la versión C INT8 (55.344 bytes de pesos y 62.848 bytes de workspace, excluyendo entrada, salida y pila); en PyTorch FP32 el checkpoint SafeTensors ocupa 53.873 valores, por lo que la huella es de unos cientos de KiB.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU, microcontroladores y WebAssembly.
- Cabe en cualquier GPU consumer y en la mayoría de MCU con SRAM suficiente; no se han publicado requisitos mínimos específicos de hardware.
- Opciones de despliegue: runtime C nativo incluido en el repositorio, script `predict.py` con NumPy y Pillow, script `training/predict_fp32.py` con PyTorch y checkpoint SafeTensors. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Papillon 144 | 53.217 | 144 × 96 RGB | 84,28% (INT8) / 84,47% (FP32) sobre 7.200 fotos | Apache 2.0 | Hugging Face, GitHub, demo en Spaces |
| Context (experimento del mismo autor) | No disponible | No disponible | 85,06% con 70,0 KiB | No disponible | Resultados publicados en el repositorio |
| Overlap (experimento del mismo autor) | No disponible | No disponible | No disponible en detalle | No disponible | Resultados publicados en el repositorio |

No se han identificado en la información proporcionada modelos externos comparables de enfoque automático embebido; la comparativa se limita a las arquitecturas evaluadas por el propio autor.

## Limitaciones y advertencias

- El modelo solo distingue personas, perros y gatos; otras especies o sujetos no están cubiertos por el entrenamiento.
- En escenas con varios sujetos puede elegir el equivocado: la model card documenta un caso en el que seleccionó al perro cuando el objetivo era la cara humana, contado como fallo en el benchmark.
- Riesgo de alucinación en el sentido de falsos positivos: siempre devuelve un punto, incluso si no hay sujeto válido, aunque marca `in_frame=false` cuando el punto cae en el relleno.
- La entrada está fija a 144 × 96 RGB con un preprocesador concreto (marco 720 × 480, Lanczos y filtro de caja); desviarse de ese pipeline puede degradar el rendimiento.
- No se han publicado análisis de sesgo por género, tono de piel, raza de mascota ni condiciones de iluminación adversas.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrece garantía ni soporte; el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta.
- El repositorio ocupa 0,0 GB según los metadatos del Hub, lo que sugiere que los archivos pueden no estar completamente subidos o que el tamaño se redondea a cero; conviene verificar la disponibilidad de los pesos antes de integrarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/NikitaPFE/papillon
- Demo en Spaces: https://huggingface.co/spaces/NikitaPFE/papillon
- Código fuente: https://github.com/papillon-vision/papillon
- Receta de entrenamiento: https://github.com/papillon-vision/papillon/blob/main/TRAINING.md
- Resultados completos de experimentos: https://github.com/papillon-vision/papillon/blob/main/results/BENCHMARKS.md
- Archivos del modelo: https://huggingface.co/NikitaPFE/papillon/tree/main
