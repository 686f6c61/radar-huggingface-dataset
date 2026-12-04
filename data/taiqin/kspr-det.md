# TaiQin/KSPR-Det

## Resumen

KSPR-Det es un detector de objetos de vocabulario abierto (open-vocabulary object detection, OVD) orientado al reconocimiento de categorias finas (fine-grained). Lo desarrolla TaiQin y se presenta como el material suplementario de los checkpoints oficiales del articulo "KSPR-Det: Knowledge-Constrained Semantic Prototype Reconstruction for Fine-Grained Open-Vocabulary Object Detection", enviado a la revista *Pattern Recognition* (identificador PR-D-26-12115, en revision mayor). No es un modelo de lenguaje: es un sistema de vision por computador construido sobre Detectron2 y CLIP.

El modelo aborda el problema de detectar y clasificar objetos de categorias muy especificas (razas de perro, modelos de coche, platos de comida) sin haber sido entrenado de forma supervisada para cada una de ellas, apoyandose en la reconstruccion de prototipos semanticos restringida por conocimiento (KSPR) y en un modulo complementario denominado CFCR. La relevancia actual reside en que el repositorio publica checkpoints entrenados sobre cuatro benchmarks (ZSFooD, UEC FOOD 256, Stanford Dogs y Stanford Cars) con resultados AP50 reportados por el autor.

El repositorio de Hugging Face ocupa 1,9 GB y contiene unicamente pesos de detectores en formato `.pth` (PyTorch). El codigo, los prototipos en `.npy` y los registros de 18 ejecuciones multi-semilla se distribuyen por separado en GitHub. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos de vocabulario abierto basado en Detectron2 con backbone/espacio semantico CLIP y modulos KSPR y CFCR |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision; las etiquetas textuales dependen del codificador CLIP) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (PyTorch / Detectron2); prototipos `.npy` en el repositorio GitHub |

## Arquitectura y entrenamiento

La informacion disponible describe KSPR-Det como un detector de vocabulario abierto construido sobre Detectron2 e integrado con CLIP. La innovacion principal que da nombre al metodo es la "Knowledge-Constrained Semantic Prototype Reconstruction" (KSPR), un mecanismo que reconstruye prototipos semanticos de categorias a partir de conocimiento restringido, orientado a mejorar el reconocimiento de clases finas. Se menciona ademas un componente CFCR que se combina con KSPR en la configuracion principal del autor.

Los checkpoints publicados cubren cuatro conjuntos de datos: ZSFooD (comida), UEC FOOD 256 (comida), Stanford Dogs (razas de perro) y Stanford Cars (modelos de coche). El autor distribuye 18 registros de ejecuciones con multiples semillas en el repositorio GitHub, lo que sugiere evaluacion repetida para medir varianza. No se detallan en la informacion proporcionada el numero de tokens o imagenes de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF/DPO (no aplicables a un detector). Tampoco se especifica el backbone visual concreto ni el numero de parametros.

## Capacidades

- Deteccion de objetos de vocabulario abierto: localiza y clasifica objetos de categorias no vistas durante el entrenamiento supervisado, apoyandose en el espacio semantico de CLIP.
- Reconocimiento de categorias finas: disena especificamente para distinguir clases muy similares (razas de perro, modelos de coche, tipos de plato).
- Deteccion de comida: checkpoints entrenados sobre ZSFooD y UEC FOOD 256.
- Deteccion de razas de perro: checkpoint sobre Stanford Dogs.
- Deteccion de modelos de coche: checkpoint sobre Stanford Cars.
- Transferencia entre metodos: se publica un checkpoint que combina CLIFF con transferencia KSPR sobre ZSFooD.
- No se documentan capacidades de generacion de texto, tool calling, agentes ni procesamiento de audio.

## Casos de uso

- Inventario automatico de alimentos en cocina o retail: el checkpoint `uecfood256_kspr_det_cfcr.pth` permite detectar y clasificar platos de un catalogo de 256 categorias, util para control de stock o analisis nutricional asistido.
- Reconocimiento de razas en aplicaciones veterinarias o de adopcion: el checkpoint de Stanford Dogs (`stanford_dogs_kspr.pth`) sirve para etiquetar imagenes de perros por raza en plataformas de refugios o apps de identificacion.
- Catalogacion de vehiculos en imagenes: el checkpoint de Stanford Cars (`stanford_cars_kspr.pth`) permite clasificar modelos de coche en flotas, seguros o tasacion automatica.
- Anotacion asistida de datasets: al ser un detector de vocabulario abierto, se puede usar para pre-etiquetar imagenes con categorias nuevas y reducir el coste de anotacion manual antes de un ajuste fino.
- Busqueda visual por texto: integrado con CLIP, permite consultar un catalogo de imagenes mediante descripciones textuales de categorias finas (por ejemplo, "perro de raza X" o "plato Y").
- Investigacion en OVD: los checkpoints y los registros multi-semilla del repositorio GitHub permiten reproducir y comparar resultados en los cuatro benchmarks publicados.
- Sistemas de control de calidad en alimentacion: deteccion de platos o ingredientes en lineas de produccion o en imagenes de menus.

## Benchmarks y rendimiento

Resultados AP50 reportados por el autor en la model card, desglosados en clases novel (N), base (B) y todas (All):

| Benchmark y configuracion | AP50 N | AP50 B | AP50 All |
|---|---:|---:|---:|
| ZSFooD — KSPR-Det + CFCR (propuesto) | 29,13 | 88,87 | 75,11 |
| ZSFooD — KSPR (solo offline) | 21,72 | 90,52 | 74,67 |
| UEC FOOD 256 — KSPR-Det + CFCR (propuesto) | 30,67 | 23,41 | 26,02 |
| ZSFooD — CLIFF + transferencia KSPR | 17,54 | 88,91 | 72,47 |
| Stanford Dogs — KSPR | 47,57 | 58,33 | 55,64 |
| Stanford Cars — KSPR | 22,86 | 70,08 | 58,04 |

No se han publicado en la informacion disponible resultados de benchmarks de lenguaje (MMLU, HumanEval, GSM8K) porque el modelo no es un LLM.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 1,9 GB, por lo que un checkpoint individual en FP32 ronda ese orden de magnitud y cabe holgadamente en GPUs de consumo con suficiente memoria.
- GPU recomendadas: no especificadas por el autor. Por la base Detectron2, una GPU NVIDIA con al menos 8-12 GB de VRAM es un punto de partida razonable para inferencia; para entrenamiento se requeriria mas memoria.
- Cabe en GPU de consumo: probablemente si (RTX 3060/4070 o superiores), aunque el dato no esta confirmado en la informacion disponible.
- Opciones de despliegue: Detectron2 (framework nativo del modelo); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que son herramientas para modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos comparativos con otros detectores de vocabulario abierto (por ejemplo, OWL-ViT, Grounding DINO o GLIP) en parametros, contexto o rendimiento sobre los mismos benchmarks. La model card solo incluye comparaciones internas entre variantes del propio metodo (KSPR, KSPR+CFCR y CLIFF+KSPR).

| Modelo | Parametros | Contexto | AP50 (ZSFooD, All) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KSPR-Det + CFCR | no disponible | no aplica | 75,11 | Apache 2.0 | Hugging Face + GitHub |
| KSPR (offline) | no disponible | no aplica | 74,67 | Apache 2.0 | Hugging Face + GitHub |
| CLIFF + KSPR | no disponible | no aplica | 72,47 | Apache 2.0 | Hugging Face + GitHub |

## Limitaciones y advertencias

- Modelo en revision: el articulo asociado esta en "major revision" (PR-D-26-12115), por lo que los resultados y el metodo pueden cambiar antes de la publicacion final.
- Evaluacion limitada: los benchmarks publicados son cuatro dominios concretos (comida, perros, coches); el rendimiento en otros dominios no esta documentado.
- Rendimiento desigual: en UEC FOOD 256 el AP50 de clases base es solo 23,41, muy inferior al de ZSFooD (88,87), lo que indica sensibilidad al dataset y posible desbalance entre clases base y novel.
- Ausencia de datos de sesgo: no se documentan sesgos conocidos ni analisis de robustez ante dominios distintos al de entrenamiento.
- Riesgo de alucinacion de categorias: como detector de vocabulario abierto, puede asignar etiquetas plausibles pero incorrectas a objetos ambiguos; requiere validacion en produccion.
- Dependencia de CLIP: el espacio semantico y las etiquetas textuales dependen del codificador CLIP subyacente; el soporte multilingue de las consultas no esta documentado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (Stanford Dogs, Stanford Cars, UEC FOOD 256, ZSFooD) y de Detectron2/CLIP antes de desplegar en produccion.
- Sin pipeline declarado en Hugging Face ni descargas registradas (0 descargas, 0 likes en el momento de la consulta), lo que limita la evidencia de uso comunitario.
- Formato de pesos `.pth` especifico de Detectron2: no hay versiones GGUF ni ONNX publicadas, lo que complica el despliegue fuera de ese ecosistema.

## Enlaces

- Hugging Face: https://huggingface.co/TaiQin/KSPR-Det
- Repositorio GitHub (codigo, prototipos `.npy` y 18 registros multi-semilla): https://github.com/LTaiQin/KSPR_Det
- Checkpoint ZSFooD KSPR-Det + CFCR: https://huggingface.co/TaiQin/KSPR-Det/resolve/main/zsfood_kspr_det_cfcr.pth
- Checkpoint ZSFooD KSPR offline: https://huggingface.co/TaiQin/KSPR-Det/resolve/main/zsfood_kspr_offline.pth
- Checkpoint UEC FOOD 256 KSPR-Det + CFCR: https://huggingface.co/TaiQin/KSPR-Det/resolve/main/uecfood256_kspr_det_cfcr.pth
- Checkpoint ZSFooD CLIFF + KSPR: https://huggingface.co/TaiQin/KSPR-Det/resolve/main/zsfood_cliff_kspr.pth
- Checkpoint Stanford Dogs KSPR: https://huggingface.co/TaiQin/KSPR-Det/resolve/main/stanford_dogs_kspr.pth
- Checkpoint Stanford Cars KSPR: https://huggingface.co/TaiQin/KSPR-Det/resolve/main/stanford_cars_kspr.pth
