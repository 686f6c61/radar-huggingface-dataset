# zengarden/tinyexp-tinyvlm

## Resumen

TinyVLM es un modelo vision-language de caracter didactico desarrollado por zengarden en el marco del proyecto TinyExp (HKUST-SAIL). Con 131.430 parametros entrenables, su proposito no es resolver tareas de vision general, sino demostrar de forma verificable si el modelo realmente mira la imagen o aprende atajos. Tres convoluciones transforman una imagen RGB de 32x32 en cuatro tokens visuales, y un transformer causal de dos bloques genera un color, una forma y una descripcion (caption) a partir de tres prompts separados.

El modelo emplea un vocabulario fijo de 22 tokens y esta entrenado exclusivamente sobre imagenes sinteticas de formas geometricas con colores. No soporta fotografias naturales ni preguntas en lenguaje libre. Su relevancia actual es metodologica: sirve como banco de pruebas reproducible para estudiar generalizacion, dependencia del contexto visual y comportamiento ante entradas fuera de distribucion en modelos multimodales diminutos.

Los pesos se distribuyen en formato safetensors (FP32, sin estado del optimizador) bajo licencia MIT, con un coste de computo minimo que permite entrenar e inferir en CPU con dos hilos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de 2 bloques con codificador convolucional (3 convoluciones) para imagenes 32x32 RGB |
| Parametros totales | 131.430 entrenables (131.654 segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (vocabulario fijo de 22 tokens; secuencias muy cortas) |
| Tipos de cuantizacion | No disponible (pesos en FP32) |
| Idiomas soportados | Ingles (vocabulario cerrado de 22 tokens, no es lenguaje natural abierto) |
| Licencia | MIT |
| Formato de pesos | safetensors (state dict FP32 con buffers de batch normalization) |

## Arquitectura y entrenamiento

La arquitectura combina un codificador visual convolucional de tres capas que comprime una imagen RGB de 32x32 pixeles en cuatro tokens visuales, seguido de un transformer causal de dos bloques que procesa esos tokens junto con los prompts de texto. El modelo responde a tres prompts independientes generando, respectivamente, un color, una forma y un caption. El vocabulario esta restringido a 22 tokens, lo que elimina la generacion de lenguaje abierto y limita la salida a combinaciones predefinidas.

El entrenamiento se realizo integramente desde cero, sin componentes preentrenados, sobre imagenes sinteticas generadas localmente. Se usaron 24 de las 30 combinaciones color-forma, con brillo, posicion y tamano aleatorizados; las seis combinaciones retenidas para evaluacion fueron triangulo azul, circulo rojo, cuadrado verde, rombo naranja, cruz morada y triangulo amarillo. La receta por defecto emplea semilla 42, 1.000 actualizaciones, optimizador AdamW, tasa de aprendizaje 0,003, dos hilos de CPU y PyTorch 2.13.0. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto restringida a un vocabulario cerrado de 22 tokens (colores, formas, tokens de prompt y token de fin de secuencia).
- Respuesta a tres prompts separados: color, forma y caption.
- Procesamiento de imagenes sinteticas de 32x32 RGB con formas geometricas sobre fondo claro.
- Capacidad de generalizacion dentro de la tarea sintetica: 99,5% de coincidencia exacta de caption con la imagen correcta en 192 imagenes retenidas.
- Sensibilidad demostrada al contenido visual: 4,7% de acierto al barajar las imagenes manteniendo fija la clave de respuestas, y 0% con imagenes en blanco o sin entrada visual.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No soporta vision de fotografias naturales ni preguntas en lenguaje libre.

## Casos de uso

- Docencia en vision-language: el modelo permite mostrar en clase, con un coste de computo minimo, como un sistema multimodal puede aprender a depender de la imagen o, por el contrario, a explotar atajos del dataset. Los resultados con imagenes barajadas y en blanco sirven como demostracion practica de evaluacion de fidelidad visual.
- Experimentos de reproducibilidad en investigacion: al entrenarse en CPU en 1.000 actualizaciones con semilla fija, cualquier investigador puede replicar el pipeline completo y comparar variaciones de arquitectura o receta sin necesidad de GPU.
- Pruebas de regresion de infraestructura de entrenamiento: el modelo actua como caso de prueba rapido para validar instalaciones de PyTorch, safetensors y el paquete TinyExp, asi como la exportacion de checkpoints.
- Evaluacion de sesgos de dataset: las seis combinaciones color-forma retenidas permiten estudiar sistematicamente que ocurre cuando el modelo se enfrenta a pares no vistos durante el entrenamiento, un fenomeno analogo al de los modelos grandes con datos fuera de distribucion.
- Prototipado de pipelines de VQA sintetica: sirve como punto de partida para construir clasificadores o generadores de atributos sobre imagenes controladas antes de escalar a modelos mayores.
- Demostracion interactiva en navegador: el playground del proyecto permite al usuario comprobar en tiempo real como el modelo responde a formas centradas o parcialmente ocultas, lo que ilustra la diferencia entre el conjunto de evaluacion y sondas adicionales.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Coincidencia exacta de caption (imagen correcta, 192 imagenes retenidas) | 99,5% |
| Coincidencia exacta de caption con imagenes barajadas (clave fija) | 4,7% |
| Coincidencia con imagenes en blanco o sin entrada visual | 0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, VQAv2 u otros) en la informacion disponible. Las cifras anteriores describen generalizacion dentro de una unica tarea sintetica y no vision o razonamiento general.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en FP32 (131.654 parametros), sin necesidad de GPU.
- GPU recomendadas: no aplica; el modelo esta disenado para ejecutarse en CPU.
- Cabe en cualquier GPU consumer y en CPU con dos hilos, segun la receta de entrenamiento del autor.
- Opciones de despliegue: carga directa con PyTorch y safetensors mediante el paquete TinyExp; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; el coste de computo es despreciable por el tamano del modelo.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (VLM didacticos de parametros minimos con vocabulario cerrado). Los VLM de referencia habituales (por ejemplo, familias de cientos de millones a miles de millones de parametros) no son comparables en escala, proposito ni regimen de entrenamiento.

## Limitaciones y advertencias

- El modelo solo entiende imagenes sinteticas de 32x32 con formas geometricas; no procesa fotografias naturales.
- El vocabulario de 22 tokens impide generar lenguaje abierto o responder preguntas libres.
- Los resultados de evaluacion (99,5% de acierto) describen generalizacion dentro de una tarea sintetica concreta y no deben interpretarse como capacidad de vision o razonamiento general.
- Las puntuaciones varian entre ejecuciones y entornos, segun advierte el propio autor.
- El conjunto de evaluacion y las sondas del playground (formas centradas o parcialmente ocultas) son distintos, por lo que los resultados del playground no son comparables con las cifras publicadas.
- La licencia MIT permite uso comercial, pero el modelo carece de utilidad practica fuera de contextos educativos o de investigacion metodologica.
- Riesgo de alucinacion: no aplica en el sentido habitual, ya que la salida esta restringida a un vocabulario cerrado; el riesgo relevante es el sesgo hacia combinaciones vistas en entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/zengarden/tinyexp-tinyvlm
- Playground: https://hkust-sail.github.io/tinyexp/play/tiny-vlm/
- Receta de entrenamiento: https://github.com/HKUST-SAIL/tinyexp/blob/4e72db723ffa7aaeba0b232a143f7702aaf08200/tinyexp/examples/vision_language/tiny_vlm_exp.py
- Tutorial: https://hkust-sail.github.io/tinyexp/experiments/vision-language/tiny_vlm/
- Colab: https://colab.research.google.com/github/HKUST-SAIL/tinyexp/blob/dev/notebooks/tiny_vlm.ipynb
- Instalacion del paquete TinyExp: https://hkust-sail.github.io/tinyexp/getting-started/#from-source
