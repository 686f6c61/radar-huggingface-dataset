# ssaanndd/dexjoco-gr00t-n17-sand-poly-actexp-50k

## Resumen

`dexjoco-gr00t-n17-sand-poly-actexp-50k` es un checkpoint de robótica derivado de NVIDIA GR00T-N1.7-3B, ajustado (fine-tuning) sobre el benchmark DexJoCo con mano Allegro para seis tareas de manipulación diestra con un solo brazo y acciones de 22 dimensiones. Lo publica el usuario `ssaanndd` como parte de una colección de experimentos comparativos (`base`, `sand`, `faster`, `molmoact2`) que evalúan distintas recetas de ajuste sobre el mismo backbone.

La receta parte del checkpoint `base-ddp-20k`: el backbone queda congelado y se entrena únicamente el "action expert" (cabeza de acción) durante 30.000 pasos adicionales, hasta alcanzar 50.000 pasos acumulados desde GR00T-N1.7-3B. La variante `sand` aplica SaND en su forma original (inverse PCA con beta 0,02 y warp polinómico de quinto orden sin acotar), sin schedule temporal. Es relevante porque documenta una ablación reproducible sobre modelos fundacionales de robótica y porque el checkpoint completo (backbone + cabeza de acción) se distribuye en safetensors.

El modelo no es de propósito general: es un policy de robótica que consume observaciones (configuración de cámara/estado) y produce acciones continuas de 22 dimensiones para la mano Allegro en DexJoCo. No hay información sobre idiomas, contexto textual ni benchmarks de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T-N1.7 (backbone congelado + action expert entrenado); detalles internos no disponibles |
| Parametros totales | No disponible (el nombre del base indica 3B, pero el recuento de este repo no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (modelo de robótica, sin contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | NVIDIA Open Model License (`license: other`, `license_name: nvidia-open-model-license`) |
| Formato de pesos | safetensors (repo de 12,6 GB) |

Otros datos: pipeline `robotics`, tags `Gr00tN1d7`, `robotics`, `gr00t`, `dexterous-manipulation`, `dexjoco`, `base_model: nvidia/GR00T-N1.7-3B`, `base_model:finetune: nvidia/GR00T-N1.7-3B`. Incluye directorios `experiment_cfg/` y `processor/` con configuraciones de GR00T y estadísticas de normalización (rutas locales reemplazadas por relativas).

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de NVIDIA GR00T-N1.7-3B y se ajusta con el backbone congelado, entrenando solo la cabeza de acción (action expert). La receta parte de `base-ddp-20k` y añade 30.000 pasos con SaND en su forma original: inverse PCA con beta 0,02 y warp polinómico de quinto orden sin acotar, sin schedule temporal. El total acumulado desde GR00T-N1.7-3B es de 50.000 pasos; este checkpoint corresponde al paso 30.000 de su propia ejecución y es el modelo final del run (`checkpoint-30000`), con backbone y cabeza de acción completos.

El entrenamiento usa un batch global de 128 sobre DexJoCo con mano Allegro: seis tareas de un solo brazo con espacio de acción de 22 dimensiones. La nomenclatura del autor es `{benchmark}-gr00t-n17-{base|sand}-{variant}-{cumulative steps}`, de modo que este checkpoint debe compararse con los baselines emparejados de la misma colección. No se detallan en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF/DPO (no aplica a un policy de robótica).

## Capacidades

- Generación de acciones continuas de 22 dimensiones para manipulación diestra con mano Allegro en un solo brazo.
- Ejecución de seis tareas de DexJoCo en el dominio de entrenamiento.
- Política de robótica condicionada a observaciones (configuración y estado según `experiment_cfg/` y `processor/`).
- Integración con el stack de inferencia de GR00T-N1.7-3B (requiere el código del action head de SaND, pendiente de publicación con el paper).
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, visión general ni tool calling: es un modelo específico de robótica.
- Capacidades multilingües: no disponibles (no aplica).
- No se documentan modos especiales (thinking, audio, etc.).

## Casos de uso

- Evaluación comparativa de recetas de ajuste: usar este checkpoint junto a los baselines `base`, `faster` y `molmoact2` de la misma colección para medir el efecto de SaND sobre las seis tareas de DexJoCo con idéntico backbone y presupuesto de pasos.
- Manipulación diestra en simulación: desplegar el policy en el entorno DexJoCo con mano Allegro para ejecutar las tareas de un brazo y 22-D de acción, aprovechando las estadísticas de normalización incluidas en `processor/`.
- Punto de partida para fine-tuning posterior: al estar el backbone congelado y la cabeza de acción entrenada, sirve como inicialización para nuevas tareas con el mismo espacio de acción de 22 dimensiones.
- Reproducción de experimentos: el repo incluye `experiment_cfg/` y `processor/` con rutas relativas, lo que facilita reproducir la configuración de entrenamiento e inferencia en otra máquina.
- Investigación en políticas fundacionales de robótica: analizar el efecto de un warp polinómico de quinto orden sin acotar (SaND) frente a recetas estándar en un benchmark controlado.
- Base para transferencia a hardware real: el policy entrenado en simulación puede servir de referencia para evaluar transferencia sim-to-real en manipuladores con mano Allegro, aunque no se documentan resultados de transferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito por tarea ni comparativas numéricas con los baselines de la colección.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 12,6 GB en safetensors, pero el recuento de parámetros no está verificado y no se debe inferir VRAM a partir de ese tamaño.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan; el modelo requiere el stack de GR00T-N1.7 y el código del action head de SaND (pendiente de publicación con el paper).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dexjoco-gr00t-n17-sand-poly-actexp-50k | No disponible (base 3B) | No aplica | No disponible | NVIDIA Open Model License | Hugging Face (`ssaanndd`) |
| nvidia/GR00T-N1.7-3B (base) | 3B (según nombre) | No aplica | No disponible | NVIDIA Open Model License | Hugging Face (`nvidia`) |
| Variantes `base`, `faster`, `molmoact2` de la colección del autor | No disponible | No aplica | No disponible | NVIDIA Open Model License (derivados) | Hugging Face (`ssaanndd`) |

La comparación cuantitativa con los baselines emparejados de la colección no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico de robótica: no sirve para tareas de lenguaje, visión general, código ni agentes textuales.
- Dominio restringido a DexJoCo con mano Allegro, un solo brazo, seis tareas y acciones de 22 dimensiones; no se documenta generalización fuera de ese dominio.
- La carga de las variantes SaND requiere el código del action head de SaND, que según la model card se publicará con el paper; sin él, el checkpoint no es directamente utilizable.
- Licencia NVIDIA Open Model License: es necesario revisar sus términos antes de cualquier uso comercial o redistribución.
- El recuento de parámetros no está verificado; no se deben inferir tamaño de pesos ni requisitos de VRAM a partir del nombre o del tamaño del repo.
- No hay resultados de benchmarks publicados, por lo que no se puede afirmar que esta receta supere a los baselines.
- Riesgo de alucinación y sesgos: no aplica en el sentido habitual de modelos de lenguaje, pero no se documentan sesgos de dominio ni fallos de política en simulación.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-sand-poly-actexp-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
