# padiredd/dp-blockpick-fullregion-dr2-statenoise

## Resumen

dp-blockpick-fullregion-dr2-statenoise es una política de difusión (diffusion policy) para robótica desarrollada por el usuario padiredd, entrenada con LeRobot sobre un fork propio (lerobot-cyclo) del framework de ROBOTIS. Resuelve una tarea concreta de manipulación: el agarre cenital (top-down pick) de un bloque verde lima de 5x5x4 cm con el brazo izquierdo del robot humanoide FFW SG2 de ROBOTIS, en un entorno simulado con Isaac Lab. El modelo consume tres cámaras (cabeza, muñeca izquierda y muñeca derecha) a 240x240 píxeles más un estado articular de 22 dimensiones, y produce 16 objetivos articulares a 15 Hz.

La relevancia de esta ficha es acotada y experimental: no es un modelo de lenguaje ni un modelo fundacional generalista, sino un checkpoint de investigación de 287,5 millones de parámetros (ResNet18 por cámara más un UNet de difusión) que documenta con detalle inusual su protocolo de evaluación. La model card publica resultados comparativos honestos que muestran que esta variante con ruido de estado rinde peor que sus hermanas sin ese ruido, lo que la convierte en un caso de estudio sobre el efecto de la aumentación de estado en políticas de imitación.

El contexto es de simulación pura (Isaac Sim 5.1) y el modelo no ha sido validado en hardware real. Su interés principal reside en la trazabilidad del experimento: checkpoints cada 10.000 pasos, evaluación pareada sobre 100 poses de bloque y desglose de fallos por posición.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion policy: ResNet18 por cámara (3) + UNet de difusión DDPM |
| Parámetros totales | 287.533.680 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; horizonte de predicción 64 pasos, 32 ejecutados, n_obs_steps 1 |
| Tipos de cuantización | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no aplica (modelo de robótica, sin entrada de texto salvo la cadena de tarea) |
| Licencia | other |
| Formato de pesos | safetensors (formato LeRobot) |

## Arquitectura y entrenamiento

Se trata de una diffusion policy clásica: tres codificadores ResNet18 procesan las imágenes de las cámaras de cabeza y ambas muñecas (240x240 cada una), que se concatenan con el vector de estado articular de 22 dimensiones. Un UNet de difusión genera secuencias de acciones de 16 objetivos articulares con horizonte 64 (32 ejecutados) mediante DDPM de 100 pasos. El entrenamiento usó Adam con tasa 1e-4 y schedule coseno, batch 32, semilla 1000 y 100.000 pasos sobre una única RTX A5000 de 24 GB a 4-5,7 pasos por segundo.

Los datos provienen del dataset `padiredd/pick-cube-topdown-region10k-full-dr2-3cam`: 11.710 demostraciones simuladas y 1.984.945 fotogramas recogidos en Isaac Lab, con muestreo uniforme sobre todos los fotogramas (EpisodeAwareSampler por defecto de LeRobot). La randomización dr2 incluye pose inicial ±2 grados, apertura/cierre de pinza por episodio, empujones lentos con etiquetas limpias, focos de luz, desplazamientos de cámara, variación de timing y altura de mesa de -2 a +2 cm. La aumentación de imagen es agresiva: hasta 5 transformaciones aleatorias entre brillo, contraste, saturación, tono, nitidez, afin, perspectiva, desenfoque, borrado aleatorio y escala de grises. La innovación específica de esta variante es la inyección de ruido gaussiano de 1 grado sobre las 7 posiciones articulares del brazo izquierdo en la entrada de estado durante el entrenamiento (`state_noise_std`), campo exclusivo del fork lerobot-cyclo.

## Capacidades

- Generación de trayectorias de agarre cenital para un bloque de 5x5x4 cm en la región alcanzable del brazo izquierdo (1.154 cm²).
- Control visomotor con tres cámaras simultáneas (cabeza y dos muñecas) a 240x240.
- Producción de acciones articulares continuas a 15 Hz (16 objetivos por paso).
- Robustez parcial a randomización de apariencia no vista en entrenamiento (fondos, colores de mesa y bloque, luces, montajes de cámara).
- Muestreo alternativo con DDIM de 10 pasos (eta 0) para inferencia más rápida a costa de éxito.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente reactivo de política.

## Casos de uso

- Investigación en políticas de imitación: sirve como punto de comparación controlado para medir el efecto del ruido de estado en la entrada, ya que la model card publica resultados pareados frente a la variante sin ruido.
- Benchmark de robustez visual en simulación: el conjunto de evaluación incluye condiciones "dr" con fondos, texturas y luces nunca vistos, útil para estudiar generalización de diffusion policies.
- Reproducción de experimentos con LeRobot: el repo incluye checkpoints cada 10.000 pasos, lo que permite trazar curvas de aprendizaje y validar recetas de entrenamiento.
- Desarrollo de pipelines de recogida de datos en Isaac Lab: el modelo y su dataset asociado documentan el protocolo completo (dr2, cámaras calibradas, altura de mesa) para replicar la escena.
- Estudio de fallos en agarre: el desglose por bandas de posición y tipo de fallo (miss, holding@timeout) permite analizar sesgos espaciales de la política.
- Base para fine-tuning en hardware real: al ser un checkpoint sim-to-real candidato, puede servir de inicialización para ajuste con datos reales, aunque sin validación publicada en robot físico.
- Docencia y divulgación: ejemplo didáctico de diffusion policy con métricas y artefactos de evaluación completos.

## Benchmarks y rendimiento

Evaluación en Isaac Sim 5.1 sobre 100 poses de bloque uniformes en la región alcanzable, éxito definido como bloque sostenido 5 cm sobre la mesa durante 1 s en 400 ticks (26,7 s a 15 Hz). Paso 100k:

| Modelo | DDPM clean | DDIM-10 clean | DDPM dr | DDIM-10 dr |
|---|---|---|---|---|
| fullregion-dr2 | 74% | 66% | 60% | 54% |
| fullregion-dr2-statenoise (este) | 48% | 26% | 31% | 16% |
| cotrain-real075-statenoise | 78% | 87% | 59% | 63% |

Barrido de checkpoints, DDIM-10, condición clean:

| Modelo | 20k | 40k | 60k | 80k | 100k |
|---|---|---|---|---|---|
| fullregion-dr2 | 0% | 1% | 26% | 49% | 66% |
| fullregion-dr2-statenoise (este) | 0% | 5% | 22% | 24% | 26% |
| cotrain-real075-statenoise | 33% | 46% | 76% | 87% | 87% |

Desglose de este modelo por posición (aciertos/episodios): banda x 0,28-0,33 m: 14/35 (DDPM clean); x 0,33-0,39: 15/23; x 0,39-0,44: 16/28; x 0,44-0,50: 3/14. El fallo dominante es "miss" (pinza cierra en vacío): 48 de 100 episodios en DDPM clean y 71 en DDIM-10 dr.

## Requisitos de hardware

- VRAM estimada: el entrenamiento cupo en una RTX A5000 de 24 GB con batch 32; la inferencia con batch 1 requiere bastante menos (no se publica cifra exacta, no disponible).
- GPU recomendadas: RTX A5000 (usada en entrenamiento), A100/H100 para mayor throughput, RTX 4090 viable para inferencia.
- Cabe en GPU de consumo: previsiblemente sí en RTX 3090/4090 y superiores; no confirmado para GPUs de 8-12 GB.
- Despliegue: LeRobot (fork lerobot-cyclo de ROBOTIS) con `DiffusionPolicy.from_pretrained`; el campo `state_noise_std` debe eliminarse de config.json para cargar con lerobot-cyclo estándar.
- Latencia y throughput: entrenamiento a 4-5,7 pasos/s en A5000; no se publica throughput de inferencia. DDIM-10 reduce coste frente a DDPM-100 pero baja el éxito del 48% al 26% en clean.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/horizonte | Éxito DDPM clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp-blockpick-fullregion-dr2-statenoise | 287,5 M | 64 pasos / 32 ejecutados | 48% | other | Hugging Face |
| dp-blockpick-fullregion-dr2 | 287,5 M (misma base) | 64 / 32 | 74% | other | Hugging Face |
| dp-blockpick-cotrain-real075-statenoise | 287,5 M (misma base) | 64 / 32 | 78% | other | Hugging Face |

Las tres variantes comparten arquitectura y dataset base; difieren en el ruido de estado y en el co-entrenamiento con datos reales. La variante cotrain-real075-statenoise es claramente superior en todas las condiciones publicadas.

## Limitaciones y advertencias

- Rendimiento inferior a sus variantes hermanas: el ruido de estado degrada el éxito de 74% a 48% en DDPM clean y de 66% a 26% en DDIM-10 clean.
- Solo validado en simulación (Isaac Sim 5.1); no hay resultados en robot físico.
- Tarea única y estrecha: agarre cenital de un bloque concreto con el brazo izquierdo; no generaliza a otras tareas ni objetos.
- Sesgo espacial: éxito muy bajo en la banda x 0,44-0,50 m (3/14) y en y +0,35 a +0,65 (8/38 en dr).
- Fallo dominante "miss" (pinza cierra en vacío), indicativo de imprecisión en la localización del bloque.
- El campo `state_noise_std` es exclusivo del fork lerobot-cyclo; requiere parche o eliminación del campo para cargar con LeRobot estándar.
- Licencia "other": no se especifican términos comerciales; verificar antes de cualquier uso productivo.
- Riesgo de sobreajuste a la escena de recogida pese a la randomización dr2; la caída en condición dr (48% a 31%) lo evidencia.
- Repo de 11,6 GB con checkpoints intermedios; descarga y almacenamiento considerables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/padiredd/dp-blockpick-fullregion-dr2-statenoise
- Dataset de entrenamiento: https://huggingface.co/datasets/padiredd/pick-cube-topdown-region10k-full-dr2-3cam (referenciado en la model card)
- Repositorio cyclo_lab-real2sim (protocolo y scripts de evaluación): referenciado en la model card, URL exacta no disponible
- LeRobot: https://github.com/huggingface/lerobot
- Isaac Lab: https://github.com/isaac-sim/IsaacLab
