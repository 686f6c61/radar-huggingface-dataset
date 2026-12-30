# tauseefau/alkindex-4b-GGUF

## Resumen

Alkindex 4B es un ajuste fino de Qwen3-4B-Instruct-2507, publicado por tauseefau, disenado como asistente local para tareas de Microsoft Fabric y Power BI. La version principal del repositorio (v11, fichero `alkindex-4b-Q4_K_M.gguf`) esta entrenada para responder preguntas sobre Fabric llamando a herramientas (busqueda en la documentacion, lectura de documentos, grep, comandos `fab`/`az` de solo lectura) y para generar T-SQL y DAX a partir de un esquema dado. Desde la version v8 tambien planifica paginas de informes de Power BI: a partir de una peticion y de las tablas, columnas y medidas de un modelo, emite un plan en JSON con visuales, medidas, granularidad, filtros y Top N, pensado para que un validador lo compruebe y lo ejecute sobre los datos.

El modelo se distribuye en formato GGUF con soporte directo para Ollama, incluyendo plantilla de chat con formato de tool calling de Qwen y parametros (temperatura 0, `num_ctx` 8192). El cuantizado Q4_K_M ocupa aproximadamente 2,5 GB, lo que permite ejecutarlo en una GPU de 4 GB con descarga parcial a CPU y con mucho mejor rendimiento a partir de 6 GB. Es relevante porque cubre un nicho tecnico muy concreto (analitica Microsoft Fabric, DAX, T-SQL y planificacion de informes) con un modelo pequeno ejecutable en local y con licencia Apache 2.0.

El proyecto mantiene un hermano mayor orientado a planificacion de paginas, `tauseefau/alkindex-9b-GGUF`, y publica el codigo de la aplicacion y los datos de entrenamiento de forma abierta. El modelo base es Qwen3-4B-Instruct-2507, sobre el que se aplico LoRA, y el autor declara que no es un producto oficial de Microsoft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, ajuste LoRA (rango 16) sobre Qwen3-4B-Instruct-2507 |
| Parametros totales | ~4B (segun modelo base Qwen3-4B; no se indica recuento verificado en la ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (`num_ctx` configurado en el repositorio) |
| Tipos de cuantizacion | GGUF, Q4_K_M disponible en el repositorio |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no incluido en el repo) |

## Arquitectura y entrenamiento

Alkindex 4B parte de Qwen3-4B-Instruct-2507 y se ajusta mediante LoRA. La version v4 empleo un LoRA en bf16 con longitud maxima de 8192, durante 2 epocas, en una RTX 4090 alquilada con un tiempo de entrenamiento aproximado de 2 horas. La version v8 uso LoRA de rango 16, tambien 2 epocas y secuencias de hasta 8192 tokens, sobre 5555 ejemplos: los datos de v4 mas planes de paginas generados por un modelo profesor (DeepSeek v4.1 flash) sobre 21 conjuntos de datos abiertos, filtrados para conservar solo los que validaban y se ejecutaban en DuckDB y recibian aprobacion de un juez, ademas de respuestas DAX ejecutadas en un modelo semantico de demostracion y evaluadas.

Los datos de v4 constan de 690 transcripciones de uso de herramientas registradas por un modelo profesor contra un espacio de trabajo de Fabric de demostracion (conservadas solo cuando la respuesta estaba fundamentada en la salida de las herramientas) y 805 filas de ejemplos de T-SQL, DAX, enrutamiento de skills y respuesta documental. El conjunto de datos es publico en `tauseefau/alkindex-agent-data`. La version v11 es la version principal actual del repositorio y anade planificacion de visuales combo, scatter, matrix y map; v8 se conserva en el subdirectorio `v8/` y v9 (experimental, con peor rendimiento global) en `v9/`. No se documenta el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y respuesta conversacional en ingles.
- Tool calling y function calling con el formato de chat de Qwen, orientado a bucles de agente con herramientas de busqueda documental, lectura, grep y comandos `fab`/`az` de solo lectura.
- Razonamiento en varios pasos orientado a agentes: el modelo busca documentacion, la lee y responde fundamentandose en lo encontrado.
- Generacion de T-SQL y DAX a partir de un esquema proporcionado.
- Planificacion de paginas de informes de Power BI en JSON: visuales, medidas, granularidad, filtros y Top N, con validacion posterior por un checker.
- Soporte de visuales combo, scatter, matrix y map en la version v11.
- Capacidad multilingue limitada al ingles declarado.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Asistente local para consultas sobre Microsoft Fabric: el modelo se integra en un bucle de herramientas que le da acceso a la documentacion y a comandos de solo lectura, de modo que responde con comandos y rutas de API fundamentados en la salida de las herramientas.
- Generacion de DAX a partir de un modelo semantico: se le pasa el esquema (tablas, columnas, medidas) y produce expresiones DAX que se pueden ejecutar y comprobar en el modelo de demostracion.
- Generacion de T-SQL para analitica: dado un esquema, el modelo produce consultas T-SQL para pipelines internos de BI.
- Planificacion de paginas de Power BI: a partir de una peticion y del modelo de datos, emite un plan JSON con visuales y consultas que un validador ejecuta sobre los datos antes de construir el informe.
- Validacion automatizada de planes de informe: el plan JSON generado se somete a un checker que verifica parseo, encaje con el esquema y ejecucion de cada consulta, lo que permite puntuar versiones del modelo con un criterio objetivo.
- Despliegue en estacion de trabajo sin GPU de gama alta: con Q4_K_M (~2,5 GB) cabe en una GPU de 4 GB con descarga parcial a CPU o en una GPU de 6 GB con holgura, util para desarrolladores que trabajan en local sobre portatiles.
- Automatizacion en Ollama: el repositorio incluye plantilla y parametros que Ollama detecta automaticamente, lo que facilita exponerlo como endpoint local compatible con integraciones tipo chat conversacional.

## Benchmarks y rendimiento

Resultados v11 y v8 sobre la misma version de la aplicacion Alkindex (28 al 30 de diciembre de 2026), Q4_K_M, temperatura 0. Un plan se considera valido si parsea, encaja con el esquema y todas las consultas de cada visual se ejecutan; las preguntas trampa se comparan con la respuesta conocida.

| Conjunto de prueba | Casos | 4B v11 | 4B v8 |
|---|---|---|---|
| Held-out (datasets Ofcom, nunca en entrenamiento) | 99 | 73 (73,7 %) | 65 (65,7 %) |
| Peticiones dificiles sobre tablas enlazadas | 144 | 118 (81,9 %) | 119 (82,6 %) |
| Preguntas trampa | 49 | 47 | no repetido |

Resultados v8 (puntuados con una version anterior del checker, no comparables con la tabla anterior):

| Conjunto de prueba | Casos | v8 | v7 |
|---|---|---|---|
| Held-out (datasets Ofcom) | 99 | 69,7 % | 65,7 % |
| Peticiones dificiles | 264 | 70,1 % | 71,6 % |
| Eval | 350 | 92,0 % | 92,9 % |
| Fresh (tres datasets sinteticos nuevos) | 90 | 100 % | 97,8 % |

Uso de herramientas de Fabric v8 (30 tareas held-out del conjunto v3, misma maquina sin inicio de sesion en Fabric, por lo que `fab`/`az` no pudieron ejecutarse):

| Modelo | Respondidas | Uso de herramienta | Fundamentadas | Fundamentadas con comandos |
|---|---|---|---|---|
| v8 | 97 % | 100 % | 83 % | 6/10 |
| v4 | 100 % | 100 % | 80 % | 6/12 |

Resultados v4 (agente con bucle de herramientas sobre documentacion de skills de Fabric, Q4_K_M en Ollama, temperatura 0). "Fundamentada" significa que cada comando, ruta de API y flag de la respuesta aparece en lo devuelto por las herramientas.

| Conjunto de prueba | Modelo | Respondidas | Uso de herramienta | Fundamentadas |
|---|---|---|---|---|
| 30 tareas held-out (conjunto v3) | v4 | 100 % | 100 % | 100 % |
| | v3 | 77 % | 97 % | 77 % |
| | profesor (DeepSeek v4.1 flash) | 100 % | 100 % | 87 % |
| 89 tareas held-out nuevas | v4 | 100 % | 100 % | 96 % |
| | v3 | 90 % | 100 % | 83 % |
| | profesor | no disponible | no disponible | 84 % |

76 de las 119 tareas de prueba son sobre skills no vistas en entrenamiento (v4 72/76 fundamentadas, v3 59/76). Solo 26 de las respuestas de v4 contenian comandos o rutas de API; 22 de esas fueron completamente fundamentadas. Tiempo mediano por tarea en una RTX 4090: 16-24 s.

Version v9 (experimental, no recomendada): held-out 77,8 % (v8 69,7 %), dificiles 50,0 % (v8 70,1 %), DAX 34/98 (v8 39/98).

## Requisitos de hardware

- VRAM estimada con Q4_K_M: ~2,5 GB de pesos; cabe en GPU de 4 GB con descarga parcial a CPU, y el autor recomienda 6 GB o mas para mayor velocidad.
- GPU recomendadas: el repositorio cita una RTX 4090 para entrenamiento v4 y para medir el tiempo mediano por tarea (16-24 s). Para inferencia, cualquier GPU consumer de 6 GB o mas (por ejemplo RTX 3060 6 GB en adelante) es suficiente con Q4_K_M; con 4 GB se recurre a descarga parcial a CPU.
- Cabe en GPU consumer: si, en modelos de 6 GB o mas con Q4_K_M, y en 4 GB con descarga parcial a CPU.
- Opciones de despliegue: Ollama (soporte nativo en el repositorio con `ollama pull hf.co/tauseefau/alkindex-4b-GGUF:Q4_K_M`), llama.cpp y cualquier runtime compatible con GGUF. El repositorio se marca como compatible con endpoints y la etiqueta `ollama` esta presente.
- Latencia y throughput: tiempo mediano de 16-24 s por tarea en bucle de agente sobre una RTX 4090; no se publican cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alkindex-4b-GGUF (este) | ~4B | 8192 | Microsoft Fabric, power BI, DAX, T-SQL, tool calling | Apache 2.0 | GGUF, Ollama |
| alkindex-9b-GGUF | ~9B (no disponible detalle) | no disponible | Hermano mayor orientado a planificacion de paginas | Apache 2.0 | GGUF, Ollama |
| Qwen3-4B-Instruct-2507 | 4B | no disponible | Modelo base generalista | Apache 2.0 | Hugging Face, safetensors y GGUF |

El autor indica que el 9B es un hermano mayor y mas preciso para planificacion de paginas, aunque no se aportan cifras comparativas en la informacion disponible. Frente al Qwen3-4B base, alkindex anade el ajuste especifico de dominio Fabric y DAX, a costa de limitar el idioma declarado al ingles.

## Limitaciones y advertencias

- Al ser un modelo de 4B, puede inventar comandos o nombres de columna; el autor advierte explicitamente de que hay que comprobar cualquier orden que proponga.
- Su rendimiento depende de un bucle de herramientas que le proporcione la documentacion; sin herramientas recurre a lo memorizado durante el entrenamiento.
- Idioma declarado unicamente ingles; no se garantiza calidad en otros idiomas.
- Contexto configurado en 8192 tokens; no se documenta soporte superior.
- No es un producto oficial de Microsoft.
- Los resultados de las distintas versiones (v4, v8, v9, v11) no son directamente comparables entre si porque se midieron con versiones distintas del checker y con o sin inicio de sesion en Fabric.
- La version v9, marcada como experimental, obtiene peor rendimiento global que v8 y se conserva solo como referencia.
- No se publican cifras de sesgo, pero un modelo ajustado sobre datos sinteticos y transcripciones de un espacio de trabajo de demostracion puede arrastrar sesgos de ese entorno.
- El recuento de parametros no esta verificado y se infiere del modelo base; no se debe calcular VRAM a partir de cifras no confirmadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tauseefau/alkindex-4b-GGUF
- Modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Hermano mayor 9B: https://huggingface.co/tauseefau/alkindex-9b-GGUF
- Codigo de la aplicacion: https://github.com/tauseefau/alkindex
- Datos de entrenamiento: https://huggingface.co/datasets/tauseefau/alkindex-agent-data
- Apoyo al proyecto: https://buymeacoffee.com/fabriclocal
