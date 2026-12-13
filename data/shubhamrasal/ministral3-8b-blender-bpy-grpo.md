# ShubhamRasal/ministral3-8b-blender-bpy-grpo

## Resumen

Ministral 3 8B Blender bpy GRPO es un ajuste fino del modelo Ministral 3 8B Instruct de Mistral AI, especializado en la generacion de scripts de Python para Blender 4.5 mediante el modulo `bpy`. Lo desarrolla ShubhamRasal en el contexto de la White Circle Halo Competition (pista de post-entrenamiento, categoria Mistral), y su proposito es transformar una descripcion textual de una escena en un script ejecutable que construya esa escena de forma headless.

El modelo parte de la arquitectura Mistral 3 del modelo base (transformer multimodal con capacidad image-text-to-text) y anade un proceso de post-entrenamiento en dos fases: primero un ajuste supervisado (SFT v2) sobre el dataset `halo-blender-bpy-v2`, y despues un ciclo de GRPO offline en el que Blender 4.5 actua como funcion de recompensa, puntuando cada script generado segun la proporcion de comprobaciones de escena superadas.

Su relevancia es doble: por un lado demuestra una receta concreta de RL con verificador real (el propio motor 3D) para tareas de generacion de codigo con restricciones fisicas; por otro, los resultados muestran una mejora sustancial frente al modelo base (de 0,222 a 0,994 en el conjunto de evaluacion original) y una mejora mas modesta pero consistente del GRPO sobre el SFT (de 0,779 a 0,847 en escenas escritas a mano). El modelo tiene 8.918.026.240 parametros y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Mistral 3 (image-text-to-text), ajustada para generacion de codigo |
| Parametros totales | 8.918.026.240 (aproximadamente 8,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el modelo base se distribuye en BF16) |
| Idiomas soportados | no disponible (la model card no declara idiomas; las tareas de entrenamiento estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `mistralai/Ministral-3-8B-Instruct-2512-BF16`, un transformer multimodal de Mistral AI con pipeline image-text-to-text. El ajuste no modifica la arquitectura: se parte de los pesos del instruct y se aplica un post-entrenamiento orientado a una unica tarea, la generacion de scripts `bpy` para Blender 4.5 que se ejecutan con `blender -b --python` sobre una escena vacia (sin cubo, camara ni luz por defecto) y con unidades en metros y escala 1.

El entrenamiento consta de dos etapas. La primera es un SFT v2 realizado con el script `scripts/training/sft.py` de Halo sobre el dataset `ShubhamRasal/halo-blender-bpy-v2`, cuyos pesos resultantes se publican como `ShubhamRasal/ministral3-8b-blender-bpy-v2`. La segunda es un GRPO offline implementado en `scripts/training/grpo/offline.py`: en cada ronda el modelo en curso genera 8 scripts por tarea, Blender 4.5 los puntua (proporcion de comprobaciones de escena superadas, con 0 si el script lanza una excepcion), se descartan los grupos en los que los 8 scripts empatan, y se entrena un LoRA de rango 32 con ventajas de grupo normalizadas por z-score y una penalizacion KL k3 (beta 0,04) respecto al modelo de inicio de la ronda; el LoRA se fusiona despues en los pesos. La ronda 2 partio del SFT v2 con 800 tareas mas dificiles (237 grupos conservados, unos 60 pasos) y la ronda 3, que produce este modelo, partio de la ronda 2 con 800 tareas duras nuevas (191 grupos conservados, 834 segundos en una B200). Una ronda 1 previa sobre tareas mas faciles redujo la puntuacion en el conjunto de validacion y se descarto.

## Capacidades

- Generacion de codigo Python para Blender 4.5 usando el modulo `bpy`, a partir de una descripcion de escena en lenguaje natural.
- Construccion de escenas 3D completas desde cero: geometria, materiales, iluminacion, camaras y configuracion de render, dentro de lo cubierto por las familias de tareas de entrenamiento.
- Salida restringida a un unico bloque de codigo Python, segun el formato de prompt prescrito.
- Capacidad multimodal heredada del modelo base (pipeline image-text-to-text), aunque el ajuste se centra en texto a codigo.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso mas alla del ciclo de generacion y verificacion usado en el entrenamiento.
- Capacidades multilingues no declaradas; el prompt de entrenamiento esta en ingles.

## Casos de uso

- Generacion automatizada de escenas de prueba para Blender: el modelo convierte una descripcion textual en un script `bpy` que se ejecuta headless con `blender -b --python`, lo que permite crear lotes de escenas de test sin intervencion manual.
- Prototipado rapido de escenas 3D en pipelines de render: dado que el script parte de una escena vacia y usa metros con escala 1, encaja en flujos que necesitan escenas reproducibles y versionables como codigo.
- Generacion de datos sinteticos para vision por computador: el modelo puede producir scripts que construyan variaciones de escenas (posiciones, materiales, luces) para renderizar datasets de entrenamiento de forma programatica.
- Automatizacion de tareas de modelado repetitivas: descripciones de tareas acotadas (colocar objetos, asignar materiales, configurar camara) se traducen en scripts que pueden insertarse en herramientas internas de artistas tecnicos.
- Evaluacion de modelos de codigo con verificador ejecutable: la receta SFT + GRPO con Blender como recompensa sirve como referencia para construir entornos de RL donde el resultado se valida ejecutando el codigo, no comparando texto.
- Docencia y experimentacion en RL para generacion de codigo: el modelo y la receta publicada (YAML de GRPO, script `rl_round.py`) permiten reproducir el ciclo de recompensa con un motor 3D real en una sola GPU B200.
- Integracion en asistentes de Blender: el modelo puede actuar como backend de un asistente que recibe una descripcion y devuelve un script listo para ejecutar, siempre que la escena este dentro de las familias de tareas vistas en entrenamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card, expresados como media de la proporcion de comprobaciones de escena superadas sobre 3 semillas:

| Conjunto de prueba | Base | SFT v2 | Este modelo |
|---|---|---|---|
| Evaluacion original (240 tareas) | 0,222 | 0,992 | 0,994 |
| Reformulaciones held-out (240 tareas) | 0,056 | 0,943 | 0,957 |
| Escenas escritas a mano (20) | 0,030 | 0,779 | 0,847 |

Datos adicionales de la model card: en las escenas escritas a mano, el 96,5 % de los scripts generados se ejecutan sin error, pero solo el 34,8 % supera todas las comprobaciones. En seis escenas abiertas fuera de todas las familias de tareas (una muestra por escena), solo 1 de 6 se ejecuto hasta el final. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de orden de magnitud para un modelo de aproximadamente 8,9 B de parametros, en BF16 se necesitan del orden de 18 GB solo para pesos, mas memoria para el contexto; en cuantizacion de 8 bits, del orden de 9-10 GB, y en 4 bits, del orden de 5-6 GB. Estas cifras son estimaciones genericas, no datos publicados del modelo.
- GPU recomendadas: el entrenamiento de la ronda 3 se ejecuto en una unica NVIDIA B200 (834 s). Para inferencia no se especifican GPU; por tamano, una A100 de 40 GB o 80 GB, una H100 o una RTX 4090 de 24 GB en cuantizacion caben con holgura en BF16 o 8 bits.
- Cabe en GPU de consumo: si, en principio en RTX 4090 (24 GB) con cuantizacion de 8 bits o inferior; no confirmado por el autor.
- Opciones de despliegue: al publicarse en formato transformers/safetensors, es compatible con vLLM, TGI y transformers; para llama.cpp u Ollama seria necesario convertir los pesos a GGUF, conversion no documentada por el autor.
- Latencia y throughput: no disponibles. El unico dato de tiempo publicado es el de entrenamiento (834 s para la ronda 3 en una B200), no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral 3 8B Blender bpy GRPO (este) | 8,9 B | no disponible | Generacion de scripts `bpy` para Blender 4.5 | Apache 2.0 | Hugging Face |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | 8,9 B (heredado) | no disponible | Instruct generalista multimodal | Apache 2.0 | Hugging Face |
| ShubhamRasal/ministral3-8b-blender-bpy-v2 | 8,9 B (heredado) | no disponible | Mismo dominio, solo SFT v2 | Apache 2.0 | Hugging Face |

La comparacion con modelos de proposito general no es directa: este ajuste esta optimizado para una tarea muy concreta y no se han publicado evaluaciones en benchmarks generales que permitan situarlo frente a otros modelos de 8-9 B. Los unicos datos comparativos disponibles son los de la propia model card frente al base y al SFT v2.

## Limitaciones y advertencias

- Rendimiento fuera de distribucion limitado: en seis escenas abiertas ajenas a las familias de tareas de entrenamiento solo 1 de 6 scripts se ejecuto hasta el final, y en escenas escritas a mano solo el 34,8 % supero todas las comprobaciones.
- El 96,5 % de scripts que se ejecutan en escenas escritas a mano no implica correccion: muchos producen escenas que no cumplen todos los requisitos.
- La mejora del GRPO sobre el SFT es pequena en los conjuntos principales (0,992 a 0,994 y 0,943 a 0,957) y mas apreciable solo en escenas escritas a mano (0,779 a 0,847).
- Dependencia fuerte del formato de prompt: el autor prescribe un prompt concreto que exige un unico bloque de codigo Python; desviarse de el puede degradar la calidad.
- El modelo asume una escena inicial completamente vacia, unidades en metros y escala 1; no se ha entrenado para escenas con contenido previo.
- No se declaran idiomas soportados; el prompt de entrenamiento esta en ingles, por lo que el rendimiento en castellano no esta verificado.
- No se documentan sesgos, riesgos de alucinacion especificos ni evaluaciones de seguridad; al ser un ajuste de dominio, el riesgo principal es generar codigo que se ejecute pero produzca escenas incorrectas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias y el modelo base conserva sus propios terminos.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.
- No se dispone de datos de contexto maximo, cuantizaciones publicadas ni rendimiento de inferencia, lo que limita la planificacion de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShubhamRasal/ministral3-8b-blender-bpy-grpo
- Modelo SFT v2 (etapa previa): https://huggingface.co/ShubhamRasal/ministral3-8b-blender-bpy-v2
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/ShubhamRasal/halo-blender-bpy-v2
- Repositorio Halo (herramienta de entrenamiento): https://github.com/whitecircle/halo
