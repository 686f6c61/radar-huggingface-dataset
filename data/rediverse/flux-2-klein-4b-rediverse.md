# ReDiverse/FLUX.2-klein-4B-ReDiverse

## Resumen

FLUX.2-klein-4B-ReDiverse es un adaptador de inferencia (no un modelo con pesos nuevos) publicado por ReDiverse, un grupo de investigacion con autores de la University of Illinois at Urbana-Champaign, fal y la Johns Hopkins University, sobre el modelo de generacion de imagenes black-forest-labs/FLUX.2-klein-4B. Su objetivo es corregir el colapso de diversidad del estudiante destilado: FLUX.2 [klein] 4B genera imagenes de 1024x1024 en 4 pasos, pero distintas semillas con el mismo prompt producen practicamente la misma imagen.

Los autores localizan el colapso en `single_transformer_blocks.18` durante el primer paso de muestreo, comparando las activaciones del estudiante con las del profesor FLUX.2 [klein] Base 4B. La solucion, denominada ReDiverse-TF, inyecta variacion en ese bloque mediante direcciones principales de las activaciones del profesor, sin modificar los pesos del estudiante. El resultado es un pipeline de text-to-image que recupera aproximadamente el 100 % de la brecha de diversidad DINO entre estudiante y profesor manteniendo la estetica del modelo destilado y su coste de 4 pasos.

La relevancia practica es directa: permite usar un generador destilado rapido (4 pasos, sin guidance) en produccion sin la perdida de variedad tipica de la destilacion, a cambio de un coste de calculo adicional en la fase de estimacion de direcciones por prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion de flujo (FLUX.2 [klein] 4B) con adaptador de steering sobre activaciones; bloque intervenido `single_transformer_blocks.18` |
| Parametros totales | 4B (modelo base FLUX.2-klein-4B); el adaptador ReDiverse no anade pesos al estudiante |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de generacion de imagen; la longitud de prompt no se especifica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompts en ingles en todos los ejemplos de la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (libreria `diffusers`; el repositorio incluye `generate_flux2_klein_4b.py` y requiere descargar los pesos del modelo base) |

## Arquitectura y entrenamiento

El modelo base es FLUX.2 [klein] 4B, un modelo de difusion de flujo (flow matching) destilado que genera imagenes de 1024x1024 en 4 pasos de muestreo y sin classifier-free guidance. El modelo profesor de referencia es FLUX.2 [klein] Base 4B, que genera en 50 pasos con CFG 4. La intervencion ReDiverse-TF no reentrena el estudiante: para cada prompt, estima las 8 direcciones principales (top-8) de las activaciones de FLUX.2 [klein] Base 4B en el bloque 23 sobre 25 ruidos distintos, y en el primer paso de muestreo suma una combinacion aleatoria de esas direcciones con coeficiente alpha ~ U[-2, 2] en `single_transformer_blocks.18`. Los pasos restantes ejecutan el estudiante sin cambios, de modo que se conserva su apariencia.

La estimacion de direcciones por prompt cuesta 25 rollouts de 10 pasos del profesor, aproximadamente 47 segundos y 10 GiB de memoria de GPU en una RTX PRO 6000 Blackwell, y se cachea por prompt (`--cache`) para que las semillas posteriores arranquen de inmediato. El parametro `--band` controla la fuerza del steering (valor publicado: 2). No se dispone de informacion sobre el dataset de entrenamiento del estudiante, el numero de tokens de imagen, ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de imagenes text-to-image a 1024x1024 en 4 pasos de muestreo, sin guidance.
- Recuperacion de diversidad entre semillas para un mismo prompt: los autores reportan una distancia DINO media entre 8 muestras de 52,4 frente a 46,9 del estudiante original (prompts held-out).
- Conservacion de la estetica y de la alineacion prompt-imagen del estudiante destilado (CLIPScore 31,6 frente a 31,8 en held-out).
- Control configurable de la fuerza de diversidad mediante `--band` (alpha ~ U[-band, band]).
- Generacion de imagenes comparativas semilla a semilla frente al estudiante solo (`--compare`).
- Cache de direcciones de steering por prompt para acelerar la generacion de multiples semillas.
- No se documentan capacidades de edicion de imagen, inpainting, vision, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Generacion de variantes de concepto en diseno publicitario: con un mismo prompt y 8 semillas se obtienen 8 composiciones distintas en lugar de 8 imagenes casi identicas, lo que permite presentar opciones reales al cliente con un coste de 4 pasos por imagen.
- Prototipado rapido de assets para videojuegos o interfaces: la diversidad recuperada entre semillas permite explorar variaciones de un personaje o escena sin reescribir el prompt, manteniendo el estilo del estudiante destilado.
- Generacion de datasets sinteticos con variedad controlada: al fijar `--band` se puede ajustar el grado de diversidad para producir conjuntos de imagenes con distribucion mas amplia que la del estudiante original, util en aumento de datos.
- Evaluacion de modelos de generacion: el pipeline incluye `--compare` para renderizar el estudiante solo desde el mismo ruido, lo que facilita experimentos reproducibles de diversidad y alineacion en investigacion.
- Creacion de moodboards y storyboards: multiples semillas por prompt con cache de direcciones permiten generar rapidamente un tablero de opciones visuales coherentes con la descripcion.
- Demostraciones interactivas en Spaces o notebooks: al ser un adaptador sin pesos nuevos y con licencia Apache 2.0, se puede desplegar sobre el modelo base para mostrar el efecto de la intervencion en tiempo casi real una vez cacheada la direccion del prompt.

## Benchmarks y rendimiento

Resultados en prompts held-out (12 prompts x 8 semillas = 96 imagenes), 1024x1024, mismos ruidos iniciales en cada fila. Diversidad: distancia media por pares entre las 8 muestras de un prompt (DINO y DreamSim x100; Vendi en crudo), mayor es mas diverso. "Gap closed" es la fraccion de la brecha DINO estudiante-profesor recuperada.

| | DINO | Vendi | DreamSim | CLIPScore | HPSv2.1 | ImageReward | DINO gap closed |
|---|---:|---:|---:|---:|---:|---:|---:|
| FLUX.2 [klein] 4B (4 pasos) | 46,9 | 1,80 | 16,6 | 31,8 | 31,8 | 1,457 | 0 % |
| + ReDiverse (TF ±2) | 52,4 | 2,13 | 21,9 | 31,6 | 31,2 | 1,393 | 105 % |
| FLUX.2 [klein] Base 4B (profesor, 50 pasos) | 52,2 | 2,29 | 25,6 | 31,7 | 30,1 | 1,260 | 100 % |

Resultados en desarrollo (6 prompts GenEval x 8 semillas = 48 imagenes; prompts usados tambien para elegir la configuracion publicada, por lo que las cifras son optimistas):

| | DINO | Vendi | DreamSim | CLIPScore | HPSv2.1 | ImageReward | DINO gap closed |
|---|---:|---:|---:|---:|---:|---:|---:|
| FLUX.2 [klein] 4B (4 pasos) | 50,4 | 2,80 | 21,6 | 29,0 | 28,3 | 0,583 | 0 % |
| + ReDiverse (TF ±2) | 57,5 | 3,36 | 30,6 | 28,9 | 27,7 | 0,491 | 104 % |
| FLUX.2 [klein] Base 4B (profesor, 50 pasos) | 57,2 | 3,28 | 32,7 | 29,0 | 28,3 | 0,536 | 100 % |

## Requisitos de hardware

- Memoria de GPU: la estimacion de direcciones de steering consume aproximadamente 10 GiB en una RTX PRO 6000 Blackwell, segun la model card; la inferencia del estudiante de 4B no se detalla.
- GPU recomendadas: RTX PRO 6000 Blackwell (entorno de referencia de los autores); no se especifican requisitos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible como dato explicito; el modelo base es de 4B parametros, pero no se documenta el consumo de memoria en tarjetas consumer.
- Opciones de despliegue: `diffusers` (version probada 0.39.0) con `torch` 2.9.1+cu128, `transformers` 5.2.0 y `huggingface_hub`; script incluido `generate_flux2_klein_4b.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la estimacion de direcciones por prompt tarda unos 47 segundos (25 rollouts de 10 pasos del profesor) y se cachea; la generacion posterior de cada semilla es inmediata tras la cache. No se da throughput de imagenes por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Pasos de muestreo | DINO (held-out) | CLIPScore (held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FLUX.2 [klein] 4B (estudiante) | 4B | 4 | 46,9 | 31,8 | no disponible en la informacion | Hugging Face |
| FLUX.2 [klein] 4B + ReDiverse | 4B + adaptador | 4 (+ estimacion de direcciones) | 52,4 | 31,6 | apache-2.0 | Hugging Face |
| FLUX.2 [klein] Base 4B (profesor) | 4B | 50, CFG 4 | 52,2 | 31,7 | no disponible en la informacion | Hugging Face |

No se dispone de comparativas con otros generadores de imagen de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- La diversidad se recupera mediante una intervencion en inferencia, no mediante reentrenamiento; el comportamiento fuera del bloque `single_transformer_blocks.18` y del primer paso de muestreo no esta documentado.
- La estimacion de direcciones por prompt requiere ejecutar el profesor (FLUX.2 [klein] Base 4B) con 25 rollouts de 10 pasos, lo que anade latencia (unos 47 s) y memoria (unos 10 GiB) si no se cachea.
- Los resultados de desarrollo son optimistas porque esos prompts se usaron para elegir la configuracion publicada; las cifras held-out son la referencia mas fiable.
- Se observa una ligera caida de metricas de calidad y alineacion en held-out: CLIPScore 31,6 frente a 31,8, HPSv2.1 31,2 frente a 31,8 e ImageReward 1,393 frente a 1,457.
- El repositorio no incluye los pesos del estudiante ni del profesor: hay que descargar ambos modelos base de black-forest-labs por separado.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento con prompts fuera del ingles.
- Licencia Apache 2.0 para el adaptador; las condiciones de uso comercial de los modelos base dependen de sus propias licencias, no detalladas aqui.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ReDiverse/FLUX.2-klein-4B-ReDiverse
- Modelo base estudiante: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Modelo profesor: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Pagina del proyecto: https://rediverse-distillation.github.io/rediverse-distillation/
- Paper (arXiv 2611.18550): https://arxiv.org/abs/2611.18550
- Codigo en GitHub: https://github.com/H-furkan/rediverse
- Organizacion ReDiverse en Hugging Face: https://huggingface.co/ReDiverse
