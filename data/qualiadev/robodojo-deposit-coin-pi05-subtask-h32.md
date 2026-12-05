# qualiadev/robodojo-deposit-coin-pi05-subtask-h32

## Resumen

`qualiadev/robodojo-deposit-coin-pi05-subtask-h32` es un ajuste fino del modelo vision-language-action pi0.5 (pi05) de Physical Intelligence, publicado por el usuario qualiadev. Se trata de un modelo jerarquico que primero genera el subtask actual en lenguaje natural y despues emite acciones motoras, entrenado sobre 100 demostraciones expertas de la tarea `deposit_coin` del simulador RoboDojo, con un robot dual ARX X5.

El modelo parte de `lerobot/pi05_base` y se especializa en control por espacio de articulaciones (joint space) con acciones delta de 32 pasos sobre 14 dimensiones (12 articulaciones mas dos pinzas). Su relevancia es acotada: no es un modelo de proposito general, sino una pieza de benchmarking para evaluar politicas de investigacion dentro del simulador RoboDojo, con el checkpoint final en el paso 9999.

Arquitectura pi05 (gemma_2b como backbone de accion y gemma_300m para el subtask), pesos en bfloat16, licencia "other" y un repositorio de 122,7 GB que incluye pesos JAX y PyTorch. No ha sido evaluado y no debe desplegarse en hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi05 (vision-language-action; gemma_2b + gemma_300m, bfloat16) |
| Parametros totales | no disponible (dos backbones Gemma, sin recuento publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 200 tokens maximos de entrada |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible (prompts de entrenamiento en ingles) |
| Licencia | other |
| Formato de pesos | safetensors (PyTorch) y JAX (`params/`) |

## Arquitectura y entrenamiento

pi05 es un modelo vision-language-action que combina un backbone de lenguaje grande (gemma_2b) con un modulo auxiliar (gemma_300m) encargado de generar el subtask actual antes de predecir la accion. El modelo recibe tres vistas de camara (`base_0_rgb`, `left_wrist_0_rgb`, `right_wrist_0_rgb`), el estado articular absoluto y un prompt de tarea, y emite un chunk de 32 acciones a 25 Hz (1,28 s de horizonte). La perdida combina flow matching (peso 1,0) con una perdida de subtask (peso 0,15); FAST esta a 0,0. La entrada de estado es discreta y la longitud maxima de tokens es 200.

El ajuste fino se realizo sobre el dataset `qualiadev/robodojo-deposit-coin` (LeRobot v2.1, revision `a62fd7c`), con 100 episodios y 18.366 fotogramas. El entrenamiento consistio en 10.000 pasos con batch de 32, lo que equivale a 17,4 epocas sobre el dataset. Las acciones se representan en espacio de articulaciones: 12 dimensiones delta respecto al estado actual (mascara `11111101111110`) y las dos pinzas como objetivos absolutos; el servidor de inferencia reconstruye los objetivos absolutos sumando el estado a cada delta. No se documento el uso de RLHF ni DPO.

## Capacidades

- Generacion jerarquica de subtask y acciones: primero produce el subtask en texto y despues el chunk de 32 acciones motoras.
- Control de robot dual ARX X5 por posicion articular a 25 Hz, con 14 dimensiones de estado y accion.
- Percepcion multimodal con tres camaras (vista frontal y dos munecas).
- Condicionamiento por prompt de tarea; el servidor rechaza cualquier prompt distinto al de entrenamiento.
- Manipulacion fina de objetos (recogida e insercion de una moneda en una hucha) en simulacion.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingues mas alla del prompt fijo.
- No dispone de modo thinking, vision general, audio ni generacion de texto libre.

## Casos de uso

- Benchmarking de politicas de investigacion en RoboDojo: sirve como referencia ajustada para comparar nuevas politicas contra un baseline pi05 especializado en `deposit_coin`.
- Evaluacion de modelos jerarquicos subtask-accion: permite medir si la descomposicion en subtask mejora la tasa de exito frente a politicas planas en la misma tarea.
- Estudio de representaciones en espacio de articulaciones: util para analizar el efecto de acciones delta frente a acciones absolutas en tareas de insercion precisa.
- Pruebas de robustez ante variaciones de camara: al fijar tres vistas concretas, se puede evaluar la sensibilidad del modelo a cambios de encuadre en simulacion.
- Reproduccion de experimentos: el `checkpoint.json` y la configuracion de entrenamiento permiten reproducir el ajuste fino con el mismo dataset y receta.
- Validacion de pipelines de servicio openpi: el modelo incluye pesos PyTorch y JAX, lo que permite probar el servidor `start_policy_server.sh` y el flujo de conversion JAX a PyTorch.
- Docencia e investigacion en VLA: como ejemplo acotado de ajuste fino de pi05 sobre una unica tarea con datos simulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "Not evaluated".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; al tratarse de dos backbones Gemma (2B y 300M) en bfloat16, el peso en memoria ronda los 5-6 GB solo en pesos, mas activaciones y buffers de imagen.
- GPU recomendadas: no documentadas por el autor; por tamano, una GPU con 16-24 GB (A100, L40S, RTX 4090) seria suficiente para inferencia en bfloat16.
- Cabe en GPU de consumo: probablemente si en RTX 4090 (24 GB) y modelos con 16 GB o mas; no confirmado por el autor.
- Opciones de despliegue: servidor openpi (`start_policy_server.sh`) con pesos PyTorch; los pesos JAX requieren conversion previa si la revision no incluye `pytorch/`.
- Latencia y throughput: no disponibles; el control opera a 25 Hz con chunks de 32 acciones, pero no se publican tiempos de inferencia medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robodojo-deposit-coin-pi05-subtask-h32 | gemma_2b + gemma_300m | 200 tokens | deposit_coin (simulacion) | other | Hugging Face |
| lerobot/pi05_base | gemma_2b + gemma_300m | no disponible | VLA generalista | no disponible | Hugging Face |
| Otros ajustes pi05 en RoboDojo | no disponible | no disponible | otras tareas | no disponible | no disponible |

No se dispone de datos publicos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Solo simulacion: entrenado y pensado para el simulador RoboDojo; el autor prohibe explicitamente su despliegue en hardware real.
- Una unica tarea: solo `deposit_coin`, con 100 demostraciones expertas; no generaliza a otras tareas.
- Prompt fijo: el servidor rechaza cualquier prompt distinto al de entrenamiento, lo que impide uso abierto.
- Sin evaluacion: no hay resultados de benchmarks ni tasa de exito publicada.
- Sesgos: no documentados; al entrenarse en simulacion, hereda las simplificaciones fisicas del entorno Isaac Sim.
- Riesgo de alucinacion: no aplica en el sentido textual, pero el subtask generado puede ser incorrecto y condicionar acciones erroneas.
- Licencia "other": restricciones de uso comercial no especificadas; conviene revisar los terminos antes de cualquier uso productivo.
- Repositorio muy grande (122,7 GB) con pesos duplicados en JAX y PyTorch, lo que encarece el almacenamiento y la descarga.
- Idiomas: no se declaran idiomas soportados; el unico prompt esta en ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualiadev/robodojo-deposit-coin-pi05-subtask-h32
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset: https://huggingface.co/datasets/qualiadev/robodojo-deposit-coin/tree/a62fd7cd0afbf3e69e58a80eccd663e0bb37635d
- Repositorio openpi (referenciado en la model card): no disponible como enlace directo en la informacion proporcionada.
