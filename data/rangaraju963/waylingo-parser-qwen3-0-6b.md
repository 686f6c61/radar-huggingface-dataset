# rangaraju963/waylingo-parser-qwen3-0.6b

## Resumen

waylingo-parser-qwen3-0.6b es un modelo de lenguaje de 596 millones de parámetros obtenido por ajuste fino (LoRA) de Qwen/Qwen3-0.6B, desarrollado por el usuario rangaraju963. Su única tarea es convertir una petición de viaje en lenguaje natural en el plan JSON que consume Waylingo, una librería open source que planifica rutas con paradas a partir de una sola frase. No es un navegador ni un modelo de propósito general: actúa como parser determinista de intenciones, extrayendo destino, paradas, categorías y anclas temporales o de distancia.

El modelo resuelve un problema acotado pero recurrente en aplicaciones de movilidad: transformar texto libre ("llévame a Branmont, café en 20 minutos") en una estructura JSON validable por un compilador de planes. Al ejecutarse localmente, sin clave de API y sin coste por llamada, evita enviar las peticiones del usuario a servicios externos. La arquitectura subyacente es un transformer decoder-only de Qwen3 con 28 capas, y el ajuste se realizó con MLX sobre un adaptador LoRA de rango 8.

La relevancia actual reside en su enfoque: un modelo pequeño y especializado, con salida estructurada validada por un compilador real, que cabe en un portátil y ofrece entre el 82 % y el 90 % de coincidencia exacta de plan según el conjunto de prueba. Se distribuye bajo licencia Apache 2.0 en safetensors, GGUF y adaptador LoRA en formato MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino con LoRA |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con secuencias de hasta 512 tokens) |
| Tipos de cuantizacion | bf16 (GGUF bf16 publicado); otras cuantizaciones no disponibles |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, adaptador LoRA (MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer decoder-only de 28 capas y 596 millones de parámetros. Sobre él se aplicó un adaptador LoRA de rango 8 y escala 20 en las 28 capas, entrenado con MLX. La pérdida enmascara los tokens del prompt, usa learning rate 1e-4, tamaño de lote 2, secuencias de hasta 512 tokens y 1.000 pasos, lo que supone aproximadamente 2.000 de las 44.000 filas de entrenamiento. Los checkpoints de 2.000 y 3.000 pasos obtuvieron puntuaciones inferiores.

Los datos de entrenamiento constan de 36.000 peticiones generadas por plantilla que mezclan topónimos y marcas reales e inventados, más 4.000 reescritas a lenguaje natural por Claude (incluidas dos veces). Cada etiqueta compila con el compilador de planes real de Waylingo, de modo que el objetivo de entrenamiento es siempre un plan válido. El dataset publicado elimina todas las filas que contienen calles o direcciones postales. La selección del checkpoint se hizo por precisión en un conjunto de desarrollo con lenguaje natural, 300 peticiones con lugares no vistos, direcciones y peticiones solo con destino, no por pérdida de validación.

Una particularidad técnica: la plantilla de chat del modelo base inserta un bloque de etiquetas think vacío en cada objetivo de entrenamiento, por lo que las respuestas comienzan con ese bloque vacío y el JSON debe extraerse tomando las llaves más externas. La decodificación recomendada es greedy (temperatura 0).

## Capacidades

- Generación de JSON estructurado a partir de peticiones de viaje en lenguaje natural, con destino, paradas, categorías y anclas de tipo offset (tiempo o distancia desde el origen o desde otra parada).
- Copia literal de topónimos, direcciones y marcas tal como aparecen en la petición; no inventa ubicaciones.
- Uso de categorías genéricas ("coffee", "somewhere to charge") solo cuando la petición no nombra un lugar concreto.
- Respuesta de error controlada: `{"error":"not_understood","stops":[]}` ante entradas que no son peticiones de viaje.
- Soporte de lugares guardados mediante referencias del tipo `saved:home`.
- Manejo de localización (locale) en el mensaje de usuario, aunque el modelo solo está entrenado en inglés.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito más allá del bloque think vacío heredado de la plantilla.

## Casos de uso

- Planificación de rutas con paradas en aplicaciones de movilidad: el modelo traduce "drive to Utrecht, coffee halfway" al plan JSON que Waylingo compila y envía al proveedor de mapas (TomTom o HERE), que resuelve las ubicaciones reales.
- Asistentes de navegación embebidos en el vehículo: al ejecutarse en local con llama.cpp o MLX, la petición del conductor no sale del vehículo ni requiere conectividad con servicios de terceros.
- Aplicaciones móviles con backend ligero: los 596 millones de parámetros y el GGUF bf16 permiten servir el modelo en un portátil o un servidor pequeño, con latencias de 1,1 a 1,4 s por petición en Apple Silicon.
- Preprocesado de lenguaje natural en pipelines de logística: convertir solicitudes de reparto o recogida en estructuras JSON validadas antes de pasarlas a un planificador de rutas.
- Sustitución de llamadas a APIs de LLM en productos con requisitos de privacidad: al no haber coste por llamada ni envío de texto a terceros, encaja en entornos con datos sensibles de ubicación.
- Filtrado de entradas no válidas: la respuesta de error explícita permite descartar mensajes que no son peticiones de viaje antes de invocar al proveedor de mapas.
- Integración en Waylingo con reparación automática: la librería comprueba los nombres contra el texto original, corrige erratas menores y solicita al modelo la reparación de planes inválidos, elevando la precisión respecto al uso aislado.

## Benchmarks y rendimiento

| Conjunto de prueba | Filas | Mismo plan (con Waylingo) | Modelo solo |
|---|---:|---:|---:|
| Lenguaje natural, test reservado | 150 | 82,0 % | 78,0 % |
| Lugares y marcas no vistos | 1.000 | 89,9 % | 86,5 % |
| Peticiones con dirección postal (manual, no publicado) | 10 | 8/10 | 6/10 |
| Solo destino, sin paradas (manual) | 30 | 28/30 | 26/30 |

- JSON válido en más del 99 % del conjunto de lugares no vistos.
- Latencia mediana de 1,1 a 1,4 s por petición en un portátil Apple Silicon con MLX, a temperatura 0.
- El GGUF bf16 obtiene puntuaciones equivalentes con llama.cpp a temperatura 0: 83,3 % en lenguaje natural, 90,7 % en 300 peticiones con lugares no vistos y 28/30 en solo destino.
- Advertencia del autor: los conjuntos de lenguaje natural son reescrituras por LLM de filas del conjunto no visto, y aproximadamente la mitad de las filas de test son reescrituras de peticiones usadas para elegir el checkpoint; la entrada real de usuarios puede puntuar más bajo.

## Requisitos de hardware

- VRAM estimada: el modelo en bf16 ocupa aproximadamente 1,2 GB de pesos; con overhead de inferencia, entre 2 y 3 GB de VRAM o memoria unificada.
- Cabe en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y cualquier Apple Silicon con al menos 8 GB de memoria unificada.
- GPU de datacenter (A100, H100) no necesarias para este tamaño; su uso solo tendría sentido para servir muchas réplicas en paralelo.
- Despliegue: llama.cpp (llama-server con `--jinja --temp 0`), MLX, transformers con safetensors, y cualquier servidor compatible con la API de OpenAI.
- Throughput y latencia: 1,1 a 1,4 s por petición en Apple Silicon con MLX a temperatura 0; no se han publicado datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| waylingo-parser-qwen3-0.6b | 596 M | no disponible | Parser JSON de viajes (fine-tune) | Apache 2.0 | Hugging Face (safetensors, GGUF, LoRA) |
| Qwen/Qwen3-0.6B (base) | 596 M | no disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| Qwen3-1.7B | 1.700 M | no disponible | Modelo generalista | Apache 2.0 | Hugging Face |

La comparación directa con alternativas especializadas en parsing de viajes no está disponible: no se conocen modelos públicos con la misma tarea y el mismo formato de salida validado por compilador. Frente a su modelo base, la diferencia es de especialización y formato de salida garantizado, no de capacidad general.

## Limitaciones y advertencias

- Solo inglés: aunque el prompt incluye un campo de locale, el entrenamiento y los datos son en inglés; el rendimiento en otros idiomas no está evaluado.
- No conoce ubicaciones: no geocodifica ni valida direcciones; depende de Waylingo y del proveedor de mapas para resolver los lugares.
- Rendimiento limitado con direcciones postales: 8/10 con la comprobación de nombres de Waylingo y 6/10 sin ella en el conjunto manual de 10 filas.
- Riesgo de alucinación controlado pero presente: puede introducir erratas en nombres de lugares o calles, que Waylingo corrige parcialmente; sin la librería, la precisión baja varios puntos.
- Sesgo de evaluación: parte de los conjuntos de test son reescrituras de peticiones usadas para seleccionar el checkpoint, por lo que las cifras publicadas pueden ser optimistas respecto a tráfico real.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-0.6B mantiene su propia licencia Apache 2.0, compatible.
- En producción: requiere temperatura 0 y extracción del JSON entre las llaves más externas; el bloque de etiquetas think vacío al inicio de la respuesta debe gestionarse en el cliente.
- El dataset publicado excluye filas con calles y direcciones, por lo que no es posible reproducir exactamente el entrenamiento con los datos públicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rangaraju963/waylingo-parser-qwen3-0.6b
- Dataset de entrenamiento: https://huggingface.co/datasets/rangaraju963/waylingo-parser-data
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio de Waylingo: https://github.com/Rohith295/waylingo
- Guía de inicio rápido de Waylingo: https://rohith295.github.io/waylingo/quick-start.html
