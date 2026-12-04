# octamap/mask-foreground

## Resumen

mask-foreground es una conversión del modelo BiRefNet_lite (Zheng, Gao, Fan, Liu, Laaksonen, Ouyang y Sebe, *Bilateral Reference for High-Resolution Dichotomous Image Segmentation*, CAAI AIR 2024) empaquetada para la crate de Rust `mask-foreground`. No se trata de un modelo nuevo ni de un reentrenamiento: la red neuronal es idéntica a la del original, y solo cambia su formato para permitir la inferencia en dos motores distintos, MLX sobre GPU de Apple silicon y ONNX Runtime sobre CPU en el resto de plataformas.

El modelo resuelve segmentación dicotómica de imágenes de alta resolución, es decir, la separación binaria entre primer plano y fondo. Dada una imagen RGB de 1024x1024, devuelve los logits del primer plano a la misma resolución, que el llamante convierte en máscara mediante sigmoide y reescalado. Es relevante para pipelines de eliminación de fondos, recorte automático y generación de máscaras en aplicaciones de escritorio y servidor, especialmente en entornos Rust donde no se quiere depender de PyTorch.

El repositorio ocupa 0,3 GB e incluye dos artefactos: pesos en float16 para MLX (unos 89 MB) y un grafo ONNX en float32 con opset 17 (unos 183 MB). La licencia es MIT, heredada del modelo base, y no se declaran idiomas soportados porque la tarea es puramente visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet_lite (Swin Transformer con referencias bilaterales y convoluciones deformables) |
| Parametros totales | no disponible (repo de 0,3 GB; pesos MLX float16 de 89.226.150 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 1024x1024 píxeles) |
| Tipos de cuantizacion | float16 (MLX) y float32 (ONNX); no se distribuyen cuantizaciones int8/int4 |
| Idiomas soportados | no disponible (tarea de segmentación de imagen, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) y ONNX (opset 17) |

## Arquitectura y entrenamiento

La red es la de BiRefNet_lite, una variante ligera de BiRefNet basada en un backbone Swin Transformer con módulos de referencia bilateral que combinan características de alta y baja resolución para producir una segmentación dicotómica de alta calidad. La conversión preserva la topología: se pliegan las batch norm en las convoluciones, se eliminan las cabezas de supervisión multi-escala y de predicción de gradientes usadas solo en entrenamiento, se reorganiza el sesgo de posición relativa de cada bloque Swin en forma (heads, 49, 49) y se reordena la última convolución 1x1 alrededor del último upsampling, operación exacta por ser lineal. Las convoluciones deformables del ONNX se expresan como gathers y productos matriciales, de modo que no requieren operadores personalizados.

No se aportan datos sobre el entrenamiento original en esta información: no se indica el número de tokens, la composición del dataset ni si hubo RLHF o DPO (procedimientos que, por otra parte, no aplican a un modelo de segmentación). La validación de la conversión sí está documentada: el script `conversion/convert.py` reconstruye la red solo a partir de los pesos convertidos y la compara con el modelo de los autores en cuatro imágenes de prueba, con logits dentro de 1e-3; la salida de ONNX Runtime queda dentro de 1,2e-3 del original, y el motor MLX en float16 sobre GPU Apple M5 coloca como máximo 22 de los 1.048.576 píxeles al otro lado del umbral 0,5.

## Capacidades

- Segmentación dicotómica de primer plano a 1024x1024 píxeles, con salida de logits a la misma resolución.
- Eliminación de fondo y generación de máscaras binarias tras aplicar sigmoide y umbral.
- Preprocesado definido: normalización con media y desviación de ImageNet (`(x/255 - [0.485, 0.456, 0.406]) / [0.229, 0.224, 0.225]`).
- Inferencia en dos motores: MLX sobre GPU de Apple silicon y ONNX Runtime sobre CPU.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües, de texto, audio ni modo de razonamiento.
- El reescalado de la imagen de entrada (bilineal de Pillow) y de la máscara de salida (sigmoide, x255, bicúbico de Pillow) corre a cargo del llamante.

## Casos de uso

- Eliminación de fondos en aplicaciones de escritorio: integrar el ONNX en una app nativa y procesar imágenes de usuario a 1024x1024 sin depender de Python ni de GPU dedicada.
- Procesado por lotes en servidor: usar ONNX Runtime en CPU para recortar productos de catálogo y generar máscaras de primer plano de forma determinista.
- Edición fotográfica en macOS: emplear los pesos MLX en float16 para acelerar el recorte sobre GPU de Apple silicon en herramientas de retoque.
- Generación de máscaras para pipelines de composición: producir la máscara binaria y reescalarla al tamaño original para usarla como canal alfa en el montaje.
- Preprocesado para otros modelos visuales: aislar el sujeto antes de pasarlo a un clasificador o a un modelo de generación, reduciendo el ruido de fondo.
- Automatización de flujos de trabajo en Rust: al estar empaquetado para la crate `mask-foreground`, encaja en servicios y CLIs escritos en Rust sin capa de interoperabilidad con PyTorch.
- Extracción de recortes en herramientas de diseño: separar el objeto principal de una imagen de alta resolución para reutilizarlo en maquetas y presentaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la fidelidad de la conversión (logits dentro de 1e-3 respecto al modelo original, 1,2e-3 en ONNX Runtime y un máximo de 22 píxeles discrepantes en MLX float16 sobre GPU Apple M5), no métricas de calidad de segmentación como IoU, F-measure o MAE.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los pesos MLX en float16 ocupan unos 89 MB y el grafo ONNX en float32 unos 183 MB, a lo que hay que sumar las activaciones de una entrada de 1024x1024.
- GPU recomendadas: GPU de Apple silicon para la ruta MLX; para ONNX Runtime basta CPU, sin requisito de GPU indicado.
- Cabe en GPU de consumo: sí, por el tamaño reducido de los pesos, aunque no se detallan modelos concretos de NVIDIA o AMD.
- Opciones de despliegue: MLX (Apple silicon) y ONNX Runtime (CPU); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; solo se cita una prueba cualitativa en GPU Apple M5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mask-foreground (esta ficha) | no disponible | 1024x1024 | MIT | safetensors (MLX), ONNX | Conversión de BiRefNet_lite para Rust |
| ZhengPeng7/BiRefNet_lite | no disponible | 1024x1024 | MIT | safetensors (PyTorch) | Modelo base original, requiere PyTorch |
| ZhengPeng7/BiRefNet | no disponible | 1024x1024 | MIT | safetensors (PyTorch) | Variante completa, más pesada que la lite |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en segmentación de primer plano; no genera texto, código ni razonamiento.
- Entrada fija de 1024x1024: cualquier imagen debe redimensionarse antes, lo que puede degradar detalles finos en originales muy grandes o muy pequeños.
- El reescalado de entrada y de salida no está incluido en los artefactos; una implementación incorrecta del llamante altera la máscara.
- No se documentan sesgos concretos, pero al derivar de un modelo entrenado con datos no especificados puede fallar en dominios alejados de la distribución de entrenamiento.
- Riesgo de alucinación no aplica en el sentido textual, pero sí de máscaras incorrectas en imágenes ambiguas o con primer plano mal definido.
- Licencia MIT: permite uso comercial, pero conviene conservar el aviso de copyright de los autores originales.
- La fidelidad de la conversión está verificada solo en cuatro imágenes de prueba; no hay garantía formal sobre el resto de entradas.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que carece de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/octamap/mask-foreground
- Modelo base: https://huggingface.co/ZhengPeng7/BiRefNet_lite
- Repositorio del modelo original: https://github.com/ZhengPeng7/BiRefNet
- Paper: Zheng, Gao, Fan, Liu, Laaksonen, Ouyang, Sebe, *Bilateral Reference for High-Resolution Dichotomous Image Segmentation*, CAAI AIR 2024 (no se proporciona URL directa en la información disponible)
