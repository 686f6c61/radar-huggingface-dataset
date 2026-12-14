# nthpaul/Inkling-2-Mini-Rewire

## Resumen

Inkling-2-Mini Rewire es un ajuste fino (finetune) del modelo thinkingmachines/Inkling-2-Mini, desarrollado por nthpaul para la competición White Circle Halo en la categoría de post-entrenamiento. El modelo está especializado en una tarea muy concreta de robótica: escribir código NumPy que adapte un controlador neuronal existente a una nueva interfaz de motor y sensores en simulación. El resultado esperado define una función `edit(weights)` que un evaluador independiente ejecuta para comprobar si las órdenes articulares se preservan sobre secuencias de medidas simuladas.

El modelo parte de la base Inkling-2-Mini y se entrena mediante LoRA sobre las capas de atención con el framework Halo 1.3.1, usando 630 ejemplos sintéticos resueltos. La innovación principal no es arquitectónica sino de comportamiento: reduce drásticamente la longitud de las respuestas generadas (de una media de 21.421 tokens a 1.904 con el mismo límite de 32.000) y mejora la tasa de acierto en la tarea objetivo en unos 10 puntos porcentuales.

Es relevante ahora porque documenta un caso extremo de especialización mediante fine-tuning ligero (15,4 millones de parámetros entrenables) sobre un modelo base, con un análisis honesto de los compromisos: la mejora en la tarea específica viene acompañada de un deterioro en instrucciones generales, matemáticas y detección de fallos. El checkpoint es de acceso abierto bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos expertos empaquetados (modelo base Inkling-2-Mini); ajuste LoRA sobre atención |
| Parametros totales | no disponible (alcance del recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.000 tokens en evaluación principal; 4.096 tokens en prueba separada |
| Tipos de cuantizacion | 8-bit (modelopt); no se detallan otras variantes |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Inkling-2-Mini, que conserva los pesos expertos empaquetados y el tokenizador original. El ajuste se realizó con LoRA sobre las capas de atención, con rango 32 y parámetro de escala 64, sumando 15.433.728 parámetros entrenables. Se entrenó sobre 630 ejemplos sintéticos trabajados del dataset nthpaul/inkling-2-mini-rewire, donde cada respuesta define una función de conversión antes de rellenar una tabla de ajustes de motor; el código pliega esa conversión en las capas de entrada y salida originales.

El entrenamiento usó una única Modal H200, semilla 0, packs de 8.192 tokens con acumulación sobre cuatro packs, seis pasos de calentamiento y un schedule coseno con tasa pico de 0,0001. El checkpoint seleccionado corresponde al paso 237 tras 3 pasadas completas. La receta está en agentmimic_tasks/configs/mini-transfer-sft.yaml en la revisión c5e994766e743c4ee7b57c1c38c554818737b991. El merge en streaming de Halo integró la actualización en la release: de los 1.244 tensores almacenados, solo cambiaron los 120 tensores de atención objetivo. No incluye los pesos opcionales de decodificación especulativa.

## Capacidades

- Generación de código NumPy para adaptar controladores neuronales a nuevas interfaces de motor y sensores.
- Definición de funciones `edit(weights)` que transforman pesos de red preservando órdenes articulares.
- Razonamiento estructurado sobre manuales de hardware (surgery_hw_prompt.py) para extraer especificaciones de conversión.
- Comprensión de tablas de ajustes de motor y su plegado en capas de entrada y salida.
- Capacidad matemática residual: 3.778/3.957 en los dos grupos de GSM8K evaluados.
- Razonamiento de sentido común residual: 287/300 en ARC-Challenge (primeras 100 preguntas).
- Seguimiento de instrucciones estricto limitado: 1.344/1.623 en IFEval estricto.
- Capacidades multilingües: solo inglés declarado.
- No se documenta soporte de tool calling, function calling ni modo thinking explícito más allá del razonamiento interno consumido en tokens.

## Casos de uso

- Adaptación de controladores en simulación robótica: el modelo genera código que reasigna pesos de una red neuronal para que un controlador existente funcione con un nuevo esquema de motores y sensores, útil en pipelines de transferencia sim-to-sim antes de tocar hardware.
- Generación automática de capas de compatibilidad en firmware: dado un manual de hardware, produce funciones de conversión que se pueden revisar y portar a código de producción tras validación humana.
- Pruebas de regresión de interfaces de control: el código generado permite comparar órdenes articulares predichas frente a las esperadas en secuencias simuladas, integrable en CI para detectar roturas de compatibilidad.
- Investigación en post-entrenamiento especializado: sirve como caso de estudio reproducible de cómo un LoRA de 15,4 M de parámetros altera el comportamiento de un modelo mayor en una tarea estrecha.
- Evaluación de robustez frente a variaciones de formato: el checkpoint documenta su fallo al invertir filas de ángulos, lo que lo convierte en referencia para estudiar sensibilidad al orden de datos tabulares.
- Docencia y reproducción de recetas: la configuración y el dataset públicos permiten reproducir el entrenamiento en una sola H200 y analizar los compromisos entre especialización y capacidades generales.
- No adecuado como asistente general: su uso en atención al cliente, generación de código general o monitorización de fallos no está respaldado por los resultados (48/216 en identificación de fallos frente a 168/216 del base).

## Benchmarks y rendimiento

| Prueba | Inkling-2-Mini | Rewire |
|---|---:|---:|
| Órdenes articulares coincidentes en 60 manuales G1 | 119/180 | 137/180 |
| Nuevas muestras, mismos manuales y semillas | 117/180 | 143/180 |
| Mismo cableado, frases por puerto y filas de ángulo en orden inverso | 112/180 | 0/180 |
| Caminatas exitosas de diez segundos (intentos principales) | 146/180 | 137/180 |
| Órdenes coincidentes en 60 manuales nuevos, 4.096 tokens | 0/180 | 139/180 |
| GSM8K, primeras 200 preguntas | 582/600 | 566/600 |
| GSM8K, 1.119 preguntas restantes | 3.253/3.357 | 3.212/3.357 |
| ARC-Challenge, primeras 100 preguntas | 288/300 | 287/300 |
| IFEval estricto, 541 preguntas | 1.465/1.623 | 1.344/1.623 |
| Identificación de fallo oculto o caso sano desde log corto | 168/216 | 48/216 |

Cada recuento incluye tres muestras por problema. La ganancia principal fue de 10 puntos porcentuales, con intervalo pareado del 95 % de −1,7 a +21,7 puntos por manuales completos. Las caminatas exitosas cayeron 5 puntos (intervalo −15 a +5). La caída en IFEval estricto fue de 7,46 puntos porcentuales. En el experimento separado con 60 manuales nuevos a 4.096 tokens, el modelo pasó 140/180 con filas de ángulo en orden y 0/180 al invertirlas; con frases de motor pasó 19/180 en orden normal y 0/180 en inverso.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repo es de 19,6 GB en safetensors de 8 bits, lo que orienta a un despliegue en GPU de gama alta, pero no se confirma el tamaño real del modelo.
- GPU recomendadas: H200 para la evaluación oficial con la imagen Halo 1.3.1 (vLLM 0.34.0rc1.dev1133-1.3.1).
- GPU de consumo: no confirmado; el formato de 8 bits y el tamaño del repo sugieren que no cabe en GPU de consumo típicas, pero no se dispone de dato verificado.
- Despliegue: vLLM mediante la imagen public.ecr.aws/whitecircle/halo:vllm-0.34.0rc1.dev1133-1.3.1; no se documentan opciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se documenta que el modelo base generaba 21.421 tokens por intento y el ajustado 1.904 con el mismo límite de 32.000, lo que reduce el coste de inferencia en la tarea objetivo.
- Requisito de seguridad: ejecutar el código generado solo en contenedor desechable sin red ni credenciales; nunca en un robot ni en un sistema de confianza.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini Rewire | no disponible (15,4 M entrenables vía LoRA) | 32.000 / 4.096 tokens | Adaptación de controladores | Apache 2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini | no disponible | 32.000 tokens | Base generalista | no disponible en la información | Hugging Face |
| Modelos comparables de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos de la competición Halo ni de alternativas equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: el ajuste degrada capacidades generales; la caída en IFEval estricto es de 7,46 puntos porcentuales y la identificación de fallos cae de 168/216 a 48/216.
- Sensibilidad al orden de datos: con filas de ángulo invertidas el modelo pasa de 140/180 a 0/180; con frases de motor, de 19/180 a 0/180.
- Dependencia de esquema: entrenamiento y evaluación comparten esquema, convenciones de interfaz y solución general, lo que limita la generalización a especificaciones estructuradas distintas.
- Alucinación y código inválido: las ediciones inválidas cuentan como fallo en ambas métricas; el modelo puede generar código que no supera las comprobaciones ejecutables.
- Riesgo de seguridad: el código generado no debe ejecutarse en hardware físico ni en sistemas de confianza; solo en contenedores aislados sin red.
- Cobertura de hardware: no se ha probado en hardware físico ni con daño mecánico no modelado.
- Idioma: solo inglés declarado; no hay soporte multilingüe documentado.
- Uso comercial: permitido por Apache 2.0, pero la utilidad práctica fuera de la tarea de conversión no está respaldada por los resultados.
- Monitor de fallos: el monitor online independiente es un experimento de simulación separado; el modelo de lenguaje no se ejecuta dentro del controlador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nthpaul/Inkling-2-Mini-Rewire
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/5703cc202c340ac1bfcaa761345d5fd4cfc1d21c
- Dataset de entrenamiento: https://huggingface.co/datasets/nthpaul/inkling-2-mini-rewire
- Dataset de seguimiento: https://huggingface.co/datasets/nthpaul/inkling-2-mini-rewire-by-name
- Framework Halo: https://github.com/whitecircle/halo
- Estudio interactivo: https://huggingface.co/spaces/nthpaul/rewire
