# padiredd/dp-blockpick-fullregion-dr2

## Resumen

`dp-blockpick-fullregion-dr2` es una política de difusión (diffusion policy) para robótica manipulativa, entrenada sobre el framework LeRobot con un fork específico del fabricante ROBOTIS (lerobot-cyclo). El modelo resuelve una tarea concreta y acotada: el pick vertical (top-down) de un bloque de 5x5x4 cm con el brazo izquierdo del robot bípedo-humanoide FFW SG2, equipado con pinza ROBOTIS CAD y cámaras de muñeca calibradas. Lo desarrolla el usuario `padiredd` y se publica como checkpoint de investigación, no como modelo de propósito general.

La relevancia es doble. Por un lado, es un ejemplo práctico de entrenamiento de políticas visuomotoras en simulación (Isaac Lab) con un volumen de datos notable: 11.710 demostraciones simuladas y casi 2 millones de frames. Por otro, la model card documenta de forma inusualmente rigurosa la evaluación: 100 poses de bloque muestreadas uniformemente sobre toda la región alcanzable del brazo, con resultados pareados entre condiciones limpias y con aleatorización de apariencia (dr2), y un barrido de checkpoints cada 10.000 pasos.

Arquitectónicamente es una diffusion policy con backbone ResNet18 por cámara, 287,5 millones de parámetros y salida de 16 consignas articulares a 15 Hz. No es un modelo de lenguaje: no procesa texto libre ni genera lenguaje natural, sino que mapea observaciones visuales y de estado a acciones motoras.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion policy (DDPM) con encoder ResNet18 por cámara y cabeza de acción de 16 dimensiones |
| Parámetros totales | 287.533.680 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; horizonte de predicción de 64 pasos, 32 ejecutados, n_obs_steps = 1 |
| Tipos de cuantización | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (modelo no lingüístico; instrucción de tarea fija en inglés: "pick up the lime green block with the left arm") |
| Licencia | other (ver limitaciones) |
| Formato de pesos | safetensors (repo de 11,6 GB con checkpoints intermedios) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma de diffusion policy: se aprende una distribución de trayectorias de acción mediante un proceso de difusión DDPM de 100 pasos, condicionado por observaciones visuales y propioceptivas. La entrada combina tres cámaras de 240x240 (cabeza, muñeca izquierda y muñeca derecha) más un vector de estado articular de 22 dimensiones; la salida es un bloque de 16 objetivos articulares a 15 Hz, con un horizonte de predicción de 64 pasos del que se ejecutan los primeros 32. Cada cámara se procesa con un ResNet18 independiente.

El entrenamiento se realizó durante 100.000 pasos con batch 32, optimizador Adam a 1e-4 con decaimiento coseno, semilla 1000, sobre una única NVIDIA RTX A5000 de 24 GB a 4-5,7 pasos por segundo. Los datos provienen del dataset `padiredd/pick-cube-topdown-region10k-full-dr2-3cam`: 11.710 demostraciones simuladas en Isaac Lab (1.984.945 frames) con aleatorización dr2 que incluye variación de pose inicial de ±2 grados, apertura y cierre de pinza por episodio, empujones lentos con etiquetas limpias, focos de luz, desplazamientos de cámara, variación de timing y altura de mesa de -2 a +2 cm. El muestreo es uniforme sobre todos los frames (EpisodeAwareSampler de LeRobot). Se aplicó aumento de imagen agresivo (hasta 5 transformaciones en orden aleatorio: brillo, contraste, saturación, tono, nitidez, afín, perspectiva, desenfoque, borrado aleatorio y escala de grises) pero sin ruido de estado. El repo incluye checkpoints intermedios cada 10.000 pasos en carpetas `step-<n>/`.

## Capacidades

- Manipulación robótica visuomotora: pick top-down de un bloque de 5x5x4 cm en toda la región alcanzable del brazo izquierdo (1.154 cm²).
- Control de brazo de 16 articulaciones a 15 Hz con horizonte de acción de 64 pasos.
- Fusión de tres vistas de cámara (cabeza y ambas muñecas) con estado articular de 22 dimensiones.
- Robustez parcial a cambios de apariencia (fondo, color de mesa, iluminación, montaje de cámara) gracias a la aleatorización dr2, aunque el rendimiento cae respecto a la condición nominal.
- Inferencia con dos muestreadores: DDPM de 100 pasos (mayor precisión) y DDIM de 10 pasos con eta 0 (menor coste computacional).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo de política motora, no un LLM.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo sirve como política de referencia para recoger bloques en la región de trabajo del brazo izquierdo del FFW SG2, con una tasa de éxito del 74 % en condiciones nominales (DDPM) y del 66 % con DDIM-10.
- Investigación en sim-to-real: la evaluación con aleatorización de apariencia (dr2) permite estudiar la brecha entre simulación limpia y condiciones visuales no vistas, útil para diseñar estrategias de domain randomization.
- Benchmark de diffusion policies en robótica: el protocolo de 100 poses pareadas y el barrido de checkpoints lo convierten en una referencia reproducible para comparar variantes (con y sin ruido de estado, con y sin cotrain real).
- Estudio de eficiencia de muestreadores: la comparación DDPM-100 frente a DDIM-10 cuantifica el coste en éxito (74 % frente a 66 % en limpio) a cambio de reducir pasos de difusión, relevante para despliegue en tiempo real.
- Generación de datos sintéticos y currículos: los checkpoints intermedios (20k, 40k, 60k, 80k) permiten analizar la curva de aprendizaje y usar políticas parcialmente entrenadas en pipelines de aprendizaje por refuerzo o destilación.
- Validación de entornos Isaac Lab: sirve como política de prueba para verificar escenas de recolección, calibración de cámaras y protocolos de evaluación en Isaac Sim 5.1.

## Benchmarks y rendimiento

Evaluación en Isaac Sim 5.1 sobre 100 poses uniformes en la región alcanzable, éxito = bloque sostenido ≥ 5 cm sobre la mesa durante 1 s en 400 ticks (26,7 s a 15 Hz):

| Modelo | DDPM limpio | DDIM-10 limpio | DDPM dr | DDIM-10 dr |
|---|---|---|---|---|
| fullregion-dr2 (este modelo) | 74 % | 66 % | 60 % | 54 % |
| fullregion-dr2-statenoise | 48 % | 26 % | 31 % | 16 % |
| cotrain-real075-statenoise | 78 % | 87 % | 59 % | 63 % |

Barrido de checkpoints con DDIM-10 en condición limpia:

| Modelo | 20k | 40k | 60k | 80k | 100k |
|---|---|---|---|---|---|
| fullregion-dr2 (este modelo) | 0 % | 1 % | 26 % | 49 % | 66 % |
| fullregion-dr2-statenoise | 0 % | 5 % | 22 % | 24 % | 26 % |
| cotrain-real075-statenoise | 33 % | 46 % | 76 % | 87 % | 87 % |

Desglose por banda de posición (aciertos/episodios) para este modelo: x 0,28-0,33 m: 30/35 (DDPM limpio), 21/35 (DDPM dr); x 0,33-0,39 m: 19/23 y 15/23; x 0,39-0,44 m: 20/28 y 18/28; x 0,44-0,50 m: 5/14 y 6/14. El fallo dominante es "miss" (la pinza cierra en el aire): 18 casos en DDPM limpio y 23 en DDPM dr, frente a 2 casos de "holding@timeout" en ambos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento cupo en una RTX A5000 de 24 GB con batch 32, por lo que la inferencia con batch 1 debería caber holgadamente en GPUs de 8-12 GB.
- GPU recomendadas: NVIDIA RTX A5000 (usada en entrenamiento), A100, H100 para evaluación a gran escala; RTX 4090 válida para inferencia.
- Cabe en GPU de consumo: probablemente sí en RTX 3060 12 GB o superiores, aunque no se documenta una medición explícita.
- Opciones de despliegue: LeRobot (carga vía `DiffusionPolicy.from_pretrained`), Isaac Sim 5.1 para evaluación en simulación; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: entrenamiento a 4-5,7 pasos/s en A5000; no se publica latencia de inferencia por episodio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Éxito limpio (DDIM-10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fullregion-dr2 (este modelo) | 287,5 M | 64 pasos, 32 ejecutados | 66 % | other | Hugging Face |
| fullregion-dr2-statenoise | 287,5 M (misma receta) | 64 pasos, 32 ejecutados | 26 % | other | Hugging Face (mismo autor) |
| cotrain-real075-statenoise | no disponible | 64 pasos, 32 ejecutados | 87 % | other | Hugging Face (mismo autor) |

Las tres variantes comparten arquitectura y dataset base; la diferencia está en el ruido de estado y en el cotrain con datos reales. El modelo cotrain supera a este en éxito, pero este último ofrece mejor robustez relativa en la condición dr (54 % frente a 16 % de la variante con ruido de estado).

## Limitaciones y advertencias

- Licencia "other": no se especifican términos de uso comercial; debe consultarse la model card y el repositorio del autor antes de cualquier despliegue productivo.
- Tarea extremadamente específica: solo pick top-down de un bloque verde lima de 5x5x4 cm con el brazo izquierdo del FFW SG2; no generaliza a otros objetos, brazos o tareas.
- Caída de rendimiento con aleatorización de apariencia: del 74 % al 60 % (DDPM) y del 66 % al 54 % (DDIM-10), lo que indica sensibilidad a condiciones visuales no vistas en entrenamiento.
- El fallo dominante es "miss" (cierre en el aire), especialmente en la banda x 0,44-0,50 m, donde el éxito cae a 5/14.
- Entrenamiento exclusivamente en simulación (Isaac Lab); no hay validación sim-to-real documentada.
- El éxito aún crecía en el checkpoint de 100k (66 % con DDIM-10), por lo que el modelo está infraentrenado según el propio autor.
- Sin datos de sesgos, alucinación o multilingüismo por no ser un modelo lingüístico; no aplica.
- El repo ocupa 11,6 GB por incluir checkpoints intermedios; conviene descargar solo el checkpoint raíz si no se necesita el barrido.

## Enlaces

- Hugging Face: https://huggingface.co/padiredd/dp-blockpick-fullregion-dr2
- Dataset de entrenamiento: `padiredd/pick-cube-topdown-region10k-full-dr2-3cam` (referenciado en la model card)
- Repositorio de evaluación: `data_collection/region10k/eval/` del repo cyclo_lab-real2sim (referenciado en la model card)
- Framework LeRobot: no se proporciona URL directa en la información disponible
- Isaac Lab / Isaac Sim 5.1: no se proporciona URL directa en la información disponible
