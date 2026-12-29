# zcheng256/Tesuji-4B

## Resumen
Tesuji-4B es un modelo de vision-lenguaje de 4B (5,17 mil millones de parametros en los pesos completos, segun metadatos del Hub) desarrollado por el usuario zcheng256 y afinado a partir de Qwen/Qwen3.5-4B. Su proposito es actuar como "robot-use agent": lee dos vistas de camara (camara fija y camara de muneca), el estado del robot y el historial de interaccion, y emite un comando de efector final para manipulacion robotica en bucle cerrado.

El modelo se publica junto al proyecto Rehearse-4B, centrado en el entrenamiento supervisado de una politica de manipulacion sobre la suite LIBERO. Segun la model card, el pipeline completo consume 10,694 horas-GPU de A100 y consta de mid-training de lenguaje (32 actualizaciones), mid-training visual (64 actualizaciones) y SFT multiturno (2.560 actualizaciones), con 169.984 respuestas supervisadas en total.

Su relevancia actual radica en que demuestra que un VLM de solo 4B puede alcanzar tasas de exito competitivas en tareas roboticas de horizonte largo (74,2% en tareas Long) con un presupuesto de entrenamiento muy reducido, y con inferencia sin optimizaciones especificas a 0,692 s por decision en una unica A100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3.5-4B, transformador multimodal de entrada imagen-texto a texto; el tipo qwen3_5 aparece en los tags) |
| Parametros totales | 5.174.964.736 (pesos completos, metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tamano del repo: 10,4 GB) |

## Arquitectura y entrenamiento
Tesuji-4B parte de Qwen/Qwen3.5-4B, un modelo multimodal de entrada imagen-texto, y se especializa mediante tres etapas de aprendizaje supervisado. El pipeline publicado en el proyecto Rehearse-4B se detalla asi:

- **Mid-training de lenguaje**: 32 actualizaciones, 0,545 horas-GPU A100. El modelo practica la conversion de instrucciones y objetivos recordados en comandos relativos.
- **Mid-training visual**: 64 actualizaciones, 0,486 horas-GPU. El modelo aprende a inferir movimiento, predecir resultados y responder a acciones fallidas.
- **SFT multiturno**: 2.560 actualizaciones, 9,663 horas-GPU, sobre 2,5 pasadas. El modelo completa tareas mas largas y se recupera de errores.

En total, 2.656 actualizaciones y 169.984 respuestas supervisadas, con un coste agregado de 10,694 horas-GPU A100 (1 h 20 min 12 s sobre ocho A100 de 80 GB, excluyendo preentrenamiento base, preparacion de datos, inferencia del modelo profesor, extraccion de caracteristicas y ejecuciones de desarrollo). El dataset asociado es zcheng256/Rehearse-4B-Data, que incluye dialogos originales, imagenes, mascaras de supervision y orden de batch. La model card describe el entrenamiento como exclusivamente supervisado, sin mencionar RLHF ni DPO.

## Capacidades
- Recepcion de entrada multimodal: dos vistas de camara (camara fija `[agentview]` y camara de muneca `[wrist]`), mas estado del robot e historial de interaccion.
- Generacion de comandos de efector final en bucle cerrado, un comando por paso, a partir de instrucciones en lenguaje natural.
- Razonamiento multiturno sobre la tarea, con capacidad de recordar objetivos y recuperarse de acciones fallidas.
- Prediccion de resultados de la accion y respuesta ante acciones fallidas.
- Operacion con modo de pensamiento desactivado (la demo de la model card indica "Thinking disabled").
- Formato conversacional estructurado en roles System (interfaz del robot, convenciones de camara y tarea) y User (estado actual, recordatorio de accion e imagenes etiquetadas).
- Compatibilidad con `endpoints_compatible` segun los tags del Hub.
- Capacidad multilingue: solo ingles declarado.

## Casos de uso
- **Manipulacion robotica en laboratorio sobre LIBERO**: el modelo actua como politica end-to-end que traduce instrucciones como "put the black bowl in the bottom drawer and close it" en secuencias de comandos de efector final, con una tasa de exito del 87,15% en 2.000 episodios evaluados.
- **Tareas de horizonte largo con recuperacion de errores**: en la evaluacion, las tareas Long suben del 69,8% al 74,2% tras el mid-training visual, lo que lo hace adecuado para secuencias de decenas de pasos (la demo completa la tarea del cajon en 19 acciones).
- **Investigacion en robot learning con presupuesto reducido**: el proyecto documenta 10,694 horas-GPU A100 para el post-entrenamiento completo, de modo que un grupo pequeno puede reproducir el pipeline con el dataset y el codigo publicados.
- **Prototipado de agentes roboticos en simulacion con bucle cerrado rapido**: 0,692 s de mediana 0,672 s por decision en una sola A100 sobre 320 decisiones de 80 inicios, sin optimizaciones especificas, permite iterar sobre politicas en tiempo casi real (20 Hz de movimiento combinado con 13,45 s de tiempo de decision medido en la demo).
- **Evaluacion comparativa de politicas VLM**: las trazas de evaluacion y los resultados por pares publicados permiten usar Tesuji-4B como referencia contra configuraciones de control (por ejemplo, Language + SFT frente a Language + Visual + SFT).
- **Generacion de datos y destilacion supervisada en robotica**: el dataset Rehearse-4B-Data, con dialogos, imagenes, mascaras y orden de batch, sirve como semilla para entrenar variantes sobre otros modelos base.

## Benchmarks y rendimiento

Evaluacion sobre 40 tareas con 50 inicios cada una, un intento por inicio (2.000 episodios LIBERO):

| Tasa de exito (%) | Spatial | Object | Goal | Long | LIBERO |
|:---|---:|---:|---:|---:|---:|
| Language + SFT | 87,8 | 97,8 | 86,2 | 69,8 | 85,40 |
| Tesuji-4B (Rehearse-4B) | 88,8 | 98,8 | 86,8 | 74,2 | 87,15 |
| Ganancia (puntos porcentuales) | +1,0 | +1,0 | +0,6 | +4,4 | +1,75 |

El mid-training visual incrementa las completaciones de 1.708 a 1.743; 22 de los 35 exitos adicionales corresponden a tareas Long. No se han publicado resultados de benchmarks generales de lenguaje (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- **VRAM estimada**: no disponible de forma explicita. Con 5,17 mil millones de parametros en BF16, la inferencia requiere del orden de 10-12 GB de VRAM; los ejemplos usan `dtype=torch.bfloat16`.
- **GPU empleadas en el proyecto**: A100 de 80 GB para entrenamiento (ocho unidades) y una unica A100 para inferencia y demo.
- **GPU recomendadas**: A100 para reproducir las cifras publicadas; no se documentan pruebas en GPU de consumo.
- **Opciones de despliegue**: Transformers 5.10.4 con `AutoModelForImageTextToText` y `AutoProcessor`, PyTorch, Accelerate, Pillow y Hugging Face Hub. No se mencionan vLLM, llama.cpp,TGI ni Ollama.
- **Latencia**: 0,692 s por decision de media sobre 320 decisiones de 80 inicios; mediana de 0,672 s; percentil 95 de 0,792 s, medida desde observacion preparada hasta comando parseado, sin optimizaciones especificas de politica.
- **Throughput**: no disponible.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas frente a otros modelos de la misma categoria. La model card solo compara Tesuji-4B con su configuracion de control interna (Language + SFT) en las mismas 40 tareas de LIBERO, con los resultados reflejados en la tabla de benchmarks.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; la model card no documenta analisis de sesgo.
- Riesgo de alucinacion: no se cuantifica; al emitir comandos de efector final en bucle cerrado, un comando erroneo puede llevar a fallo de tarea o movimiento inseguro.
- Cobertura idiomatica limitada: solo ingles declarado.
- La evaluacion se restringe a la suite LIBERO (40 tareas, 50 inicios cada una); el rendimiento fuera de ese dominio o sobre robot fisico no se documenta.
- Las cifras de entrenamiento excluyen preentrenamiento base, preparacion de datos, inferencia del modelo profesor, extraccion de caracteristicas y ejecuciones de desarrollo.
- Licencia Apache 2.0, sin restricciones comerciales documentadas en la informacion disponible.
- El modo de pensamiento esta desactivado en la demo publicada; no se documenta el comportamiento con razonamiento activado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/zcheng256/Tesuji-4B
- Variante LIBERO: https://huggingface.co/zcheng256/Rehearse-4B-LIBERO
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/zcheng256/Rehearse-4B-Data
- Resultados y trazas de evaluacion: https://huggingface.co/datasets/zcheng256/rehearse-4b-libero-eval-results
- Resultados por pares (outcomes): https://huggingface.co/datasets/zcheng256/Rehearse-4B-Data/tree/main/outcomes
- Repositorio de codigo: https://github.com/JayCheng113/Rehearse-4B
- Leaderboard RUA: https://littleor.github.io/RUA-Leaderboards/model/rehearse-4b/
- Demo en video: https://huggingface.co/zcheng256/Rehearse-4B-LIBERO/resolve/main/assets/drawer.mp4
