# yuanzhang/GEAR-VLA

## Resumen

GEAR-VLA es un marco de vision-lenguaje-accion (VLA) disenado para conectar percepcion encarnada, razonamiento geometrico y control de robots. Lo desarrolla el autor identificado como `yuanzhang` y se publica bajo licencia MIT. La release incluye dos artefactos: GEAR-VLA Base, una politica preentrenada que incorpora un experto de acciones DiT y un proyector de estado del robot, y GEAR-VLA-9B, el backbone vision-lenguaje de aproximadamente 8.860 millones de parametros obtenido tras el preentrenamiento encarnado.

El modelo resuelve el problema de transferir conocimiento visual y linguistico general a tareas de manipulacion robotica. Para ello combina una rama visual 2D congelada (que preserva las representaciones semanticas del VLM original) con una rama VGGT entrenable que extrae geometria 3D multivista. Ambas corrientes se concatenan y se proyectan antes de entrar en el modelo de lenguaje.

Es relevante ahora porque propone tres disenos tecnicos concretos: aprendizaje de acciones de grueso a fino (combinando acciones latentes de videos de manipulacion con acciones discretizadas del robot), integracion de geometria 3D alineada semanticamente, y canonicalizacion de la encarnacion mediante un espacio de acciones relativo del efector final. El preentrenamiento uso unos 4,189 millones de muestras y 23.027,6 horas de datos de manipulacion, con 350.000 iteraciones sobre 240 NVIDIA H200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (backbone InternVL-VGGT) con rama visual 2D congelada + rama VGGT 3D entrenable; experto de acciones DiT en la politica Base |
| Parametros totales | 8.863.975.936 (GEAR-VLA-9B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (custom_code, arquitectura `internvl_vggt_chat`) |

## Arquitectura y entrenamiento

GEAR-VLA-9B emplea una arquitectura visual de doble rama. El codificador visual 2D original permanece congelado para preservar las representaciones semanticas preentrenadas, mientras que VGGT actua como codificador espacial 3D entrenable para razonamiento geometrico multivista. La implementacion actual usa el VGGT Aggregator y descarta sus cabezas de camara, profundidad, puntos y tracking. Las caracteristicas 2D (H2D) y 3D (H3D) se concatenan en la dimension de caracteristicas y pasan por un proyector MLP expandido; los pesos del proyector asociados a la via 2D se heredan del VLM preentrenado, mientras que la via 3D nueva se inicializa a cero, lo que preserva el comportamiento vision-lenguaje original al inicio del entrenamiento y permite aprender caracteristicas geometricas de forma progresiva.

El preentrenamiento encarnado uso aproximadamente 4,189 millones de muestras generales de vision-lenguaje y percepcion encarnada, junto con 23.027,6 horas de datos de robots y manipulacion egocentrica. Todas las tareas se formulan como prediccion autorregresiva de tokens bajo un objetivo unificado: para trayectorias con anotaciones de accion se predicen tanto tokens de accion estilo FAST como identificadores de accion latente; para videos sin anotaciones se aprende solo a partir de identificadores de accion latente. El entrenamiento se ejecuto durante 350.000 iteraciones en 240 GPU NVIDIA H200 con batch size de ocho por GPU. La politica Base anade al backbone un experto de acciones DiT y un proyector de estado del robot, y se afina con demostraciones para obtener una politica especifica de cada robot.

## Capacidades

- Comprension de imagenes y razonamiento vision-lenguaje heredado del backbone VLM preentrenado.
- Razonamiento encarnado: evaluado en EgoPlan2 y EmbSpatial, entre otros.
- Comprension espacial y geometria 3D multivista mediante la rama VGGT.
- Grounding visual y prediccion de affordances (ShareRobot-affordance).
- Razonamiento de trayectorias (ShareRobot-trajectory).
- Prediccion de acciones roboticas: tokens de accion estilo FAST e identificadores de accion latente.
- Soporte de multiples encarnaciones mediante canonicalizacion de estado y espacio de acciones relativo del efector final.
- Afinamiento sobre robots propios y sobre la suite LIBERO.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.

## Casos de uso

- Manipulacion robotica en laboratorio: afinar GEAR-VLA Base con demostraciones del robot propio para obtener una politica de control; el diseno de canonicalizacion de encarnacion permite reutilizar el backbone entre plataformas sin prompts semanticos especificos de robot.
- Benchmarking en LIBERO: entrenar y evaluar la politica sobre la suite LIBERO usando los ejemplos oficiales del repositorio, lo que permite comparar el rendimiento con otras politicas VLA de forma reproducible.
- Razonamiento espacial en entornos industriales: usar la rama VGGT para estimar relaciones geometricas multivista antes de planificar agarres o colocaciones, aprovechando que la via 2D congelada mantiene el conocimiento semantico.
- Prediccion de affordances para seleccion de puntos de agarre: el modelo ha sido evaluado en ShareRobot-affordance, por lo que puede emplearse para identificar regiones manipulables en imagenes de escena.
- Planificacion de trayectorias de efector final: con el espacio de acciones relativo unificado, el modelo puede generar trayectorias transferibles entre brazos roboticos distintos.
- Aprendizaje a partir de video sin anotaciones: los identificadores de accion latente permiten aprovechar videos de manipulacion humana o robotica sin etiquetas de accion para preentrenar o adaptar el modelo.
- Despliegue de inferencia remota: el repositorio incluye documentacion de `remote_inference.md` para servir checkpoints afinados desde un servidor y consumirlos desde el robot.
- Comprension visual general: el backbone GEAR-VLA-9B puede usarse como VLM para tareas de entendimiento de imagen, aunque su entrenamiento esta orientado a percepcion encarnada.

## Benchmarks y rendimiento

La model card indica evaluacion en EgoPlan2, Where2Place, RefSpatial-bench, ShareRobot-affordance, ShareRobot-trajectory, BLINK, EmbSpatial, ERQA, SAT y CVBench, pero los resultados numericos se presentan unicamente en imagenes (radar y graficas de rendimiento) y no como cifras textuales en la informacion proporcionada.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion. Como referencia orientativa, un modelo de 8.860 millones de parametros en FP16 requiere aproximadamente 17,7 GB solo para pesos, a lo que hay que sumar el estado del optimizador en entrenamiento y las activaciones; en cuantizacion de 8 bits serian unos 8,9 GB y en 4 bits unos 4,4 GB, aunque no se confirman formatos de cuantizacion soportados.
- GPU recomendadas: el preentrenamiento se realizo en 240 NVIDIA H200, lo que indica que el entrenamiento completo requiere hardware de centro de datos. Para inferencia no se especifican requisitos.
- Cabe en GPU de consumo: no confirmado. Por tamano de pesos, una GPU con 24 GB (RTX 4090) podria alojar el modelo en FP16 ajustadamente, pero la rama VGGT y el experto de acciones anaden memoria no cuantificada en la informacion.
- Opciones de despliegue: el repositorio oficial incluye instrucciones de despliegue e inferencia remota (`docs/remote_inference.md`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos VLA ni datos numericos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al entrenarse con datos de manipulacion robotica y egocentrica, es probable que herede sesgos de esos dominios, pero no se cuantifica.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un VLA orientado a control, los errores de prediccion de accion tienen consecuencias fisicas directas.
- Longitud de contexto e idiomas soportados no documentados, lo que limita la planificacion de despliegues multilingues o con historiales largos.
- La implementacion actual de VGGT usa solo el Aggregator y no las cabezas de camara, profundidad, puntos o tracking, por lo que no se obtienen esas salidas geometricas explicitas.
- El repo ocupa 36,7 GB y requiere `custom_code` y la arquitectura `internvl_vggt_chat`, lo que exige `trust_remote_code` y complica la integracion con stacks estandar.
- Licencia MIT: permite uso comercial, pero conviene verificar las licencias de los componentes heredados (backbone VLM y VGGT) antes de produccion.
- El modelo tiene solo 59 descargas y 1 like en el momento de la consulta, lo que indica validacion externa muy limitada.
- No se documentan formatos de cuantizacion ni requisitos de hardware para inferencia, lo que dificulta estimar costes de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/yuanzhang/GEAR-VLA
- Pagina del proyecto: https://babynabeauty.github.io/gear-vla-p/
- Paper (arXiv 2606.08530): https://arxiv.org/pdf/2606.08530
- Dataset: https://huggingface.co/datasets/yuanzhang/GEAR-VLA-Dataset
- Repositorio GitHub: https://github.com/babynabeauty/GEAR-VLA
- Ejemplo de afinamiento en robot propio: https://github.com/babynabeauty/GEAR-VLA/tree/main/examples/custom_robot
- Ejemplo LIBERO: https://github.com/babynabeauty/GEAR-VLA/tree/main/examples/libero
- Documentacion de inferencia remota: https://github.com/babynabeauty/GEAR-VLA/blob/main/docs/remote_inference.md
- Pesos Base: https://huggingface.co/yuanzhang/GEAR-VLA/tree/main/gear_vla_base
