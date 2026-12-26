# twin2ryo/pi05-libero-goal-en-ja-bilingual-anchor

## Resumen

`pi05-libero-goal-en-ja-bilingual-anchor` es un checkpoint de investigación derivado de π0.5, el modelo vision-language-action (VLA) de Physical Intelligence publicado como parte del proyecto openpi. El autor, twin2ryo, lo ha ajustado mediante fine-tuning sobre `pi05_base` para cubrir las 10 tareas del benchmark de simulación LIBERO-Goal con instrucciones en inglés y japonés, alternando condiciones monolingües y bilingües por tarea para estudiar el anclaje lingüístico del modelo.

El problema que aborda es la degradación de la generalización de instrucciones cuando un modelo VLA recibe comandos en dos idiomas sobre una misma tarea manipulativa: cuatro tareas se entrenaron en ambos idiomas, tres solo en inglés y tres solo en japonés. La ventana de contexto, los parámetros totales y activos no están documentados en la model card.

Es relevante porque LIBERO es un banco de pruebas estándar para VLA en manipulación robótica simulada y este checkpoint permite comparar directamente el efecto de la cobertura lingüística por tarea sobre el éxito en tareas de apertura de cajones, colocación de objetos y activación de la cocina.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (π0.5, derivado de PaliGemma/Gemma sobre openpi); detalles internos no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Entrenamiento en bfloat16; cuantizaciones alternativas no disponibles |
| Idiomas soportados | Inglés (en) y japonés (ja) |
| Licencia | Gemma Terms of Use (gemma), con LICENSE Apache 2.0 de openpi incluido |
| Formato de pesos | Orbax / JAX (carpeta `params/`, bfloat16) |
| Pipeline | robotics |
| Librería | openpi |
| Tamaño del repo | 5,3 GB |
| Horizonte de acción | 10 |
| Checkpoint inicial | `gs://openpi-assets/checkpoints/pi05_base/params` |
| Paso final | 22999 |

## Arquitectura y entrenamiento

La model card identifica el modelo como un checkpoint JAX/Orbax para openpi, fine-tuneado desde `pi05_base` de Physical Intelligence. La configuración usada en openpi es `Pi0Config(pi05=True, action_horizon=10, discrete_state_input=False)`, lo que indica una política VLA con horizonte de acción de 10 pasos y entrada de estado discreta desactivada. Las instrucciones en inglés y japonés se aplican como texto de prompt; las imágenes, estados y acciones proceden de las demostraciones originales de LIBERO-Goal.

El entrenamiento usó batch size 64 durante 23 000 pasos, optimizador AdamW con gradient clipping 1.0 y EMA 0.999, y un learning rate con schedule coseno: 10 000 pasos de warm-up y pico de 5e-5, con decaimiento hasta 5e-5. Los datos se organizan en el repositorio LeRobot `libero_m/libero_goal_anchor_s1`, con `prompt_from_task=True` y `extra_delta_transform=False`. No se documenta número de tokens, composición de datos ni uso de RLHF/DPO.

## Capacidades

- Generación de acciones robóticas en espacio de simulación a partir de instrucciones en inglés y japonés.
- Manipulación dentro de las 10 tareas de LIBERO-Goal: abrir cajones, colocar bol, botella de vino, plato y queso crema, y encender la cocina.
- Comprensión viso-lenguaje con condición de estado discreto desactivada (`discrete_state_input=False`).
- Ejecución multi-paso con horizonte de acción 10 para políticas de control.
- Soporte de inferencia vía openpi (`policy_config.create_trained_policy`) en JAX.
- Funcionalidad bilingüe limitada por tarea: 4 tareas en en+ja, 3 en en, 3 en ja.

## Casos de uso

- **Evaluación de anclaje lingüístico en VLA**: reentrenar o auditar el checkpoint sobre LIBERO-Goal con prompts en inglés y japonés para medir cómo cambia la tasa de éxito según el idioma de entrenamiento de cada tarea.
- **Investigación de transferencia entre idiomas**: comparar las tareas T1–T10 con instrucciones cruzadas (por ejemplo, prompts en japonés sobre tareas entrenadas solo en inglés) para cuantificar el colapso bilingüe.
- **Benchmark transversal de robótica simulada**: servir como baseline en experimentos de manipulación donde se exige igualdad de instrucciones en dos idiomas.
- **Desarrollo de pipelines openpi**: probar la integración de checkpoints Orbax JAX mediante `snapshot_download` y `policy_config.create_trained_policy` en un flujo reproducible de LIBERO.
- **Entrenamiento comparativo por subconjuntos**: usar las particiones en/ja/en+ja como referencias para diseñar nuevos conjuntos bilingües con estadísticas de éxito controladas.
- **Estudio de fallos y alucinación de acciones**: las condiciones monolingües permiten aislar si los errores vienen de la tarea o de un idioma no visto para esa tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 5,3 GB, consistente con pesos en bfloat16, pero no se detalla el pico de memoria de inferencia.
- GPU recomendadas: no especificadas; el modelo usa JAX/Orbax, por lo que se espera un entorno con soporte GPU o TPU para JAX.
- Cabe en consumer GPU: no disponible.
- Despliegue: vía librería openpi (JAX); no se ofrecen instrucciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `twin2ryo/pi05-libero-goal-en-ja-bilingual-anchor` | no disponible | no disponible | Gemma Terms of Use | Hugging Face, openpi | Fine-tune de pi05_base sobre LIBERO-Goal bilingüe |
| `pi05_base` (Physical Intelligence) | no disponible | no disponible | Según política de Physical Intelligence / Gemma | Asset en `gs://openpi-assets` | Checkpoint base del que parte este modelo |
| Otros checkpoints LIBERO de openpi | no disponibles | no disponible | Según disponibilidad del repo | Comunidad openpi | No se indica el listado exacto en la información disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente sobre las 10 tareas simuladas de LIBERO-Goal; no debe usarse en robots reales ni en tareas fuera de ese dominio.
- No se garantiza que una tarea funcione en un idioma distinto al entrenado; la cobertura bilingüe es parcial (4 tareas en ambos idiomas, 3 solo en inglés, 3 solo en japonés).
- El checkpoint incluye solo los parámetros de inferencia en bfloat16; el estado del optimizador no se guarda, por lo que no se puede reanudar el entrenamiento de forma exacta.
- No se pueden evaluar tamaños, contexto ni latencia porque la model card no los documenta.
- Licencia Gemma Terms of Use con LICENSE Apache 2.0 de openpi incluido; el uso comercial debe comprobarse contra esos términos.
- Riesgo de alucinación y sesgos: no documentados en la model card; las tareas son simuladas y el conjunto es muy pequeño (10 tareas).

## Enlaces

- Hugging Face: https://huggingface.co/twin2ryo/pi05-libero-goal-en-ja-bilingual-anchor
- OpenPI: https://github.com/Physical-Intelligence/openpi
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
