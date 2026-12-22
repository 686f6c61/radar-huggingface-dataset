# ReDiverse/DMAD-Wan2.1-1.3B-ReDiverse

## Resumen

ReDiverse/DMAD-Wan2.1-1.3B-ReDiverse es un adaptador LoRA (ReDiverse-FT) publicado por ReDiverse que se aplica sobre DMAD-Wan2.1-1.3B, una destilación a 4 pasos de Wan2.1-T2V-1.3B para generación de vídeo texto-a-vídeo. El problema que resuelve es la pérdida de diversidad del estudiante destilado: diferentes semillas del mismo prompt producen vídeos casi idénticos. Los autores localizan el colapso en `blocks.27` durante el primer paso de denoising y restauran la variación únicamente en ese bloque y ese paso.

La propuesta combina dos componentes: ReDiverse-FT, un LoRA de rango 32 (40,8 M de parámetros en fp32, 163 MB) entrenado para igualar las activaciones del bloque 27 del profesor en su forward 9, y ReDiverse-TF, una inyección de variación en tiempo de inferencia mediante las 8 direcciones principales de las activaciones del profesor para ese prompt. El resto de pasos se ejecutan con el estudiante sin cambios, conservando su estética. Es relevante porque permite recuperar diversidad en generadores destilados sin reentrenar el modelo base ni aumentar el número de pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32) sobre un modelo de difusión vídeo texto-a-vídeo (DMAD-Wan2.1-1.3B, destilación a 4 pasos de Wan2.1-T2V-1.3B) |
| Parametros totales | 40,8 M de parámetros del adaptador (fp32); el modelo base Wan2.1-T2V-1.3B tiene 1.300 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusión; genera 81 fotogramas a 832x480 y 16 fps) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`dmad-wan2.1-1.3b-rediverse.safetensors`, 163 MB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 aplicado sobre los bloques 0 a 27 del transformer de difusión del estudiante DMAD-Wan2.1-1.3B. Se entrenó para que las activaciones del bloque 27 en el forward 9 coincidan con las del profesor Wan2.1-T2V-1.3B, y solo se activa en el primero de los 4 pasos de denoising. El archivo se distribuye con la fuerza de publicación ya aplicada (lora_B multiplicado por 0,5), por lo que debe cargarse con escala 1.

El componente ReDiverse-TF añade, en el mismo bloque y paso, una perturbación Σ_k α_k s_k u_k con α_k ~ U[−2, 2], donde u_k y s_k son las 8 direcciones principales de las activaciones del bloque 27 del profesor para ese prompt, calculadas sobre 25 rollouts condicionales hasta el forward 9. Estas direcciones no se distribuyen: se calculan en tiempo de ejecución a partir del profesor, una vez por prompt, y se almacenan en caché. El estudiante DMAD genera 81 fotogramas de 832x480 en 4 pasos sin CFG; el profesor Wan2.1-T2V-1.3B usa 50 pasos (UniPC, shift 3) con CFG 5.

## Capacidades

- Generación de vídeo texto-a-vídeo en 4 pasos de denoising (81 fotogramas, 832x480, 16 fps).
- Restauración de diversidad entre semillas para un mismo prompt, actuando solo en `blocks.27` del primer paso.
- Compatible con el ecosistema diffusers como adaptador LoRA sobre el modelo base DMAD.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Producción de variantes creativas para publicidad: con un mismo prompt se obtienen clips distintos gracias a ReDiverse-TF, útil para explorar opciones sin cambiar el texto ni reentrenar.
- Generación rápida de borradores de vídeo en 4 pasos: adecuado para previsualizaciones en pipelines donde el coste por clip debe ser bajo y la diversidad importa.
- Investigación en destilación de modelos de difusión: sirve como referencia reproducible para estudiar el colapso de diversidad y su corrección por bloques.
- Aumento de datos sintéticos de vídeo: la mayor variación entre semillas reduce la redundancia en datasets generados para entrenamiento posterior.
- Prototipado de herramientas creativas en local: el adaptador de 163 MB se puede cargar sobre el modelo base en entornos con recursos moderados.
- Evaluación comparativa de generadores destilados: permite medir DINO, Vendi, V-JEPA, CLIP y consistencia temporal frente al estudiante y al profesor.

## Benchmarks y rendimiento

Resultados sobre 6 prompts de VBench mantenidos fuera del entrenamiento (índices 0, 20, 80, 150, 170, 240) × 8 clips = 48 vídeos. DINO y V-JEPA están multiplicados por 100; CLIP es CLIPScore (ViT-B/32, ×100).

| Modelo | DINO | Vendi | V-JEPA | CLIP | TCons | DINO gap closed |
|---|---:|---:|---:|---:|---:|---:|
| DMAD-1.3B (4 pasos) | 45,0 | 3,47 | 13,6 | 27,04 | 0,933 | 0 % |
| + ReDiverse (FT ×0,5 + TF ±2) | 53,3 | 4,05 | 16,5 | 26,93 | 0,921 | 114 % |
| Wan2.1-T2V-1.3B (profesor, 50 pasos) | 52,3 | 4,04 | 19,2 | 27,92 | 0,940 | 100 % |

Resultados en los 6 prompts de desarrollo (índices 10, 30, 60, 120, 160, 180), usados también para elegir la configuración publicada, por lo que son optimistas:

| Modelo | DINO | Vendi | V-JEPA | CLIP | TCons | DINO gap closed |
|---|---:|---:|---:|---:|---:|---:|
| DMAD-1.3B (4 pasos) | 33,4 | 2,81 | 13,9 | 28,94 | 0,953 | 0 % |
| + ReDiverse (FT ×0,5 + TF ±2) | 46,3 | 3,63 | 16,8 | 29,29 | 0,949 | 94 % |
| Wan2.1-T2V-1.3B (profesor, 50 pasos) | 47,1 | 3,85 | 20,2 | 28,96 | 0,957 | 100 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Wan2.1-T2V-1.3B y de la resolución (832x480, 81 fotogramas).
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: librería diffusers (adaptador LoRA sobre el modelo base DMAD).
- Latencia y throughput: no disponibles; el estudiante ejecuta 4 pasos de denoising y el cálculo de ReDiverse-TF requiere 25 rollouts condicionales del profesor por prompt, una sola vez y con caché.

## Comparativa con modelos similares

| Modelo | Parámetros | Pasos | Contexto / salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DMAD-Wan2.1-1.3B (estudiante) | 1.300 M | 4 | 81 fotogramas 832x480, 16 fps | no disponible | Hugging Face (ZhengmingYu/DMAD) |
| Wan2.1-T2V-1.3B (profesor) | 1.300 M | 50 (UniPC, shift 3), CFG 5 | 81 fotogramas 832x480, 16 fps | no disponible | Hugging Face (Wan-AI) |
| ReDiverse/DMAD-Wan2.1-1.3B-ReDiverse | 40,8 M de adaptador sobre 1.300 M | 4 | 81 fotogramas 832x480, 16 fps | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- La métrica "DINO gap closed" en el conjunto mantenido fuera se calcula sobre una diferencia pequeña (7,3 puntos entre estudiante y profesor) y es ruidosa; conviene comparar los valores absolutos de DINO.
- Los resultados del conjunto de desarrollo son optimistas porque esos prompts se usaron para elegir la configuración publicada.
- ReDiverse-TF requiere acceso al profesor Wan2.1-T2V-1.3B en tiempo de inferencia para calcular las direcciones principales por prompt, lo que añade coste computacional y dependencia externa.
- El adaptador solo actúa en `blocks.27` durante el primer paso de denoising; no corrige otras posibles fuentes de colapso.
- No se documentan sesgos conocidos, riesgos de alucinación, idiomas soportados ni restricciones adicionales de licencia más allá de apache-2.0.
- La licencia del modelo base DMAD y del profesor Wan2.1-T2V-1.3B no se especifica en la información disponible y debe verificarse antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ReDiverse/DMAD-Wan2.1-1.3B-ReDiverse
- Modelo base DMAD: https://huggingface.co/ZhengmingYu/DMAD
- Profesor Wan2.1-T2V-1.3B: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
- Página del proyecto: https://rediverse-distillation.github.io/rediverse-distillation/
- Artículo arXiv: https://arxiv.org/abs/2611.18550
- Repositorio GitHub: https://github.com/H-furkan/rediverse
- Organización ReDiverse en Hugging Face: https://huggingface.co/ReDiverse
