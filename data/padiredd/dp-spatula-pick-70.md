# padiredd/dp-spatula-pick-70

## Resumen

`dp-spatula-pick-70` es una política de manipulación robótica de tipo Diffusion Policy publicada por el usuario padiredd en Hugging Face bajo el ecosistema LeRobot. El modelo controla el brazo izquierdo del robot ROBOTIS FFW SG2 para coger una espátula de la mesa por el mango y mantenerla levantada, tarea en la que el brazo derecho no interviene. La política recibe el estado articular del brazo izquierdo, dos cámaras (cabeza y muñeca izquierda) y una instrucción de texto fija, y devuelve posiciones articulares absolutas a 15 Hz.

Su relevancia radica en que ha sido entrenada únicamente con demostraciones simuladas sobre 70 espátulas distintas en Isaac Sim 5.1, con el objetivo explícito de generalizar a espátulas no vistas. El checkpoint principal corresponde al paso 100.000 y en pruebas de simulación alcanza 92 de 100 éxitos con 20 espátulas nuevas cuando se introduce el retardo de 0,6 s propio del robot real.

El modelo tiene 274.233.800 parámetros en pesos completos y el repositorio ocupa 11,0 GB, incluyendo los checkpoints intermedios del paso 10.000 al 90.000. No se ha probado en un robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy: ResNet-18 por cámara + U-Net 1-D condicional, DDPM/DDIM |
| Parametros totales | 274.233.800 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | n_obs_steps = 1, horizon = 64, n_action_steps = 32 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucción de texto fija en inglés: "pick up the spatula with the left arm") |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

La política combina un extractor visual ResNet-18 por cada cámara (cabeza y muñeca izquierda, redimensionadas a 240 × 240) con una U-Net unidimensional condicional que genera trayectorias de acción mediante difusión. Se emplea DDPM con 100 pasos de entrenamiento y, en inferencia, se puede configurar DDIM con 10 pasos (`num_inference_steps = 10`, `noise_scheduler_type = "DDIM"`) o dejar el DDPM de 100 pasos. La observación consta de un único paso (`n_obs_steps = 1`) y el horizonte de predicción es de 64 pasos con 32 pasos de acción ejecutables. El vector de estado tiene 14 dimensiones (articulaciones 1-7 del brazo izquierdo, pinza izquierda, 2 de cabeza, elevación y 3 de odometría de la base) y la acción tiene 8 dimensiones (articulaciones 1-7 y pinza, en posiciones absolutas a 15 Hz, con pinza 0,26 abierta y 1,10 cerrada).

El entrenamiento se realizó sobre 4.680 episodios simulados correctos con 70 espátulas (688.823 fotogramas a 15 fps) generados en Isaac Sim 5.1, variando posición, dirección, tiempos, mesa, fondo e iluminación en cada episodio. Se entrenó durante 100.000 pasos con batch 32 (4,6 pasadas sobre los datos), Adam con lr 1e-4, schedule coseno con 500 pasos de warm-up, aumento de imágenes activado y semilla 1000, alcanzando una pérdida final de 0,003. No se menciona RLHF, DPO ni ningún ajuste posterior por refuerzo.

## Capacidades

- Generación de trayectorias de acción continua para el brazo izquierdo del FFW SG2 (posiciones articulares absolutas a 15 Hz).
- Condicionamiento multimodal: dos cámaras (cabeza y muñeca izquierda) más estado propioceptivo de 14 dimensiones y una instrucción de texto fija.
- Generalización a espátulas no vistas: 92 de 100 éxitos con 20 espátulas nuevas y retardo de 0,6 s.
- Generalización parcial a partes familiares y a geometrías nuevas: 47 de 50 con piezas familiares y 45 de 50 con cuchilla, recorte o tipo de mango nunca entrenados (con retardo).
- Muestreo rápido en inferencia mediante DDIM de 10 pasos, frente a los 100 pasos del DDPM de entrenamiento.
- No dispone de tool calling, agentes, capacidades multilingües, visión general ni modo de razonamiento.

## Casos de uso

- Recogida de utensilios en cocina simulada: la política coge espátulas por el mango en el rango x 0,29-0,60 m, y -0,25-0,68 m delante de la base, con la hoja alejada del robot y giro de hasta 60 grados a cada lado, idóneo para tareas de pick-and-hold en bancos de pruebas en Isaac Sim.
- Evaluación de generalización de políticas de imitación: sirve como referencia para medir cuánto degrada el rendimiento al pasar de espátulas de entrenamiento (100/100) a espátulas nuevas (92/100 con retardo).
- Investigación en robustez frente a retardo de observación a acción: el autor reporta resultados con 0 s y con 0,6 s de latencia, útil para estudiar políticas tolerantes a latencia en lazo cerrado.
- Prototipado de control para el brazo izquierdo del ROBOTIS FFW SG2: la acción es directamente interpretable como posiciones articulares absolutas, lo que facilita integrarla en un bucle de control a 15 Hz.
- Estudio de configuraciones de muestreo por difusión: comparar DDIM de 10 pasos frente a DDPM de 100 pasos en términos de éxito y coste computacional.
- Generación de datos sintéticos de evaluación: los 10.000 episodios de prueba (100 por celda) con fondos, mesas e iluminación nuevos pueden replicarse como banco de evaluación reproducible.
- Línea base para experimentos de normalización de estado: el caso de la cabeza, la elevación y la odometría (constantes de entrenamiento que deben sustituirse por valores fijos) sirve de ejemplo didáctico sobre los riesgos de la normalización con rangos mínimos.

## Benchmarks y rendimiento

Resultados de simulación del paso 100.000 reportados por el autor, 100 episodios por celda, 5 posiciones por espátula, fondo, mesa e iluminación nuevos en cada episodio. Éxito definido como espátula levantada y quieta en la mano en el último segundo (menos de 10 mm de desplazamiento y menos de 10 grados de giro).

| Espátulas | Sin retardo | Retardo 0,6 s (como en el robot) |
|---|---|---|
| 20 nuevas | 95/100 | 92/100 |
| 10 con piezas familiares | 45/50 | 47/50 |
| 10 con cuchilla, recorte o mango nunca entrenados | 50/50 | 45/50 |
| 20 del conjunto de entrenamiento | 100/100 | 100/100 |

Para referencia, el guion de movimiento de las demostraciones logra 100/100 en esas mismas posiciones. En todos los fallos, la mano se cerró y la espátula permaneció sobre la mesa. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni equivalentes) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 11,0 GB e incluye diez checkpoints (pasos 10.000 a 100.000); un único checkpoint con 274 millones de parámetros en precisión de entrenamiento ronda los 1,1 GB en pesos, más los buffers de inferencia del DDPM/DDIM.
- GPU recomendadas: no especificadas por el autor. Un modelo de 274 M de parámetros con dos extractores ResNet-18 es compatible con GPUs consumer de gama media (por ejemplo, RTX 3060 o superiores); no hay datos publicados para confirmarlo.
- Cabe en GPU consumer: probable por tamaño de parámetros, sin datos verificados de latencia ni consumo.
- Opciones de despliegue: LeRobot mediante `PreTrainedConfig` y `get_policy_class(...).from_pretrained(...)`, con `make_pre_post_processors` para el preprocesado de observaciones y el postprocesado de acciones. No se reporta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a esta política.
- Latencia y throughput: el bucle de control es a 15 Hz y el autor evalúa con 0,6 s de latencia entre imagen y acción; no se publican tiempos de inferencia por paso ni throughput en hardware concreto.
- Movimiento seguro en hardware: el autor recomienda limitar velocidad y añadir detección de colisiones. En las pruebas con retardo, 3 de 200 episodios superaron el límite de carga de motor; la aceleración mediana del brazo es de 6,2 rad/s² frente a 1,4 en las demostraciones, y el comando articular más rápido es de 0,9 rad/s frente a 0,5, con un máximo de 2,1.

## Comparativa con modelos similares

No disponible. La información facilitada no incluye políticas comparables (otras Diffusion Policy, ACT, SmolVLA u otras del catálogo LeRobot) con datos de rendimiento medidos sobre la misma tarea.

## Limitaciones y advertencias

- No se ha probado en un robot real; todos los resultados son de simulación en Isaac Sim 5.1.
- El movimiento resultante es más abrupto que el de las demostraciones (aceleración 6,2 rad/s² frente a 1,4 rad/s²; 0,9 rad/s frente a 0,5 rad/s). Es imprescindible limitar velocidad y añadir comprobaciones de colisión antes de ejecutar en hardware.
- En las pruebas con retardo, 3 de 200 episodios (los fallidos) superaron el límite de carga de motor del entorno de test.
- Sesgo de dominio fuerte: la cabeza, la elevación y la base no se mueven en las demostraciones, por lo que la normalización estira un rango mínimo a [-1, 1] y cualquier desviación pequeña saca a la política de su distribución. Deben alimentarse constantes: cabeza 0,7563 y 0,0077 rad, elevación -0,0852 m, odometría 0.
- La geometría de la espátula está restringida: hoja alejada del robot, mango hacia el robot, giro máximo de 60 grados a cada lado; la mano cierra entre x 0,29 y 0,60 m e y -0,25 a 0,68 m delante de la base, apuntando hacia abajo.
- Solo se usa el brazo izquierdo; el derecho no participa en la tarea.
- Todos los fallos observados corresponden a agarres en los que la pinza se cierra sin coger la espátula; en escenarios con la espátula en tareas distintas o posiciones fuera de rango no hay datos.
- La licencia no está disponible: antes de cualquier uso comercial o de redistribución debe confirmarse con el autor.
- No hay información sobre sesgos, idiomas ni alucinación, ya que no es un modelo de lenguaje.
- Los datos de entrenamiento y de prueba son simulados; el salto al dominio real (iluminación, fricción, ruido sensorial) no está cuantificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/padiredd/dp-spatula-pick-70
- Librería LeRobot: no se ha proporcionado URL específica en la información disponible.
- Paper, blog, repositorio adicional o demo: no disponibles en la información proporcionada.
