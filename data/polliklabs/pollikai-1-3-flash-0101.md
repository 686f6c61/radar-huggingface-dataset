# PollikLabs/PollikAI-1.3-Flash-0101

## Resumen

PollikAI 1.3 Flash 0101 es un modelo de lenguaje conversacional en inglés desarrollado por PollikLabs, con 97.536.768 parámetros y una ventana de contexto de 1.024 tokens. Es un ajuste fino de PollikAI 1.3 Flash (a su vez derivado de PollikAI 1.2) orientado a conversaciones cotidianas reales: mensajes muy cortos o atípicos, preguntas sobre el propio modelo, correcciones del usuario, aritmética simple y generación de código en el idioma solicitado.

La versión 0101 corresponde a la primera build de 2027 (1 de enero) y se entrenó con rondas adicionales de datos construidos a partir de los tipos de mensajes recibidos en el chat web de PollikLabs, más una ronda final para generar páginas web completas en HTML con CSS, Python y Lua. Los pesos resultantes se promediaron con los ajustes anteriores para conservar la calidad conversacional y el recuerdo de contexto.

Su relevancia radica en que demuestra mejoras sustanciales en tareas conversacionales concretas frente a la versión 1.3 Flash base (por ejemplo, 230/279 frente a 120/279 en el test de conversación cotidiana), manteniendo prácticamente intacto el rendimiento en benchmarks académicos (macro media de 49,37 % frente a 49,20 %). Es un modelo pequeño, con licencia MIT y disponible en safetensors y GGUF, pensado para despliegues locales y demos en navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estándar (implementación propia, `modeling_pollik.py`, requiere `trust_remote_code`) |
| Parametros totales | 97.536.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No especificados en la model card; existen ficheros GGUF publicados (PollikLabs/PollikAI-1.3-Flash-0101-GGUF) |
| Idiomas soportados | Inglés (etiqueta `en`); el modelo puede responder en otros idiomas solicitados (9/9 en la categoría "Other languages" del test interno) |
| Licencia | MIT |
| Formato de pesos | safetensors (también GGUF para llama.cpp) |

## Arquitectura y entrenamiento

El modelo emplea un transformer estándar, sin mecanismos de mezcla de expertos ni arquitecturas híbridas. La implementación reside en un módulo Python propio (`modeling_pollik.py`) que obliga a activar `trust_remote_code` al cargar el modelo con la librería `transformers`. El modelo base es PollikAI 1.2, sobre el que se construyó PollikAI 1.3 Flash; el checkpoint 0101 parte del estado posterior a la etapa de ajuste por preferencias de 1.3 Flash y se vuelve a ajustar con todos los datos conversacionales limpios de 1.3, parte de los datos de ajuste de 1.1 y nuevas rondas generadas a partir de plantillas que imitan mensajes reales del chat web de PollikLabs. No se copió texto de usuarios reales; los ejemplos nuevos son plantillas y se usaron conjuntos de datos públicos para el código.

Una ronda final corta enseñó al modelo a producir páginas web de un solo fichero (HTML con bloque de estilo), Python y Lua. Los pesos de las rondas finales se promediaron con los ajustes anteriores, lo que mantuvo la calidad conversacional y el recuerdo de contexto en niveles similares. No hay información disponible sobre número total de tokens vistos, composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO más allá de la mencionada etapa de ajuste por preferencias de la versión 1.3.

## Capacidades

- Generación de texto conversacional en inglés, orientada a mensajes cortos, ambiguos o inusuales.
- Comprensión y gestión de correcciones del usuario ("eso está mal", "¿estás seguro?").
- Aritmética simple y conocimiento de hechos comunes (capitales, datos básicos).
- Respuestas a preguntas sobre el propio modelo y sobre lo que conoce del usuario.
- Generación de código en el lenguaje solicitado: se probó en 24 peticiones con 17 lenguajes distintos, con 44/72 aciertos frente a 10/72 de la versión base.
- Generación de páginas web completas de un solo fichero (HTML con CSS embebido): 5/16 frente a 0/16 de la versión base.
- Recuerdo de contexto: 62/66 en pasajes nuevos con hechos ocultos entre 150 y 900 tokens de texto no relacionado, y en chats donde el hecho aparece primero.
- Capacidad multilingüe emergente limitada: 9/9 en la categoría "Other languages" del test interno, aunque el idioma principal declarado es únicamente el inglés.
- Gestión de conversación multi-turno mediante comandos `/reset` y `/exit` en el script de ejemplo.
- No se documenta soporte de tool calling ni de function calling, ni modo de razonamiento explícito (existe un modelo hermano PollikAI 1.3 Thinking con esa capacidad).

## Casos de uso

- Atención al cliente de baja latencia: el modelo puede gestionar conversaciones cortas en inglés con ventanas de hasta 1.024 tokens, con un coste computacional mínimo en hardware modesto.
- Asistente integrado en el sitio web de PollikLabs: la demo oficial en Spaces y el ajuste específico a los tipos de mensajes del chat web lo hacen directamente desplegable en ese escenario.
- Generación de páginas web de un solo fichero: con las recomendaciones de muestreo (temperatura 0,5, top-p 0,9, top-k 30, hasta 512 tokens nuevos) produce HTML con CSS completo, útil para prototipos rápidos o landings sencillas.
- Generación y corrección de código multilingüe: se entrenó explícitamente con código en el idioma que pide el usuario y alcanzó 44/72 en un test de 17 lenguajes, adecuado para snippets cortos en Python, Lua y otros.
- Aritmética sencilla y hechos comunes dentro de diálogos: útil en asistentes de consulta básica, con 23/30 en el test interno de aritmética y 26/36 en hechos comunes.
- Detección y manejo de correcciones en bucle de conversación: el modelo alcanza 18/21 en prompts de corrección, útil para interfaces de edición iterativa o asistentes que deben reconocer errores señalados por el usuario.
- Evaluación académica de modelos pequeños en inglés: disponer de resultados comparables en ARC, PIQA, SWAG y HellaSwag con un modelo MIT de menos de 100M de parámetros lo hace útil como línea base en investigación sobre modelos compactos.
- Carga y ejecución local mediante GGUF: los ficheros GGUF publicados permiten ejecutarlo con llama.cpp en CPU o GPU de consumo, adecuado para demos sin infraestructura.

## Benchmarks y rendimiento

Benchmarks zero-shot con pesos originales en precisión FP32, arnés compartido con 1.1, 1.2 y 1.3 Flash.

| Tarea | Metrica | Preguntas | 1.2 | 1.3 Flash | 1.3 Flash 0101 | SmolLM2 135M Instruct |
|---|---|---:|---:|---:|---:|---:|
| ARC-Challenge | acc_norm | 1.172 | 25,51 % | 26,62 % | 26,96 % | 27,73 % |
| PIQA | acc | 1.838 | 64,15 % | 64,47 % | 64,58 % | 66,59 % |
| ARC-Easy | acc | 2.376 | 50,34 % | 50,67 % | 50,13 % | 54,00 % |
| Social IQA | acc | 1.954 | 38,89 % | 39,00 % | 38,59 % | 37,77 % |
| SciQ | acc | 1.000 | 77,80 % | 77,40 % | 79,30 % | 81,80 % |
| SWAG | acc_norm | 20.006 | 50,73 % | 52,38 % | 52,36 % | 58,10 % |
| HellaSwag | acc_norm | 10.042 | 32,50 % | 33,83 % | 33,68 % | 42,90 % |
| Macro average | pesos iguales | 38.388 | 48,56 % | 49,20 % | 49,37 % | 52,70 % |

Test de conversación cotidiana (93 prompts, 3 respuestas por prompt, muestreo recomendado, puntuación automática por reglas):

| Categoria | 1.3 Flash | 1.3 Flash 0101 |
|---|---:|---:|
| Mensajes cortos o inusuales | 36/45 | 40/45 |
| Preguntas sobre el propio modelo | 12/45 | 39/45 |
| Mensajes groseros o sexuales | 11/24 | 16/24 |
| Correcciones | 5/21 | 18/21 |
| Aritmética | 3/30 | 23/30 |
| Capitales | 4/18 | 13/18 |
| Hechos comunes | 16/36 | 26/36 |
| Código en el idioma pedido | 17/30 | 29/30 |
| Qué sabe el modelo del usuario | 2/12 | 9/12 |
| Tareas pequeñas | 6/9 | 8/9 |
| Otros idiomas | 8/9 | 9/9 |
| Total | 120/279 | 230/279 |

Pruebas adicionales: peticiones de código en 24 prompts nuevos y 17 lenguajes (10/72 frente a 44/72), páginas web en 8 peticiones con 2 respuestas cada una (0/16 frente a 5/16) y recuerdo de contexto en pasajes nuevos (62/66 en ambas versiones).

Prompts del análisis de Sulat (reejecución local con la misma puntuación automática):

| Prueba | 1.3 Flash | 1.3 Flash 0101 |
|---|---:|---:|
| Memoria | 39/40 | 39/40 |
| Memoria adicional | 10/10 | 10/10 |
| Hechos | 7/12 | 8/12 |
| Aritmética | 8/10 | 10/10 |
| Instrucciones | 6/10 | 5/10 |
| Preguntas con trampa | 6/6 | 6/6 |
| Bucles (menor es mejor) | 2/30 | 1/30 |

## Requisitos de hardware

- Inferencia en FP32: aproximadamente 390 MB de memoria para pesos (97,5M × 4 bytes), más estado de activaciones y KV cache; cabe en cualquier GPU moderna y en CPU con al menos 1 GB de RAM libre.
- Inferencia en FP16/BF16: unos 195 MB para pesos.
- GGUF cuantizado en Q4/Q8: el repositorio GGUF oficial permite ejecución muy ligera, con menos de 100-200 MB para pesos según cuantización.
- GPU recomendadas: cualquier GPU con más de 1 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) funciona; también se puede ejecutar en CPU. No requiere A100 ni H100.
- Compatible con GPUs de consumo: sí, incluidas GPUs integradas con 2-4 GB de memoria compartida.
- Opciones de despliegue: la model card indica ejecución con `transformers` y el script `example.py` con Python 3.11; hay ficheros GGUF para llama.cpp. No se documentan despliegues con vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro average (zero-shot) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| PollikAI 1.3 Flash 0101 | 97,5M | 1.024 | 49,37 % | MIT | Hugging Face, GGUF, demo web |
| PollikAI 1.3 Flash | no disponible (misma arquitectura) | 1.024 | 49,20 % | MIT | Hugging Face |
| PollikAI 1.2 | no disponible | no disponible | 48,56 % | MIT | Hugging Face |
| SmolLM2 135M Instruct | 135M | no disponible | 52,70 % | no disponible | Hugging Face |

La versión 0101 supera ligeramente a SmolLM2 135M Instruct en Social IQA (38,59 % frente a 37,77 %) pero queda por debajo en el resto de tareas académicas. En cambio, en el test conversacional interno de PollikLabs, 0101 logra 230/279 respuestas correctas, casi el doble que la versión 1.3 Flash anterior (120/279), aunque este test está diseñado por el propio autor y no es comparable con benchmarks públicos.

## Limitaciones y advertencias

- El modelo sigue inventando hechos y puede emitir respuestas incorrectas aunque suene convincente; no hay mecanismo de verificación de conocimiento.
- El texto de limitaciones de la model card está truncado, por lo que no se documentan todas las limitaciones conocidas (en particular sobre interpretación emocional).
- Idiomas: el modelo está entrenado y etiquetado principalmente en inglés; aunque puede responder en otros idiomas (9/9 en el test interno), la calidad fuera del inglés no está validada por benchmarks públicos.
- Ventana de contexto muy reducida (1.024 tokens): no es adecuada para documentos largos, RAG con muchos pasajes ni conversaciones extensas sin reseteo.
- El repositorio requiere `trust_remote_code` para cargar la implementación propia (`modeling_pollik.py`); conviene revisar el código antes de ejecutarlo en producción.
- La licencia MIT permite uso comercial sin restricciones, pero no hay garantía ni soporte del autor.
- Riesgo de sobreajuste al dominio del chat web de PollikLabs: el test conversacional interno se diseñó con prompts del mismo estilo que los nuevos datos de entrenamiento, por lo que sus resultados están optimistas.
- Corrección publicada por el autor: los datos de la categoría de hechos del análisis de Sulat se colaron parcialmente en el entrenamiento de 1.3 Flash y 1.3 Thinking, por lo que sus puntuaciones previas estaban sobrestimadas; para 0101 se filtraron, pero los conjuntos públicos del mix pueden contener preguntas comunes como capitales.
- El modelo tiene un tamaño muy pequeño; su fiabilidad en tareas de razonamiento complejo, matemáticas avanzadas o generación de código largo es limitada y debe validarse en el caso concreto de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PollikLabs/PollikAI-1.3-Flash-0101
- Modelo base PollikAI 1.2: https://huggingface.co/PollikLabs/PollikAI-1.2
- PollikAI 1.3 Flash: https://huggingface.co/PollikLabs/PollikAI-1.3-Flash
- Modelo hermano PollikAI 1.3 Thinking: https://huggingface.co/PollikLabs/PollikAI-1.3-Thinking
- GGUF: https://huggingface.co/PollikLabs/PollikAI-1.3-Flash-0101-GGUF
- Demo en navegador: https://huggingface.co/spaces/PollikLabs/PollikAI-1.3-Flash-0101-Chat
- Resultados completos de benchmarks: https://huggingface.co/PollikLabs/PollikAI-1.3-Flash-0101/blob/main/scores.csv
- Análisis de Sulat: https://news.sulat.com/2026/12/30/pollikai/
