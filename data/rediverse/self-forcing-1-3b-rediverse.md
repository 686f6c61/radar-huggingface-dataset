# ReDiverse/Self-Forcing-1.3B-ReDiverse

## Resumen

Self-Forcing-1.3B-ReDiverse es un adaptador LoRA publicado por ReDiverse (colaboración entre University of Illinois at Urbana-Champaign, fal y Johns Hopkins University) sobre el modelo de generación de vídeo texto-a-vídeo Self-Forcing-1.3B de gdhe17. Self-Forcing es a su vez una destilación autoregresiva de Wan2.1-T2V-1.3B que genera vídeos de 81 fotogramas a 832×480 píxeles y 16 fps en bloques (*chunks*) con solo 4 pasos de eliminación de ruido por bloque, pero con el problema de que distintas semillas del mismo prompt producen vídeos casi idénticos.

ReDiverse aborda esa pérdida de diversidad detectando mediante sondeo de activaciones que el colapso se produce en `blocks.27` durante el primer paso de eliminación de ruido del primer bloque (fotogramas latentes 0–2). El adaptador restaura la variación únicamente en ese bloque y ese paso, dejando el resto del pipeline del estudiante intacto. El repositorio contiene un LoRA de rango 32 (40,8 M de parámetros en fp32) de 163 MB, con licencia Apache 2.0.

La relevancia actual reside en que permite recuperar parte de la diversidad perdida por la destilación en generadores de vídeo rápidos sin sacrificar la eficiencia de 4 pasos por bloque, un compromiso crítico para despliegues de generación de vídeo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32) sobre transformer de difusión autoregresivo Self-Forcing-1.3B, derivado de Wan2.1-T2V-1.3B |
| Parametros totales | 40,8 M (adaptador LoRA en fp32); el modelo base Self-Forcing-1.3B tiene 1,3 B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (generación de vídeo de 81 fotogramas por bloques) |
| Tipos de cuantizacion | no disponible (adaptador en fp32; el modelo base admite las cuantizaciones de Wan2.1/Self-Forcing) |
| Idiomas soportados | no disponible (prompts de texto; el modelo base trabaja principalmente en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`self-forcing-1.3b-rediverse.safetensors`, 163 MB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre los bloques 0–27 del transformer de Self-Forcing-1.3B, que es la destilación autoregresiva de Wan2.1-T2V-1.3B mediante *distribution matching distillation* (DMD) con pesos EMA (`self_forcing_dmd.pt`). El estudiante genera vídeos de 81 fotogramas a 832×480 y 16 fps bloque a bloque con 4 pasos de denoising por bloque mediante el pipeline oficial `CausalInferencePipeline`.

ReDiverse se entrena para igualar las activaciones de `blocks.27` del profesor Wan2.1-T2V-1.3B en su *forward* 8, y solo se activa en el primer paso de denoising del primer bloque (fotogramas latentes 0–2). Se publican dos variantes: ReDiverse-FT, el LoRA entrenado que se carga a escala 1; y ReDiverse-TF, que en el mismo bloque y paso añade una perturbación Σ_k α_k s_k u_k con α_k ~ U[−2, 2], donde u_k y s_k son las 8 direcciones principales de las activaciones del profesor en `blocks.27` calculadas en tiempo de ejecución por prompt (25 rollouts condicionales hasta el *forward* 8) y cacheadas. Las direcciones no se distribuyen con el modelo. El resto de pasos y bloques ejecutan el estudiante sin cambios.

## Capacidades

- Generación de vídeo texto-a-vídeo de 81 fotogramas a 832×480 y 16 fps.
- Generación autoregresiva por bloques con 4 pasos de denoising por bloque (herencia de Self-Forcing).
- Restauración de diversidad entre semillas para un mismo prompt, actuando solo en el primer paso del primer bloque.
- Soporte de dos modos complementarios: adaptador LoRA fijo (FT) y perturbación de direcciones principales calculadas por prompt (TF).
- No dispone de tool calling, function calling, modo agente ni capacidades multilingües declaradas.
- No dispone de visión, audio ni modo de razonamiento explícito (etiquetas think no aplicables).

## Casos de uso

- Generación de variaciones creativas de un mismo prompt: usar ReDiverse-TF para obtener clips distintos del mismo texto sin cambiar la semilla ni el pipeline, útil en publicidad y previsualización de guiones.
- Producción de vídeo corto en pipelines rápidos: mantener los 4 pasos por bloque de Self-Forcing y aplicar el LoRA para evitar que todos los clips de una campaña sean visualmente idénticos.
- Exploración de *storyboards*: generar 8 clips por prompt (como en la evaluación del autor) para que el equipo creativo elija entre opciones realmente distintas.
- Investigación en destilación de modelos de difusión: usar el adaptador como referencia reproducible de cómo restaurar diversidad localizando el bloque y paso donde ocurre el colapso.
- *Data augmentation* para modelos de vídeo: producir conjuntos de clips diversos a partir de un banco de prompts para entrenar o evaluar otros generadores.
- Evaluación comparativa de diversidad: emplear el par FT+TF como baseline controlado en métricas DINO, Vendi y V-JEPA frente a estudiantes destilados.
- Integración en servicios de generación bajo demanda: el adaptador de 163 MB se superpone al modelo base sin requerir un pipeline nuevo, siempre que se disponga del profesor Wan2.1-T2V-1.3B para el modo TF.

## Benchmarks y rendimiento

Evaluación sobre 81 fotogramas a 832×480, 16 fps. DINO y V-JEPA multiplicados por 100. "DINO gap closed" indica el porcentaje del gap estudiante → profesor recuperado.

**Held-out** (6 prompts VBench × 8 clips = 48 vídeos, no usados en entrenamiento ni selección):

| Modelo | DINO | Vendi | V-JEPA | CLIP | TCons | DINO gap closed |
|---|---:|---:|---:|---:|---:|---:|
| Self-Forcing-1.3B (4 pasos/bloque) | 33,2 | 2,72 | 12,8 | 28,72 | 0,960 | 0 % |
| + ReDiverse (FT + TF ±2) | 43,9 | 3,59 | 16,6 | 28,38 | 0,968 | 56 % |
| Wan2.1-T2V-1.3B (profesor, 50 pasos) | 52,3 | 4,04 | 19,2 | 27,92 | 0,940 | 100 % |

**Development** (6 prompts VBench × 8 clips = 48 vídeos, usados para elegir la configuración; cifras optimistas):

| Modelo | DINO | Vendi | V-JEPA | CLIP | TCons | DINO gap closed |
|---|---:|---:|---:|---:|---:|---:|
| Self-Forcing-1.3B (4 pasos/bloque) | 29,6 | 2,63 | 11,6 | 29,49 | 0,973 | 0 % |
| + ReDiverse (FT + TF ±2) | 46,2 | 3,86 | 18,2 | 29,18 | 0,962 | 95 % |
| Wan2.1-T2V-1.3B (profesor, 50 pasos) | 47,1 | 3,85 | 20,2 | 28,96 | 0,957 | 100 % |

Métricas: DINO = 1 − similitud coseno media por pares de características CLS de DINOv2-B promediadas sobre 16 fotogramas; Vendi = Vendi score de las características CLS medias de los clips; V-JEPA = 1 − similitud coseno media por pares de embeddings de V-JEPA 2; CLIP = CLIPScore (ViT-B/32) de 8 fotogramas frente al prompt; TCons = similitud coseno media de características DINOv2 CLS de fotogramas consecutivos muestreados.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada para el adaptador ni para el modelo base Self-Forcing-1.3B.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: el adaptador se carga sobre el pipeline oficial `CausalInferencePipeline` de Self-Forcing; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM, no aplicables a este pipeline de difusión).
- Latencia y throughput: no disponible en la información proporcionada.
- Nota: el modo ReDiverse-TF requiere ejecutar el profesor Wan2.1-T2V-1.3B en tiempo de ejecución (25 rollouts condicionales hasta el *forward* 8 por prompt), lo que añade coste de cómputo y VRAM no cuantificado en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / salida | Diversidad (DINO held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Self-Forcing-1.3B (base) | 1,3 B | 81 fotogramas, 832×480, 16 fps | 33,2 | no disponible en la información | Hugging Face (gdhe17/Self-Forcing) |
| Self-Forcing-1.3B + ReDiverse | 1,3 B + 40,8 M LoRA | 81 fotogramas, 832×480, 16 fps | 43,9 | Apache 2.0 | Hugging Face (ReDiverse/Self-Forcing-1.3B-ReDiverse) |
| Wan2.1-T2V-1.3B (profesor) | 1,3 B | 81 fotogramas, 832×480, 16 fps, 50 pasos | 52,3 | no disponible en la información | Hugging Face (Wan-AI/Wan2.1-T2V-1.3B-Diffusers) |

El adaptador mantiene el coste de inferencia del estudiante (4 pasos por bloque) y recupera el 56 % del gap de diversidad DINO en held-out respecto al profesor, que requiere 50 pasos.

## Limitaciones y advertencias

- El adaptador solo actúa en `blocks.27` durante el primer paso de denoising del primer bloque (fotogramas latentes 0–2); no corrige colapsos de diversidad en bloques o pasos posteriores.
- ReDiverse-TF depende del profesor Wan2.1-T2V-1.3B en tiempo de ejecución para calcular las direcciones principales por prompt; las direcciones no se distribuyen y deben recalcularse y cachearse.
- Las métricas de *development* son optimistas porque esos prompts se usaron para elegir la configuración publicada; las cifras fiables son las de *held-out*.
- El CLIPScore baja ligeramente con ReDiverse (28,72 → 28,38 en held-out), lo que sugiere una alineación texto-vídeo marginalmente menor.
- No hay información sobre sesgos, riesgo de alucinación visual, idiomas soportados ni evaluación cualitativa fuera de los prompts VBench.
- La licencia del modelo base Self-Forcing y del profesor Wan2.1 no se detalla en la información disponible; la del adaptador es Apache 2.0.
- El repositorio tiene 19 descargas y 0 likes, por lo que no hay evidencia comunitaria de robustez en producción.
- No se documentan requisitos de hardware, latencias ni opciones de cuantización específicas para este adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/ReDiverse/Self-Forcing-1.3B-ReDiverse
- Modelo base Self-Forcing: https://huggingface.co/gdhe17/Self-Forcing
- Profesor Wan2.1-T2V-1.3B: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
- Página del proyecto: https://rediverse-distillation.github.io/rediverse-distillation/
- Artículo arXiv: https://arxiv.org/abs/2611.18550
- Repositorio GitHub: https://github.com/H-furkan/rediverse
- Organización ReDiverse en Hugging Face: https://huggingface.co/ReDiverse
- Licencia: https://huggingface.co/ReDiverse/Self-Forcing-1.3B-ReDiverse/blob/main/LICENSE
