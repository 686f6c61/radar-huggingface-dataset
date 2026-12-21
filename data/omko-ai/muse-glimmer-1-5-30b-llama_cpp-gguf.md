# omko-ai/Muse-Glimmer-1.5-30B-llama_cpp-GGUF

## Resumen

Muse-Glimmer-1.5-30B es un modelo denso de aproximadamente 30.000 millones de parámetros (27.854.794.240 según los metadatos del Hub) orientado a trabajo agéntico y generación de código, diseñado para ejecución local. El modelo original lo publica la organización `meta-models` bajo el identificador `meta-models/Muse-Glimmer-1.5-30B`, y la ficha que nos ocupa corresponde a los builds cuantizados en formato GGUF para llama.cpp elaborados por `omko-ai`.

Estos builds GGUF están disponibles en cuatro niveles de cuantización (IQ2_XXS, IQ2_S, Q5_K_M y Q8_0) pensados para encajar en GPUs de 12, 16, 24 y 32 GB respectivamente, dejando espacio para un contexto de 32.000 tokens, un modelo borrador para decodificación especulativa y, a partir de 16 GB, un codificador de visión. El autor publica métricas de fidelidad frente al modelo original BF16 (porcentaje de mismo token siguiente y KLD medio) medidas sobre 373.948 tokens, lo que permite comparar objetivamente sus builds con los de otros cuantizadores como bartowski, Unsloth, AtomicChat o ggml-org.

La relevancia de esta ficha es práctica: permite saber qué build elegir según la VRAM disponible y qué pérdida de calidad se asume, sin necesidad de ejecutar el modelo original en BF16 (que requeriría del orden de 56-60 GB de memoria).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (no MoE); detalles internos no disponibles |
| Parámetros totales | 27.854.794.240 (~27,85 B; etiquetado comercialmente como 30B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.000 tokens (según las notas de medición del autor sobre los builds) |
| Tipos de cuantización | IQ2_XXS, IQ2_S, Q5_K_M, Q8_0 |
| Idiomas soportados | No disponible explícitamente; los prompts de evaluación incluyen datos multilingües |
| Licencia | OOML (licencia «other» con nombre `ooml`, enlace a `LICENSE` en el repo) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de ~27,85 B de parámetros publicado por `meta-models`. La información disponible no detalla el número de capas, dimensiones de atención, tipo de normalización ni si emplea atención lineal o mecanismos híbridos. Tampoco se documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF, DPO o instrucción supervisada.

Lo que sí está documentado es el proceso de cuantización y su evaluación. El autor (`omko-ai`) ha generado builds GGUF para llama.cpp (build b13487 o superior) y ha medido la fidelidad frente al modelo original BF16 sobre 373.948 tokens generados por el propio modelo original a partir de 200 prompts públicos de chat, código, uso de herramientas, matemáticas y multilingüe. Las métricas son «same top token» (frecuencia con la que el build elige el mismo token siguiente que el original) y KLD medio sobre los 1.024 tokens más probables del original; KLD más bajo es mejor. Los prompts de evaluación no se usaron para construir los builds.

## Capacidades

- Generación de texto conversacional multirretorno (pipeline `text-generation`, etiqueta `conversational`).
- Generación de código, según el posicionamiento del modelo base («agentic work and coding»).
- Uso de herramientas y trabajo agéntico: los prompts de evaluación del cuantizador incluyen casos de tool-use, lo que sugiere que el modelo base está entrenado para function calling.
- Razonamiento matemático: incluido en el conjunto de evaluación del cuantizador.
- Capacidad multilingüe: los prompts de evaluación incluyen datos multilingües, aunque no se detallan los idiomas concretos.
- Soporte de visión: las notas del autor indican que, en GPUs de 16 GB o más, los builds dejan espacio para un codificador de visión, lo que implica que el modelo base tiene alguna capacidad multimodal; la ficha no detalla su alcance.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).

## Casos de uso

- Asistente de código en local para desarrolladores con GPU de 24 GB: con el build Q5_K_M (18,2 GB) y 32k de contexto se puede ejecutar un asistente de autocompletado y refactorización sin enviar código a servicios externos.
- Agentes autónomos de uso de herramientas en equipos de investigación: el modelo está orientado a trabajo agéntico y soporta tool calling; con IQ2_S (10,2 GB) cabe en una RTX 4080 de 16 GB manteniendo contexto de 32k y modelo borrador.
- Generación de código en pipelines de CI/CD: al ser GGUF y compatible con llama.cpp, puede integrarse en scripts de revisión de código o generación de tests en máquinas con GPU modesta.
- Atención al cliente o chat conversacional multirretorno: la ventana de 32k permite mantener historiales largos; el build Q8_0 (26,2 GB) ofrece fidelidad del 98,7 % frente al BF16 para casos donde la calidad es crítica.
- Evaluación de modelos en entornos académicos con presupuesto limitado: el build IQ2_XXS (8,2 GB) permite ejecutar un modelo de ~28 B en una GPU de 12 GB (p. ej. RTX 3060 12 GB) para experimentos de prompting o fine-tuning ligero.
- Despliegue en estaciones de trabajo con GPU de 32 GB (RTX 5090 o A6000): el build Q8_0 con KLD de 0,0016 es prácticamente indistinguible del original para tareas de razonamiento matemático y generación de código.
- Prototipado de aplicaciones con codificador de visión: en GPUs de 16 GB o más, los builds dejan espacio para un encoder visual, lo que permite probar flujos multimodales sin cargar el modelo en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de la cuantización frente al modelo original BF16, medidas sobre 373.948 tokens:

| GPU objetivo | Build | Tamaño (GB) | Same top token | Mean KLD |
|---|---|---|---|---|
| 12 GB | Omko IQ2_XXS | 8,20 | 84,0 % | 0,2401 |
| 12 GB | magnitudedev IQ2_XXS | 8,63 | 81,6 % | 0,2799 |
| 12 GB | AtomicChat IQ2_XS | 8,71 | 76,5 % | 0,4474 |
| 12 GB | bartowski IQ2_XXS | 8,92 | 73,6 % | 0,5577 |
| 16 GB | Omko IQ2_S | 10,20 | 88,6 % | 0,1215 |
| 16 GB | bartowski IQ2_M | 10,66 | 83,0 % | 0,2443 |
| 16 GB | AtomicChat IQ3_XXS | 11,14 | 86,3 % | 0,1565 |
| 16 GB | unsloth UD-IQ2_XXS † | 10,74 | 89,6 % | 0,0941 |
| 24 GB | Omko Q5_K_M | 18,19 | 96,7 % | 0,0094 |
| 24 GB | bartowski Q4_K_L † | 18,30 | 95,1 % | 0,0198 |
| 24 GB | unsloth UD-Q5_K_M † | 19,19 | 97,3 % | 0,0061 |
| 24 GB | ggml-org Q4_K_M † | 19,25 | 94,3 % | 0,0262 |
| 32 GB | Omko Q8_0 | 26,19 | 98,7 % | 0,0016 |
| 32 GB | bartowski Q6_K_L | 24,07 | 98,2 % | 0,0028 |
| 32 GB | unsloth UD-Q6_K_XL | 26,25 | 98,5 % | 0,0018 |
| 32 GB | superbolt-labs SB-Q6_K_XL | 26,62 | 98,3 % | 0,0024 |

† El build no encaja en esa GPU dejando el margen indicado (32k de contexto, borrador de decodificación especulativa y, desde 16 GB, codificador de visión); se muestra solo para comparación. Las métricas KLD solo son comparables dentro de la misma columna.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 8,2 GB (IQ2_XXS) y 26,2 GB (Q8_0), más el margen para contexto de 32k, modelo borrador de decodificación especulativa y, desde 16 GB, codificador de visión.
- GPU recomendadas por build: RTX 3060 12 GB o similar para IQ2_XXS; RTX 4080 16 GB para IQ2_S; RTX 4090 24 GB para Q5_K_M; RTX 5090 o A6000 32 GB para Q8_0.
- Cabe en GPU de consumo: sí, desde una GPU de 12 GB con el build IQ2_XXS.
- Opciones de despliegue: llama.cpp (build b13487 o superior), y cualquier runtime compatible con GGUF (Ollama, LM Studio, servidores basados en llama.cpp). No se mencionan vLLM ni TGI en la ficha.
- Latencia y throughput estimados: no disponibles. El autor menciona el uso de un modelo borrador para decodificación especulativa, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (original) | ~27,85 B | 32k (según builds) | OOML | BF16 (safetensors, presumiblemente) | Hugging Face (`meta-models`) |
| Muse-Glimmer-1.5-30B GGUF (esta ficha) | ~27,85 B | 32k | OOML | GGUF (IQ2_XXS a Q8_0) | Hugging Face (`omko-ai`) |
| Builds alternativos de Muse-Glimmer-1.5-30B (bartowski, Unsloth, AtomicChat, ggml-org, magnitudedev, superbolt-labs) | ~27,85 B | 32k | OOML | GGUF | Hugging Face |

No se dispone de datos de modelos de otros fabricantes de tamaño comparable en la información proporcionada, por lo que la comparativa se limita a los distintos cuantizadores del mismo modelo base. En términos de calidad medida, Unsloth UD-Q5_K_M obtiene el mejor KLD en 24 GB (0,0061 frente a 0,0094 de Omko Q5_K_M), mientras que Omko IQ2_XXS y IQ2_S lideran en sus respectivas franjas de 12 y 16 GB (excluyendo el build Unsloth marcado con †, que no encaja en 16 GB con el margen indicado).

## Limitaciones y advertencias

- Licencia OOML: es una licencia «other» con nombre propio; no se detallan sus términos en la información disponible. Antes de uso comercial es imprescindible revisar el archivo `LICENSE` del repositorio.
- Riesgo de alucinación: como cualquier modelo generativo de ~28 B, puede producir contenido plausible pero incorrecto; no se han publicado evaluaciones de fiabilidad.
- Cuantizaciones agresivas: los builds IQ2_XXS (KLD 0,2401) e IQ2_S (KLD 0,1215) introducen una deriva notable respecto al BF16; para tareas sensibles a la precisión conviene usar Q5_K_M o Q8_0.
- Contexto: la ventana de 32k se documenta en el contexto de las mediciones del cuantizador; no se confirma si es el máximo del modelo base.
- Idiomas: no se especifica la lista de idiomas soportados; la evaluación incluye datos multilingües pero sin desglose por idioma.
- Detalles de arquitectura y entrenamiento no disponibles: no se puede verificar el número de tokens de entrenamiento, la composición del dataset ni si hubo alineación con RLHF/DPO.
- La ficha corresponde a builds de terceros (`omko-ai`), no al modelo original; para producción conviene contrastar con la model card de `meta-models/Muse-Glimmer-1.5-30B`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/omko-ai/Muse-Glimmer-1.5-30B-llama_cpp-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Receta de cuantización (referenciada en la model card): https://huggingface.co/spaces/omko-ai/README/blo (enlace truncado en la información disponible)
