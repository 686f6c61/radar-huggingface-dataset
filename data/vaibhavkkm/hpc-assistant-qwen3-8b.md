# VaibhavKKM/hpc-assistant-qwen3-8b

## Resumen

HPC Assistant 8B es un ajuste fino de Qwen3-8B orientado a consultas de computacion de altas prestaciones (HPC) y, en particular, al gestor de colas Slurm. Lo desarrolla VaibhavKKM y se publica como hermano mayor de ClusterPilot-4B, compartiendo receta de destilacion. El problema que aborda es la asistencia conversacional especializada en scripting de Slurm, MPI, GPU y diagnostico de trabajos, un nicho donde los modelos generalistas fallan en detalles de sintaxis y semantica de directivas.

El modelo conserva la arquitectura transformer de Qwen3-8B con 8.190.735.360 parametros y soporte de modo de razonamiento ("thinking") activado por defecto mediante el argumento `enable_thinking` de la plantilla de chat. Los pesos se distribuyen en safetensors bf16 (16,4 GB) y dos ficheros GGUF para llama.cpp (Q4_K_M de 5,0 GB y Q8_0 de 8,7 GB), lo que permite desplegarlo tanto en GPU de servidor como en equipos de consumo.

Su relevancia actual reside en que la evaluacion publicada mide tasa de victoria frente a Qwen3-4B base (promedio de 0,9124 con razonamiento activado y 0,8662 desactivado), con menos respuestas erroneas en preguntas sobre clusters europeos con llamadas reales a herramientas. La licencia CC BY-NC-SA 4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B, modelo base Qwen/Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama-server usa -c 16384) |
| Tipos de cuantizacion | bf16, GGUF Q4_K_M, GGUF Q8_0 |
| Idiomas soportados | No disponibles |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer denso de 8,19 mil millones de parametros, y se somete a destilacion supervisada sobre respuestas de Qwen3-235B-A22B-Instruct-2507. El proceso de destilacion utilizo, segun la model card, las top-20 probabilidades logaritmicas del profesor, no solo el texto final de las respuestas. Se entrenaron conjuntos especificos de preguntas HPC y Slurm, con prompts truncados al inicio cuando superaban los 10.000 tokens (46 de 136.452 secuencias) y descarte de respuestas de razonamiento excesivamente largas.

El modelo conserva el modo de razonamiento de Qwen3, activado por defecto y conmutable mediante `enable_thinking`. La evaluacion indica que el entrenamiento con respuestas del profesor y probabilidades top-20 es la receta que se mantuvo tras descartar alternativas: una etapa de razonamiento con Qwen3.5-397B (FP8, solo texto final) dio 0,8284; rondas adicionales sobre estos pesos dieron entre 0,8841 y 0,9109; la media de pesos de varias versiones dio 0,8890; y el ajuste con tasa 1e-5 sobre todos los conjuntos del profesor dio 0,8165, con 41 de 372 respuestas que nunca terminaron el razonamiento. No se documenta un uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno especializada en HPC y Slurm.
- Redaccion y correccion de scripts de Slurm, incluidas directivas de arrays, limites de concurrencia y requisitos de recursos.
- Preguntas sobre GPU, MPI y rendimiento en entornos de cluster.
- Modo de razonamiento ("thinking") activable y desactivable por argumento de plantilla de chat; por defecto activado.
- Soporte de llamadas a herramientas: la evaluacion sobre 184 preguntas europeas se hizo con llamadas reales a herramientas, aunque la model card indica que el modo de agentes y tool calling no se ha vuelto a probar especificamente para esta version.
- Uso integrado con la aplicacion ClusterPilot, que inyecta fragmentos de documentacion en cada pregunta.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia a usuarios de cluster en scripting de Slurm: el modelo puede generar plantillas de scripts con arrays, particiones y limites de concurrencia (por ejemplo, 100 tareas con maximo de 10 simultaneas), tarea en la que fue evaluado en el conjunto Slurm dev.
- Soporte de nivel 1 en centros de calculo: con los fragmentos de documentacion del sitio inyectados por la aplicacion, responde dudas de particiones, limites y almacenamiento, reduciendo el volumen de preguntas repetitivas para el equipo de soporte.
- Diagnostico de trabajos MPI y GPU: puede interpretar errores de lanzamiento y sugerir ajustes de recursos; en las pruebas de GPU/MPI obtuvo una media de 0,840 con busqueda estandar y 0,857 con busqueda extendida.
- Generacion de scripts para pipelines cientificos: ayuda a redactar jobs de Slurm para ejecucion de entrenamientos o simulaciones, con solicitud de GPU y memoria coherente con los requisitos descritos por el usuario.
- Formacion tecnica: explicaciones razonadas (modo thinking) sobre semantica de directivas Slurm, requeue de trabajos y comportamiento de MPI, utiles para onboarding de investigadores.
- Elaboracion de guias de operacion para usuarios: convertir procedimientos documentales en ejemplos ejecutables de scripts y comandos, siempre que se proporcione la documentacion de referencia en el prompt.
- Evaluacion de preguntas sobre clusters europeos con llamadas a herramientas: el modelo reduce el numero de respuestas erroneas respecto a la variante de 4B (23 erroneas con razonamiento frente a 36 de la 4B, en 184 preguntas).

## Benchmarks y rendimiento

Los resultados publicados son tasas de victoria frente a las respuestas de Qwen3-4B base sin documentos, juzgadas por tres modelos (gpt-oss-20b, Gemma 4 26B y Qwen3-235B) en ambos ordenes y con decision por mayoria; 0,50 equivale a igual rendimiento y 1,00 a siempre mejor. Los tres conjuntos son Slurm dev (66 preguntas), Slurm (146) y GPU/MPI (106).

| Modelo / configuracion | Run 1 | Run 2 | Media |
|---|---|---|---|
| Este modelo, thinking on (por defecto) | 0,9091 | 0,9157 | 0,9124 |
| Este modelo, thinking on, busqueda extendida | 0,9197 | 0,9127 | 0,9162 |
| Este modelo, thinking off | 0,8746 | 0,8577 | 0,8662 |
| ClusterPilot-4B 1.3 (sin thinking) | 0,8665 | 0,8558 | 0,8612 |

Comprobaciones adicionales:

| Prueba | Resultado |
|---|---|
| 184 preguntas de clusters europeos con llamadas a herramientas, respuestas erroneas | 36 (ClusterPilot-4B 1.3), 27 (este modelo, thinking off), 23 (thinking on) |
| 25 casos reales Leonardo, puntos clave de 50 | 31 (4B en app), 34 (este modelo, thinking off), 35 (thinking on); 23 de 50 sin documentacion de la app |
| Preguntas sin respuesta con thinking on | 2 de 184 europeas y 2 de 25 casos del mentor sin documentos |
| GGUF | Cargan y responden correctamente en un prompt de prueba, sin puntuacion publicada |

La model card advierte que la diferencia entre ejecuciones repetidas ronda 0,01 y que el resultado con thinking off se fijo de antemano como resultado principal, por lo que las filas adicionales pueden ser mejores de entre varios intentos.

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 16,4 GB de pesos, mas el margen de KV cache y activaciones; en la practica requiere GPU de 24 GB o superiores para contexto amplio.
- GGUF Q8_0: 8,7 GB de pesos; cabe en GPU de consumo de 12 GB en adelante con contexto moderado.
- GGUF Q4_K_M: 5,0 GB de pesos; cabe en GPU de consumo de 8 GB, por ejemplo RTX 3070/4060 Ti, y en configuracion mixta CPU/GPU.
- GPU recomendadas: A100, H100, L40S o RTX 4090 para bf16; RTX 3090/4090 para Q8_0; GPUs de 8 GB para Q4_K_M.
- Opciones de despliegue: transformers (ejemplo oficial con `device_map="auto"`), llama.cpp y llama-server para GGUF; los metadatos del Hub incluyen el tag `text-generation-inference` y `endpoints_compatible`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HPC Assistant 8B (este modelo) | 8,19 B | No disponible | 0,9124 thinking on; 0,8662 thinking off (tasa de victoria media) | CC BY-NC-SA 4.0 | Hugging Face, safetensors y GGUF |
| ClusterPilot-4B 1.3 (hpc-assistant-qwen3-4b) | 4 B (base Qwen3-4B) | No disponible | 0,8612 en los mismos tres conjuntos | No disponible en la informacion proporcionada | Hugging Face |
| Qwen3-8B (base) | 8,19 B | No disponible | Referencia de partida; no puntuado en estos conjuntos | No disponible en la informacion proporcionada | Hugging Face (Qwen) |
| Qwen3-235B-A22B-Instruct-2507 | 235 B totales, 22 B activos | No disponible | Profesor de destilacion; usado tambien como juez | No disponible en la informacion proporcionada | Hugging Face (Qwen) |

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial y obligacion de compartir bajo la misma licencia las obras derivadas.
- Dependencia de documentacion externa: sin los fragmentos de documentacion que inyecta la aplicacion ClusterPilot, el modelo no conoce de forma fiable hechos del sitio (particiones, limites, almacenamiento); en los 25 casos reales de Leonardo bajo de 35 a 23 puntos sobre 50 sin documentos.
- Riesgo de alucinacion en datos especificos de cada cluster: el modelo esta entrenado con documentacion generica y puede inventar nombres de particiones, cuotas o rutas si no se le aporta contexto del sitio.
- Respuestas sin finalizar con thinking activado: 2 de 184 preguntas europeas y 2 de 25 casos del mentor quedaron sin respuesta; la model card cuenta como no respuesta cualquier razonamiento que no termina.
- Tool calling y modo de agente no se reprobaron para esta version; las metricas publicadas corresponden a los pesos bf16, no a los GGUF.
- Contaminacion residual: los prompts de entrenamiento contienen trazas de un cluster familiar reservado para test (Aalto, unas 3 por cada 30.000 muestreadas), igual que en los datos de la version 4B.
- Truncado de prompts: 46 de 136.452 secuencias de entrenamiento se cortaron al inicio por superar los 10.000 tokens, lo que puede afectar a preguntas con contexto muy largo al principio.
- Idiomas soportados no declarados en la model card; el uso en castellano u otros idiomas distintos del ingles no esta evaluado.
- Los resultados son tasas de victoria frente a Qwen3-4B base, no precision absoluta; las diferencias por debajo de 0,01 entre ejecuciones carecen de significado estadistico.
- La busqueda extendida mencionada en los resultados pertenece a la aplicacion y no a los pesos; el indice general de documentacion HPC no se distribuye.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VaibhavKKM/hpc-assistant-qwen3-8b
- Modelo hermano ClusterPilot-4B: https://huggingface.co/VaibhavKKM/hpc-assistant-qwen3-4b
- Aplicacion ClusterPilot: https://github.com/pparitoshh/alembic
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
