# Superstar111/pi05-yam-sharpa-knot14-clean1000-h50-15k

## Resumen

π0.5 two-arm knot student es un checkpoint de politica vision-language-action (VLA) derivado de π0.5, el modelo base de Physical Intelligence, y ajustado con la libreria openpi para una tarea robotica muy concreta: atar un nudo corredizo (overhand knot) con dos brazos YAM, cada uno equipado con una mano Sharpa Wave (56 articulaciones en total). El modelo recibe tres vistas de camara (cabeza y una por muneca) y una instruccion en lenguaje natural fija durante todo el episodio, y emite chunks de 50 filas de objetivos articulares a 10 Hz.

El autor del checkpoint es el usuario Superstar111 (no Physical Intelligence), y el repositorio contiene unicamente los pesos ajustados, no un modelo general. El entrenamiento se hizo exclusivamente en simulacion (MuJoCo-Warp) y el propio autor indica que no se ha ejecutado en un robot real. El resultado publicado es contundente: 0 nudos reales de 31 arranques evaluados, lo que convierte este checkpoint en un artefacto de investigacion fallido o preliminar mas que en un modelo utilizable.

Es relevante ahora porque documenta un caso real de ajuste fino de π0.5 con openpi sobre hardware bimanual de 56 articulaciones y porque expone con transparencia el protocolo de evaluacion y el resultado negativo, algo poco frecuente en checkpoints de robotica. El tamano del repositorio es de 12,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en π0.5 (transformer multimodal con proyecciones de accion) |
| Parametros totales | no disponible (el repo pesa 12,4 GB en pesos EMA) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (entrada de estado discreto con maximo de 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos openpi en precision original) |
| Idiomas soportados | no disponible (instruccion de tarea en ingles en la model card) |
| Licencia | no disponible (sujeta a los terminos de openpi y de pi05_base) |
| Formato de pesos | parametros openpi en `checkpoint/params/` (formato nativo de openpi, no safetensors ni GGUF declarados) |

## Arquitectura y entrenamiento

El modelo parte de `pi05_base` de openpi y se ajusta con la configuracion `pi05_knot_h50`: π0.5 con entrada de estado discreta (maximo 512 tokens), horizonte de accion 50 a 10 Hz y anchura de accion 56. Las proyecciones de accion del modelo base se ensancharon de 32 a 56 conservando sus valores, para acomodar las 56 articulaciones de las dos manos Sharpa Wave. El entrenamiento usa AdamW con recorte de gradiente en 1.0, EMA 0.999, aumento de imagen por defecto de openpi y batch de 64.

El entrenamiento se ejecuto en tres tramos consecutivos sobre 4 GPU H200, cada uno reiniciando el warm-up y una decodificacion coseno sobre su propia longitud: tramo 1 de 6.000 pasos (5e-5 a 5e-6, warm-up 500), tramo 2 de 4.000 pasos (3e-5 a 3e-6, warm-up 200) y tramo 3 de 5.000 pasos (2e-5 a 2e-6, warm-up 100), hasta 15.000 pasos totales. Los datos son 1.000 trayectorias simuladas exitosas: 300 generadas por un agente de codigo autonomo que construyo y ajusto un controlador a partir de una descripcion de tarea de una frase, y 700 recogidas despues con el controlador final del agente desde nuevos arranques de cuerda. Cada trayectoria se re-renderizo desde sus articulaciones y cuerda registradas, con path tracing sobre fotografias del banco de laboratorio, en tres vistas de 284 x 160 pixeles en JPEG calidad 95, generando 959.714 filas de entrenamiento.

## Capacidades

- Generacion de acciones motoras bimanuales: emite chunks de 50 filas de objetivos articulares para 56 articulaciones a 10 Hz.
- Percepcion visual multimodal: procesa tres vistas de camara (cabeza y dos munecas) de 284 x 160 pixeles.
- Seguimiento de instruccion en lenguaje natural: condicionada por la orden "tie an overhand knot in the rope".
- Manipulacion de cuerdas deformables en simulacion: la tarea objetivo es atar un nudo corredizo partiendo de un arco sobre el banco.
- Control de manos diestras: integra las 56 articulaciones de dos manos Sharpa Wave.
- No consta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles; la unica instruccion documentada esta en ingles.

## Casos de uso

- Investigacion en manipulacion deformable: servir de punto de partida para estudiar por que una politica VLA falla al atar nudos, comparando el checkpoint con el controlador que genero los datos.
- Reproduccion de experimentos openpi: el checkpoint y `RUN_INFO.txt` permiten reproducir la configuracion `pi05_knot_h50` y el protocolo de evaluacion en MuJoCo-Warp.
- Baseline negativo en robotica bimanual: util como referencia de "lo que no funciona" al disenar nuevas politicas para dos brazos YAM con manos Sharpa Wave.
- Estudio de ajuste fino con datos sinteticos: analizar el efecto de entrenar con 1.000 trayectorias re-renderizadas (path tracing sobre fotos) frente a datos reales.
- Evaluacion de protocolos de metrica: el criterio de nudo real (10 ultimos pasos con nudo, 3 cruces vistos desde arriba, sin mano sujetando la cuerda) es reutilizable para validar otros modelos.
- Docencia y divulgacion: caso practico de VLA con resultado negativo documentado de forma transparente, util para ensenar evaluacion rigurosa en robotica.
- No se recomienda su uso en produccion ni en robot real: el autor no lo ha probado fuera de simulacion y el resultado es de 0 nudos de 31.

## Benchmarks y rendimiento

| Metrica | Resultado | Protocolo |
|---|---|---|
| Nudos reales en simulacion | 0 de 31 arranques evaluados | Bucle cerrado en MuJoCo-Warp, 50 arranques fijos no vistos en entrenamiento; 31 juzgados, 19 no evaluados |
| Consulta de politica | cada 50 pasos, se ejecutan las 50 filas predichas sin recorte, hasta 2.000 pasos (200 s) a 10 Hz | Render de tres vistas con el mismo codigo que genero las imagenes de entrenamiento |
| Criterio de exito | nudo corredizo en cada uno de los ultimos 10 pasos, al menos 3 cruces vistos desde arriba, ninguna mano sujetando la cuerda al final, arranque no era nudo | Definicion del autor |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo es una politica robotica y no un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio de pesos ocupa 12,4 GB, por lo que se necesita al menos esa cantidad mas el estado del runtime y los buffers de imagen.
- GPU recomendadas: el entrenamiento se hizo en 4 GPU H200; para inferencia se requiere una GPU con suficiente memoria para los pesos completos, probablemente A100 80 GB o H100.
- Cabe en GPU de consumo: no confirmado; con 12,4 GB de pesos podria intentarse en una RTX 4090 de 24 GB si el runtime de openpi lo permite, pero no hay datos publicados.
- Opciones de despliegue: openpi (unica via documentada); no consta soporte de vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles; la politica se consulta cada 50 pasos a 10 Hz, lo que implica una inferencia cada 5 segundos en el bucle de evaluacion, pero no se publican tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π0.5 two-arm knot student (este checkpoint) | no disponible (12,4 GB) | no disponible (estado max. 512 tokens) | 0 nudos de 31 en simulacion | no disponible | Hugging Face, 0 descargas |
| openpi `pi05_base` (Physical Intelligence) | no disponible | no disponible | no disponible para esta tarea | terminos de openpi | publico via openpi |
| Controlador del agente autonomo (generador de datos) | no aplica (controlador clasico) | no aplica | genero 1.000 trayectorias exitosas en simulacion | no disponible | descrito en la model card, no publicado como modelo |

No se dispone de datos publicados de otros checkpoints comparables de la misma tarea para establecer una comparacion cuantitativa; la comparativa se limita al modelo base y al controlador que genero los datos.

## Limitaciones y advertencias

- Resultado funcional nulo: 0 nudos reales de 31 arranques evaluados; el modelo no completa la tarea en simulacion.
- Solo simulacion: el autor indica explicitamente que no se ha ejecutado en un robot real; el comportamiento en hardware fisico es desconocido.
- Evaluacion incompleta: 19 de los 50 arranques encolados no fueron evaluados, por lo que la metrica cubre solo 31.
- Datos de entrenamiento sinteticos: las imagenes se re-renderizaron con path tracing sobre fotografias, lo que puede introducir una brecha de dominio respecto a camaras reales.
- Una de las camaras de muneca no esta medida en un robot: la camara izquierda se situa en la imagen espejo de la derecha, sin validacion fisica.
- Licencia no disponible: no se declara licencia propia y el uso queda sujeto a los terminos de openpi y de `pi05_base`; el uso comercial no esta claro.
- Idiomas no disponibles: la unica instruccion documentada esta en ingles y no hay evidencia de generalizacion a otras ordenes.
- Riesgo de alucinacion motora: al ser una politica VLA, puede generar trayectorias plausibles pero fisicamente invalidas, como demuestra el resultado.
- Sin soporte de tool calling ni agentes: no es un modelo de proposito general y no debe evaluarse como tal.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin validacion externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-clean1000-h50-15k
- openpi (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
- Modelo base `pi05_base`: referenciado en openpi (no se proporciona URL directa en la informacion disponible)
- No se han encontrado papers, blogs, repos adicionales ni demos en la informacion proporcionada.
