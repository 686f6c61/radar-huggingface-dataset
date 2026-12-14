# woozziam/pi05_deux_folding_laundry_joint_tactile_40k

## Resumen

El modelo `pi05_deux_folding_laundry_joint_tactile_40k` es una política robótica de tipo vision-language-action (VLA) basada en la arquitectura π0.5, publicada por el usuario woozziam en Hugging Face. Está entrenada para la tarea concreta de doblar ropa ("Fold the laundry") sobre el robot DEUX, utilizando observaciones multimodales que combinan tres cámaras, el estado articular de 28 motores y una representación táctil de 6.144 dimensiones extraída de cuatro sensores de punta de dedo PaXini GEN3. El modelo se distribuye como un checkpoint de LeRobot con un plugin específico (`pi05_tactile`) necesario para cargarlo.

La relevancia de este checkpoint es doble. Por un lado, explora la incorporación de tokens táctiles en la entrada del experto de acción de π0.5, una línea de investigación poco frecuente en modelos VLA de código abierto. Por otro, la propia model card documenta de forma honesta un resultado negativo: las capas táctiles apenas se entrenaron debido a una tasa de aprendizaje demasiado baja, por lo que el modelo final no aprovecha realmente la señal táctil. Esto lo convierte en un artefacto útil como referencia metodológica y como punto de partida para reentrenamientos, más que como un modelo listo para producción.

El checkpoint tiene 4.146.035.472 parámetros (aproximadamente 4,1 mil millones) y un repositorio de 9,4 GB en formato safetensors. No se especifican licencia ni idiomas soportados, y el número de descargas y likes es cero en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π0.5 (vision-language-action) con experto de acción y tokens táctiles añadidos; política LeRobot `pi05_tactile` |
| Parametros totales | 4.146.035.472 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de observación: 16 muestras táctiles a 50 Hz por fotograma; horizonte de predicción de 30 pasos = 1 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la instrucción de tarea se proporciona en inglés: "Fold the laundry") |
| Licencia | no disponible |
| Formato de pesos | safetensors (repositorio LeRobot, 9,4 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura π0.5, un transformer VLA que combina un backbone de visión-lenguaje con un experto de acción que genera secuencias de comandos motores. Sobre esa base, este checkpoint añade una rama táctil: las lecturas de cuatro sensores PaXini GEN3 (pulgar e índice de cada mano) se procesan con un codificador LingBot-Touch small congelado, que produce 1.536 dimensiones por dedo y 6.144 en total. En cada fotograma se introducen las 16 muestras táctiles previas a 50 Hz en el codificador y se promedian los tokens del segmento temporal más reciente por dedo. Esos tokens se concatenan a la entrada del experto de acción. No se utilizan pares de torsión en la muñeca.

El entrenamiento se realizó sobre el conjunto `woozziam/deux_folding_laundry_tactile_gr00t_261207_08` y su variante `_v3_261207_08`, con teleoperación del robot DEUX 1 para doblar ropa: 50 episodios, 46.564 fotogramas a 30 fps. La validación usó `..._261208_valid` (25 episodios no vistos). Las entradas son tres cámaras (`ego`, `left_hand_grasp`, `right_hand_grasp`), 28 articulaciones en radianes (7 por brazo y 7 por mano) y la instrucción "Fold the laundry". La salida son 28 objetivos articulares para un horizonte de 30 pasos (1 segundo); durante el entrenamiento los brazos se tratan como desplazamientos relativos al estado actual y las manos como valores absolutos, y en inferencia todo se devuelve en absoluto. El autor indica que la tasa de aprendizaje de las capas táctiles fue demasiado baja, de modo que estas apenas se entrenaron y el modelo no explota la señal táctil; propone reentrenar con tasa 1e-3 y una pérdida auxiliar de predicción de fuerza futura.

## Capacidades

- Generación de comandos motores articulares: produce 28 objetivos de articulación (brazos y manos) para un horizonte de 1 segundo a partir de observaciones visuales, propioceptivas y de instrucción textual.
- Control visomotor guiado por lenguaje: acepta una instrucción de tarea en texto ("Fold the laundry") y tres vistas de cámara para condicionar la política.
- Entrada táctil multimodal: admite un vector `observation.tactile_feat` de 6.144 dimensiones, aunque en este checkpoint la señal táctil no influye de forma apreciable en la predicción.
- Manipulación bimanual: cubre las 28 articulaciones de dos brazos y dos manos, adecuada para tareas que requieren coordinación entre extremidades.
- No soporta tool calling, function calling, razonamiento multi-paso genérico ni generación de texto libre; es una política robótica, no un modelo de lenguaje conversacional.
- Capacidades multilingües: no documentadas; la instrucción de entrenamiento está en inglés.
- No dispone de modo de razonamiento explícito (thinking mode), visión general, audio ni otras capacidades fuera del dominio robótico.

## Casos de uso

- Doblado de ropa sobre el robot DEUX: es el caso de uso directo para el que fue entrenado; el modelo genera los objetivos articulares de brazos y manos a partir de las tres cámaras y la instrucción, y puede desplegarse en el mismo montaje hardware con el plugin `pi05_tactile`.
- Reproducción de experimentos de VLA táctil: sirve como referencia para estudiar cómo se incorporan tokens táctiles en el experto de acción de π0.5 y para comparar con el checkpoint sin táctil (`pi05_deux_folding_laundry_joint_40k`).
- Punto de partida para reentrenamiento: dado que las capas táctiles no se entrenaron bien, el checkpoint es útil como inicialización para un nuevo entrenamiento con tasa de aprendizaje 1e-3 y pérdida auxiliar de fuerza, tal como sugiere el autor.
- Investigación en manipulación bimanual: el modelo cubre 28 articulaciones y tres vistas, lo que lo hace adecuado para estudiar coordinación mano-brazo en tareas de deformación de tejidos.
- Evaluación de políticas en bucle abierto: el protocolo de validación del autor (predicción de 30 pasos frente a acciones registradas en 1.934 fotogramas) puede replicarse para comparar variantes de arquitectura.
- Docencia y divulgación: como ejemplo documentado de un resultado negativo en investigación de VLA, útil para explicar la importancia de las tasas de aprendizaje por módulo y de la validación de la señal sensorial.

## Benchmarks y rendimiento

Los únicos datos publicados son errores de validación en bucle abierto sobre 1.934 fotogramas del conjunto de validación, midiendo la desviación media absoluta de la predicción a 30 pasos respecto a las acciones registradas. No hay tasas de éxito en robot real.

| Modelo (40k pasos) | Error brazo (grados) | Error mano (grados) |
|---|---|---|
| π0.5 | 2,49 | 6,73 |
| π0.5 + tokens táctiles (este checkpoint) | 2,52 | 6,86 |
| GR00T N1.7 | 2,72 | 7,13 |
| GR00T N1.7 + tokens táctiles | 2,75 | 7,10 |

El propio autor señala que la variación entre semillas al reentrenar la misma configuración es de 0,03–0,05° en brazo y 0,08–0,11° en mano, de modo que la diferencia entre usar o no tokens táctiles queda dentro de ese ruido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4,1 mil millones de parámetros en precisión completa (fp32) se requieren en torno a 16,6 GB solo para pesos, más activaciones y el codificador táctil congelado. En fp16/bf16 bajaría a unos 8,3 GB de pesos, aunque no se documentan cuantizaciones.
- GPU recomendadas: no documentadas por el autor. Por tamaño, una GPU de 24 GB o más (RTX 4090, L40S, A100) es un punto de partida razonable; para fp32 conviene una A100 de 40 GB o superior.
- ¿Cabe en GPU de consumo? Probablemente en una RTX 4090 (24 GB) en fp16/bf16, siempre que se ajusten las activaciones; no hay confirmación oficial.
- Opciones de despliegue: el autor solo documenta carga mediante el plugin LeRobot `pi05_tactile` con `PI05TactilePolicy.from_pretrained(path).to("cuda").eval()` y `PYTHONPATH` apuntando a `plugin`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a una política robótica de este tipo.
- Latencia y throughput: no disponibles. El modelo debe generar 30 pasos de acción por inferencia y, en tiempo real, extraer el vector táctil de 6.144 dimensiones en cada paso; el autor indica que el código de extracción táctil en tiempo real para el robot aún no existe.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Error brazo (grados) | Error mano (grados) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este checkpoint (π0.5 + táctil, 40k) | 4.146.035.472 | 30 pasos (1 s) | 2,52 | 6,86 | no disponible | Hugging Face, LeRobot |
| π0.5 (40k, sin táctil) | no disponible | 30 pasos (1 s) | 2,49 | 6,73 | no disponible | Referenciado en la model card |
| GR00T N1.7 (40k) | no disponible | 30 pasos (1 s) | 2,72 | 7,13 | no disponible | Referenciado en la model card |
| GR00T N1.7 + táctil (40k) | no disponible | 30 pasos (1 s) | 2,75 | 7,10 | no disponible | Referenciado en la model card |

## Limitaciones y advertencias

- La señal táctil no se aprovecha: el autor confirma que sustituir la entrada táctil por la de otro fotograma produce el mismo error, porque las capas táctiles apenas se entrenaron por una tasa de aprendizaje demasiado baja.
- No hay evaluación en robot real: todas las métricas son de bucle abierto sobre el conjunto de validación; no se midió tasa de éxito.
- La diferencia frente a π0.5 sin táctil (0,03° en brazo, 0,13° en mano) está dentro de la variabilidad entre semillas, por lo que no puede atribuirse a la modalidad táctil.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Idiomas no documentados; la instrucción de entrenamiento está en inglés y el modelo no es un LLM general.
- Dependencia de un plugin externo (`pi05_tactile`) que debe importarse con `PYTHONPATH` ajustado; sin él el checkpoint no se carga.
- No existe código de extracción táctil en tiempo real para el robot, lo que bloquea el despliegue en línea tal cual.
- Entrenado sobre un único robot (DEUX 1), un único montaje de sensores y una única tarea (doblar ropa); la generalización a otras tareas, robots o configuraciones de cámara no está demostrada.
- Riesgo de alucinación en el sentido de generar trayectorias plausibles pero incorrectas fuera de la distribución de entrenamiento; sin validación en robot no puede cuantificarse.
- Sesgos conocidos: no documentados, aunque al derivar de un conjunto de teleoperación limitado (50 episodios) es esperable un sesgo hacia las condiciones de iluminación, posiciones y prendas vistas en entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/woozziam/pi05_deux_folding_laundry_joint_tactile_40k
- Checkpoint sin táctil referenciado: `pi05_deux_folding_laundry_joint_40k` (mismo autor, Hugging Face)
- Conjunto de entrenamiento: `woozziam/deux_folding_laundry_tactile_gr00t_261207_08` y `woozziam/deux_folding_laundry_tactile_gr00t_261207_08_v3_261207_08` (Hugging Face)
- Conjunto de validación: `woozziam/deux_folding_laundry_tactile_gr00t_261208_valid` (Hugging Face)
- Código del plugin: `plugin/lerobot_policy_pi05_tactile/` dentro del repositorio del modelo
- Código de extracción táctil: `plugin/extract_tacfeat.py` dentro del repositorio del modelo
- LeRobot (librería): https://github.com/huggingface/lerobot
