# PiXelManKao/act_r123b_r5

## Resumen

ACT R5 (`PiXelManKao/act_r123b_r5`) es un checkpoint de politica robotica basado en la arquitectura ACT (Action Chunking Transformer) de LeRobot, desarrollado por PiXelManKao para la tarea simulada de apilar vasos (*cup stacking*). El modelo recibe imagenes frontales y de muneca junto con nueve posiciones articulares y produce ocho componentes de accion, con un tamano total de 51.673.736 parametros y un repositorio de 0,2 GB en formato safetensors.

El checkpoint E es el resultado de afinar, durante 5.000 actualizaciones, el checkpoint C del modelo base R4 sobre un conjunto de 538 + 9 + 20 demostraciones simuladas en Isaac Sim 5.1.0 con LeRobot 0.4.4. Su relevancia radica en que documenta de forma exhaustiva y reproducible una evaluacion en simulacion con 488/500 episodios exitosos (97,6 %) en diez semillas distintas, incluyendo auditorias, logs de rollout y videos.

No es un modelo de lenguaje: es una politica de imitacion para control robotico en simulacion, por lo que las filas de la ficha relativas a idiomas, contexto o tool calling no aplican y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) sobre LeRobot |
| Parametros totales | 51.673.736 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de observacion: chunk de 100 pasos de accion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de politica robotica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Tamano del repositorio | 0,2 GB |
| Modelo base | PiXelManKao/act_r123b_r4 (checkpoint C) |
| Entradas | imagenes frontal y de muneca + 9 posiciones articulares |
| Salidas | 8 componentes de accion |
| Chunk size | 100 |
| Coeficiente de temporal ensembling | 0,01 |
| SHA-256 de pesos | 96d1f797e7a7fb7dfcca9c67c04d0230fa8ad2f7258925a923e5de79ca6cdbb3 |

## Arquitectura y entrenamiento

La arquitectura es ACT (Action Chunking Transformer): un transformer que predice un bloque (*chunk*) de 100 acciones futuras a partir de las observaciones visuales (vista frontal y de muneca) y del estado articular (9 posiciones). En inferencia se ejecuta una accion por consulta con *temporal ensembling* de coeficiente 0,01.

El entrenamiento parte del checkpoint C de `PiXelManKao/act_r123b_r4` y realiza 5.000 actualizaciones con optimizador AdamW nuevo, semilla 1000, batch de 8 y learning rate 1e-6 aplicado tambien al backbone. Los datos proceden del conjunto fusionado `Cody/cup_stacking_r12345` (alias local), con 538 + 9 + 20 demostraciones recogidas en Isaac Sim 5.1.0 sobre LeRobot 0.4.4 con una NVIDIA L40S. La politica de entrenamiento usa 100 pasos de accion y no aplica temporal ensembling. Se documentan tambien el checkpoint D (continuacion de C sobre 547 episodios, SHA-256 e7244953a9777546efbca36d165540579a60a4cf1573e4e59a0bdc5d8d810177), aunque solo se distribuyen los pesos de E y no se incluye estado del optimizador.

## Capacidades

- Control robotico por imitacion en simulacion: apilar vasos a partir de observaciones visuales y estado articular.
- Prediccion de chunks de accion de 100 pasos con ejecucion de una accion por consulta y temporal ensembling.
- Fusion de dos vistas de camara (frontal y de muneca) con 9 posiciones articulares como entrada.
- Generalizacion a variaciones de posicion inicial, iluminacion e instrucciones dentro del dominio cubierto por la evaluacion (16/16 en ambas rejillas de posicion, 9/9 en iluminacion, 353 referencias de nombre y 214 de color verificadas).
- No dispone de generacion de texto, razonamiento simbolico, tool calling, capacidades de agente ni soporte multilingue.

## Casos de uso

- Evaluacion de politicas de imitacion en simulacion: usar el checkpoint como referencia reproducible para comparar variantes de ACT (C, D, E) con los JSONL de comparacion incluidos en `validation/comparison/results`.
- Transferencia de politicas a robot real como punto de partida: los pesos safetensors y el `config.json` raiz permiten cargar la politica en LeRobot y evaluar su comportamiento antes de desplegar en hardware.
- Investigacion en aprendizaje por imitacion: el repositorio incluye perdidas de entrenamiento cada 100 pasos, tablas de recogida de datos y configuraciones de control, utiles para estudiar el efecto de afinar desde un checkpoint previo con learning rate bajo.
- Benchmark de tareas de manipulacion: la tarea de apilar vasos con criterios de exito medibles (offset horizontal <= 2 cm, vaso azul 8-10 cm mas alto en 20 s simulados) sirve como banco de pruebas estandarizado.
- Analisis de robustez y generalizacion: los diez seeds y los logs de rollout permiten estudiar variabilidad entre episodios y modos de fallo (los siete timeouts frescos ocurrieron cerca del robot; las transferencias largas en el lado cercano lograron 12/17 frente a 231/233 en el resto).
- Docencia y reproduccion de experimentos: el proyecto incluye codigo de evaluacion (`eval/cup_stacking_eval.py`), scripts de analisis y un visor de LeRobot para inspeccionar las demostraciones de entrenamiento.

## Benchmarks y rendimiento

Resultados publicados en simulacion (4 entornos, 50 episodios por ejecucion; exito si cada offset horizontal esta dentro de 2 cm y el vaso azul queda 8-10 cm mas alto en 20 s simulados):

| Evaluacion | Episodios exitosos | Tasa |
|---|---:|---:|
| Comparacion de equipos, seed 42 | 49/50 | 98,0 % |
| Seeds iniciales 42-44, 46-47 | 245/250 | 98,0 % |
| Seeds frescos 48-52 tras congelar E | 243/250 | 97,2 % |
| Dos repeticiones de seeds 42 y 46 | 196/200 | 98,0 % |
| Validacion final con repeticiones | 439/450 | 97,56 % |
| Diez seeds distintos, primera ejecucion | 488/500 | 97,6 % |

Primeras ejecuciones por seed (resueltos sobre 50):

| Seed | 42 | 43 | 44 | 46 | 47 | 48 | 49 | 50 | 51 | 52 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Resueltos / 50 | 49 | 49 | 49 | 49 | 49 | 48 | 48 | 50 | 49 | 48 |
| Porcentaje | 98 | 98 | 98 | 98 | 98 | 96 | 96 | 100 | 98 | 96 |

Otras metricas registradas: los episodios exitosos promediaron 9,08 segundos simulados; la latencia sincronizada de la politica fue de 52,18 ms por batch de media (p95 60,12 ms), por encima de un presupuesto de tiempo real de 60 Hz. En una grabacion posterior del seed 42 se obtuvo 50/50, pero ese registro no se aislo como factor causal y queda excluido de los agregados; la puntuacion original del seed 42 sigue siendo 49/50.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 51,7 millones de parametros en safetensors (fp32 ~207 MB, fp16/bf16 ~103 MB) el peso cabe holgadamente en cualquier GPU consumer, aunque el consumo real depende del runtime de LeRobot y de los buffers de observacion.
- GPU empleada en entrenamiento: NVIDIA L40S.
- GPU recomendadas: no se especifican; por tamano del modelo, cualquier GPU con al menos unos pocos GB de VRAM es suficiente para inferencia.
- Cabe en GPU consumer: si, por el tamano de los pesos; no hay datos publicados de latencia en GPU consumer.
- Opciones de despliegue: LeRobot 0.4.4 (libreria declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput: 52,18 ms por batch de media y p95 de 60,12 ms en la configuracion de evaluacion (sincronizada, 4 entornos), por encima del presupuesto de 60 Hz.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACT R5 (este) | 51.673.736 | Cup stacking simulado | 488/500 (97,6 %) en 10 seeds | no disponible | Hugging Face (31 descargas) |
| ACT R4 checkpoint C (`PiXelManKao/act_r123b_r4`) | no disponible | Cup stacking simulado | no disponible en esta ficha | no disponible | Hugging Face (modelo base) |
| ACT R4 checkpoint D | no disponible | Cup stacking simulado | no disponible en esta ficha | no disponible | Solo configuracion de control; pesos no distribuidos |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo se ha evaluado en la tarea simulada de apilar vasos; no hay evidencia de transferencia a robot real ni a otras tareas.
- Tasa de exito fuera de cobertura no disponible: la evaluacion clasifico los 500 layouts como cubiertos en los tres ejes, pero no se midio el rendimiento en configuraciones fuera de ese rango.
- Debilidad en transferencias largas en el lado cercano: 12/17 frente a 231/233 en el resto de episodios.
- Todos los timeouts frescos (siete) ocurrieron cerca del robot, lo que sugiere un modo de fallo localizado.
- Latencia por encima del presupuesto de tiempo real de 60 Hz (media 52,18 ms, p95 60,12 ms por batch), relevante para despliegue sincronizado.
- El resultado 50/50 de la grabacion del seed 42 no se aislo como efecto causal y esta excluido de los agregados; no debe citarse como mejora.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- No se incluye estado del optimizador, por lo que no es posible reanudar el entrenamiento exactamente desde este checkpoint.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.
- Solo se distribuyen los pesos del checkpoint E; los checkpoints D y C no estan incluidos en este repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PiXelManKao/act_r123b_r5
- Modelo base R4: https://huggingface.co/PiXelManKao/act_r123b_r4
- Checkpoint C de R4: https://huggingface.co/PiXelManKao/act_r123b_r4/tree/690a2c089f627747fed71a8ebceef8734006b2ee
- Datos y orden de fusion de R5: https://huggingface.co/datasets/PiXelManKao/cup_stacking_r5/tree/8eb4153f51fe3f738b7a759b5b99567d3625fa4a
- Logs de rollout: https://huggingface.co/PiXelManKao/act_r123b_r5/tree/main/rollouts
- Videos de rollout (seed 42): https://huggingface.co/PiXelManKao/act_r123b_r5/tree/main/rollout_videos/seed42
- Visor LeRobot del dataset R5: https://huggingface.co/spaces/lerobot/visualize_dataset?dataset=PiXelManKao/cup_stacking_r5&episode=0
- Codigo, reproduccion e interpretacion: https://github.com/Qian-0203/physical-ai26-course-project/tree/main/group/r5
