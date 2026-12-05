# qualiadev/robodojo-insert-key-pi05-subtask-h32

## Resumen

Robodojo-insert-key-pi05-subtask-h32 es un ajuste fino (fine-tune) del modelo vision-language-action pi0.5 de Physical Intelligence, publicado por el usuario qualiadev. Se trata de una variante jerarquica que primero genera el subtask actual en lenguaje natural y despues produce las acciones motoras correspondientes. El modelo esta entrenado sobre 100 demostraciones expertas de la tarea insert_key del simulador RoboDojo, con un robot dual ARX X5 en Isaac Sim, y esta pensado exclusivamente para evaluar politicas de investigacion dentro de ese entorno simulado.

El checkpoint final corresponde al paso 9999 y emplea acciones delta en espacio de articulaciones (joint space) con 14 dimensiones reales (12 deltas de articulaciones mas dos objetivos absolutos de pinza), emitidas en chunks de 32 acciones a 25 Hz. La arquitectura combina un Gemma 2B como columna vertebral vision-lenguaje con un Gemma 300M para la cabeza de acciones, todo en bfloat16, y se distribuye tanto en pesos JAX como en pesos PyTorch safetensors convertidos.

Su relevancia es acotada pero clara: sirve como referencia reproducible para comparar metodos de aprendizaje por imitacion y politicas jerarquicas en un benchmark concreto (RoboDojo, tarea insert_key), no como modelo de proposito general. No ha sido evaluado ni probado en robot real, y su licencia es "other", por lo que su uso comercial queda sujeto a los terminos del modelo base subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (vision-language-action): Gemma 2B + Gemma 300M, bfloat16 |
| Parametros totales | no disponible (repo de 121,5 GB, incluye pesos JAX y PyTorch) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 200 tokens maximos de prompt |
| Tipos de cuantizacion | no disponible (pesos distribuidos en bfloat16) |
| Idiomas soportados | no disponible (prompts de entrenamiento en ingles) |
| Licencia | other |
| Formato de pesos | safetensors (PyTorch) y JAX (params/) |
| Modelo base | lerobot/pi05_base |
| Tarea | insert_key (RoboDojo, Isaac Sim) |
| Robot | dual_arx_x5 (dos brazos ARX X5) |
| Camaras | base_0_rgb (contexto), left_wrist_0_rgb, right_wrist_0_rgb |
| Dimension de estado | 14 (12 articulaciones + 2 pinzas) |
| Dimension de accion | 14 (padded a 32 internamente), delta mask `11111101111110` |
| Chunk de acciones | 32 acciones (1,28 s a 25 Hz) |
| Frecuencia de control | 25 Hz |
| Perdidas de entrenamiento | flow matching 1.0, subtask 0.15, FAST 0.0 |
| Paso del checkpoint | 9999 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5, un transformer vision-language-action que acopla un Gemma 2B (procesamiento de imagenes y texto) con un Gemma 300M que actua como cabeza generadora de acciones mediante flow matching. La variante aqui publicada es jerarquica: el modelo genera primero el subtask actual en texto y despues las acciones condicionadas a ese subtask, lo que permite descomponer la tarea insert_key en pasos intermedios. Las acciones se representan en espacio de articulaciones como deltas respecto al estado actual (target menos state en la misma frame consultada), con las dos pinzas como objetivos absolutos; el servidor de inferencia recompone los objetivos absolutos sumando de nuevo el estado.

El entrenamiento parte de lerobot/pi05_base y se ajusta sobre el dataset qualiadev/robodojo-insert-key (formato LeRobot v2.1), compuesto por 100 episodios expertos y 17.832 frames. La configuracion usa 10.000 pasos con batch de 32, lo que equivale a aproximadamente 17,9 epocas sobre el dataset. Los hiperparametros parten de la receta empleada para robot real (configs/ml-391-smallbox-subtask-h32-a100.yaml). La entrada de estado es discreta (discrete state input: True) y la longitud maxima de token es 200. La perdida de subtask pesa 0.15 frente a 1.0 de flow matching, y la perdida FAST queda desactivada.

## Capacidades

- Generacion jerarquica de subtasks y acciones: produce primero la descripcion textual del subtask actual y despues el chunk de 32 acciones motoras.
- Control de robot bimanual en espacio de articulaciones: 14 dimensiones (12 articulaciones + 2 pinzas) para el robot dual ARX X5.
- Percepcion multimodal con tres camaras: camara de contexto/head y dos camaras de muneca.
- Ejecucion de la tarea insert_key: recoger la llave, pasarla a la otra mano, insertarla en la cerradura y girarla.
- Condicionamiento por prompt fijo: acepta unicamente el prompt de entrenamiento ("Pick up the key, hand it over to the other hand, insert it into the keyhole, then turn it."); el servidor rechaza cualquier otro.
- Inferencia a 25 Hz con chunks de 1,28 s, adecuada para control en bucle cerrado en simulacion.
- No soporta tool calling, funciones de agente, vision general, audio ni razonamiento multilingue fuera del dominio entrenado.

## Casos de uso

- Benchmark de politicas jerarquicas en RoboDojo: usar el modelo como referencia (baseline) para comparar metodos de investigacion que generen subtasks y acciones, ya que la tarea y el entorno estan fijados.
- Evaluacion de aprendizaje por imitacion con pocos datos: permite medir como se comporta un fine-tune de pi0.5 con solo 100 demostraciones en una tarea de manipulacion bimanual.
- Estudio de representaciones delta en espacio de articulaciones: el modelo sirve para analizar el efecto de predecir deltas respecto al estado frente a objetivos absolutos en tareas de insercion precisa.
- Validacion de pipelines de servido openpi: el repositorio incluye servidor de politica y pesos PyTorch convertidos, util para probar la infraestructura de despliegue antes de trasladarla a robot real.
- Investigacion en descomposicion de tareas: la cabeza de subtask permite estudiar como un VLA segmenta una tarea larga (insert_key) en pasos intermedios y como afecta la ponderacion de esa perdida (0.15).
- Reproducibilidad de experimentos: al fijar dataset, revision de codigo y checkpoint (paso 9999), facilita replicar resultados y comparar variantes de hiperparametros en el mismo entorno simulado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "Not evaluated" y el directorio `eval/` solo contiene resultados "when evaluated", es decir, actualmente vacio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al combinar Gemma 2B y Gemma 300M en bfloat16, se requiere una GPU con al menos 16-24 GB para cargar ambos componentes sin cuantizar, aunque el dato exacto no se proporciona.
- GPU recomendadas: la receta de entrenamiento parte de una configuracion para A100; para inferencia se espera que funcione en A100, H100 o GPUs consumer de gama alta con suficiente VRAM.
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) en bfloat16, aunque no confirmado en la informacion disponible.
- Opciones de despliegue: servidor de politica de openpi (`start_policy_server.sh`) con pesos PyTorch; los pesos JAX requieren conversion JAX→PyTorch si la revision no incluye `pytorch/`.
- Latencia y throughput: control a 25 Hz con chunks de 32 acciones (1,28 s por chunk); no se publican cifras de latencia por inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robodojo-insert-key-pi05-subtask-h32 | Gemma 2B + 300M | 200 tokens | insert_key (RoboDojo) | other | Hugging Face (repo 121,5 GB) |
| lerobot/pi05_base | Gemma 2B + 300M | no disponible | VLA general (base) | no disponible | Hugging Face |
| Otros fine-tunes de pi0.5 | no disponible | no disponible | varian por tarea | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparativa se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- Solo simulacion: entrenado y pensado para el simulador RoboDojo (Isaac Sim); no ha sido entrenado ni probado en robot real. No desplegar en hardware.
- Tarea unica: exclusivamente insert_key con robot dual ARX X5; no generaliza a otras tareas ni robots.
- Dataset pequeno: 100 demostraciones expertas, lo que limita la robustez ante variaciones no vistas.
- Prompt fijo: el servidor rechaza cualquier prompt distinto del de entrenamiento, lo que restringe su uso a ese condicionamiento exacto.
- Sin evaluacion publicada: no hay benchmarks ni metricas de exito en la model card.
- Licencia "other": las condiciones de uso comercial dependen de los terminos del modelo base (lerobot/pi05_base) y deben revisarse antes de cualquier uso productivo.
- Riesgo de alucinacion en la generacion de subtasks: al ser un modelo generativo, el subtask predicho puede no corresponder a la fase real de la tarea, lo que afectaria a las acciones posteriores.
- Idiomas: no se declaran idiomas soportados; los prompts de entrenamiento estan en ingles.
- Tamano del repositorio elevado (121,5 GB) por incluir pesos JAX y PyTorch, lo que complica su descarga y almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualiadev/robodojo-insert-key-pi05-subtask-h32
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/qualiadev/robodojo-insert-key/tree/0309c47832c19a1feaee5b8b882f3121dfdd5f71
- Repositorio openpi (libreria de servido): no disponible como enlace directo en la informacion proporcionada
- Paper de pi0.5: no disponible en la informacion proporcionada
- Demo o espacio interactivo: no disponible
