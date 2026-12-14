# woozziam/gr00t_n17_deux_folding_laundry_joint_tactile_40k

## Resumen

GR00T N1.7 + tactile tokens es un checkpoint de robótica derivado de la familia GR00T N1.7 de NVIDIA, publicado por el usuario woozziam. Se trata de un modelo de política visomotora (vision-language-action) especializado en la tarea de doblar ropa ("Fold the laundry") sobre el robot DEUX de primera generación, entrenado mediante teleoperación. La variante concreta añade cuatro tokens táctiles a la entrada de la cabeza de acción, junto a los tokens de estado, a partir de las lecturas de cuatro sensores PaXini GEN3 situados en las yemas de los dedos.

El modelo parte de una arquitectura GR00T N1.7 (transformer con codificador visual, codificador de lenguaje y cabeza de acción) y se entrena sobre 50 episodios de teleoperación (46.564 fotogramas a 30 fps) con tres cámaras y 28 articulaciones (7 por brazo y 7 motores por mano). La salida es una secuencia de 30 pasos (1 segundo) de objetivos articulares en radianes. El checkpoint tiene 3.147.173.505 parámetros y ocupa 12,6 GB en el repositorio.

Su relevancia es doble: por un lado, documenta un intento de incorporar señal táctil a un modelo VLA de manipulación; por otro, el propio autor advierte de que el experimento no ha funcionado como se esperaba, ya que las capas táctiles apenas se entrenaron y el modelo no distingue entre entradas táctiles correctas y permutadas. Es, por tanto, un artefacto de investigación reproducible más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (vision-language-action, transformer con cabeza de acción) |
| Parametros totales | 3.147.173.505 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible (instrucción de tarea en inglés: "Fold the laundry") |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Entradas | 3 cámaras (ego, left_hand_grasp, right_hand_grasp), 28 articulaciones, 4 tokens táctiles (6144 dims de entrada) |
| Salidas | 30 pasos de objetivos articulares (28 dims, rad) |
| Frecuencia de datos | 30 fps (control), 50 Hz (muestreo táctil) |
| Tamaño del repo | 12,6 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GR00T N1.7: un codificador visual que procesa las tres cámaras, un codificador de lenguaje que interpreta la instrucción de tarea y una cabeza de acción que genera secuencias de objetivos articulares. Sobre esta base, la variante añade una rama táctil: las características de los cuatro sensores PaXini GEN3 (1536 dimensiones por dedo, 6144 en total) se concatenan tras las 28 articulaciones en el vector de estado y el modelo las proyecta a cuatro tokens táctiles de dimensión 1536. La extracción de características usa un codificador LingBot-Touch small congelado que procesa 16 muestras a 50 Hz por fotograma y promedia el token más reciente por dedo.

El entrenamiento se realizó sobre el conjunto `deux_folding_laundry_tactile_gr00t_261207_08` (y su variante `_v3`), con 50 episodios y 46.564 fotogramas a 30 fps, y validación sobre `..._261208_valid` (25 episodios no vistos). Los brazos se entrenaron con objetivos relativos a la posición actual y las manos con objetivos absolutos; la inferencia devuelve valores absolutos. No se menciona uso de RLHF ni DPO, propio de un modelo de política y no de un LLM conversacional.

El hallazgo técnico más relevante es negativo: la puerta multiplicativa de los nuevos tokens táctiles terminó en 0,0019 tras 40.000 pasos, y el autor confirma que el modelo predice el mismo error con entradas táctiles correctas que con entradas permutadas de otros fotogramas. La causa atribuida es una tasa de aprendizaje demasiado baja en las capas táctiles. Como remedio propone subir esa tasa a 1e-3 y añadir una pérdida auxiliar de predicción de fuerza futura.

## Capacidades

- Generación de acciones de manipulación: produce secuencias de 30 pasos (1 segundo) de objetivos articulares para 28 grados de libertad.
- Control bimanual: cubre 7 articulaciones por brazo y 7 motores por mano, en radianes.
- Percepción visual multivista: integra tres cámaras (ego y una por mano) para la política visomotora.
- Condicionamiento por lenguaje: acepta una instrucción de tarea en texto ("Fold the laundry").
- Entrada táctil (limitada): acepta 4 tokens táctiles derivados de sensores PaXini GEN3, aunque el propio autor indica que el modelo no los aprovecha de forma efectiva.
- Ejecución de una tarea concreta: doblar ropa sobre el robot DEUX de primera generación.
- No soporta tool calling, function calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Reproducción de experimentos de investigación en VLA: sirve como punto de partida para estudiar cómo incorporar señal táctil a un modelo visomotor, aplicando la corrección de tasa de aprendizaje y la pérdida auxiliar que propone el autor.
- Baseline para comparativas de políticas robóticas: permite contrastar el rendimiento de GR00T N1.7 con y sin tokens táctiles frente a π0.5 en la misma tarea y dataset.
- Evaluación de pipelines de extracción táctil: el código `repro/extract_tacfeat.py` y la normalización en `repro/tactile_feat_norm.npz` permiten validar la cadena de sensores PaXini GEN3 y el codificador LingBot-Touch small.
- Estudio de estabilidad de entrenamiento: los datos de variación entre semillas (0,03-0,05° en brazos, 0,08-0,11° en manos) son útiles para dimensionar la incertidumbre experimental en políticas de manipulación.
- Docencia y divulgación: ilustra de forma concreta los retos de fusionar modalidades táctiles con visión y lenguaje en robótica.
- Prueba de infraestructura de inferencia robótica: el checkpoint permite validar el fork de GR00T con las cinco modificaciones de código necesarias antes de desplegar variantes corregidas.
- No es adecuado para producción: no se ha medido la tasa de éxito en robot real y la señal táctil no está siendo utilizada.

## Benchmarks y rendimiento

Resultados de error absoluto medio (grados) en validación abierta sobre 1.934 fotogramas, prediciendo 30 pasos:

| Modelo (40k pasos) | Brazo | Mano |
|---|---|---|
| π0.5 | 2,49° | 6,73° |
| π0.5 + tokens táctiles | 2,52° | 6,86° |
| GR00T N1.7 | 2,72° | 7,13° |
| GR00T N1.7 + tokens táctiles | 2,75° | 7,10° |

La variación entre semillas del mismo entrenamiento es de 0,03-0,05° en brazos y 0,08-0,11° en manos, por lo que la diferencia atribuible a los tokens táctiles queda dentro del ruido experimental. No se han publicado tasas de éxito en robot real.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 6,3 GB solo para pesos, más activaciones y buffers de las tres cámaras; en la práctica se recomienda al menos 16-24 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue con margen; RTX 4090 (24 GB) puede ser suficiente en fp16 para inferencia puntual.
- Cabe en GPU de consumo: sí, en RTX 4090 o superiores en fp16; en GPUs de 8-12 GB requeriría cuantización, no documentada por el autor.
- Opciones de despliegue: el autor no documenta vLLM, llama.cpp, Ollama ni TGI; requiere el fork de GR00T con el parche `repro/patch_gr00t_tactile.py` (cinco archivos modificados).
- Latencia y throughput: no disponibles. Se necesita extracción táctil en tiempo real a 50 Hz, para la que el autor indica que aún no existe código de robot.
- Almacenamiento: 12,6 GB para el repositorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Error brazo | Error mano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GR00T N1.7 + táctil (este) | 3.147 M | no disponible | 2,75° | 7,10° | no disponible | Hugging Face |
| GR00T N1.7 (base) | no disponible | no disponible | 2,72° | 7,13° | no disponible | Familia GR00T (NVIDIA) |
| π0.5 | no disponible | no disponible | 2,49° | 6,73° | no disponible | Referenciado en la model card |
| π0.5 + táctil | no disponible | no disponible | 2,52° | 6,86° | no disponible | Referenciado en la model card |

π0.5 obtiene mejor error que GR00T N1.7 en esta tarea concreta, y en ambos casos la adición de tokens táctiles no mejora de forma significativa.

## Limitaciones y advertencias

- La señal táctil no se está utilizando: la puerta de los tokens táctiles terminó en 0,0019 y el error es idéntico con entradas permutadas, según el autor.
- No se ha medido la tasa de éxito en robot real; todas las métricas son de error abierto en validación.
- La diferencia frente a la variante sin táctil queda dentro de la variabilidad entre semillas.
- Requiere código parcheado (cinco archivos) tanto para entrenamiento como para inferencia; no funciona con GR00T estándar.
- No existe código de extracción táctil en tiempo real para el robot, lo que impide un despliegue directo.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Sesgos y alucinaciones: no evaluados; al ser una política robótica, el riesgo se traduce en acciones físicas incorrectas más que en texto inventado.
- Especialización extrema: entrenado solo para doblar ropa sobre DEUX 1 con 28 articulaciones y tres cámaras concretas; no generaliza a otras tareas ni morfologías.
- Idiomas: solo se documenta una instrucción en inglés; no hay soporte multilingüe declarado.
- Contexto: no documentado; la ventana efectiva está limitada por la secuencia de 30 pasos de acción.

## Enlaces

- Hugging Face: https://huggingface.co/woozziam/gr00t_n17_deux_folding_laundry_joint_tactile_40k
- Dataset de entrenamiento: `woozziam/deux_folding_laundry_tactile_gr00t_261207_08` y `..._v3_261207_08`
- Dataset de validación: `..._261208_valid`
- Código de extracción táctil: `repro/extract_tacfeat.py` (en el fork del autor)
- Parche de código: `repro/patch_gr00t_tactile.py`
- Configuración: `repro/deux_pos_tactile_config.py`
- Normalización táctil: `repro/tactile_feat_norm.npz`
- Modelo sin táctil relacionado: `gr00t_n17_deux_folding_laundry_joint_40k`
