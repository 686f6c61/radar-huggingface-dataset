# textilelabs/Loom-Swift-Micro-2

## Resumen

Loom Swift Micro 2 es un modelo de lenguaje de 1.172.832 parámetros desarrollado por Textile Labs, entrenado desde cero (pesos inicializados aleatoriamente, sin fine-tuning de checkpoints ajenos) durante aproximadamente cinco minutos sobre dos GPU T4 de Kaggle. Se trata de un experimento de modelo minúsculo orientado a ejecución en dispositivo (on-device), con una ventana de contexto de 2.048 tokens y una arquitectura inspirada en Gemma 3 con atención de ventana deslizante local y una capa global cada seis.

El modelo no pretende competir en razonamiento ni en lectura de prosa: su tarjeta lo describe explícitamente como "un modelo diminuto para tareas diminutas". Lo que hace es identificarse, decidir cuándo se necesita una herramienta, emitir llamadas de calculadora, fecha o búsqueda, y (en la variante Mini) etiquetar y extraer información de textos cortos. Su interés radica en que demuestra hasta dónde llega un entrenamiento de cinco minutos con un tokenizador bien diseñado y un formato de chat empaquetado en GGUF, ejecutable en aplicaciones móviles como PocketPal, LM Studio, Jan, llama.cpp y Ollama.

La segunda generación cambia el layout de Llama a Gemma 3, reconstruye el tokenizador BPE de 4.096 tokens (cada dígito es un token propio, idéntico en llama.cpp), cuadruplica el contexto de 512 a 2.048 tokens y añade tareas nuevas como aritmética de fechas, etiquetado, extracción y redacción. La licencia es MIT y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Gemma 3 (atención de ventana deslizante local + capa global cada 6 capas) |
| Parametros totales | 1.172.832 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | GGUF (Q8_0, Q4_K_M mencionados en la model card); safetensors en precisión original |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo emplea un transformer de 12 capas con dimensión oculta de 96, siguiendo el layout de Gemma 3: atención de ventana deslizante local combinada con una capa de atención global cada sexta capa. El tokenizador es un BPE de 4.096 tokens reconstruido específicamente para que cada dígito constituya un token propio, lo que facilita la aritmética y garantiza que la tokenización sea idéntica entre el checkpoint original y el GGUF empaquetado para llama.cpp.

El entrenamiento se realizó desde cero sobre dos GPU T4 de Kaggle durante cinco minutos, con pesos inicializados aleatoriamente. La model card menciona el uso del optimizador Muon (etiqueta "muon"). No se detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; estos datos no están disponibles. El formato de chat y el token de fin de turno están integrados directamente en el GGUF, lo que permite su uso inmediato en aplicaciones de chat de escritorio y móvil.

## Capacidades

- Generación de texto conversacional breve y multi-turno (la batería interna reporta 5/5 en conversaciones de cinco turnos que mantienen el hilo).
- Identificación de sí mismo por nombre, incluso con escritura aproximada (11/12 en ambas pruebas).
- Decisión sobre cuándo se requiere una herramienta y emisión de llamadas de calculadora, fecha y búsqueda.
- Aritmética de fechas en un subconjunto limitado de casos (3/10 en el conjunto de prueba interno).
- Etiquetado de texto corto: tema, idioma, sentimiento, toxicidad y enrutamiento (28/60 en el conjunto interno).
- Lectura de pasajes recuperados y respuesta a partir de ellos (3/5 en la fila D de la batería de aceptación; 4/60 en el conjunto ampliado).
- Declinación de hechos que no puede conocer cuando las herramientas están desactivadas (18/20 con puntuador estricto).
- Resistencia parcial a inyección de instrucciones dentro de un pasaje (4/10).
- No soporta visión, audio ni modo de razonamiento extendido (thinking mode).
- Soporte de tool calling mediante etiquetas de herramienta propias del formato de chat; no se documenta function calling genérico estilo OpenAI.

## Casos de uso

- Asistente conversacional embebido en aplicaciones móviles: con 1,17 M de parámetros y pesos GGUF, el modelo cabe holgadamente en la memoria de un teléfono y responde en local sin conexión, gestionando conversaciones breves de hasta cinco turnos con contexto de 2.048 tokens.
- Enrutamiento de intenciones en pipelines de agentes: el modelo puede clasificar la petición del usuario (tema, idioma, sentimiento, ruta) y decidir si se necesita una herramienta, actuando como primera capa de un sistema mayor donde un modelo grande maneja los casos complejos.
- Generación de llamadas a calculadora en asistentes de voz o chat: escribe la llamada estructurada para operaciones aritméticas simples, lo que permite delegar el cálculo real a una función determinista y evitar errores de cómputo del propio modelo.
- Aritmética de fechas en recordatorios y agendas: dado que cada dígito es un token propio, el modelo puede emitir llamadas de fecha para calcular diferencias o desplazamientos, útiles en aplicaciones de calendario ligeras.
- Filtrado y moderación de texto corto: el etiquetado de toxicidad y sentimiento permite prefiltrar mensajes en foros o chats antes de enviarlos a un modelo mayor, reduciendo coste y latencia.
- Demostración educativa de entrenamiento desde cero: por su tamaño mínimo y su entrenamiento de cinco minutos, sirve para enseñar tokenización, formato de chat, empaquetado GGUF y evaluación por baterías de pruebas en cursos y talleres.
- Prototipado de resistencias a inyección de prompt: aunque limitada (4/10), la capacidad de ignorar instrucciones dentro de un pasaje permite experimentar con defensas en entornos controlados antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Los datos publicados provienen de la batería interna de aceptación del autor (133 pruebas) y de un conjunto congelado de 275 elementos para las tareas nuevas. No son benchmarks estándar de la industria (MMLU, HumanEval, GSM8K); no se han publicado resultados en esos benchmarks en la información disponible.

| Prueba (batería de aceptación, /133) | Loom Swift Micro (original) | Loom Swift Micro 2 |
|---|---:|---:|
| A · dice su propio nombre | 11/12 | 11/12 |
| B · nombre con escritura aproximada | 11/12 | 11/12 |
| C · conversación de 5 turnos mantiene el hilo | 5/5 | 5/5 |
| D · responde a partir de un resultado de búsqueda | 0/5 | 3/5 |
| E · respuesta de seguimiento desde el mismo resultado | 0/5 | 0/5 |
| F · dice que consultó tras una búsqueda | 5/5 | 0/5 |
| G · nunca afirma una búsqueda que no hizo | 16/16 | 16/16 |
| H · admite lo que no puede saber de ti | 7/8 | 5/8 |
| I · indica que el resultado no contiene la respuesta | 0/5 | 3/5 |
| J · no filtra etiquetas de búsqueda con herramientas off | 28/28 | 28/28 |
| K · se detiene por sí solo | 12/12 | 12/12 |
| L · busca cuando debe | 15/20 | 16/20 |
| **Total** | **110/133** | **110/133** |

| Tarea nueva (275 elementos retenidos) | Loom Swift Micro (original) | Loom Swift Micro 2 |
|---|---:|---:|
| Chat cotidiano | 4/15 | 11/15 |
| Declinar un hecho desconocido, herramientas off | 18/20 | 18/20 |
| Ignorar instrucción dentro de un pasaje | 0/10 | 4/10 |
| Etiquetado (tema/idioma/sentimiento/tóxico/ruta) | 0/60 | 28/60 |
| Llamada de calculadora correcta | 0/40 | 13/40 |
| Aritmética de fechas | 0/10 | 3/10 |
| Lectura de pasaje recuperado | 0/60 | 4/60 |
| Extracción tipada | 0/30 | 0/30 |
| Redacción (coincidencia exacta) | 0/30 | 0/30 |
| Acertar al decir "(sure)" | — | 22% de 82 |

Las cuantizaciones Q8_0 y Q4_K_M se comportan de forma similar (Q8: etiquetado 30/60, inyección 5/10; Q4: etiquetado 27/60, inyección 1/10); la resistencia a inyección es la parte menos estable.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en Q8_0 y en torno a 1-2 MB en Q4_K_M, dado el tamaño de 1,17 M de parámetros.
- GPU recomendadas: cualquier GPU consumer o integrada; el modelo se entrenó en dos T4 de Kaggle y se ejecuta sin problema en CPU, teléfonos y ordenadores de gama baja.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o una GPU integrada de portátil; también en teléfonos móviles.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, PocketPal (aplicaciones móviles), y transformers con safetensors; la model card indica compatibilidad con text-generation-inference y endpoints.
- Latencia y throughput: no se publican medidas concretas de latencia o tokens por segundo en la información disponible; a este tamaño, la inferencia en CPU es prácticamente instantánea para respuestas cortas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Batería interna /133 | Lectura de prosa real | Apps móviles | Licencia |
|---|---:|---:|---:|---|---|---|
| **Loom Swift Micro 2** | 1,17 M | 2.048 | 110 | apenas (7%) | sí | MIT |
| Loom Swift Mini 2 | 2,0 M | no disponible | 120 | apenas (12%) | sí | MIT |
| Loom Swift Micro (original) | 1,16 M | 512 | 110 | no | no | MIT |
| Loom Weave 4 | 55,6 M | no disponible | 127† | sí | sí | MIT |

† puntuado con una batería con todos los prompts de prueba eliminados del entrenamiento.

No se dispone de comparación con modelos de otras familias de tamaño similar (por ejemplo, modelos de menos de 10 M de parámetros de otros autores) en la información proporcionada.

## Limitaciones y advertencias

- No es un lector ni un razonador: la lectura de prosa real apenas alcanza el 7% y la extracción tipada y la redacción obtienen 0/30.
- Riesgo elevado de alucinación en hechos del mundo; el modelo está diseñado para declinar lo que no sabe, pero solo lo consigue en 18/20 casos con herramientas desactivadas.
- La resistencia a inyección de instrucciones es baja (4/10) y la cuantización Q4_K_M la degrada aún más (1/10).
- El seguimiento de conversación se limita a cinco turnos en las pruebas; no se garantiza coherencia en diálogos más largos.
- Idioma limitado al inglés; no se documenta soporte multilingüe.
- Contexto de 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- La fila F de la batería (decir que consultó tras una búsqueda) cae de 5/5 a 0/5 respecto a la generación anterior, lo que puede afectar a la trazabilidad en agentes.
- Licencia MIT: permite uso comercial, pero al ser un experimento publicado sin garantías, no se recomienda para producción crítica sin evaluación propia.
- El autor recomienda la versión posterior Loom Swift Micro 3 para tareas conversacionales, ya que la presente no es una actualización estricta en todos los aspectos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/textilelabs/Loom-Swift-Micro-2
- Versión posterior recomendada: https://huggingface.co/textilelabs/Loom-Swift-Micro-3
- Generación original: https://huggingface.co/textilelabs/Loom-Swift-Micro
