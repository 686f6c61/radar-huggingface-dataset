# tbluhm/Tatubola-1

## Resumen

Tatubola-1 es un adaptador LoRA publicado por el usuario tbluhm sobre el modelo base maritaca-ai/S5-nano (4.000 millones de parámetros), orientado a la toma de decisiones de intención en portugués de Brasil. Su función no es generar texto, sino clasificar cada consulta del usuario en una de cuatro acciones cerradas (`responder`, `esclarecimiento`, `sin_dato`, `no_responde`), indicar qué base de datos debe consultarse y determinar si una pregunta de seguimiento sigue refiriéndose a la misma entidad posterior.

La propuesta arquitectónica es de "triangulación": varios decisores pequeños emiten probabilidades independientes y un LLM de mayor tamaño actúa como juez para resolver los casos ambiguos y redactar la respuesta final. Este diseño reduce la variabilidad de un LLM frente a tareas de enrutamiento, hace predecible el coste de inferencia y permite reentrenar el clasificador con las reglas de negocio del cliente en menos de 50 minutos en una GPU de consumo.

El modelo es relevante porque muestra un patrón alternativo al de "pedir todo al mismo LLM": separar la decisión de routing de la generación de lenguaje. Aun así, su punto débil reconocido es la detección de intención ambigua, por lo que el propio autor desaconseja usarlo como decisor autónomo y lo presenta como opinión auxiliar para otro sistema.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer decoder-only; modelo base maritaca-ai/S5-nano |
| Parámetros totales | 4.000 millones (modelo base) + adaptador de 39 MB |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el repositorio se distribuye en safetensors; el modelo base puede cuantizarse con las herramientas habituales de su familia, dato no verificado) |
| Idiomas soportados | Portugués (pt, pt-BR según etiquetas); no se declara soporte de otros idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PEFT / LoRA adapter) |
| Pipeline declarada | text-classification |
| Tamaño del repositorio | 0,1 GB |
| Librería | peft |

## Arquitectura y entrenamiento

Tatubola-1 no es un modelo completo, sino un adaptador LoRA de 39 MB acoplado a maritaca-ai/S5-nano, un modelo de 4.000 millones de parámetros. El adaptador transforma la salida del modelo base en una distribución de probabilidad sobre categorías cerradas, de modo que el sistema recibe una probabilidad por opción en lugar de texto libre. La inferencia es determinista: sobre la misma entrada y el mismo entorno, la decisión no cambia entre ejecuciones.

El ajuste se realizó para tres decisiones simultáneas: qué hacer con la pregunta (responder, solicitar aclaración, indicar ausencia de dato o rechazar), qué base de datos consultar y si el turno sigue tratando sobre la misma entidad que el anterior. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO; tampoco se describen innovaciones de atención o decodificación más allá del propio esquema LoRA.

## Capacidades

- Clasificación de intención en cuatro categorías cerradas con salida probabilística: `responder`, `esclarecimiento`, `sin_dato`, `no_responde`.
- Enrutamiento de consultas hacia una base de datos concreta (por ejemplo, Clientes, Ventas o Estoque).
- Seguimiento de entidad en conversaciones multi-turno: determina si un turno de seguimiento se refiere a la misma entidad.
- Detección de consultas fuera de alcance.
- Salida calibrada como probabilidad por opción, apta para consumir como "opinión" desde otro componente.
- Inferencia determinista sin muestreo estocástico.
- Capacidad de servir como asesor (segunda opinión) para un LLM juez.
- No genera texto: no es una capacidad de generación ni de redacción de respuestas.
- No se declaran capacidades de tool calling nativo, razonamiento multi-paso, visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Enrutamiento de consultas en asistentes sobre bases de datos corporativas: el clasificador decide si la pregunta debe dirigirse a Clientes, Ventas o Estoque antes de que el sistema ejecute ninguna consulta, y devuelve la probabilidad de cada destino para que la capa de orquestación aplique umbrales.
- Detección de consultas fuera de alcance en un chatbot de atención al público: cuando la probabilidad de `no_responde` o `sin_dato` supera un umbral, el sistema responde con un mensaje prefijado en lugar de lanzar una búsqueda innecesaria.
- Solicitud de aclaración en consultas ambiguas: cuando `esclarecimiento` empata con `responder`, la aplicación puede formular una pregunta de desambiguación al usuario antes de consultar la base de datos, aprovechando que el modelo expone la duda en forma de distribución.
- Mantenimiento de contexto conversacional: en conversaciones multi-turno, el modelo indica si el nuevo turno continúa sobre la misma entidad, lo que permite decidir si se reutilizan los filtros de la consulta anterior o si se reinicializa el contexto.
- Segunda opinión para un LLM juez: el sistema pasa las salidas probabilísticas del clasificador a un LLM mayor que redacta la respuesta; el autor reporta que las opiniones del clasificador mejoraron a dos de los tres LLMs pequeños evaluados como juez.
- Migración de reglas de negocio codificadas a mano: los umbrales y reglas de enrutamiento escritos "if/else" en el backend pueden reemplazarse progresivamente por este clasificador y reentrenarse cuando cambien las reglas, con un coste de ajuste inferior a 50 minutos en una GPU común.
- Prototipado de pipelines RAG con validación previa: antes de recuperar documentos o consultar una tabla, el clasificador sirve como filtro barato que descarta consultas mal formadas o fuera de dominio.

## Benchmarks y rendimiento

| Métrica | Modelo base S5-nano | Tatubola-1 |
|---|---:|---:|
| F1 macro en "qué hacer con la pregunta" | 41,1 | 66,0 |
| Acierto en el dominio Ventas (78 preguntas) | 75,6 % | 97,4 % |
| Solicitud de aclaración en conjunto de 49 preguntas ambiguas | No disponible | 10 de 33 casos que requerían aclaración |

Datos adicionales reportados por el autor: en una RTX 4070 Ti, una decisión tarda entre 0,4 y 0,9 segundos; el ajuste tiene 39 MB y los entrenamientos de este tamaño llevaron menos de 50 minutos en una GPU común. El resultado de 97,4 % en Ventas proviene de solo 78 preguntas y debe tomarse como indicio, no como medida consolidada. El autor señala que ni el propio Tatubola-1 ni los tres LLMs pequeños probados como juez superaron al clasificador trabajando por separado.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; depende del modelo base S5-nano de 4.000 millones de parámetros, que en precisión completa requiere del orden de 8 GB y con cuantización de 8 bits o 4 bits puede situarse en el rango de 4 a 5 GB y de 2,5 a 3 GB respectivamente (estimación orientativa, no verificada en la documentación del adaptador).
- GPU recomendadas: el autor reporta mediciones en una RTX 4070 Ti con latencia de 0,4 a 0,9 segundos por decisión. No se indican pruebas en A100, H100 ni otras GPUs de centro de datos.
- GPU de consumo: por el tamaño del modelo base, debería caber en tarjetas con 8 GB o más de VRAM en cuantización de 8 o 4 bits; no hay confirmación explícita del autor para modelos concretos distintos de la RTX 4070 Ti.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la librería `peft` sobre el modelo base; no se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI. La distribución del modelo base en formatos compatibles con esas herramientas no se describe en la información disponible.
- Latencia y throughput: 0,4 a 0,9 segundos por decisión en una RTX 4070 Ti; no se proporcionan valores de throughput en peticiones por segundo.
- Coste de entrenamiento: menos de 50 minutos en una GPU común para el ajuste LoRA de 39 MB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tatubola-1 (sobre S5-nano) | 4.000 M (base) + 39 MB (adaptador) | No disponible | Clasificación de intención y routing en pt-BR | Apache-2.0 | Hugging Face (66 descargas, 0 likes) |
| S5-nano (sin adaptador) | 4.000 M | No disponible | Modelo de lenguaje general de Maritaca AI | No disponible en la información proporcionada | Hugging Face |
| LLMs pequeños usados como juez (tres modelos) | No disponible | No disponible | Juicio y generación | No disponible | No disponible |

No se dispone de datos públicos en la información proporcionada para comparar Tatubola-1 con clasificadores de intención alternativos en portugués brasileño. La comparación más directa disponible es contra su propio modelo base, donde el adaptador eleva el F1 macro de 41,1 a 66,0 en la tarea de decisión.

## Limitaciones y advertencias

- Detección de intención ambigua: en un conjunto de 49 preguntas elegidas por ser dudosas, solicitó aclaración en solo 10 de las 33 que realmente lo requerían. El autor la identifica como la debilidad principal de esta versión.
- No debe usarse como barrera de seguridad ni de permisos: el autor indica explícitamente que las comprobaciones de permisos y seguridad deben permanecer en el código.
- No debe decidir de forma autónoma sobre personas; el autor lo desaconseja en la tabla de "qué evitar".
- No genera texto: cualquier respuesta al usuario requiere un LLM adicional o una plantilla.
- Uso en dominios nuevos: el autor recomienda probar con preguntas propias antes de aplicar el modelo a un asunto no visto en el entrenamiento; el 97,4 % en Ventas proviene de una muestra de 78 preguntas.
- Alcance lingüístico limitado al portugués de Brasil; no se declara soporte de castellano ni de otros idiomas.
- Riesgo de alucinación: no aplica al modelo en sí, ya que no produce texto libre, pero las probabilidades pueden estar mal calibradas en consultas fuera de la distribución de entrenamiento.
- Licencia Apache-2.0: permisiva para uso comercial, aunque el modelo base S5-nano tiene su propia licencia, no detallada en la información proporcionada, que debe verificarse antes de desplegar.
- Versión inicial: el autor la presenta como primera pieza pública de una propuesta mayor y admite que los beneficios de reducción de reglas y de coste en producción aún no han sido medidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tbluhm/Tatubola-1
- Modelo base S5-nano: https://huggingface.co/maritaca-ai/S5-nano
- Logotipo del modelo: https://huggingface.co/tbluhm/Tatubola-1/resolve/main/logo.png
- Diagrama de triangulación de decisores: https://huggingface.co/tbluhm/Tatubola-1/blob/main/decisores_e_llm.png
- Diagrama de triangulación aplicado a una clínica ficticia: https://huggingface.co/tbluhm/Tatubola-1/blob/main/decisores_e_llm_clinica.png
- Información sobre el tatu-bola (ancla referenciada en la model card): https://huggingface.co/tbluhm/Tatubola-1#o-tatu-bola
