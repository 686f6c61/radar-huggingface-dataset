# vosldtgbj/Qwen4-35B-A3B-Orenda-Harbor-AgentRL-019-V4-BF16

## Resumen

Qwen4-35B-A3B-Orenda-Harbor-AgentRL-019-V4-BF16 es un checkpoint de inferencia en BF16 completo derivado del modelo oficial Qwen4-35B-A3B, publicado por el usuario independiente vosldtgbj. Se trata de un ajuste mediante aprendizaje por refuerzo (RL) sobre tareas de ingenieria de software y terminal multiturno, entrenado por el experimento "Orenda Harbor" (serie 019). El modelo propone acciones en un sandbox, observa los resultados y continua hasta que la tarea puede ser evaluada, recibiendo una unica puntuacion final por trayectoria aceptada. Se entrenaron adaptadores de bajo rango (LoRA) que posteriormente se fusionaron en pesos estandar de Qwen4.

El modelo base es un MoE de 35B parametros nominales con unos 3B parametros activos por token (designacion A3B), mas aproximadamente 20B en embeddings de n-gramas y 2B en prediccion multitoken. La arquitectura hybrida de atencion combina capas Gated DeltaNet y Qwen Sparse Attention, con una ventana de contexto configurada de hasta 1.048.576 posiciones. El checkpoint V4 incorpora cuatro actualizaciones acumulativas del optimizador sobre 2.048 trayectorias aceptadas, 81.286 llamadas al modelo y 75.029.704 tokens de respuesta aceptados, repartidos en 256 entradas de tarea de 7 datasets de Harbor Hub.

Este release es relevante para quienes investigan RL sobre agentes de software: documenta una metodologia basada en comparar resultados distintos sobre la misma tarea sin parches de referencia supervisados. Sin embargo, es un checkpoint intermedio sin evaluacion independiente en held-out, y la propia model card advierte que no valida calidad de imagen/video, decodificacion especulativa ni comportamiento a un millon de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE hibrida: 40 capas, atencion hibrida con 10 repeticiones de 3 capas Gated DeltaNet y 1 capa Qwen Sparse Attention; top-8 de 256 expertos enrutados mas 1 experto compartido; encabezado de vision y componente de prediccion multitoken de una capa |
| Parametros totales | 56.823.261.843 en metadatos del Hub (35B nominales en el modelo base; ~20B en embeddings de n-gramas y 2B en prediccion multitoken) |
| Parametros activos | ~3B por token (designacion A3B) |
| Longitud de contexto | 1.048.576 posiciones configuradas en config.json |
| Tipos de cuantizacion | No disponible (release en BF16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (33 shards, 113.646.722.552 bytes, ~105,8 GiB) |

Configuracion adicional heredada del base: clase `Qwen4MoeForConditionalGeneration` (tipo `qwen4_moe`), ancho oculto 2.048, vocabulario 248.320, DeltaNet con 16 cabezas de clave y 32 de valor de ancho 128, atencion dispersa con 16 cabezas de query, 2 de clave/valor, ancho de cabeza 256 e indexador con presupuesto 2.048, expertos con ancho intermedio 512 y embedding de n-gramas en capa ID 2 con vocabulario base de 10.000.000 y ancho 2.048.

## Arquitectura y entrenamiento

El stack de lenguaje tiene 40 capas con ancho oculto 2.048 y vocabulario de 248.320 tokens. La atencion es hibrida: diez repeticiones de tres capas Gated DeltaNet y una capa de Qwen Sparse Attention. Las capas DeltaNet usan 16 cabezas de clave y 32 de valor de ancho 128; las de atencion dispersa usan 16 cabezas de query, 2 de clave/valor, ancho de cabeza 256 e indexador con presupuesto de 2.048. El MoE enruta a top-8 de 256 expertos mas un experto compartido, con ancho intermedio 512. Se conservan el codificador de vision y el componente de prediccion multitoken de una sola capa.

El entrenamiento de RL partio de los pesos oficiales post-entrenados de Qwen/Qwen4-35B-A3B (revision c93e56b88723044caa5fb44d752795e41f7a0cc8) con factores LoRA inicializados de nuevo. El modelo proponia acciones en un sandbox multiturno sobre repositorios y terminal, observaba los resultados y recibia una unica puntuacion final por trayectoria. El aprendiz sube o baja la probabilidad de las acciones aceptadas respecto a intentos alternativos sobre la misma tarea, sin parche de referencia ni etiquetas de correccion por comando. La cadena de checkpoints es V0 oficial → V1 → V2 → V3 → V4; la cuarta actualizacion anade 64 entradas de tarea y 512 trayectorias. Acumulado hasta la fecha: 256 entradas de tarea en 7 datasets de Harbor Hub, 2.048 trayectorias, 81.286 llamadas al modelo y 75.029.704 tokens de respuesta aceptados. La configuracion de rollout usaba paralelismo tensorial y de expertos 2 sobre un par de H200 por motor, con el embedding de n-gramas en memoria de host. Todas las actualizaciones estan fusionadas en este export como modelo independiente; aplicar de nuevo el adaptador de entrenamiento duplicaria la actualizacion.

## Capacidades

- Generacion de texto y razonamiento multiturno en tareas de software y terminal.
- Ejecucion de ciclos de accion-observacion en sandbox: el modelo propone comandos y ediciones, observa los resultados y continua hasta que la tarea puede evaluarse.
- Ingenieria de software y agentes: resolucion de tareas de repositorio, edicion de codigo y ejecucion de pruebas dentro del entorno de Harbor.
- Capacidades de imagen-texto heredadas de la arquitectura del base (pipeline image-text-to-text), aunque el RL solo uso texto y herramientas y no se validan calidad de vision, video ni decodificacion especulativa.
- Contexto configurado de 1.048.576 posiciones, si bien solo el limite de llamadas del entrenamiento estaba sustancialmente por debajo.
- Soporte multilingue: no disponible (no se documentan idiomas).
- Tool calling y modo de razonamiento: no documentados en la informacion disponible.

## Casos de uso

- Agentes de mantenimiento de repositorios: el modelo puede recibir un issue o tarea, proponer ediciones, ejecutar las pruebas en un sandbox y iterar hasta obtener una verificacion, que es exactamente el regimen con el que se entreno.
- Resolucion de tareas de terminal multiturno: util como policy en entornos Harbor con verificador automatico, porque el modelo esta adaptado a observar salidas de comandos y ajustar acciones.
- Automatizacion de flujos de CI de caracter experimental: puede integrarse como policy en pipelines de evaluacion, aunque al ser un checkpoint intermedio debe tratarse como candidato a validar antes que como solución de produccion.
- Investigacion en RL para agentes: sirve como linea base documentada para estudiar el aprendizaje a partir de resultados contrastados sobre la misma tarea, con metadatos de 2.048 trayectorias y 256 entradas de tarea.
- Comparacion de estrategias sobre una tarea: el modelo permite probar politicas distintas frente al mismo verificador y analizar diferencias de comportamiento entre intentos aceptados y rechazados.
- Generacion de codigo en entornos con verificacion: puede usarse en tareas donde exista un test que valide la correccion, aprovechando la entrenabilidad hacia trayectorias puntuadas positivamente.
- Despliegue experimental con vision y texto: el pipeline declara image-text-to-text, aunque la calidad de imagen no esta validada y no se recomienda como caso de uso en produccion sin evaluacion propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que es un checkpoint intermedio y que no se reporta ninguna puntuacion de calidad independiente en held-out.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato oficial. El repo ocupa ~105,8 GiB en BF16 (33 shards; el tuo indica 113,7 GB). Con cuantizacion de 8 bits o 4 bits seria previsiblemente menor, pero no se documentan variantes cuantizadas.
- GPU recomendadas: la configuracion de rollout del propio entrenamiento usaba un par de H200 por motor con paralelismo tensorial y de expertos 2 y el embedding de n-gramas en memoria de host; es la referencia mas concreta disponible.
- Cabida en GPU de consumo: no disponible; con ~106 GiB en BF16 no cabe en las GPU de consumo actuales sin cuantizacion, y no hay variantes documentadas.
- Opciones de despliegue: se requiere una version del stack de inferencia que soporte explicitamente Qwen4 MoE y su tokenizador. No se documentan configuraciones de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Orenda-Harbor-AgentRL-019-V4-BF16 | 56,8B en metadatos Hub (35B nominales) | ~3B | 1.048.576 configurado | Apache 2.0 | Checkpoint intermedio sin evaluacion independiente |
| Qwen/Qwen4-35B-A3B (base oficial) | 35B nominales | ~3B | 1.048.576 configurado | No disponible en la informacion | Modelo base oficial post-entrenado del que deriva |
| V1, V2 y V3 de la misma serie Orenda | Mismo base | ~3B | Mismo base | Apache 2.0 | Checkpoints previos de la misma cadena, con menos actualizaciones acumulativas |

No se dispone de resultados de rendimiento comparativos para justificar una tabla de benchmarks frente a alternativas.

## Limitaciones y advertencias

- Checkpoint intermedio: no existe evaluacion independiente en held-out, por lo que el efecto real de las cuatro actualizaciones de RL no esta cuantificado.
- Aplicar de nuevo el adaptador de entrenamiento duplica la actualizacion; el repositorio debe servirse directamente como modelo fusionado.
- Solo se entreno con interacciones de texto y herramientas; no hay validacion de la calidad de imagen o video, ni de decodificacion especulativa, ni del comportamiento a un millon de tokens.
- La designacion A3B implica calculo condicional: aunque solo se activan ~3B parametros por token, el servidor debe almacenar el checkpoint completo, incluidos los expertos que un token concreto no activa.
- Riesgo de alucinacion: no documentado de forma especifica, pero al ser un modelo generativo de texto y codigo conviene verificar las acciones propuestas con un motor de ejecucion o verificador.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: Apache 2.0, sin condiciones adicionales documentadas, pero al derivar de un modelo base conviene revisar la licencia y condiciones del modelo origen antes de uso comercial.
- El repositorio excluye estado del optimizador, adaptadores separados, paquetes de tarea, prompts, trayectorias, contenido del sandbox y registros de infraestructura privada; no puede usarse como dataset de reproduccion.
- Uso en produccion: no recomendado sin evaluacion propia y sin una version del stack de inferencia validada para Qwen4 MoE y su tokenizador.

## Enlaces

- Hugging Face: https://huggingface.co/vosldtgbj/Qwen4-35B-A3B-Orenda-Harbor-AgentRL-019-V4-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del base citada en la model card: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Model card del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/c93e56b88723044caa5fb44d752795e41f7a0cc8/README.md
- V1: https://huggingface.co/vosldtgbj/Qwen4-35B-A3B-Orenda-Harbor-AgentRL-019-V1-BF16
- V2: https://huggingface.co/vosldtgbj/Qwen4-35B-A3B-Orenda-Harbor-AgentRL-019-V2-BF16
- V3: https://huggingface.co/vosldtgbj/Qwen4-35B-A3B-Orenda-Harbor-AgentRL-019-V3-BF16
- Perfil del autor: https://huggingface.co/vosldtgbj
- Paper LoRA (arxiv:2106.09685): https://arxiv.org/abs/2106.09685
- Paper citado en los tags (arxiv:2610.11959): https://arxiv.org/abs/2610.11959
