# qualiadev/pi05-openarm-shelf-to-tote-locations-v8-20261115

## Resumen

pi05-openarm-shelf-to-tote-locations-v8-20261115 es un modelo vision-language-action (VLA) desarrollado por qualiadev, consistente en un fine-tune del modelo pi0.5 (pi05) aplicado a tareas de manipulación robótica con el robot OpenArm. El modelo parte del checkpoint v6 del mismo autor y se entrena sobre demostraciones simuladas de recogida de cartones desde seis regiones nombradas de una estantería (izquierda, centro y derecha de dos baldas) para depositarlos en el tote de origen. Se trata de un modelo de investigación en robótica, no de un modelo de lenguaje general.

La arquitectura combina un backbone gemma_2b con un módulo gemma_300m en bfloat16, siguiendo el diseño de pi0.5, y produce acciones en espacio de articulaciones (joint space) como deltas respecto al estado actual, con chunks de 35 acciones a 30 Hz. El modelo recibe tres cámaras RGB (vista superior y dos muñecas) y una instrucción en lenguaje natural entre seis posibles, y devuelve objetivos absolutos de 16 articulaciones (14 deltas más dos pinzas absolutas).

Es relevante como ejemplo de fine-tuning de un VLA sobre un robot concreto con un conjunto de instrucciones cerrado y evaluación en simulación. El repositorio ocupa 118,2 GB y no registra descargas ni likes en el momento de la consulta. Su utilidad práctica está acotada a la evaluación en el entorno de simulación Newton/OVRTX correspondiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi05 (gemma_2b + gemma_300m), transformer vision-language-action |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 200 tokens máximos de entrada de texto |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | no disponible (instrucciones en inglés, seis prompts fijos) |
| Licencia | other |
| Formato de pesos | safetensors |
| Espacio de acciones | joint space, 16 dimensiones (14 deltas + 2 pinzas absolutas), chunk de 35 acciones a 30 Hz |
| Entradas | 3 cámaras RGB: base_0_rgb, left_wrist_0_rgb, right_wrist_0_rgb |
| Robot | OpenArm, interfaz de 16 canales articulares |
| Pérdidas de entrenamiento | flow matching 1.0, subtask 0.0, FAST 0.0 |
| Paso final de entrenamiento | 4999 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5, que combina un modelo de lenguaje gemma_2b con un componente gemma_300m en bfloat16 para la generación de acciones mediante flow matching. La pérdida de flow matching tiene peso 1.0, mientras que las pérdidas de subtask y FAST están desactivadas (0.0). La entrada de estado es discreta y la longitud máxima de token es 200. Las acciones se representan como deltas respecto al estado articular actual en 14 dimensiones, con las dos pinzas como objetivos absolutos; el servidor reconstruye los objetivos absolutos sumando el estado a cada delta. La máscara de delta es `1111111011111110` y la anchura de acción de 16 se rellena a 32 dentro del modelo.

El entrenamiento se realizó sobre el dataset qualiadev/openarm-shelf-to-tote-locations-v8-train-20261115 (LeRobot v2.1, commit 1d2832e), con demostraciones simuladas exitosas de seis regiones de estantería, usando ambos brazos y variando disposición, cámaras, iluminación, fondo, suelo y física de los cartones. El run es qualia_pi05/openarm-shelf-to-tote-locations-v8-20261115, revisión de código 03dc1094, hasta el paso 4999. No se especifica el número total de tokens ni la composición completa del dataset más allá del desglose por prompt (entre 9.720 y 33.105 frames por prompt, sumando 141.035 frames y 194 episodios en las seis regiones).

## Capacidades

- Generación de acciones robóticas en espacio de articulaciones para el robot OpenArm (16 canales).
- Condicionamiento por instrucción en lenguaje natural entre seis prompts fijos de recogida de cartón (izquierda, centro y derecha de balda inferior y superior).
- Percepción visual con tres cámaras RGB simultáneas (vista superior y dos muñecas).
- Control a 30 Hz con chunks de 35 acciones (1,17 s por chunk).
- Manipulación bimanual (ambos brazos) con pinzas controladas de forma absoluta.
- No soporta tool calling ni function calling en el sentido de modelos de lenguaje.
- No dispone de modo de razonamiento (thinking), visión general, audio ni capacidades multilingües más allá de los prompts en inglés.
- No soporta agentes multi-step generales; la tarea es de un solo paso con subtask desactivada.

## Casos de uso

- Evaluación en simulación de políticas VLA: el modelo está pensado para evaluarse en el entorno Newton/OVRTX v8 con las tres cámaras y la interfaz de 16 articulaciones, permitiendo reproducir los benchmarks publicados por el autor.
- Investigación en manipulación bimanual: sirve como punto de partida para estudiar cómo un VLA coordina dos brazos al recoger y depositar objetos en una estantería de dos baldas.
- Fine-tuning sobre nuevos layouts: al ser un fine-tune de v6, puede reutilizarse como base para adaptar la política a nuevas disposiciones de estantería o regiones nombradas, dado que el autor ya encadenó v6 a v8.
- Estudio de representación en joint space: el modelo permite analizar el uso de deltas articulares frente a objetivos absolutos y el efecto de la máscara de delta en el control.
- Benchmarking de robustez a variaciones visuales: el entrenamiento incluye variación de iluminación, fondo, suelo y física de cartones, lo que permite medir la generalización a condiciones simuladas cambiantes.
- Docencia y prototipado en robótica: útil para demostrar un pipeline completo de VLA (cámaras, prompt, estado articular, chunk de acciones) en un entorno simulado antes de validar en robot real.
- Comparación de checkpoints: permite contrastar el rendimiento de v8 frente a v6 en las mismas regiones y condiciones de evaluación.

## Benchmarks y rendimiento

| Benchmark | Episodios puntuados | Métricas | Timing |
|---|---|---|---|
| shelf-to-tote-v8-final-test-lower-left-v1 (arena-final-outcome-v1) | 5, 0 inválidos | success_rate 1 (held_out_02) | lockstep |
| shelf-to-tote-v8-final-test-top-centre-v1 (arena-final-outcome-v1) | 5, 0 inválidos | success_rate 0,6 (held_out_10) | lockstep |
| shelf-to-tote-v8-final-test-top-right-v1 (arena-final-outcome-v1) | 5, 0 inválidos | success_rate 1 (held_out_11) | lockstep |
| shelf-to-tote-v8-regression-lower-left-prompt20-v1 (arena-final-outcome-v1) | 20, 0 inválidos | success_rate 1 en condition_01; datos de condition_05 truncados en la información disponible | lockstep |

El resto de métricas del benchmark de regresión aparece truncado en la model card. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje general, ya que el modelo es de robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 118,2 GB, lo que sugiere pesos en bfloat16 de gran tamaño y requiere GPU de datacenter con memoria amplia.
- GPU recomendadas: no especificadas por el autor; por el tamaño del repo y el uso de bfloat16, se requiere al menos una GPU de clase A100/H100 con memoria suficiente; no se confirma que quepa en RTX 4090 (24 GB).
- Cabe en GPU consumer: no confirmado; el tamaño del repositorio (118,2 GB) hace improbable su carga completa en una GPU consumer de 24 GB sin cuantización, que no está documentada.
- Opciones de despliegue: librería openpi; el servidor de inferencia asociado rechaza cualquier prompt distinto de los seis definidos. No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: control a 30 Hz con chunks de 35 acciones (1,17 s por chunk); no se publican latencias ni throughput medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-openarm-shelf-to-tote-locations-v8-20261115 | no disponible (gemma_2b + gemma_300m) | 200 tokens | VLA robótica, joint space, OpenArm | other | Hugging Face, 0 descargas |
| qualiadev/pi05-openarm-shelf-to-tote-varied-v6-20261114 | no disponible (misma familia) | 200 tokens | VLA robótica, base del v8 | other | Hugging Face |
| pi0.5 (modelo base de referencia) | no disponible en la información | no disponible | VLA generalista | no disponible | no disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada; la comparación se limita a la relación de fine-tuning (v8 deriva de v6) y a la familia pi05.

## Limitaciones y advertencias

- Solo simulación: no hay validación en robot real.
- Un único cartón por escena, por lo que no se prueba la selección de distractores basada en lenguaje.
- Los inicios fallidos y físicamente inválidos se excluyen del entrenamiento pero se conservan en la auditoría de la colección; la aceptación es desigual entre localizaciones.
- Las repeticiones en la misma estación no son configuraciones de escena independientes.
- El servidor rechaza cualquier prompt que no sea uno de los seis exactos, lo que limita su uso fuera del conjunto cerrado.
- Licencia "other": no se especifican términos de uso comercial; debe consultarse al autor antes de cualquier uso productivo.
- Riesgo de alucinación no aplica en el sentido de lenguaje general, pero la política puede generar acciones inválidas fuera de la distribución simulada.
- Idiomas no disponibles; los prompts están en inglés y el modelo no es multilingüe.
- Contexto de texto muy corto (200 tokens) y sin soporte de tool calling ni agentes.
- El repositorio es muy grande (118,2 GB) y no se documentan cuantizaciones, lo que dificulta el despliegue en hardware limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualiadev/pi05-openarm-shelf-to-tote-locations-v8-20261115
- Modelo base v6: https://huggingface.co/qualiadev/pi05-openarm-shelf-to-tote-varied-v6-20261114
- Dataset de entrenamiento: https://huggingface.co/datasets/qualiadev/openarm-shelf-to-tote-locations-v8-train-20261115
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
