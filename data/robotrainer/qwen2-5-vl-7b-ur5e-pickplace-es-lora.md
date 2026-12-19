# robotrainer/qwen2.5-vl-7b-ur5e-pickplace-es-lora

## Resumen

`robotrainer/qwen2.5-vl-7b-ur5e-pickplace-es-lora` es un conjunto de adaptadores LoRA/QLoRA sobre Qwen2.5-VL-7B-Instruct que convierten el modelo base en el modulo de percepcion de un robot simulado UR5e para tareas de pick-and-place sobre mesa. El modelo recibe una imagen cenital de la mesa (672x672, 576 tokens de imagen) y una instruccion en castellano del tipo "Coge el cubo amarillo y dejalo en el cajon verde", y devuelve un JSON con las poses de agarre y colocacion en el marco de la base del robot: `{"object_pose": [tx, ty, rw], "target_pose": [tx, ty, rw]}`, con x e y en metros y el yaw de la pinza en grados.

Lo relevante no es el modelo base, sino el resultado del ajuste: frente a Qwen2.5-VL-7B sin fine-tuning, que acierta ambas poses en el 0-1 % de las escenas, los adaptadores alcanzan un 98,5-100 % de exito en escenas de test con pares color-forma y contenedores nunca vistos en entrenamiento (split composicional), con un error mediano de pick de 0,5-0,9 cm y de yaw de 2,8-4,1 grados. Es un ejemplo de grounding espacial en castellano para robotica, empaquetado como adaptador PEFT de 40,37 M de parametros (161,5 MB en fp32) que exige cargarse sobre el base en cuantizacion 4-bit NF4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA/QLoRA (PEFT) sobre Qwen2.5-VL-7B-Instruct (transformer vision-language) |
| Parametros totales | 40,37 M en el adaptador (0,49 % del base); base completo 8,29 B en bf16 |
| Parametros activos | No aplica (no es MoE); el adaptador LoRA anade 40,37 M sobre el base |
| Longitud de contexto | No disponible (heredada de Qwen2.5-VL-7B-Instruct; no se especifica en la ficha) |
| Tipos de cuantizacion | Entrenado y debe usarse con base en 4-bit NF4 (double quant, compute dtype bfloat16); adaptadores en fp32 |
| Idiomas soportados | Espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), libreria `peft` |

Otros datos del repo: tamano total 1,1 GB, pipeline `image-text-to-text`, dataset `robotrainer/ur5e-tabletop-pickplace-es`, creado y actualizado el 13 de diciembre de 2026, 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango bajo (QLoRA, con el base cuantizado a 4-bit NF4) sobre Qwen2.5-VL-7B-Instruct. La entrada combina una imagen cenital de 672x672 (576 tokens visuales, camara a 1,30 m sobre la mesa) con un prompt de sistema y una instruccion en castellano; la salida es un JSON con dos poses de pinza en el marco de la base del robot, pensado para que un ejecutor clasico de IK/trayectoria lo consuma. El adaptador raiz recomendado es `exp-b-mix6k-ep3`, entrenado sobre el dataset D2 (6000 muestras: 3000 con el brazo aparcado fuera de vista y 3000 con el brazo en posicion home), 3 epocas, 2250 pasos y perdida de validacion final de 0,424. En `runs/` se publican los checkpoints intermedios de las epocas 1 y 2, ademas de la variante `exp-a-park3k-ep3` entrenada sobre D1 (3000 muestras con el brazo aparcado, 1125 pasos, perdida de validacion 0,430) y una ejecucion separada `ur5e-pickplace-es` de 1 epoca (375 pasos, perdida 0,506).

No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF o DPO. La innovacion tecnica destacable es el planteamiento de grounding espacial composicional: el split de test usa pares color-forma y contenedores que no aparecen en entrenamiento, y el modelo generaliza a esas combinaciones nuevas. Los errores residuales de `exp-b-mix6k-ep3` corresponden todos a la misma confusion: una peticion de "cubo amarillo" apunta a la "barra naranja", dos objetos que solo existen en las escenas en vivo.

## Capacidades

- Generacion de texto y razonamiento visual sobre imagenes cenitales de una mesa de trabajo.
- Grounding espacial: estimacion de poses de agarre y colocacion en el marco de la base del robot (x, y en metros, yaw en grados).
- Salida estructurada en JSON con los campos `object_pose` y `target_pose`, validada en el 100 % de las escenas de test con los adaptadores entrenados.
- Comprension de instrucciones en castellano del tipo pick-and-place con referencias a color y forma de objetos y a contenedores.
- Generalizacion composicional a combinaciones color-forma y contenedores no vistos en entrenamiento.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo thinking, audio ni vision general fuera del dominio mesa/UR5e.

## Casos de uso

- Percepcion para pick-and-place simulado con UR5e: el modelo recibe la imagen cenital y la instruccion en castellano y devuelve las poses que un ejecutor de IK/trayectoria convierte en movimiento; es adecuado porque el error mediano de pick (0,5-0,9 cm) queda muy por debajo de la apertura de la pinza Hand-E (5 cm) y del tamano de los objetos (3-8 cm).
- Automatizacion de celdas de manipulacion en simulacion: permite prototipar tareas de recogida y deposito en contenedores sin entrenar un modelo desde cero, reutilizando el base Qwen2.5-VL-7B y un adaptador de 161,5 MB.
- Investigacion en grounding espacial composicional: el split de test con pares color-forma y contenedores no vistos sirve como banco de evaluacion reproducible para comparar metodos de fine-tuning visual.
- Interfaces en lenguaje natural para robots de laboratorio: un operario puede dictar "Coge el cubo amarillo y dejalo en el cajon verde" en castellano y obtener coordenadas accionables, lo que reduce la necesidad de programar poses a mano.
- Generacion de datos sinteticos de percepcion: el modelo puede etiquetar imagenes cenitales de mesa con poses de agarre y colocacion para ampliar datasets de robotica.
- Evaluacion de robustez ante posicion del brazo: los adaptadores estan entrenados y evaluados con el brazo aparcado fuera de vista y en posicion home, lo que permite medir el impacto de la oclusion del brazo en el rendimiento (100 % en ambos casos para `exp-a-park3k-ep3`, 98,5 % y 99,5 % para `exp-b-mix6k-ep3`).

## Benchmarks y rendimiento

Escenas en vivo con 5 pares color-forma y contenedores nunca vistos en entrenamiento (split composicional), 200 escenas por pose de brazo. Errores como mediana / p90 en cm.

| Modelo | Brazo en imagen | JSON valido | Objeto correcto | Contenedor correcto | Ambos correctos | Error de pick | Error de place | Error de yaw |
|---|---|---|---|---|---|---|---|---|
| Qwen2.5-VL-7B (sin fine-tuning) | parked | 77,5 % | 21,0 % | 3,0 % | 0,0 % | 63,0 / – | 59,2 / – | 16,1° |
| Qwen2.5-VL-7B (sin fine-tuning) | home | 93,5 % | 21,5 % | 2,0 % | 1,0 % | 62,8 / 83,2 | 60,8 / 98,6 | 22,2° |
| `runs/exp-a-park3k-ep3` | parked | 100 % | 100 % | 100 % | 100 % | 0,9 / 1,9 | 3,9 / 6,8 | 3,4° |
| `runs/exp-a-park3k-ep3` | home | 100 % | 100 % | 100 % | 100 % | 0,9 / 1,9 | 4,0 / 6,8 | 4,1° |
| `exp-b-mix6k-ep3` (raiz) | parked | 100 % | 98,5 % | 100 % | 98,5 % | 0,6 / 1,5 | 3,45 / 6,4 | 2,8° |
| `exp-b-mix6k-ep3` (raiz) | home | 100 % | 99,5 % | 100 % | 99,5 % | 0,5 / 1,3 | 3,8 / 7,0 | 2,8° |

En el split de validacion (8 pares no vistos adicionales, 300 escenas por pose), tanto `exp-a-park3k-ep3` como `exp-b-mix6k-ep3` obtienen el 100 % en ambas poses, con error mediano de pick de 0,9-1,0 cm para A y 0,6-0,7 cm para B. El error de place se mantiene en torno a 3,5-4 cm por diseno: los puntos de colocacion de referencia son aleatorios dentro del contenedor, con una mediana de 3,4-3,8 cm respecto al centro, y el modelo aprende a apuntar al centro; todas las colocaciones caen dentro del contenedor solicitado. El adaptador `exp-a-park3k-ep1` obtiene un 94 % de acierto en ambos, por debajo del 97,5 % de la ejecucion separada de 1 epoca `ur5e-pickplace-es`, porque los checkpoints intermedios de una agenda coseno de 3 epocas aun no habian decaido completamente el learning rate.

## Requisitos de hardware

- VRAM para inferencia: el base cuantizado a 4-bit NF4 ocupa 5,78 GB en memoria de GPU (7,20 B parametros en 4-bit mas 1,09 B en bf16); el adaptador LoRA en fp32 anade 161,5 MB. En total, en torno a 6 GB de VRAM mas el overhead de activaciones y del procesador de imagen.
- El base completo en bf16 ocupa 16,58 GB en disco (8,29 B parametros), pero los adaptadores fueron entrenados para usarse con la version 4-bit NF4, no con el base en bf16.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para la configuracion 4-bit NF4 (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 4070); en el ejemplo de la model card se usa `device_map={"": 0}`, es decir, una sola GPU.
- Cabe en GPU de consumo con 8 GB o mas en cuantizacion 4-bit; no se recomienda cargar el base en bf16 en GPUs de menos de 24 GB.
- Opciones de despliegue: la model card solo documenta `transformers` con `AutoModelForImageTextToText`, `BitsAndBytesConfig` (NF4, double quant, compute dtype bfloat16) y `PeftModel` de la libreria `peft`. No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `robotrainer/qwen2.5-vl-7b-ur5e-pickplace-es-lora` (`exp-b-mix6k-ep3`) | 40,37 M de adaptador sobre base de 8,29 B | No disponible | 98,5-99,5 % ambos correctos en test composicional | Apache 2.0 | Hugging Face (repo publico, 0 descargas) |
| `runs/exp-a-park3k-ep3` (mismo repo) | 40,37 M de adaptador sobre base de 8,29 B | No disponible | 100 % ambos correctos en test composicional | Apache 2.0 | Hugging Face (subcarpeta `runs/`) |
| Qwen2.5-VL-7B-Instruct sin fine-tuning | 8,29 B | No disponible | 0-1 % ambos correctos en test composicional | Apache 2.0 | Hugging Face (`Qwen/Qwen2.5-VL-7B-Instruct`) |

No se dispone de datos de otros adaptadores de robotica comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia estricta de la configuracion de camara y mesa: las coordenadas solo tienen sentido para la vista cenital de 672x672 con la camara a 1,30 m sobre la mesa descrita en el dataset; cambiar la camara o la mesa invalida las poses.
- Requiere cargarse sobre el base en 4-bit NF4 con la configuracion exacta de bitsandbytes; usarlo con el base en bf16 o con otra cuantizacion no esta soportado.
- Confusion residual documentada: las peticiones de "cubo amarillo" pueden apuntar a la "barra naranja", dos objetos que solo aparecen en las escenas en vivo.
- El error de place de 3,5-4 cm es intrinseco al diseno (los puntos de referencia son aleatorios dentro del contenedor); no debe interpretarse como un fallo del modelo, pero limita la precision de colocacion a la que se obtendria apuntando al centro del contenedor.
- Dominio muy acotado: solo pick-and-place sobre mesa con UR5e simulado e instrucciones en castellano; no se documentan capacidades generales de vision, codigo, matematicas ni agentes.
- No se documenta el numero de tokens de entrenamiento ni la composicion completa del dataset, lo que dificulta evaluar sesgos y cobertura.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-VL-7B-Instruct tiene su propia licencia que debe respetarse al distribuirlo.
- El modelo es un adaptador, no un modelo autonomo: no puede ejecutarse sin descargar el base Qwen2.5-VL-7B-Instruct.
- Riesgo de alucinacion en la salida JSON si la imagen o la instruccion quedan fuera de la distribucion de entrenamiento; la model card no reporta tasas de JSON invalido fuera del split evaluado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/robotrainer/qwen2.5-vl-7b-ur5e-pickplace-es-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/robotrainer/ur5e-tabletop-pickplace-es
- Resultados completos por modelo y split: `results/results.md` dentro del repositorio
- Configuracion del prompt de sistema: `training_info.json` dentro del repositorio
