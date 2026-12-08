# padiredd/fm-yellowthrow-clean-grid20-5800

## Resumen

fm-yellowthrow-clean-grid20-5800 es una política de robótica entrenada con imitación para controlar el brazo izquierdo del robot humanoide ROBOTIS FFW SG2 en una tarea muy concreta: coger un bloque de espuma amarillo y lanzarlo por debajo del hombro dentro de un cuenco azul inclinado. No es un modelo de lenguaje: es un checkpoint de LeRobot basado en diffusion policy con rectified-flow matching (tipo de política `dpflow`), con 274.233.800 parámetros y un repositorio de 5,5 GB.

El modelo lo publica el usuario padiredd y se entrena exclusivamente con demostraciones simuladas en Isaac Sim 6.2 (5.800 episodios correctos, 1.641.694 fotogramas a 15 fps). La variante "clean" corrige un defecto de las versiones anteriores (`fm-yellowthrow-715` y `fm-yellowthrow-5974`): en aquellas, los primeros fotogramas de cada episodio contenían fantasmas de renderizado del cuenco y el bloque del episodio previo, o imágenes muy ruidosas; aquí se limpia el historial del renderizador antes del fotograma 0.

Es relevante como ejemplo de receta reproducible de policy learning en robótica: misma red que la diffusion policy estándar de LeRobot, sustituyendo el objetivo de difusión por rectified flow, con evaluación pendiente. No hay resultados de éxito publicados ni en simulación ni en el robot real, por lo que debe tratarse como un artefacto de investigación, no como un componente listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion policy con rectified-flow matching (`dpflow`): ResNet-18 por cámara + U-Net 1-D condicional |
| Parámetros totales | 274.233.800 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (n_obs_steps 1; horizonte de acción 64, 32 pasos ejecutados) |
| Tipos de cuantización | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo LeRobot con pesos y pre/post-procesadores; sin estado del optimizador) |

## Arquitectura y entrenamiento

La política reutiliza la red de la diffusion policy de LeRobot sin cambios: un ResNet-18 por cada cámara (cabeza y muñeca izquierda, ambas reescaladas a 240 x 240) que extrae características visuales, y una U-Net condicional 1-D que predice la secuencia de acciones. La observación (`observation.state`, 14 dimensiones) incluye las articulaciones 1-7 del brazo izquierdo, la pinza izquierda, 2 de la cabeza, el elevador y 3 de odometría de la base; las últimas 6 no se mueven en los datos. La acción es de 8 dimensiones (articulaciones 1-7 + pinza) como posiciones articulares absolutas a 15 Hz.

La innovación está en el objetivo de entrenamiento: en lugar de la difusión estándar, se usa rectified-flow matching con x_t = (1 - t)·a + t·eps, de modo que la U-Net predice eps - a. En inferencia se integra con Euler desde t = 1 hasta t = 0 con `num_flow_steps` pasos (10 por defecto; la model card sugiere bajar a 4). El entrenamiento usó 100.000 pasos, batch 32, Adam con lr 0,0001 (betas 0,95/0,999, weight decay 1e-06), schedule coseno con 500 pasos de warm-up, aumento de imagen activado y semilla 1000, en una única RTX A5000 compartida con otro experimento. Los datos son 5.800 episodios simulados exitosos con aleatorización de dominio visual, cubriendo 20 puntos de mira con ±4 cm de variación y cualquier orientación (yaw) del cuenco.

## Capacidades

- Generación de trayectorias de control articular para el brazo izquierdo del FFW SG2 en una tarea de picking y lanzamiento.
- Percepción visual egocéntrica mediante dos cámaras (cabeza y muñeca izquierda) a 240 x 240.
- Condicionamiento multimodal: combina estado propioceptivo de 14 dimensiones con imágenes.
- Inferencia por integración de flujo con número de pasos configurable (4-10), lo que permite ajustar latencia frente a calidad.
- Generalización limitada a variaciones de posición del cuenco (76-116 cm desde el borde izquierdo de la mesa, 33-65 cm desde el borde cercano) y a cualquier orientación.
- No soporta tool calling, function calling, agentes, multilingüismo, visión general, audio ni modo de razonamiento: es una política motora especializada.

## Casos de uso

- Investigación en imitación robótica: reproducir la receta `dpflow` sobre la diffusion policy de LeRobot para comparar rectified flow frente a difusión estándar en una tarea de manipulación concreta.
- Benchmark interno de lanzamiento: usar la tarea de lanzar un bloque a un cuenco como test estandarizado de precisión de agarre y control balístico con el brazo izquierdo del FFW SG2.
- Estudio de robustez visual: evaluar cómo afecta la limpieza de fotogramas iniciales (render ghosts) al rendimiento, comparando este checkpoint con `fm-yellowthrow-715` y `fm-yellowthrow-5974`.
- Ajuste fino con datos reales: partir de este checkpoint y hacer fine-tuning con demostraciones teleoperadas del robot físico para cerrar la brecha sim-to-real.
- Docencia y prototipado: ejemplo mínimo de pipeline LeRobot con plugin `lerobot_policy_fastdp`, carga de configuración y pre/post-procesadores en pocas líneas.
- Evaluación de latencia en hardware de laboratorio: medir throughput de inferencia con 4 frente a 10 pasos de flujo en una GPU de gama media como la RTX A5000.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el modelo no ha sido evaluado todavía, ni en simulación ni en el robot real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 274 M de parámetros en safetensors, los pesos ocupan aproximadamente 1,1 GB en fp32 o 0,55 GB en fp16, más las activaciones de ResNet-18 y la U-Net 1-D.
- GPU recomendadas: el entrenamiento se hizo en una RTX A5000; para inferencia debería bastar una GPU consumer con 8 GB o más, aunque no hay cifras publicadas.
- Cabe en GPU consumer: probablemente sí (RTX 3060 12 GB, RTX 4070, RTX 4090), sin datos verificados.
- Opciones de despliegue: LeRobot con el plugin `lerobot_policy_fastdp` instalado con `pip install --no-deps -e lerobot_policy_fastdp`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Latencia y throughput: no disponibles; dependen del número de pasos de flujo (4-10) y del hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fm-yellowthrow-clean-grid20-5800 | 274,2 M | horizonte 64, 32 pasos | Lanzamiento de bloque con brazo izquierdo FFW SG2 | no disponible | Hugging Face (0 descargas) |
| padiredd/fm-yellowthrow-5974 | no disponible | no disponible | Misma tarea, datos con render ghosts | no disponible | Hugging Face |
| padiredd/fm-yellowthrow-715 | no disponible | no disponible | Misma tarea, conjunto de datos menor | no disponible | Hugging Face |
| Diffusion policy estándar de LeRobot (referencia) | depende de la configuración | horizonte configurable | Manipulación genérica | licencia de LeRobot | Repositorio LeRobot |

No se dispone de datos de rendimiento comparado entre estas variantes.

## Limitaciones y advertencias

- Sin evaluación: no hay tasas de éxito ni en simulación ni en el robot real; no debe asumirse que la política funciona.
- Entrenada solo con datos simulados: la brecha sim-to-real (iluminación, fricción, dinámica del bloque de espuma) no está caracterizada.
- Tarea extremadamente estrecha: un único objeto, un único cuenco, un único brazo; no generaliza a otras tareas sin reentrenamiento.
- El brazo derecho permanece sin alimentación durante la tarea; el modelo no lo controla.
- Las 6 últimas dimensiones de la observación (cabeza, elevador, odometría) no varían en los datos, por lo que el modelo no aprende a usarlas.
- Licencia no declarada: riesgo legal para uso comercial; conviene contactar con el autor antes de cualquier despliegue.
- Riesgo de alucinación en el sentido de trayectorias plausibles pero incorrectas: al ser un modelo generativo de acciones, puede producir movimientos que no alcancen el cuenco sin señal de error explícita.
- Dependencia de un plugin externo (`lerobot_policy_fastdp`) y de un fork de LeRobot (lerobot-cyclo), lo que complica la reproducibilidad a largo plazo.
- Repositorio con 0 descargas y 0 likes: sin validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/padiredd/fm-yellowthrow-clean-grid20-5800
- Dataset de entrenamiento: https://huggingface.co/datasets/padiredd/Yellow_block_throw_left_arm_only_clean_grid20_5800
- Variante previa: https://huggingface.co/padiredd/fm-yellowthrow-5974
- Variante previa: https://huggingface.co/padiredd/fm-yellowthrow-715
- LeRobot (librería base): https://github.com/huggingface/lerobot
