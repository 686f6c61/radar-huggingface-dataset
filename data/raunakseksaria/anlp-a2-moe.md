# RaunakSeksaria/anlp-a2-moe

## Resumen

anlp-a2-moe es un conjunto de cinco variantes de un transformer decoder-only entrenado desde cero para traduccion automatica vi->en y ja->en, desarrollado por RaunakSeksaria como parte de la asignatura ANLP (Assignment 2, Task 1). El objetivo del trabajo no es producir un modelo de traduccion de proposito general, sino aislar el efecto de la capa feed-forward comparando una MLP densa clasica frente a cuatro configuraciones de mezcla de expertos (MoE) con el mismo presupuesto de parametros y de entrenamiento.

Todas las variantes comparten la misma arquitectura base: d_model 384, 8 capas, decoder-only, con un vocabulario derivado del dataset belumind/en-vi-ja-curated-500k-triplets. La unica diferencia entre modelos es la capa FFN, lo que convierte el repositorio en un experimento controlado de ablacion sobre MoE. Los modelos tienen entre 26,45 M y 35,90 M de parametros totales segun la variante, con parametros activos entre 19,38 M y 26,46 M.

El interes practico es limitado para produccion: se trata de un artefacto academico de ~1,1 GB con pesos en formato PyTorch (.pt), sin licencia declarada ni idiomas documentados en la ficha de Hugging Face. Su valor esta en los resultados comparativos, que muestran que la MoE no supera de forma consistente a la MLP densa en este regimen de tamano y datos, y en servir como referencia reproducible para quien quiera replicar el experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (d_model 384, 8 capas), variantes con FFN densa o MoE |
| Parametros totales | 26,45 M (v1, v2, v3, v4) / 35,90 M (v5) |
| Parametros activos | 26,45 M (v1) / 19,38 M (v2) / 21,74 M (v3, v4) / 26,46 M (v5) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch) |
| Idiomas soportados | vietnamita e ingles, japones e ingles (pares de traduccion vi->en y ja->en) |
| Licencia | no disponible |
| Formato de pesos | PyTorch `.pt` (`best.pt`, `final.pt`) con `state_dict` y config YAML embebida |

## Arquitectura y entrenamiento

La base es un transformer decoder-only con d_model 384 y 8 capas, entrenado desde cero (sin inicializacion desde un modelo preentrenado) sobre el dataset belumind/en-vi-ja-curated-500k-triplets, con tareas de traduccion vi->en y ja->en. Las cinco variantes solo difieren en la capa feed-forward: v1 usa una MLP densa de 2 capas; v2 usa 4 expertos con enrutamiento top-1; v3, 4 expertos con top-2; v4, 1 experto compartido mas 3 enrutados con top-1; y v5, 4 expertos con top-2 pero con los parametros activos igualados a los de la MLP densa (26,46 M activos frente a 26,45 M de v1).

El entrenamiento se realizo con un presupuesto de tiempo de entre 0,60 h (v1) y 0,76 h (v5) por variante, con throughput de 80.410 a 101.434 tokens/s y pico de memoria de 4.647 a 5.460 MB. No se documenta en la model card el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO; dado el caracter academico del trabajo, lo mas probable es un entrenamiento supervisado puro de traduccion, pero este dato no esta confirmado en la informacion disponible. Tampoco se detalla la estrategia de tokenizacion ni el mecanismo de balanceo de carga de los expertos.

## Capacidades

- Traduccion automatica vietnamita->ingles (BLEU 46,12 en v1, 46,31 en v5).
- Traduccion automatica japones->ingles (BLEU 36,20 en v1, 36,64 en v5).
- Generacion de texto condicionada a la tarea de traduccion, con decoder-only y atencion causal.
- Modelado de lenguaje a nivel de tokens sobre el vocabulario del dataset en-vi-ja.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio.
- Capacidad multilingue limitada a los pares vi-en y ja-en del dataset de entrenamiento.

## Casos de uso

- Reproduccion de experimentos academicos de MoE: el repositorio permite comparar directamente MLP densa frente a top-1, top-2 y shared+routed con el mismo presupuesto, util para cursos y trabajos de investigacion sobre eficiencia de parametros.
- Estudio de la relacion entre parametros activos y calidad: la variante v5, con parametros activos igualados a la densa, sirve para analizar si el ahorro de computo de la MoE compensa la perdida de calidad en regimenes de modelos pequenos.
- Prototipado de traduccion vi->en y ja->en de baja latencia: con 26 M de parametros y 80.000-101.000 tok/s en el hardware de entrenamiento, el modelo puede ejecutarse en CPU o GPU de gama baja para demos internas.
- Generacion de datos sinteticos de traduccion para aumento de corpus: el modelo puede producir pares vi-en y ja-en adicionales que luego se filtren con metricas de calidad (BLEU, ROUGE-L o un modelo juez).
- Evaluacion de tecnicas de enrutamiento: los checkpoints v2, v3 y v4 permiten inspeccionar el comportamiento de top-1 frente a top-2 y del experto compartido en tareas de traduccion de baja资源.
- Base para experimentos de destilacion: al ser modelos pequenos y con pesos abiertos en `.pt`, se pueden usar como estudiantes en pipelines de destilacion desde modelos de traduccion mayores.
- Referencia para comparativas de eficiencia: sirve para medir el coste real (horas de entrenamiento, tok/s, MB de pico) de introducir MoE en lugar de MLP densa en un transformer pequeno.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de validacion del dataset:

| Variante | PPL | PPL vi | PPL ja | BLEU | BLEU vi | BLEU ja | ROUGE-L | Train h | tok/s | Peak MB |
|---|---|---|---|---|---|---|---|---|---|---|
| v1 dense MLP | 4,04 | 3,54 | 4,61 | 41,19 | 46,12 | 36,20 | 67,06 | 0,60 | 101.434 | 4.859 |
| v2 4E top-1 | 4,26 | 3,69 | 4,92 | 39,98 | 44,85 | 35,06 | 66,12 | 0,69 | 87.472 | 4.647 |
| v3 4E top-2 | 4,07 | 3,57 | 4,63 | 40,84 | 45,32 | 36,26 | 66,80 | 0,72 | 85.305 | 5.010 |
| v4 1S+3E top-1 | 4,18 | 3,63 | 4,81 | 40,50 | 45,16 | 35,77 | 66,47 | 0,70 | 87.321 | 4.863 |
| v5 4E top-2 (active=dense) | 4,02 | 3,52 | 4,60 | 41,49 | 46,31 | 36,64 | 67,08 | 0,76 | 80.410 | 5.460 |

Lectura de los datos: la MLP densa (v1) supera a todas las MoE con menos parametros activos (v2, v3, v4) en PPL, BLEU y ROUGE-L, y solo es superada ligeramente por v5, que iguala los parametros activos de la densa a costa de un 36 % mas de parametros totales y de un throughput un 21 % menor. El top-2 (v3) se acerca mas a la densa que el top-1 (v2), y el experto compartido (v4) mejora al top-1 puro pero no alcanza al top-2.

## Requisitos de hardware

- VRAM estimada para inferencia: con 26-36 M de parametros en fp32, el peso ocupa aproximadamente 106-144 MB; en fp16, unos 53-72 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre, incluidas GTX 1650, RTX 3060, RTX 4090, A100 o H100. El modelo es tan pequeno que la latencia estara dominada por el overhead de lanzamiento de kernels mas que por el computo.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas de los ultimos diez anos, y tambien en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: al estar en formato PyTorch `.pt` con `state_dict` y config YAML, requiere cargar el codigo del repositorio de entrega del autor; no hay conversion publicada a GGUF, no hay soporte directo en llama.cpp, Ollama, vLLM ni TGI sin trabajo previo de conversion y definicion de arquitectura.
- Latencia y throughput: la model card reporta 80.410-101.434 tokens/s durante el entrenamiento, pero no se publican cifras de latencia de inferencia ni de throughput en produccion.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada. Los modelos de traduccion vi-en y ja-en de tamano similar (por ejemplo, variantes pequenas de NLLB o MarianMT) no aparecen en la busqueda y no se han incluido resultados suyos en la model card, por lo que una comparacion directa exigiria evaluarlos sobre el mismo conjunto de validacion.

| Modelo | Parametros | Contexto | BLEU vi | BLEU ja | Licencia |
|---|---|---|---|---|---|
| anlp-a2-moe v1 | 26,45 M | no disponible | 46,12 | 36,20 | no disponible |
| anlp-a2-moe v5 | 35,90 M (26,46 M activos) | no disponible | 46,31 | 36,64 | no disponible |
| Alternativas de traduccion vi-en / ja-en | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo academico de 26-36 M de parametros entrenado desde cero: su calidad esta muy por debajo de modelos de traduccion de proposito general y no debe usarse en produccion sin una evaluacion exhaustiva.
- Sin licencia declarada: no se especifican terminos de uso comercial, redistribucion ni atribucion; ante la ausencia de licencia, el uso comercial queda en un limbo legal.
- Idiomas no declarados en la ficha de Hugging Face: aunque la model card menciona vi->en y ja->en, la metadata del repositorio no lista idiomas soportados.
- Sin datos sobre longitud de contexto: se desconoce la ventana maxima efectiva y el comportamiento mas alla de las longitudes vistas en entrenamiento.
- Riesgo de alucinacion y de traducciones incorrectas en dominios fuera del dataset en-vi-ja-curated-500k-triplets, especialmente en terminologia tecnica o registros formales.
- Sesgos potenciales heredados del corpus de entrenamiento (noticias y texto curado), no documentados ni auditados en la model card.
- Requiere el codigo del repositorio de entrega del autor para cargar los pesos; no hay integracion con librerias estandar de inferencia.
- Los resultados de BLEU y ROUGE-L se obtuvieron sobre el conjunto de validacion del propio dataset, sin evaluacion en benchmarks externos como FLORES-200 o WMT, por lo que no son directamente comparables con la literatura.
- El throughput reportado corresponde al entrenamiento, no a inferencia; no debe interpretarse como rendimiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/RaunakSeksaria/anlp-a2-moe
- Dataset de entrenamiento: https://huggingface.co/datasets/belumind/en-vi-ja-curated-500k-triplets
- Codigo del modelo: no disponible como enlace publico en la informacion proporcionada (la model card menciona un "submission repository" sin URL)
- Paper, blog o demo: no disponible
