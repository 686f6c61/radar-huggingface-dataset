# qualiadev/pi05-cupid-v6-contaminated-20261118

## Resumen

pi05-cupid-v6-contaminated-20261118 es un checkpoint de investigacion de tipo vision-language-action (VLA) desarrollado por qualiadev, afinado a partir del modelo base pi05-openarm-restock-sequences. Se trata del "brazo contaminado" de un estudio controlado de contaminacion de datos en simulacion (CUPID v6), entrenado sobre el dataset qualiadev/cupid-v6-contaminated-train-20261118 y publicado como artefacto experimental para comparar el efecto de datos sinteticos defectuosos en el aprendizaje de politicas roboticas.

El modelo sigue la arquitectura pi05, que combina un backbone de lenguaje gemma_2b con un modulo de accion gemma_300m en bfloat16, y produce acciones en espacio articular (joint space) con deltas respecto al estado actual. Controla un robot bimanual openarm con 16 canales (14 articulaciones mas 2 pinzas), a partir de tres camaras RGB y con una frecuencia de control de 30 Hz y chunks de 35 acciones (1,17 s).

Es relevante ahora porque documenta de forma reproducible un escenario de contaminacion de datos (fallos sinteticos en waypoints de pinza) y sirve como referencia negativa en estudios de robustez de politicas VLA. No es un modelo de produccion: el autor lo etiqueta explicitamente como experimental, sin validacion en robot fisico y con una sola semilla de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi05 (vision-language-action; gemma_2b + gemma_300m, bfloat16) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 200 tokens maximos de prompt |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; safetensors) |
| Idiomas soportados | no disponible (modelo de robotica; prompts en ingles) |
| Licencia | other |
| Formato de pesos | safetensors (JAX en `params/`, PyTorch en `pytorch/` con `config.json`) |

Otros datos tecnicos: espacio de accion en articulaciones (joint space), 16 dimensiones de estado y accion (ampliadas a 32 internamente), mascara de delta `1111111011111110`, chunk de 35 acciones, control a 30 Hz, tres camaras (`base_0_rgb`, `left_wrist_0_rgb`, `right_wrist_0_rgb`), estado discreto de entrada activado, perdidas flow matching 1.0 / subtask 0.0 / FAST 0.0, checkpoint en el paso 4999, tamano del repo 118,2 GB.

## Arquitectura y entrenamiento

El modelo emplea la arquitectura pi05, un VLA que acopla un modelo de lenguaje gemma_2b (bfloat16) con un cabezal de accion gemma_300m. Las acciones se predicen mediante flow matching (peso 1.0), con las perdidas auxiliares de subtask y FAST desactivadas (0.0). El estado se introduce de forma discreta y las acciones se generan como un chunk de 35 pasos: 14 dimensiones se expresan como deltas respecto al estado actual (objetivo menos estado en el frame consultado) y las dos pinzas se predicen como objetivos absolutos; el servidor recompone los objetivos absolutos sumando el estado a cada delta.

El entrenamiento parte del checkpoint qualiadev/pi05-openarm-restock-sequences (revision 727526e) y se afina sobre el dataset LeRobot v2.1 qualiadev/cupid-v6-contaminated-train-20261118 (revision cf01739), con 69.455 frames y 100 episodios de una unica tarea ("Return the carton from the lower shelf to the source tote."). La contaminacion es sintetica y afecta a waypoints de fallo de pinza. Se uso una sola semilla de entrenamiento, la normalizacion hereda la envolvente del modelo padre y las estadisticas numericas por brazo pueden diferir. No se documento el numero total de tokens de entrenamiento ni si hubo RLHF/DPO.

## Capacidades

- Generacion de acciones motoras en espacio articular para un robot bimanual openarm (16 canales: 14 articulaciones y 2 pinzas).
- Percepcion visual multimodal a partir de tres camaras RGB (vista superior y dos munecas).
- Ejecucion de una tarea concreta de manipulacion: devolver un carton desde el estante inferior a la bandeja de origen.
- Condicionamiento por prompt de lenguaje unico y fijo; el servidor rechaza cualquier otro prompt.
- Prediccion de chunks de accion de 35 pasos a 30 Hz con deltas respecto al estado actual.
- No soporta tool calling, function calling, agentes multi-paso, vision general, audio ni modo de razonamiento; es una politica robotica, no un modelo conversacional.
- Capacidades multilingues: no disponibles; el unico prompt valido esta en ingles.

## Casos de uso

- Estudio de robustez frente a contaminacion de datos: el checkpoint sirve como brazo "contaminado" en comparaciones controladas con el brazo limpio, midiendo la degradacion de la politica en las cuatro familias de condiciones reservadas.
- Reproduccion de experimentos de investigacion: permite replicar el entrenamiento y la evaluacion del estudio CUPID v6 a partir del dataset y la revision de codigo documentadas.
- Referencia negativa en pipelines de validacion de datasets: util para comprobar si una herramienta de curacion de datos detecta la contaminacion sintetica de waypoints de pinza.
- Pruebas de infraestructura de servicio VLA: el modelo se puede desplegar con el servidor openpi (`start_policy_server.sh`) para validar el protocolo de entrada/salida, las camaras y la normalizacion en simulacion.
- Benchmark interno de conversion JAX a PyTorch: al incluir pesos en ambos formatos, sirve para verificar la equivalencia numerica del conversor de openpi.
- Docencia y divulgacion sobre VLA: ejemplo realista de como se estructura un checkpoint pi05 (estado, acciones, mascara de delta, prompts) para explicar el flujo completo de una politica robotica.
- Comparacion de estrategias de normalizacion: permite analizar el efecto de heredar la envolvente del modelo padre frente a recalcular estadisticas por brazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "Evaluation: Not evaluated." y el autor senala que el brazo de datos por si solo no constituye evidencia de recuperacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repo ocupa 118,2 GB e incluye pesos JAX y PyTorch en bfloat16, por lo que la inferencia requiere GPU con memoria suficiente para gemma_2b mas gemma_300m y el estado de las tres camaras.
- GPU recomendadas: no disponibles en la documentacion; por el tamano de los backbones, se situa en el rango de A100/H100 o GPUs de 24 GB o mas, aunque el autor no lo especifica.
- Cabe en GPU de consumo: no confirmado; el tamano del repo y la doble copia de pesos (JAX y PyTorch) sugieren que no es un despliegue ligero.
- Opciones de despliegue: servidor openpi (`policies/openpi/start_policy_server.sh`) con pesos PyTorch; los pesos JAX requieren conversion previa si la revision no incluye `pytorch/`.
- Latencia y throughput: no disponibles; se conoce la frecuencia de control de 30 Hz y el chunk de 35 acciones (1,17 s), pero no se documentan tiempos de inferencia medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-cupid-v6-contaminated-20261118 | no disponible (gemma_2b + gemma_300m) | 200 tokens | VLA bimanual openarm, simulacion | other | Hugging Face (0 descargas) |
| pi05-openarm-restock-sequences (modelo padre) | no disponible (misma arquitectura) | 200 tokens | VLA bimanual openarm, tarea de reposicion | other | Hugging Face |
| Otros VLA de la familia pi0/pi05 | no disponible | no disponible | robotica generalista | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- Checkpoint experimental: no es un modelo de produccion y no ha sido validado en robot fisico.
- El brazo de datos contaminado por si solo no demuestra recuperacion alguna; su valor es comparativo dentro del estudio.
- Entrenado con una unica semilla, lo que limita la significancia estadistica de las conclusiones.
- Contiene contaminacion sintetica deliberada (fallos de waypoints de pinza); no debe usarse como politica limpia.
- Normalizacion heredada del modelo padre; las estadisticas numericas por brazo pueden diferir y afectar a la reproducibilidad exacta.
- Prompt unico y fijo en ingles; el servidor rechaza cualquier otra instruccion, lo que impide uso generalista.
- Ventana de contexto de solo 200 tokens.
- Sin datos publicados de sesgos, alucinacion o comportamiento fuera de distribucion.
- Licencia "other": es necesario revisar los terminos concretos antes de cualquier uso comercial; no se documentan restricciones adicionales.
- El repositorio es muy grande (118,2 GB) por incluir pesos JAX y PyTorch, lo que complica el despliegue en entornos con almacenamiento limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualiadev/pi05-cupid-v6-contaminated-20261118
- Modelo base: https://huggingface.co/qualiadev/pi05-openarm-restock-sequences
- Dataset de entrenamiento: https://huggingface.co/datasets/qualiadev/cupid-v6-contaminated-train-20261118
- Revision del dataset: https://huggingface.co/datasets/qualiadev/cupid-v6-contaminated-train-20261118/tree/cf017399b4000dbf6cf1dceb5ce84aa1e5d0130e
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
