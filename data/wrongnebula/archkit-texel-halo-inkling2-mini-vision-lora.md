# wrongnebula/archkit-texel-halo-inkling2-mini-vision-lora

## Resumen

ArchKit TexelAtlas-Halo es un adaptador LoRA multimodal especializado en arquitectura 3D y generación de shaders de gráficos en tiempo real, construido sobre el modelo base Thinking Machines `Inkling-2-Mini`. Lo desarrolla el usuario `wrongnebula` en el contexto de la competición White Circle Halo, y combina tres fases de post-entrenamiento: un SFT LoRA sobre una H200, un proceso DAPO (GRPO offline) sobre pares de contraste generados con Nebius Token Factory, y un SFT-VLM final que convierte imágenes de planos arquitectónicos en código Python 3D.

El adaptador resuelve un problema muy concreto: que un modelo de lenguaje generalista produzca recetas de arquitectura 3D y shaders correctos, verificables geométricamente y libres de trampas adversarias. Según la model card, el modelo base obtiene un 0% de acierto exacto en la tarea principal de arquitectura 3D, mientras que la versión post-entrenada alcanza un 100% en el conjunto de 5 casos y un 50% en un test de estrés de 30 edificios.

Es relevante ahora porque demuestra un pipeline completo de post-entrenamiento (SFT → RL con DAPO → SFT multimodal) sobre un modelo pequeño, con resultados medibles en una tarea de nicho y con licencia Apache 2.0. No obstante, el repositorio tiene 0 descargas, 0 likes y un tamaño de 0.0 GB en el momento de la consulta, lo que sugiere que los pesos pueden no estar publicados o que el artefacto es meramente declarativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer multimodal (modelo base `thinkingmachines/Inkling-2-Mini`); arquitectura interna del base no disponible |
| Parametros totales | no disponible (adaptador LoRA; tamano del repo declarado 0.0 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador se entrena en tres etapas sobre `Inkling-2-Mini`. La primera es un SFT LoRA de 93 pasos ejecutado en una única GPU H200 dentro del marco White Circle Halo. La segunda es un DAPO (variante de GRPO) offline de 102 pasos adicionales sobre 72 grupos de pares de contraste generados con Nebius Token Factory. La tercera es un SFT-VLM nativo que alinea imágenes de planos arquitectónicos con salida de código Python 3D, bajo el identificador `sft_inkling2_vision_3d`.

La innovación principal no está en la arquitectura del transformer subyacente (no documentada en la información disponible), sino en el pipeline de post-entrenamiento y en la verificación geométrica: el reward se calcula sobre la validez de la geometría 3D generada (métrica `R >= 0.90`), lo que permite usar RL con una señal objetiva en lugar de preferencias humanas. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo DPO adicional más allá del DAPO.

## Capacidades

- Generación de recetas de arquitectura 3D y restricciones geométricas verificables.
- Generación de shaders y código de gráficos en tiempo real.
- Conversión de imágenes de planos arquitectónicos (blueprint) a código Python 3D.
- Razonamiento multi-paso orientado a cumplir restricciones (constraint-verified).
- Capacidades de visión-lenguaje heredadas del SFT-VLM sobre el modelo base.
- Especialización en evitar "trampas" adversarias en el dominio de arquitectura (forbidden traps).
- Capacidades generales del modelo base `Inkling-2-Mini`: no disponibles en detalle.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible de forma explícita.

## Casos de uso

- Generación automática de geometría 3D a partir de descripciones textuales de edificios: el adaptador produce recetas de arquitectura con validez geométrica verificada (93.3% de geometría válida en el test de 30 edificios), adecuado para prototipado rápido en estudios de arquitectura.
- Digitalización de planos en papel o PDF a modelos 3D: la fase SFT-VLM alcanza un 93.3% de acierto exacto en 15 planos estrictamente no vistos, lo que permite convertir blueprints en código Python 3D de forma automatizada.
- Generación de shaders para motores de gráficos en tiempo real: el entrenamiento en shaders y graphics permite producir código de shading con restricciones de rendimiento, útil en pipelines de videojuegos o visualización arquitectónica.
- Verificación de restricciones en diseños arquitectónicos: el modelo está entrenado para detectar y evitar "forbidden traps", por lo que puede usarse como validador de propuestas geométricas antes de enviarlas a un motor CAD.
- Asistente de diseño paramétrico: integrado en un IDE o notebook, genera y corrige código Python 3D iterativamente, aprovechando el razonamiento multi-paso del DAPO.
- Evaluación de robustez en dominios de nicho: sirve como caso de estudio reproducible de un pipeline SFT → DAPO → SFT-VLM sobre un modelo pequeño, útil para investigadores que quieran replicar la receta con otros dominios.
- Generación de variantes tipológicas de edificios: el 20% de acierto en tipologías OOD (fuera de dominio) indica que puede proponer variantes no vistas, aunque con menor fiabilidad, para ideación temprana.

## Benchmarks y rendimiento

Resultados declarados en la model card (no verificados de forma independiente):

| Etapa | TexelAtlas Adversarial Pass@1 (n=24) | Trampas prohibidas (↓) | ArchKit 3D Exact Pass (n=5) | ArchKit 3D Avg Reward |
|---|---:|---:|---:|---:|
| Base `Inkling-2-Mini` | 58.3% (14/24) | 16.7% (4/24) | 0.0% (0/5) | 0.000 |
| Halo LoRA SFT v2 (93 pasos) | 70.8% (17/24) | 4.2% (1/24) | 60.0% (3/5) | 0.780 |
| Halo DAPO v1 (+102 pasos, 72 grupos Nebius) | 70.8% (17/24) | 4.2% (1/24, 4× menos) | 100.0% (5/5) | 1.000 |

| Modelo | Exact Pass global (n=30) | Reward geométrico medio | In-domain (n=15) | OOD zero-shot (n=15) | Geometría válida (R >= 0.90) |
|---|---:|---:|---:|---:|---:|
| Base `Inkling-2-Mini` | 0.0% (0/30) | 0.003 | 0.0% (0/15) | 0.0% (0/15) | 0.0% |
| Halo SFT v2 + Nebius DAPO (merged) | 50.0% (15/30) | 0.890 | 80.0% (12/15) | 20.0% (3/15) | 93.3% (28/30) |

| Modelo | Vision-to-3D Exact Pass (n=15) | Reward geométrico medio |
|---|---:|---:|
| Halo Native SFT-VLM `Inkling-2-Mini` | 93.3% (14/15) | 0.993 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el adaptador LoRA es pequeño, pero requiere cargar el modelo base `Inkling-2-Mini`, cuyo tamaño no se especifica).
- GPU de entrenamiento documentada: 1× H200 para el SFT LoRA inicial.
- GPU recomendadas para inferencia: no disponibles; dependen del tamaño del modelo base.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama, TGI no mencionados).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores LoRA multimodales para arquitectura 3D y shaders). El único punto de comparación documentado es el propio modelo base `Inkling-2-Mini`, frente al que el adaptador mejora de forma sustancial en las tareas evaluadas (0% → 100% en ArchKit 3D exact pass, 0% → 93.3% de geometría válida).

## Limitaciones y advertencias

- El repositorio declara 0 descargas, 0 likes y un tamaño de 0.0 GB: los pesos pueden no estar efectivamente publicados o el artefacto puede estar incompleto.
- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente.
- El rendimiento cae drásticamente en tipologías fuera de dominio: 20% de acierto exacto en OOD frente al 80% in-domain.
- El conjunto de evaluación principal de arquitectura 3D es muy pequeño (n=5), lo que limita la significancia estadística del 100% reportado.
- No hay información sobre sesgos, idiomas soportados ni comportamiento multilingüe.
- No se documentan restricciones de uso comercial más allá de la licencia Apache 2.0, que en principio permite uso comercial.
- La especialización es muy estrecha (arquitectura 3D y shaders); no se debe esperar un rendimiento generalista equiparable al modelo base en otras tareas.
- No se especifican requisitos de hardware ni opciones de despliegue, lo que dificulta la puesta en producción.
- Riesgo de alucinación geométrica en dominios no cubiertos por el entrenamiento; se recomienda validación con un motor CAD antes de usar la salida en producción.

## Enlaces

- Hugging Face: https://huggingface.co/wrongnebula/archkit-texel-halo-inkling2-mini-vision-lora
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Nebius Token Factory: no disponible en la información proporcionada (mencionado como plataforma de generación de pares de contraste)
- White Circle Halo Competition: no disponible en la información proporcionada
- Paper, blog o repositorio adicional: no disponibles en la información proporcionada
