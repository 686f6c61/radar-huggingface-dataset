# padiredd/dp-yellowthrow-clean-right38-5382

## Resumen

dp-yellowthrow-clean-right38-5382 es una política de difusión (diffusion policy) entrenada con LeRobot para control robótico de manipulación. La desarrolla el usuario padiredd y resuelve una tarea muy concreta: el brazo izquierdo de un robot ROBOTIS FFW SG2 recoge un bloque de espuma amarilla y lo lanza por debajo del hombro a un cuenco azul inclinado situado en la mesa, mientras el brazo derecho permanece desenergizado.

El modelo no es un LLM ni un modelo de lenguaje: es una política visomotora que mapea observaciones (imágenes de dos cámaras, estado articular y odometría) a acciones articulares absolutas a 15 Hz. La arquitectura combina un codificador ResNet-18 por cámara con una U-Net 1-D condicional, siguiendo la implementación de diffusion policy de LeRobot con DDPM de 100 pasos de entrenamiento.

Su relevancia es acotada pero técnica: forma parte de una familia de políticas de lanzamiento del mismo autor (las series 715 y 5.974) y se distingue por entrenarse sobre 38 posiciones de cuenco repartidas hasta 146 cm desde el borde izquierdo de la mesa, un área mayor que las anteriores, y por usar demostraciones con arranque limpio (sin fantasmas de renderizado del episodio previo). No se ha evaluado todavía, ni en simulación ni en el robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion policy (DDPM, 100 pasos de entrenamiento): ResNet-18 por cámara + U-Net 1-D condicional |
| Parametros totales | 274.233.800 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (n_obs_steps 1, horizonte 64, n_action_steps 32) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32 por defecto) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo con pesos y pre/post-procesadores, sin estado del optimizador) |

## Arquitectura y entrenamiento

La política sigue el diseño de diffusion policy de LeRobot: cada cámara (cabeza y muñeca izquierda, reescaladas a 240 x 240) pasa por un ResNet-18 independiente, y las características resultantes se concatenan con el estado de observación de 14 dimensiones para condicionar una U-Net 1-D que genera secuencias de acción. La observación incluye las articulaciones 1-7 del brazo izquierdo, la pinza izquierda, 2 valores de cabeza, el elevador y 3 de odometría de la base (los últimos 6 no se mueven en los datos). La acción es de 8 dimensiones: articulaciones 1-7 más pinza, en posiciones articulares absolutas a 15 Hz. Se usa n_obs_steps 1, horizonte de predicción 64 y 32 pasos de acción ejecutados.

El entrenamiento emplea el dataset padiredd/Yellow_block_throw_left_arm_only_clean_right38_5382: 5.382 episodios simulados exitosos, 1.498.830 fotogramas a 15 fps, generados en Isaac Sim 5.1 con randomización visual de dominio. La receta es de 100.000 pasos, batch 32, Adam con lr 0.0001 (betas 0.95/0.999, weight decay 1e-06), schedule coseno con 500 pasos de calentamiento, aumento de imagen activado y semilla 1000, sobre una RTX A5000. La innovación destacable es la limpieza del historial del renderizador antes del fotograma 0, que elimina los fantasmas de renderizado y los fotogramas granulosos presentes en las series anteriores. El repo incluye checkpoints intermedios cada 10.000 pasos hasta 90.000, además del paso 100.000 en la raíz.

## Capacidades

- Control visomotor de un brazo robótico de 7 grados de libertad más pinza, con acciones articulares absolutas a 15 Hz.
- Recogida y lanzamiento por debajo del hombro de un bloque de espuma amarilla (4 7/8 x 1 7/8 x 1 1/2 pulgadas) hacia un cuenco azul inclinado.
- Generalización sobre 38 posiciones de cuenco en el lado derecho de la mesa, hasta 146 cm desde el borde izquierdo, con jitter de ±4 cm por posición y cualquier orientación (yaw).
- Estilo de lanzamiento único de muñeca rígida, con swings que varían suavemente entre posiciones.
- Inferencia con DDPM de 100 pasos o, alternativamente, DDIM de 10 pasos configurable.
- No soporta tool calling, agentes, razonamiento multi-paso, multilingüismo, visión general, audio ni modo de pensamiento: es una política de control específica de tarea.

## Casos de uso

- Investigación en diffusion policies: sirve como checkpoint de referencia para estudiar la generalización espacial de políticas de lanzamiento sobre un área amplia de la mesa (38 posiciones, hasta 146 cm).
- Comparación de recetas de datos: al compartir receta con dp-yellowthrow-5974, permite aislar el efecto del arranque limpio de las demostraciones frente a los fantasmas de renderizado de las series 715 y 5.974.
- Aprendizaje por imitación en simulación: base para experimentos de imitación con Isaac Sim 5.1 y randomización visual de dominio, sin necesidad de datos reales.
- Punto de partida para fine-tuning: los checkpoints intermedios (cada 10.000 pasos) permiten analizar la curva de aprendizaje y elegir un compromiso entre pasos y calidad para reentrenar en otra tarea de lanzamiento.
- Evaluación de robustez a la posición del objetivo: útil para medir cómo decae el éxito al desplazar el cuenco fuera del área entrenada o al aplicar jitter mayor de ±4 cm.
- Docencia y divulgación: ejemplo compacto (274 M parámetros) de pipeline LeRobot completo, desde la configuración con PreTrainedConfig hasta los pre/post-procesadores, ejecutable en una sola GPU de laboratorio.
- Pruebas de inferencia acelerada: el cambio a DDIM con 10 pasos de inferencia permite medir la pérdida de éxito frente a DDPM de 100 pasos en un entorno simulado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el modelo no se ha evaluado todavía, ni en simulación ni en el robot real, por lo que no existen tasas de éxito ni comparaciones numéricas verificables.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 274,2 M parámetros en fp32 los pesos ocupan aproximadamente 1,1 GB, a los que se suman las activaciones de dos ResNet-18 y la U-Net 1-D, por lo que se espera un consumo moderado en una GPU de consumo, aunque no hay medición publicada.
- GPU recomendadas: el entrenamiento se realizó en una RTX A5000 compartida con una segunda ejecución; para inferencia debería bastar una RTX 3090, RTX 4090 o superior, sin dato confirmado.
- Cabe en GPU de consumo: probablemente sí (gama RTX 30/40 con suficiente VRAM), aunque no está verificado.
- Opciones de despliegue: librería lerobot con get_policy_class y make_pre_post_processors; el fork ROBOTIS lerobot-cyclo es el código de referencia. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; la política opera a 15 Hz y admite DDIM de 10 pasos de inferencia en lugar de DDPM de 100, lo que reduce el coste por acción, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Entrenamiento | Evaluacion | Licencia |
|---|---|---|---|---|---|
| dp-yellowthrow-clean-right38-5382 | 274,2 M | n_obs_steps 1, horizonte 64, 32 acciones | 5.382 episodios sim, 38 posiciones de cuenco, arranque limpio | No evaluado | no disponible |
| dp-yellowthrow-5974 (mismo autor) | no disponible | misma receta LeRobot | 5.974 episodios sim, área de entrenamiento menor, sin arranque limpio | no disponible | no disponible |
| Serie 715 (mismo autor) | no disponible | misma receta LeRobot | 715 episodios sim, área de entrenamiento menor, con fantasmas de renderizado | no disponible | no disponible |

La comparación se limita a la familia del mismo autor porque no se han identificado en la información disponible políticas de lanzamiento comparables de otros desarrolladores con parámetros, contexto y licencia verificables.

## Limitaciones y advertencias

- Modelo no evaluado: no hay evidencia publicada de éxito ni en simulación ni en el robot real, por lo que no debe desplegarse en producción sin una validación propia.
- Entrenado solo con demostraciones simuladas (Isaac Sim 5.1): el salto a la realidad (sim-to-real) no está demostrado y puede degradarse por diferencias de iluminación, textura, dinámica del bloque o calibración.
- Área de generalización acotada: 38 posiciones de cuenco en el lado derecho de la mesa, hasta 146 cm, con jitter de ±4 cm y cualquier yaw; fuera de ese dominio el comportamiento es incierto.
- Estilo de lanzamiento único de muñeca rígida: no se cubren otras formas de lanzar ni variaciones de velocidad no presentes en los datos.
- Tarea y morfología específicas: brazo izquierdo del ROBOTIS FFW SG2 con 7 articulaciones más pinza; no es reutilizable directamente en otro robot sin reentrenamiento.
- El brazo derecho permanece desenergizado durante la tarea; no se modela control bimanual.
- Riesgo de alucinación no aplicable en el sentido de los LLM, pero sí de acciones erróneas o fuera de distribución ante observaciones no vistas.
- Sesgos conocidos: no documentados; la randomización visual de dominio mitiga parcialmente el sesgo de apariencia, pero no hay análisis publicado.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier explotación.
- Idiomas no aplicables: el modelo no procesa texto.
- El repo contiene solo pesos y pre/post-procesadores, sin estado del optimizador, lo que impide reanudar el entrenamiento exactamente desde el checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/padiredd/dp-yellowthrow-clean-right38-5382
- Dataset de entrenamiento: https://huggingface.co/datasets/padiredd/Yellow_block_throw_left_arm_only_clean_right38_5382
- Modelo de referencia de la misma receta: https://huggingface.co/padiredd/dp-yellowthrow-5974
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Fork utilizado (ROBOTIS lerobot-cyclo): no disponible como enlace directo en la informacion proporcionada
- Paper de diffusion policy: no disponible en la informacion proporcionada
- Demo o blog del autor: no disponible
