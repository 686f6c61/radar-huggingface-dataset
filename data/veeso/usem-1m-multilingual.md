# veeso/usem-1m-multilingual

## Resumen

µSEM-1M-multilingual es un modelo de embeddings estáticos multilingüe desarrollado por veeso, pensado para ordenadores de placa única y microcontroladores de gran tamaño. Está construido sobre minishlab/potion-multilingual-128M mediante la técnica model2vec, que destila un modelo transformer en una tabla de búsqueda de vectores estáticos. El resultado es un artefacto de 2.781.184 parámetros que proyecta texto a vectores de 64 valores sin depender de ningún runtime ni librería en tiempo de inferencia.

El modelo cubre seis idiomas (inglés, italiano, francés, alemán, chino simplificado y español) con una única tabla de vocabulario compartida de 43.456 entradas. Su propósito declarado es la recuperación de pasajes y el enrutado de comandos en el dispositivo, sin conexión, en cinco dominios: domótica, mantenimiento industrial, robótica, diagnóstico en el borde y configuración de dispositivos. Una pregunta en italiano puede recuperar un pasaje en inglés, lo que lo diferencia de las ediciones monolingües del mismo proyecto.

La relevancia actual radica en su huella: el fichero empaquetado ocupa 3.627.004 bytes en precisión INT8 con una escala por fila, y la longitud máxima de entrada es de 512 tokens. Esto permite ejecutar búsqueda semántica y clasificación de intenciones en hardware con recursos muy limitados, algo inviable con modelos de embeddings transformer convencionales. La licencia es MIT y la fecha de publicación en el Hub es el 14 de diciembre de 2026, con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estaticos (model2vec, destilado de un transformer) |
| Parametros totales | 2.781.184 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens de entrada maxima |
| Tipos de cuantizacion | INT8 con una escala por fila (formato empaquetado propio) |
| Idiomas soportados | en, it, fr, de, zh, es |
| Licencia | MIT |
| Formato de pesos | safetensors y packed.bin (3.627.004 bytes) |
| Dimension del embedding | 64 valores por token |
| Vocabulario | 43.456 entradas x 64 valores |
| Modelo base | minishlab/potion-multilingual-128M |
| Libreria | model2vec |
| Dataset de entrenamiento | veeso/usem-corpus-multilingual |

## Arquitectura y entrenamiento

El modelo no es un transformer en tiempo de inferencia: es una tabla de embeddings estáticos destilada del modelo base minishlab/potion-multilingual-128M mediante model2vec. Cada token del vocabulario tiene asociado un vector de 64 dimensiones, y la representación de un texto se obtiene por agregación de los vectores de sus tokens. Al eliminar las capas de atención y las operaciones matriciales por token, el coste de inferencia se reduce a búsquedas en tabla y operaciones vectoriales triviales, lo que permite ejecutarlo en microcontroladores sin acelerador.

El entrenamiento parte de un corpus multilingüe propio (veeso/usem-corpus-multilingual) con seis conjuntos de datos por idioma; cinco de ellos son traducciones del conjunto inglés. Según la model card, las particiones de test de las traducciones fueron revisadas únicamente por una IA (Claude Opus 5.5) y no por hablantes nativos de cada lengua, y el ajuste se seleccionó sobre validación con una única evaluación final sobre test. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del corpus ni si hubo etapas de RLHF o DPO, que en cualquier caso no aplican a un modelo de embeddings estáticos.

## Capacidades

- Generación de embeddings de texto de 64 dimensiones para búsqueda semántica y similitud coseno.
- Recuperación de pasajes multilingüe: una consulta en un idioma puede recuperar pasajes en otro de los seis soportados.
- Enrutado de comandos e intenciones en el dispositivo, con política de decisión por defecto de esp-agent.
- Funcionamiento totalmente offline, sin runtime ni librería en tiempo de ejecución.
- Despliegue en ordenadores de placa única (por ejemplo, Raspberry Pi) y en microcontroladores con aproximadamente 3,6 MB de flash disponible.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento: es exclusivamente un modelo de representación.
- Capacidades multilingües limitadas a los seis idiomas declarados; no admite otros ni comandos que mezclen dos idiomas.

## Casos de uso

- Domótica local: el modelo convierte comandos de voz transcritos en intenciones (encender luz, subir persiana) comparando el embedding del comando con ejemplos predefinidos por intent, todo en el propio dispositivo y sin conexión.
- Mantenimiento industrial: búsqueda de pasajes en manuales técnicos almacenados en el equipo; con Hit@3 en manuales en torno al 60 % en test por idioma, sirve como primer filtro de recuperación antes de una revisión humana.
- Robótica de bajo consumo: clasificación de instrucciones operativas en un microcontrolador con ~3,6 MB de flash, evitando enviar texto a un servicio en la nube y reduciendo la latencia a meras operaciones de tabla.
- Diagnóstico en el borde: emparejamiento de mensajes de error o síntomas con entradas de una base de conocimiento local para sugerir causas probables en equipos sin conectividad.
- Configuración de dispositivos: recuperación de fragmentos de documentación de configuración a partir de preguntas del usuario en cualquiera de los seis idiomas, con recuperación cruzada entre idiomas (media de Hit@3 entre direcciones del 43,65 %).
- Filtro previo en pipelines RAG: al ser un modelo de 64 dimensiones, puede actuar como recuperador de primera etapa en un sistema mayor, descartando candidatos antes de un reordenador más costoso.
- Asistencia multilingüe en quioscos o paneles empotrados: atención de consultas en inglés, italiano, francés, alemán, chino o español con una sola tabla de vocabulario, simplificando el despliegue en flotas de dispositivos.

## Benchmarks y rendimiento

Resultados sobre las particiones de test de veeso/usem-corpus-multilingual, según la model card:

| Idioma | Precision de enrutado | Acciones erroneas | Hit@3 en manuales | Hit@3 ingles general |
|---|---:|---:|---:|---:|
| en | 18,95 % | 13 de 745 | 60,63 % | 48,23 % |
| it | 16,90 % | 7 de 741 | 62,44 % | 34,75 % |
| fr | 17,28 % | 12 de 741 | 59,95 % | 42,55 % |
| de | 15,60 % | 16 de 741 | 57,47 % | 39,01 % |
| zh | 17,63 % | 20 de 742 | 60,63 % | 38,30 % |
| es | 16,71 % | 18 de 740 | 61,76 % | 36,88 % |

Hit@3 entre idiomas sobre 442 preguntas por dirección (media de las 30 direcciones: 43,65 %):

| Consulta \ pasaje | en | it | fr | de | zh | es |
|---|---:|---:|---:|---:|---:|---:|
| en | - | 53,17 % | 51,58 % | 50,68 % | 34,62 % | 48,87 % |
| it | 50,45 % | - | 49,10 % | 49,10 % | 29,86 % | 51,81 % |
| fr | 47,06 % | 49,55 % | - | 47,06 % | 28,28 % | 48,64 % |
| de | 47,29 % | 46,61 % | 45,70 % | - | 32,81 % | 44,80 % |
| zh | 36,65 % | 35,07 % | 33,48 % | 36,43 % | - | 33,26 % |
| es | 48,42 % | 52,04 % | 53,85 % | 45,48 % | 27,83 % | - |

En validación, la precisión de enrutado oscila entre el 14,00 % (es) y el 18,74 % (en), y el Hit@3 en manuales entre el 49,64 % (de y zh) y el 57,91 % (en). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no realiza generación.

## Requisitos de hardware

- Huella de almacenamiento: 3.627.004 bytes para packed.bin en INT8, más el vocabulario y las escalas incluidas en el propio fichero.
- VRAM/RAM de inferencia: mínima; al no requerir runtime ni operaciones matriciales por token, el modelo cabe holgadamente en la memoria de un ordenador de placa única.
- Microcontroladores: viables solo si se dispone de aproximadamente 3,6 MB de flash libres; en caso contrario, conviene usar la edición monolingüe del idioma correspondiente.
- GPU: no requiere GPU; no se documentan latencias ni throughput medidos en la información disponible.
- Opciones de despliegue: carga directa como modelo model2vec (compatible con la librería model2vec en Python) y lectura del fichero packed.bin en entornos embebidos; no se documenta soporte específico de vLLM, llama.cpp, Ollama ni TGI, que en general no aplican a embeddings estáticos de este tipo.
- Integración de referencia: la política de decisión por defecto de esp-agent se usó para puntuar el enrutado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---:|---|---|---|
| µSEM-1M-multilingual | 2.781.184 | 512 tokens | 6 | MIT | Embeddings estáticos INT8, 64 dim |
| minishlab/potion-multilingual-128M | no disponible en la informacion | no disponible | multilingue | no disponible en la informacion | Modelo base transformer destilado |
| Ediciones monolingües de µSEM-1M | no disponible en la informacion | 512 tokens (presumible) | 1 | MIT | Embeddings estáticos, menor huella |

No se dispone en la información proporcionada de resultados comparativos directos con otros modelos de embeddings estáticos multilingües (por ejemplo, variantes de potion de otros tamanos), por lo que la comparación cuantitativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- Precisión de enrutado baja en test (15,60 %–18,95 %): el modelo por sí solo no es fiable para clasificar intenciones sin ejemplos adicionales por intent y pruebas propias.
- Riesgo de acciones erróneas: entre 7 y 20 comandos negativos por idioma se enviaron a un intent en test; la model card advierte explícitamente de que una acción enrutada incorrectamente nunca debe ejecutar algo inseguro sin confirmación.
- Sesgo de evaluación: las particiones de test de las traducciones fueron revisadas solo por una IA (Claude Opus 5.5) y no por hablantes nativos, lo que puede inflar o distorsionar los resultados en it, fr, de, zh y es.
- Cobertura lingüística cerrada: no soporta otros idiomas ni comandos que mezclen dos lenguas en una misma frase.
- El chino simplificado rinde claramente peor en recuperación cruzada (27,83 %–36,65 % de Hit@3 en las direcciones que lo implican).
- Naturaleza estática: sin atención ni contexto largo real; la ventana de 512 tokens limita la longitud de los textos indexados o consultados.
- No apto para generación, razonamiento, código, matemáticas, visión ni tool calling.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del modelo base minishlab/potion-multilingual-128M antes de redistribuir derivados.
- Sin tracción en el Hub (0 descargas, 0 likes) y publicación muy reciente: no hay validación independiente de los resultados declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veeso/usem-1m-multilingual
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/veeso/usem-corpus-multilingual
- Modelo base: https://huggingface.co/minishlab/potion-multilingual-128M
- Logotipo y sitio del proyecto: https://usem.veeso.dev/logotype-200.png
