# PollikLabs/PollikAI-1.2

## Resumen

PollikAI 1.2 es un modelo de lenguaje conversacional en inglés desarrollado por PollikLabs, publicado el 30 de diciembre de 2026. Se trata de un modelo experimental de 97.645.706 parámetros con una ventana de contexto de 1.024 tokens, distribuido en formato safetensors bajo licencia MIT y con código de modelado propio (`custom_code`). Su interés radica en que es un ejemplo de iteración incremental sobre una arquitectura pequeña: añade al backbone congelado de la versión 1.1 una red residual aprendida tras la normalización RMS final, con 108.938 parámetros adicionales que se ejecutan durante la inferencia.

El modelo está orientado a generación de texto y conversación multi-turno en inglés, con una ventana de contexto muy reducida (1.024 tokens) que limita las tareas de recuperación de memoria a corto plazo. La model card publica una comparativa cerrada frente a PollikAI 1.1 en siete tareas de evaluación de opción múltiple y en un conjunto de pruebas conversacionales internas, con una media macro que sube de 47,48 % a 48,56 % (+1,08 puntos porcentuales).

Es relevante ahora porque ilustra un caso de "mejora parcial": gana en seis de siete tareas de benchmark de comprensión, reduce la repetición, pero empeora de forma notable en seguimiento de instrucciones, memoria conversacional y recall de contexto, además de introducir más casos de fabricación de información ausente (3/30 frente a 0/30 en la prueba de color no especificado). El propio autor lo recomienda solo para experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con `custom_code` (modeling_pollik.py), backbone congelado de la versión 1.1 más red residual aprendida tras la normalización RMS final |
| Parametros totales | 97.645.706 (backbone 1.2 congelado de 97.536.768 + 108.938 parámetros de la red residual, según la diferencia declarada en la model card) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | FP32 (evaluación principal en la model card); variantes GGUF y de navegador mencionadas sin especificar los tipos concretos (no disponible) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (+ archivo de modelado Python propio, requirements.txt y example.py) |

## Arquitectura y entrenamiento

La model card describe un modelo de 97.645.706 parámetros cuya construcción principal es un backbone congelado de la versión 1.2 (el texto indica que la red residual añade 108.938 parámetros "sobre el backbone congelado 1.1". La documentación no detalla el número de capas, dimensiones de atención, cabezas, función de activación, tipo de posición ni si usa decodificación especulativa o atención lineal. Tampoco se especifican los datos de entrenamiento: no se publica el número de tokens, la composición del corpus, ni si hubo RLHF, DPO o ajuste supervisado.

El único elemento técnico explícito es la red residual aprendida tras la normalización RMS final, que se ejecuta durante la inferencia y que se añadió en la versión 1.2 sobre el backbone congelado de 1.1. El ejemplo de ejecución local usa `trust_remote_code=True` y requiere revisar `modeling_pollik.py` antes de ejecutar, lo cual indica que la arquitectura no es estándar de `transformers`. La model card menciona también variantes cuantizadas (GGUF y de navegador) evaluadas por separado en comprobaciones pequeñas de conversión y chat, sin resultados completos disponibles.

## Capacidades

- Generación de texto y conversación en inglés, con gestión de estado de conversación mediante comandos `/reset` y `/exit` en el ejemplo local.
- Resolución de tareas de conocimiento y razonamiento lingüístico de opción múltiple: ARC-Challenge, ARC-Easy, PIQA, Social IQA, SciQ, SWAG y HellaSwag.
- Memoria conversacional a corto plazo dentro de una ventana de 1.024 tokens, incluyendo inserción y actualización de datos en el contexto.
- Correspondencia a preguntas de actualización de datos ("recalled an updated color" 30/30 en la versión 1.2).
- Aritmética elemental y preguntas con trampa, con resultados mixtos y muestra pequeña (ver benchmarks).
- Aparición de "etiquetas think" no consta en la información disponible: no se documenta modo de razonamiento explícito.
- Soporte de tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Evaluación de arquitecturas "degelación + adaptador residual" en investigación: el modelo permite reproducir el experimento de congelar un backbone de ~97 M de parámetros y añadir una red residual de 108.938 parámetros tras la normalización RMS final, midiendo el impacto en siete tareas de opción múltiple. Es adecuado porque la model card publica las puntuaciones comparadas con la versión 1.1 y el `scores.csv` en bruto.
- Estudio de cambios de comportamiento entre versiones: sirve para analizar fenómenos de regresión al mejorar un modelo pequeño (por ejemplo, la caída de Instruction500 de 148/500 a 62/500 o de Context recall de 27/72 a 8/72), con las pruebas reutilizadas durante el desarrollo como conjunto de diagnóstico.
- Chat de propósito general en inglés dentro de contextos muy cortos: la ventana de 1.024 tokens es suficiente para asistentes de intercambio breve (pregunta-respuesta o conversación de pocos turnos) sin necesidad de herramientas externas de búsqueda.
- Punto de partida para fine-tuning académico en modelos <100 M de parámetros: con licencia MIT y ~0,4 GB de repo, es viable entrenarlo y ajustarlo con recursos modestos, por ejemplo para estudiar efectos de DPO o instrucción con recursos limitados.
- Prototipado y depuración de cuantizaciones GGUF y variantes de navegador: el autor menciona variantes cuantizadas y de navegador evaluadas con comprobaciones de chat y conversión, lo que sirve como caso de prueba pequeño para validar pipelines de conversión.
- Ejecución local como linea base "pequeña" en benchmarks de opción múltiple: útil para reproducir métricas `acc` y `acc_norm` con una muestra de 38.388 preguntas (macro media) y comparar contra modelos de tamaño equiparable antes de invertir en modelos mayores.

## Benchmarks y rendimiento

Resultados en FP32 published en la model card (comparativa PollikAI 1.1 vs 1.2, muestra total de 38.388 preguntas):

| Tarea | Métrica | Preguntas | 1.1 | 1.2 | Cambio (pp) |
|---|---|---:|---:|---:|---:|
| ARC-Challenge | acc_norm | 1.172 | 24,74 % | 25,51 % | +0,77 |
| PIQA | acc | 1.838 | 61,92 % | 64,15 % | +2,23 |
| ARC-Easy | acc | 2.376 | 47,69 % | 50,34 % | +2,65 |
| Social IQA | acc | 1.954 | 38,64 % | 38,89 % | +0,26 |
| SciQ | acc | 1.000 | 77,90 % | 77,80 % | −0,10 |
| SWAG | acc_norm | 20.006 | 49,36 % | 50,73 % | +1,37 |
| HellaSwag | acc_norm | 10.042 | 32,12 % | 32,50 % | +0,39 |
| Macro media | Pesos iguales | 38.388 | 47,48 % | 48,56 % | +1,08 |

Resultados de las pruebas internas de conversación (0.1 vs 1.2, reutilizadas en desarrollo, con advertencia del autor de que pueden sobrestimar el rendimiento en conversaciones nuevas):

| Prueba | 1.1 | 1.2 |
|---|---:|---:|
| Instruction500 | 148/500 | 62/500 |
| PollikChat scored items | 183/625 | 113/625 |
| Conversation memory (subconjunto PollikChat) | 83/150 | 60/150 |
| Context recall | 27/72 | 8/72 |
| Repetition flags (menor es mejor) | 67/375 | 16/375 |
| Guessed an unspecified color (menor es mejor) | 0/30 | 3/30 |
| Acknowledged missing color information | 30/30 | 23/30 |
| Recalled a supplied color | 30/30 | 30/30 |
| Recalled an updated color | 30/30 | 30/30 |

Resultados en las "Sulat review prompts" (n muestras pequeña):

| Prueba | 1.1 | 1.2 |
|---|---:|---:|
| Memory | 36/40 | 37/40 |
| Immediate recall | 18/20 | 19/20 |
| Recall after two questions | 18/20 | 18/20 |
| Additional memory | 8/10 | 9/10 |
| Facts | 7/12 | 8/12 |
| Arithmetic | 5/10 | 3/10 |
| Instructions | 2/10 | 2/10 |
| Trick questions | 0/6 | 4/6 |
| Loops (menor es mejor) | 2/30 | 0/30 |

Las variantes GGUF y de navegador se evaluaron por separado en pequeñas comprobaciones de conversión y chat; sus resultados en la suite completa no están disponibles. No se han publicado resultados de benchmarks de terceros en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 97.645.706 parámetros, en FP32 el modelo ocupa aproximadamente 0,39 GB solo en pesos (390 MB, considerado 4 bytes por parámetro); en BF16/FP16 el peso sería de ~0,195 GB y en cuantizaciones de 8 bits o 4 bits, ~0,10 GB y ~0,05 GB respectivamente, antes de añadir activaciones y caché KV. Los valores de cuantización son estimaciones, no están publicados en la model card.
- GPU recomendadas: no disponible (la model card no lista GPU). Por tamaño, cualquier GPU con al menos 1-2 GB de memoria libre sería suficiente, incluidas iGPU y CPU.
- Cabida en GPU de consumo: sí, en cualquier GPU de consumo actual (por ejemplo RTX 3060, RTX 4060, RTX 4090) y en CPUs modernas, dado el tamaño del repositorio de ~0,4 GB.
- Opciones de despliegue: el ejemplo local usa `transformers` con `trust_remote_code=True`, `requirements.txt` y `example.py` en Python 3.11. El autor menciona variantes GGUF (lo que sugiere compatibilidad con llama.cpp) y variantes de navegador, sin detallar el procedimiento. No se documenta vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. No hay mediciones publicadas de tokens por segundo ni de latencia. Las puntuaciones de las pruebas conversacionales no pueden convertirse en estimaciones de throughput.

## Comparativa con modelos similares

No hay comparativas externas publicadas en la información disponible. La única comparación directa es frente al propio PollikAI 1.1, del mismo autor:

| Modelo | Parámetros | Contexto | Macro media (7 tareas) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| PollikAI 1.1 | 97.536.768 (según diferencia declarada) | no disponible (el 1.2 indica 1.024 tokens) | 47,48 % | MIT | Hugging Face (PollikLabs/PollikAI-1.1) |
| PollikAI 1.2 | 97.645.706 | 1.024 tokens | 48,56 % |

No se dispone de datos verificados sobre modelos comparables del mismo tamaño y tarea (no disponible). El autor no ofrece comparaciones con modelos externos.

## Limitaciones y advertencias

- El propio autor indica que el modelo puede inventar detalles, olvidar correcciones, repetirse y dar respuestas incorrectas; recomienda su uso solo para experimentos.
- Las pruebas internas de conversación se reutilizaron durante el desarrollo y la selección de checkpoints, por lo que pueden sobrestimar el rendimiento en conversaciones nuevas.
- Regresiones claras frente a la versión 1.1 en seguimiento de instrucciones (62/500 frente a 148/500), items puntuados de PollikChat (113/625 frente a 183/625), memoria conversacional (60/150 frente a 83/150) y recall de contexto (8/72 frente a 27/72).
- Aumento de la fabricación de información ausente: 3/30 respuestas que adivinaron un color no especificado (frente a 0/30 en 1.1) y 23/30 reconocimientos de información ausente (frente a 30/30). La model card advierte de que estas pruebas cubren un tipo muy estrecho de afirmación no respaldada.
- Las banderas de repetición (16/375 frente a 67/375) pueden disminuir simplemente porque la respuesta queda incompleta.
- Ventana de contexto muy reducida (1.024 tokens): insuficiente para documentos largos, RAG con contexto extenso o conversaciones de muchos turnos.
- Solo inglés: no hay soporte multilingüe documentado.
- Resultados de benchmarks de opción múltiple moderados: macro media de 48,56 %, con HellaSwag en 32,50 % y Social IQA en 38,89 %.
- Requiere `trust_remote_code=True` y revisión manual de `modeling_pollik.py` antes de ejecutar; esto implica ejecutar código del autor en el entorno local.
- La model card afirma que la arquitectura usa una red residual añadida al backbone congelado de 1.1; la redacción es ambigua respecto a si el backbone es 1.2 o 1.1, y no se detallan capas ni dimensiones.
- Licencia MIT: permite uso comercial, pero la documentación no especifica si existen restricciones adicionales para modelos derivados ni para datos de entrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación de terceros ni trauma de issues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PollikLabs/PollikAI-1.2
- Versión anterior: https://huggingface.co/PollikLabs/PollikAI-1.1
- Resultados en bruto (scores.csv): https://huggingface.co/PollikLabs/PollikAI-1.2/blob/main/scores.csv
- Artículo Sulat review: https://news.sulat.com/2026/12/30/pollikai/
- Paper: no disponible
- Blog técnico del autor: no disponible
- Repositorio de código: no disponible
- Demo: no disponible
