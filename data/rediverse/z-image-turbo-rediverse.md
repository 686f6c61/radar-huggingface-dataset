# ReDiverse/Z-Image-Turbo-ReDiverse

## Resumen

Z-Image-Turbo-ReDiverse es un adaptador LoRA de rango 32 (76,5 millones de parametros en fp32, 306 MB) desarrollado por ReDiverse (University of Illinois at Urbana-Champaign, fal y Johns Hopkins University) sobre el modelo de generacion de imagenes Tongyi-MAI/Z-Image-Turbo. Resuelve un problema concreto de los modelos destilados: Z-Image-Turbo genera imagenes de 1024x1024 en 9 pasos, pero distintas semillas con el mismo prompt producen imagenes casi identicas. El equipo localiza el colapso de diversidad en el bloque `layers.26` durante el primer paso de muestreo, comparando activaciones contra Z-Image (el hermano SFT de Z-Image-Turbo, no el profesor de destilacion original).

La propuesta tiene dos componentes: ReDiverse-FT, el LoRA entrenado para igualar las activaciones del bloque 26 de Z-Image, activo solo en el primer paso de los 9; y ReDiverse-TF, una tecnica de steering sin cambios de pesos que anade en cada muestra una combinacion aleatoria (alpha ~ U[-2, 2]) de las 8 direcciones principales de Z-Image en ese bloque. El resultado recupera entre el 60% y el 71% de la brecha de diversidad DINO frente al profesor manteniendo la alineacion al prompt (CLIPScore 32,0 frente a 31,7 en held-out) y conservando el estilo del estudiante en los 8 pasos restantes. Es relevante porque permite reutilizar generadores destilados rapidos en produccion sin sacrificar variabilidad entre muestras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adapter) sobre el modelo de difusion Tongyi-MAI/Z-Image-Turbo; rango 32 sobre bloques 0-26 |
| Parametros totales | 76,5 millones (LoRA, fp32); 306 MB en disco |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image; resolucion de salida 1024x1024) |
| Tipos de cuantizacion | No disponible (pesos LoRA en fp32; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible (prompts en lenguaje natural; el repo no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`z-image-turbo-rediverse.safetensors`), compatible con diffusers y peft |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 (76,5 millones de parametros, fp32) aplicado a los bloques 0-26 del transformer de difusion Z-Image-Turbo. Se entreno para que las activaciones del bloque 26 en el primer paso de muestreo coincidan con las de Z-Image (modelo SFT hermano, ejecutado a 50 pasos con CFG 4), que actua como referencia de diversidad. El archivo se distribuye a la fuerza de liberacion: `lora_B` ya esta multiplicado por 0,5, por lo que debe cargarse con escala 1. El adaptador solo interviene en el primer paso de los 9 de muestreo; los 8 restantes ejecutan el estudiante sin cambios.

El segundo componente, ReDiverse-TF, no modifica pesos: para cada prompt calcula las 8 direcciones principales de Z-Image en el bloque 26 sobre 25 ruidos y, en cada muestra, suma una combinacion aleatoria con alpha ~ U[-2, 2] durante el primer paso. Ambas tecnicas se combinan en la configuracion publicada (FT a media fuerza + TF con alpha entre -2 y 2 en `layers.26`, paso 1). No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento ni el uso de RLHF/DPO; el entrenamiento es de destilacion por coincidencia de activaciones, no de ajuste por preferencias.

## Capacidades

- Generacion de imagenes texto-a-imagen a 1024x1024 en 9 pasos de muestreo (hereda la velocidad de Z-Image-Turbo).
- Restauracion de diversidad entre semillas: distintas semillas del mismo prompt producen imagenes mas variadas que el estudiante sin adaptar.
- Preservacion de la alineacion al prompt: CLIPScore 32,0 frente a 31,7 del estudiante base en el conjunto held-out.
- Conservacion del estilo visual del estudiante en los pasos 2-9, ya que el adaptador solo actua en el primer paso.
- Modo adapter-only (sin descargar el profesor Z-Image) o modo completo con steering ReDiverse-TF.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo thinking: es exclusivamente un generador de imagenes.
- Capacidades multilingues: no disponibles; el repo no declara idiomas soportados.

## Casos de uso

- Generacion de variantes creativas en produccion: con el adaptador activo, un mismo prompt produce 8 imagenes claramente distintas (DINO 50,9 frente a 42,3 del estudiante base en held-out), lo que permite ofrecer opciones al usuario sin reescribir el prompt.
- Ilustracion editorial y de marca: mantiene la alineacion al prompt (CLIPScore 32,0, HPSv2.1 30,2) mientras aumenta la variabilidad, util cuando se necesitan varias propuestas visuales coherentes con una misma brief.
- Generacion rapida en pipelines de e-commerce: 9 pasos a 1024x1024 con el estudiante destilado, anadiendo diversidad en el primer paso sin coste apreciable de latencia.
- Prototipado de conceptos en diseno: el modo adapter-only (sin descargar Z-Image) permite iterar con semillas distintas y obtener imagenes diferenciadas para explorar direcciones visuales.
- Aumento de datos sinteticos: la mayor distancia pairwise (Vendi 1,73 frente a 1,61 en held-out) reduce la redundancia de un dataset generado con un solo prompt, util para entrenar clasificadores o detectores.
- Investigacion en destilacion de modelos de difusion: el repo documenta el diagnostico del colapso en `layers.26` y ofrece un metodo reproducible (LoRA + steering) para estudiar y corregir perdida de diversidad en generadores destilados.
- Generacion de storyboards o secuencias: al combinar semillas con el steering ReDiverse-TF se obtienen variaciones controladas del mismo concepto, adecuadas para explorar encuadres alternativos.

## Benchmarks y rendimiento

Resultados publicados en la model card. 1024x1024, mismos ruidos iniciales en cada fila. La diversidad es la distancia pairwise media entre las 8 muestras de un prompt (DINO y DreamSim x100; Vendi en crudo), mayor es mas diverso; "gap closed" es la proporcion de la brecha DINO estudiante -> profesor recuperada. CLIPScore (x100), HPSv2.1 (x100) e ImageReward miden alineacion al prompt y calidad.

Conjunto held-out: 12 prompts x 8 semillas = 96 imagenes. Ningun prompt se uso para entrenar el adaptador ni para elegir la configuracion publicada.

| Modelo | DINO | Vendi | DreamSim | CLIPScore | HPSv2.1 | ImageReward | DINO gap closed |
|---|---:|---:|---:|---:|---:|---:|---:|
| Z-Image-Turbo (9 pasos) | 42,3 | 1,61 | 13,0 | 31,7 | 30,3 | 1,220 | 0% |
| + ReDiverse (FT x0,5 + TF +-2) | 50,9 | 1,73 | 16,9 | 32,0 | 30,2 | 1,067 | 60% |
| Z-Image (profesor, 50 pasos) | 56,8 | 2,37 | 26,2 | 31,5 | 30,0 | 1,074 | 100% |

Conjunto de desarrollo: 6 prompts GenEval x 8 semillas = 48 imagenes. Estos prompts se usaron tambien para elegir la configuracion publicada, por lo que los numeros son optimistas.

| Modelo | DINO | Vendi | DreamSim | CLIPScore | HPSv2.1 | ImageReward | DINO gap closed |
|---|---:|---:|---:|---:|---:|---:|---:|
| Z-Image-Turbo (9 pasos) | 48,0 | 2,71 | 18,1 | 28,1 | 28,2 | 0,488 | 0% |
| + ReDiverse (FT x0,5 + TF +-2) | 60,6 | 3,40 | 32,3 | 29,0 | 27,4 | 0,340 | 71% |
| Z-Image (profesor, 50 pasos) | 65,6 | 3,77 | 36,4 | 28,3 | 27,2 | 0,389 | 100% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del modelo base Z-Image-Turbo (no se documenta su huella de memoria en la model card).
- El adaptador LoRA ocupa 306 MB en disco y 76,5 millones de parametros en fp32; el coste adicional de memoria es minimo frente al modelo base.
- GPU recomendadas: no disponibles en la informacion proporcionada. El modelo base Z-Image-Turbo no especifica GPU objetivo en el repo.
- Compatibilidad con GPU de consumo: no disponible; no se indica si Z-Image-Turbo cabe en RTX 4090 u otras consumer GPU.
- Opciones de despliegue: diffusers (0.39.0), transformers (5.2.0), peft (0.19.1), torch (2.9.1+cu128) y huggingface_hub. El script `generate_z_image_turbo.py` incluido en el repo ejecuta la inferencia con `--prompt`, `--seeds` y `--out`.
- Latencia y throughput: no disponibles. El estudiante base genera en 9 pasos; el adaptador solo actua en el primer paso y el steering ReDiverse-TF requiere estimar las direcciones del profesor una vez por prompt (luego se cachean).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Pasos | DINO (held-out) | CLIPScore (held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Z-Image-Turbo (base) | Modelo destilado completo | No disponible | 9 | 42,3 | 31,7 | No disponible en esta ficha | Hugging Face (Tongyi-MAI) |
| Z-Image-Turbo + ReDiverse | LoRA + steering | 76,5 M (LoRA) | 9 | 50,9 | 32,0 | Apache 2.0 | Hugging Face (ReDiverse) |
| Z-Image (profesor SFT) | Modelo SFT completo | No disponible | 50, CFG 4 | 56,8 | 31,5 | No disponible en esta ficha | Hugging Face (Tongyi-MAI) |

La comparativa se limita a los modelos del propio ecosistema Z-Image porque la informacion proporcionada no incluye otros generadores texto-a-imagen comparables.

## Limitaciones y advertencias

- El adaptador solo recupera el 60-71% de la brecha DINO frente al profesor; no iguala la diversidad de Z-Image (DINO 50,9 frente a 56,8 en held-out).
- ImageReward empeora respecto al estudiante base: 1,067 frente a 1,220 en held-out y 0,340 frente a 0,488 en desarrollo, lo que sugiere una posible perdida de calidad percibida o de preferencia humana.
- HPSv2.1 baja ligeramente (30,2 frente a 30,3 en held-out; 27,4 frente a 28,2 en desarrollo).
- Los numeros del conjunto de desarrollo son optimistas porque esos prompts se usaron para seleccionar la configuracion publicada.
- El modo completo (FT + TF) requiere descargar tambien el profesor Z-Image, con el coste de memoria y almacenamiento asociado; el modo adapter-only no aplica steering y su rendimiento no se reporta por separado.
- El adaptador debe cargarse con escala 1 (el archivo ya incluye `lora_B` multiplicado por 0,5); cargarlo con otra escala altera el comportamiento publicado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion visual (elementos incoherentes en la imagen): no cuantificado en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Tongyi-MAI/Z-Image-Turbo y del profesor Z-Image, no declaradas en esta ficha.
- Idiomas soportados: no disponibles; no se documenta el comportamiento con prompts en castellano u otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/ReDiverse/Z-Image-Turbo-ReDiverse
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Profesor Z-Image: https://huggingface.co/Tongyi-MAI/Z-Image
- Pagina del proyecto: https://rediverse-distillation.github.io/rediverse-distillation/
- Paper (arXiv 2611.18550): https://arxiv.org/abs/2611.18550
- Codigo en GitHub: https://github.com/H-furkan/rediverse
- Todos los modelos ReDiverse: https://huggingface.co/ReDiverse
