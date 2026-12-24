# zqkra/stet

## Resumen

Stet es un adaptador LoRA de PEFT publicado por el usuario zqkra sobre el modelo base `Qwen/Qwen3.8-27B`. Su objetivo es concreto: escribir y reescribir texto en inglés con una cadencia humana, eliminando muletillas de asistente, clichés de IA y guiones largos (em dashes). Se distribuye bajo licencia Apache 2.0 y está etiquetado para generación de texto en inglés.

El adaptador se entrenó con un pipeline de tres fases (CPT, SFT y ajuste con DPO y GRPO) sobre 63.674 textos humanos en inglés anteriores a 2022, en una única GPU NVIDIA RTX PRO 6000 de 96 GB con un coste de cómputo estimado de unos 40 dólares. El repositorio, de 3,8 GB, incluye dos checkpoints: la rama `main` (stet2-final, pipeline completo) y la revisión `sft` (stet2-sft, CPT + SFT), orientada a reescritura estricta con mayor retención de hechos.

Es relevante ahora porque ataca un problema específico de producción —el tono reconociblemente sintético de los textos generados— con métricas propias y de terceros (SlopBench, retención de hechos, detector Desklib, comprobaciones puntuales con Pangram 4.2), y porque demuestra que un ajuste de este tipo puede hacerse con presupuesto muy bajo sobre un modelo de 27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformador Qwen3.8-27B (PEFT, `r=64`, `alpha=128`, `dropout=0.03`) |
| Parametros totales | 466,9 M entrenables en el adaptador; el modelo base `Qwen/Qwen3.8-27B` (27B) no se incluye en el repo |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (los bloques de entrenamiento CPT usan 2048 tokens) |
| Tipos de cuantizacion | No disponible (los pesos del adaptador se publican en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT) |
| Modulos objetivo | `q_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`, `gate_proj`, `up_proj`, `down_proj` |
| Libreria | `peft` (compatible con Transformers y vLLM con `--enable-lora`) |
| Revisiones publicadas | `main` (`stet2-final`, por defecto) y `sft` (`stet2-sft`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.8-27B` en BF16, con LoRA de rango 64 y alpha 128, afectando a las doce proyecciones de texto del modelo base. El entrenamiento consta de cuatro etapas:

1. **CPT (continued pre-training):** 63.674 textos humanos en inglés anteriores a 2022, 12,27 M de tokens empaquetados en 5.992 bloques fijos de 2.048 tokens, 375 pasos, con pérdida de 2,67 a 2,295.
2. **SFT limpio:** 18.817 pares filtrados para excluir guiones largos y artefactos `--`, con pérdida restringida a la completación, 1.177 pasos, pérdida de 1,552 a 1,351.
3. **DPO:** 2.400 pares de preferencia limpios (65 % de copy web breve, publicaciones sociales y correos o mensajes directos), `beta=0.25`, `lr=2e-6`.
4. **GRPO:** 320 prompts con un discriminador de estilo local `roberta-large` construido a partir de rollouts on-policy frente a texto humano anterior a 2022, `beta=0.05`, `lr=2e-6`, 160 pasos.

El entrenamiento se realizó en una única NVIDIA RTX PRO 6000 de 96 GB sobre InstaBox, con un coste aproximado de 40 dólares. No se documenta un número de tokens totales de entrenamiento más allá de los 12,27 M de la etapa CPT, ni la composición detallada del corpus.

## Capacidades

- Generación de texto y reescritura en inglés con registro natural y sin muletillas de asistente.
- Eliminación de clichés de IA, jerga corporativa y guiones largos en la salida.
- Control de ritmo: el adaptador ajusta la variabilidad de longitud de las frases (burstiness) hacia valores cercanos a los del texto humano.
- Conservación de hechos: mantiene números, entidades con mayúsculas y sustantivos clave del borrador original (79,7 % de retención en la revisión `sft`).
- Conversación multi-turno con plantilla de chat de Qwen; requiere `enable_thinking=False` para el comportamiento previsto.
- Compatible con despliegue en vLLM mediante el modo LoRA (servidor compatible con OpenAI).
- No se documentan capacidades de visión, audio, tool calling ni razonamiento matemático específicas más allá de las heredadas del modelo base.

## Casos de uso

- **Reescritura de copy web y de marketing:** el adaptador convierte textos con jerga corporativa en prosa directa; su entrenamiento con un 65 % de pares de copy web breve, publicaciones sociales y correos lo hace especialmente adecuado para piezas cortas. El autor señala que Stet se está integrando en Aicher para que el texto de los sitios web generados tenga la misma limpieza que el diseño.
- **Edición de borradores editoriales:** para artículos o boletines, la revisión `sft` conserva el 79,7 % de los hechos del original (números y entidades), lo que reduce el trabajo de verificación posterior; la revisión `main` prioriza ritmo.
- **Limpieza de textos corporativos y comunicados:** elimina guiones largos y giros de "asistente" en plantillas internas, actas o notas de prensa generadas con otros modelos.
- **Normalización de correos y mensajes directos:** el lote de DPO incluye correos y DMs, de modo que el adaptador está afinado para ese registro.
- **Pipelines de publicación automatizada:** al ser un adaptador LoRA servible en vLLM con `--lora-modules`, puede montarse como un endpoint alternativo sobre el mismo despliegue de Qwen3.8-27B, sin duplicar la GPU entre ambos modelos.
- **Preprocesado para evaluación de detectores:** útil como paso intermedio antes de analizar textos con clasificadores de IA, dado que la salida puntúa mejor en Desklib que la del modelo base (66,7 % frente a 46,7 % de muestras marcadas como humanas en la revisión `sft`).

## Benchmarks y rendimiento

Evaluación sobre un banco público de 30 borradores en inglés de reescritura, más el detector independiente `desklib/ai-text-detector-v1.01` (no usado durante el entrenamiento ni el filtrado).

| Modelo | SlopBench ↓ | <12 % ↑ | Ritmo CV ↑ (humano: 0,495) | Retención de hechos ↑ | Em dashes ↓ | Desklib humano ↑ | Prob. IA media Desklib ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| Fuente humana | 0,74 | 100,0 % | 0,495 | 73,0 % | 0 | 24/30 (80,0 %) | 0,262 |
| Stet (`revision="sft"`) | 0,93 | 100,0 % | 0,504 | 79,7 % | 0 | 20/30 (66,7 %) | 0,397 |
| Stet (`main`, final) | 1,10 | 100,0 % | 0,527 | 70,2 % | 0 | 19/30 (63,3 %) | 0,395 |
| Claude Opus 5.5 | 2,10 | 93,3 % | 0,440 | 71,4 % | 0 | 13/30 (43,3 %) | 0,566 |
| Panda-1 (`Qwen4-35B-A3B`, off) | 2,24 | 100,0 % | 0,386 | 59,6 % | 0 | 6/30 (20,0 %) | 0,791 |
| GPT-6.2 Astra | 2,49 | 93,3 % | 0,405 | 72,6 % | 2 | 20/30 (66,7 %) | 0,356 |
| Slashy Prose | 3,16 | 96,7 % | 0,424 | 73,7 % | 0 | 17/30 (56,7 %) | 0,464 |
| Qwen3.8-27B (base) | 7,44 | 66,7 % | 0,393 | 81,7 % | 23 | 14/30 (46,7 %) | 0,584 |
| Gemini 4 Neon | 8,06 | 66,7 % | 0,362 | 80,5 % | 24 | 14/30 (46,7 %) | 0,610 |

Definiciones de las métricas según el autor: SlopBench (menor es mejor) mide densidad ponderada de clichés de IA, relleno y cadencia artificial; el CV de ritmo (más cercano a 0,50 es más humano) es el coeficiente de variación de la longitud en palabras de las frases; la retención de hechos mide la conservación de números, entidades y sustantivos clave; Desklib humano es el porcentaje de las 30 reescrituras con probabilidad de IA inferior a 0,5.

Comprobaciones puntuales con Pangram 4.2 (23 de diciembre de 2026): reescrituras completas (por ejemplo, `draft-004`, 166 palabras) puntuaron 100 % "Human Written" en Pangram 4.1 y 4.2. El propio autor advierte que las publicaciones cortas de menos de unas 100 palabras con jerga de IA moderna siguen siendo más difíciles y pueden ser marcadas como IA.

## Requisitos de hardware

- **Inferencia:** el adaptador añade 466,9 M de parámetros, pero se sirve junto al modelo base `Qwen/Qwen3.8-27B`. No se publican requisitos de VRAM para el adaptador por separado; el modelo base en BF16 exige del orden de 54 GB de pesos, a los que hay que sumar caché KV y activaciones.
- **GPU recomendadas:** el autor entrenó con una NVIDIA RTX PRO 6000 (96 GB) en InstaBox. Para servir el modelo base en BF16 hacen falta GPUs de 80 GB o superiores (A100 80GB, H100) o repartir el modelo entre varias tarjetas. Con cuantización del modelo base a 8 o 4 bits sería posible en tarjetas de 48 GB o 24 GB, aunque el autor no documenta cuantizaciones propias ni recetas de cuantización.
- **GPU de consumo:** no cabe en una RTX 4090 (24 GB) en BF16 con el modelo base de 27B; solo sería viable cuantizando el modelo base, algo no documentado en la ficha del adaptador.
- **Opciones de despliegue:** Transformers + PEFT (fragmento de código incluido en la model card) y vLLM con `--enable-lora --max-lora-rank 64 --lora-modules stet=...`. No se documentan llama.cpp, Ollama ni TGI.
- **Latencia y throughput:** no disponibles. El autor recomienda muestreo `temperature=0.85`, `min_p=0.06`, `repetition_penalty=1.06` y `enable_thinking=False`.

## Comparativa con modelos similares

| Modelo | Tipo | SlopBench ↓ | Retención de hechos ↑ | Desklib humano ↑ | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Stet (`sft`) | LoRA sobre Qwen3.8-27B | 0,93 | 79,7 % | 66,7 % | Apache 2.0 | Hugging Face (zqkra/stet) |
| Stet (`main`) | LoRA sobre Qwen3.8-27B | 1,10 | 70,2 % | 63,3 % | Apache 2.0 | Hugging Face (zqkra/stet) |
| Qwen3.8-27B (base) | Modelo completo | 7,44 | 81,7 % | 46,7 % | No disponible | Hugging Face (Qwen/Qwen3.8-27B) |
| Claude Opus 5.5 | Modelo propietario | 2,10 | 71,4 % | 43,3 % | Propietaria | API |
| GPT-6.2 Astra | Modelo propietario | 2,49 | 72,6 % | 66,7 % | Propietaria | API |
| Slashy Prose | Modelo de estilo | 3,16 | 73,7 % | 56,7 % | No disponible | No disponible |
| Panda-1 (`Qwen4-35B-A3B`, off) | Base Qwen4-35B-A3B | 2,24 | 59,6 % | 20,0 % | No disponible | No disponible |
| Gemini 4 Neon | Modelo propietario | 8,06 | 80,5 % | 46,7 % | Propietaria | API |

La comparativa se limita a los datos de la model card. Los datos de licencia y disponibilidad de los modelos propietarios y de terceros comparados no figuran en el material proporcionado.

## Limitaciones y advertencias

- El adaptador solo cubre inglés (`language: en`); no hay datos sobre rendimiento en otros idiomas.
- El contexto máximo del modelo no se documenta y los bloques de entrenamiento CPT son de 2.048 tokens, por lo que la calidad de reescritura en textos muy largos no está garantizada.
- El autor reconoce que las publicaciones sociales y de producto cortas (menos de unas 100 palabras) con jerga de IA moderna pueden seguir siendo detectadas como IA por Pangram y detectores similares.
- Los benchmarks son de elaboración propia sobre 30 borradores y un detector concreto; la muestra es pequeña y las métricas como SlopBench no son estándar en la comunidad.
- El repositorio no incluye los pesos del modelo base Qwen3.8-27B; es necesario descargarlo aparte y atenerse a su licencia y condiciones.
- El adaptador tiene 0 descargas y 0 me gusta en el momento de la consulta y fue publicado el 24 de diciembre de 2026: es un artefacto muy reciente, con poca validación externa.
- El despliegue con vLLM requiere argumentos específicos de LoRA (`--enable-lora --max-lora-rank 64`); un servidor vLLM estándar no carga el adaptador por sí solo.
- Se requiere desactivar el modo de razonamiento (`enable_thinking=False`) para el comportamiento previsto; con las etiquetas think activas no hay datos sobre la calidad de salida.
- Licencia Apache 2.0 en el adaptador: permite uso comercial, pero conviene verificar la licencia del modelo base antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zqkra/stet
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Plataforma de cómputo mencionada por el autor: https://instabox.sh
- Detector usado en la evaluación: https://huggingface.co/desklib/ai-text-detector-v1.01
- Recursos adicionales: no disponibles en la información proporcionada.
