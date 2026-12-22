# ReDiverse/Krea-Realtime-14B-ReDiverse

## Resumen

Krea-Realtime-14B-ReDiverse es un adaptador LoRA (rank 32, 145,7 millones de parámetros en fp32, archivo de 583 MB) publicado por ReDiverse que se aplica sobre el modelo de generación de vídeo texto-a-vídeo Krea Realtime 14B, a su vez una destilación autorregresiva de Wan2.1-T2V-14B. El problema que resuelve es la pérdida de diversidad típica de los modelos destilados: diferentes semillas con el mismo prompt producen vídeos casi idénticos. Los autores localizan el colapso en `blocks.37` durante el primer paso de denoising del primer bloque (frames latentes 0-2) y reintroducen la variación únicamente en ese punto, dejando el resto del estudiante sin cambios para conservar su aspecto visual.

La propuesta combina dos componentes: ReDiverse-FT, el LoRA entrenado para igualar las activaciones del profesor en `blocks.37` (aplicado a fuerza 0,5 por defecto), y ReDiverse-TF, una perturbación en el espacio de activaciones del profesor (direcciones principales de las activaciones del profesor sobre 25 rollouts condicionales, con coeficientes α_k ~ U[-4, 4]) que se calcula en tiempo de ejecución por prompt. El resultado es un aumento sustancial de la diversidad (DINO de 21,0 a 46,3 en el conjunto held-out) cerrando el 78 % de la brecha entre estudiante y profesor, con una caída mínima de consistencia temporal.

Es relevante ahora porque aborda un compromiso central en la generación de vídeo en tiempo real: los modelos destilados ganan velocidad (6 pasos por bloque frente a 50 del profesor) a costa de colapsar la variabilidad, y este adaptador recupera parte de esa diversidad sin tocar la arquitectura ni el pipeline de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32) sobre un modelo de difusión autorregresivo de vídeo (destilación de Wan2.1-T2V-14B); bloques 0-37 |
| Parametros totales | 145,7 M (adaptador LoRA, fp32); modelo base de 14B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (genera 81 frames en 7 bloques de 3 frames latentes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (583 MB), librería diffusers |

## Arquitectura y entrenamiento

El adaptador se construye sobre Krea Realtime 14B, una destilación autorregresiva de Wan2.1-T2V-14B que genera vídeos de 81 frames a 832×480 en 7 bloques de 3 frames latentes, con 6 pasos de denoising por bloque. El análisis de activaciones frente al profesor identificó que el colapso de diversidad ocurre en `blocks.37` durante el primer paso de denoising del primer bloque (frames latentes 0-2). ReDiverse-FT es un LoRA de rank 32 sobre los bloques 0-37, entrenado para igualar las activaciones del profesor en `blocks.37` en su forward 7, y solo se activa en ese bloque y ese paso. ReDiverse-TF añade, en el mismo punto, una perturbación Σ_k α_k s_k u_k con α_k ~ U[-4, 4], donde u_k y s_k son las 8 direcciones principales de las activaciones del profesor en `blocks.37` calculadas sobre 25 rollouts condicionales; estas direcciones no se distribuyen, se calculan en tiempo de ejecución a partir del profesor una vez por prompt y se cachean.

El resto de pasos y bloques ejecutan el estudiante sin modificar, de modo que se preserva su apariencia. El archivo distribuye el adaptador a fuerza completa, pero la configuración publicada lo aplica a 0,5 (`--ft-scale 0.5`, valor por defecto del script). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO, ya que es un adaptador de destilación de difusión y no un modelo de lenguaje.

## Capacidades

- Generación de vídeo texto-a-vídeo: 81 frames a 832×480, 16 fps, en 7 bloques de 3 frames latentes con 6 pasos de denoising por bloque.
- Restauración de diversidad entre semillas: distintas semillas del mismo prompt producen vídeos con variación real, corrigiendo el colapso del estudiante destilado.
- Control de fuerza del adaptador (FT ×0,5 por defecto) y de la perturbación (α_k ~ U[-4, 4]) para modular el compromiso entre diversidad y fidelidad.
- Preservación del aspecto visual del estudiante en el resto de bloques y pasos.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües propias (es un modelo de difusión de vídeo, no un LLM).

## Casos de uso

- Generación de vídeo publicitario con variantes: para un mismo prompt de producto, el adaptador permite obtener múltiples clips distintos entre sí, útil cuando se necesitan varias tomas de la misma escena sin cambiar el texto.
- Prototipado creativo en producción audiovisual: los equipos pueden explorar variaciones de una idea con la misma semilla de ruido inicial y comparar resultados, gracias a que la diversidad se recupera sin cambiar el pipeline.
- Generación de vídeo en tiempo real: al mantener los 6 pasos por bloque del estudiante, el adaptador es adecuado para aplicaciones interactivas donde se requiere baja latencia y a la vez variedad entre generaciones.
- Investigación en destilación de modelos de difusión: sirve como referencia reproducible para estudiar cómo la diversidad colapsa en bloques concretos (`blocks.37`) y cómo recuperarla con un LoRA y una perturbación de activaciones.
- Creación de contenido para redes sociales: permite generar varios clips cortos (81 frames, 832×480) por prompt con variación visual suficiente para publicar series de vídeos relacionados.
- Evaluación comparativa de modelos de vídeo: los benchmarks DINO, Vendi, V-JEPA, CLIP y TCons publicados facilitan usar el adaptador como caso de estudio en pipelines de evaluación de diversidad.

## Benchmarks y rendimiento

Resultados en el conjunto held-out (6 prompts de VBench × 8 clips = 48 vídeos, 81 frames a 832×480, 16 fps). Diversidad medida sobre los clips de un prompt (mayor es más diverso): DINO y V-JEPA ×100, Vendi, CLIP ×100 y TCons como proxy de consistencia temporal.

| Modelo | DINO | Vendi | V-JEPA | CLIP | TCons | Brecha DINO cerrada |
|---|---:|---:|---:|---:|---:|---:|
| Krea Realtime 14B (6 pasos/bloque) | 21,0 | 2,05 | 7,4 | 29,36 | 0,981 | 0 % |
| + ReDiverse (FT ×0,5 + TF ±4) | 46,3 | 3,70 | 18,0 | 27,97 | 0,971 | 78 % |
| Wan2.1-T2V-14B (profesor, 50 pasos) | 53,7 | 4,25 | 21,8 | 29,27 | 0,963 | 100 % |

Conjunto de desarrollo (6 prompts de VBench × 8 clips = 48 vídeos; prompts usados también para elegir la configuración, por lo que las cifras son optimistas):

| Modelo | DINO | Vendi | V-JEPA | CLIP | TCons | Brecha DINO cerrada |
|---|---:|---:|---:|---:|---:|---:|
| Krea Realtime 14B (6 pasos/bloque) | 26,2 | 2,31 | 8,1 | 29,93 | 0,975 | 0 % |
| + ReDiverse (FT ×0,5 + TF ±4) | 46,8 | 3,74 | 18,0 | 29,78 | 0,970 | 79 % |
| Wan2.1-T2V-14B (profesor, 50 pasos) | 52,4 | 4,12 | 20,1 | 29,00 | 0,967 | 100 % |

## Requisitos de hardware

- El adaptador LoRA pesa 583 MB en disco y 145,7 M de parámetros en fp32; requiere cargar además el modelo base Krea Realtime 14B (14B parámetros).
- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base de 14B y de su cuantización, no del adaptador.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: el adaptador está pensado para el pipeline oficial Modular Diffusers de Krea Realtime 14B; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de vídeo).
- Latencia y throughput estimados: no disponible; se conoce que el estudiante genera 81 frames con 6 pasos de denoising por bloque en 7 bloques, frente a los 50 pasos del profesor, pero no se publican tiempos medidos.
- ReDiverse-TF requiere ejecutar el profesor (Wan2.1-T2V-14B) una vez por prompt para calcular las direcciones principales de las activaciones en `blocks.37`, lo que añade coste de cómputo en tiempo de ejecución (cacheado por prompt).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / salida | Diversidad (DINO, held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea Realtime 14B (base) | 14B | 81 frames, 7 bloques × 3 frames latentes | 21,0 | no disponible en la información | Hugging Face (krea/krea-realtime-video) |
| Krea Realtime 14B + ReDiverse (este) | 14B + LoRA 145,7 M | 81 frames, 7 bloques × 3 frames latentes | 46,3 | Apache 2.0 | Hugging Face (ReDiverse/Krea-Realtime-14B-ReDiverse) |
| Wan2.1-T2V-14B (profesor) | 14B | 81 frames, 50 pasos (UniPC, shift 3), CFG 5 | 53,7 | no disponible en la información | Hugging Face (Wan-AI/Wan2.1-T2V-14B-Diffusers) |

No se dispone de información sobre otros adaptadores de diversidad comparables en la información proporcionada.

## Limitaciones y advertencias

- El adaptador solo actúa en `blocks.37` durante el primer paso de denoising del primer bloque (frames latentes 0-2); no corrige el colapso en otros puntos si existiera.
- ReDiverse-TF exige ejecutar el profesor en tiempo de ejecución para calcular las direcciones principales por prompt, lo que incrementa el coste y la complejidad del despliegue.
- Las direcciones principales no se distribuyen con el modelo; deben calcularse a partir del profesor, por lo que se necesita acceso a Wan2.1-T2V-14B.
- Los resultados del conjunto de desarrollo son optimistas porque esos prompts se usaron para elegir la configuración publicada.
- El CLIPScore baja ligeramente con ReDiverse (de 29,36 a 27,97 en held-out) y TCons también disminuye (de 0,981 a 0,971), lo que indica una pequeña pérdida de alineación texto-vídeo y de consistencia temporal.
- La licencia Apache 2.0 cubre el adaptador; el modelo base Krea Realtime 14B y el profesor Wan2.1-T2V-14B tienen sus propias licencias que deben verificarse antes de uso comercial.
- No se dispone de información sobre sesgos, idiomas soportados, cuantizaciones ni requisitos de hardware en la documentación proporcionada.
- El número de descargas (17) y likes (0) es muy bajo, por lo que el modelo no cuenta aún con validación amplia de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ReDiverse/Krea-Realtime-14B-ReDiverse
- Página del proyecto: https://rediverse-distillation.github.io/rediverse-distillation/
- Paper (arXiv): https://arxiv.org/abs/2611.18550
- Código en GitHub: https://github.com/H-furkan/rediverse
- Organización ReDiverse en Hugging Face: https://huggingface.co/ReDiverse
- Modelo base Krea Realtime 14B: https://huggingface.co/krea/krea-realtime-video
- Profesor Wan2.1-T2V-14B: https://huggingface.co/Wan-AI/Wan2.1-T2V-14B-Diffusers
- Licencia: https://huggingface.co/ReDiverse/Krea-Realtime-14B-ReDiverse/blob/main/LICENSE
