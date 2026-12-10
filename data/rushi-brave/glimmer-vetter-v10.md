# rushi-brave/glimmer-vetter-v10

## Resumen

Glimmer-vetter-v10 es un adaptador QLoRA publicado por el desarrollador independiente rushi-brave sobre el modelo base Muse Glimmer 30B (en su variante cuantizada a 4 bits de Unsloth). No es un modelo de propósito general, sino un especialista de dominio: un "vettedor" de señales planetarias para Tessa, un agente que rastrea curvas de luz de TESS de la NASA en busca de exoplanetas alrededor de enanas K y M cercanas. El adaptador se creó para el Meta Global AI Developer Hackathon (octubre-noviembre de 2026).

El problema que resuelve es concreto: dado un dip periódico detectado en una curva de luz y el conjunto de comprobaciones de código ya ejecutadas sobre él (profundidades par/impar, eclipse secundario, profundidades por sector, estrellas vecinas, centroide por difference-imaging, un ranking XGBoost), el modelo puede invocar hasta cinco herramientas de medición y emitir un dossier JSON con un veredicto (`reject`, `flag` o `gate2`), las razones y un resumen público. Es relevante porque demuestra un patrón de adaptación de un LLM grande a un flujo científico con tool calling acotado, con datos generados por otro modelo (Muse Spark Open) y validación sobre un conjunto de test retenido.

El adaptador tiene 745 trazas de entrenamiento (705 de entrenamiento y 40 reservadas para eval loss), una ventana de secuencia máxima de 9.000 tokens y un tamaño de repositorio de 0,4 GB. Está entrenado exclusivamente en inglés y su licencia combina la Muse Spark Open con Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Muse Glimmer 30B) con adaptador LoRA sobre atención y MLP del modelo de lenguaje; capas de visión congeladas |
| Parametros totales | no disponible (el adaptador LoRA tiene rango 16; el modelo base es de 30B) |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (longitud máxima de secuencia en entrenamiento: 9.000 tokens) |
| Tipos de cuantizacion | Base entrenado en 4-bit (bitsandbytes); despliegue sobre FP8-block (`RedHatAI/Muse-Glimmer-30B-FP8-block`) |
| Idiomas soportados | en (inglés) |
| Licencia | muse-spark-open-and-apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica mediante QLoRA con Unsloth sobre el modelo base `unsloth/Muse-Glimmer-30B-unsloth-bnb-4bit`, que es Muse Glimmer 30B cuantizado a 4 bits con bitsandbytes. El LoRA tiene rango 16, alpha 16 y dropout 0, y se aplica a las capas de atención y MLP del modelo de lenguaje; las capas de visión del modelo base quedan congeladas. El entrenamiento usó adamw_8bit, learning rate 2e-4 con schedule coseno, warmup ratio 0,05, weight decay 0,01, 2 épocas (94 pasos), batch efectivo de 16 (2 por dispositivo x 8 de acumulación de gradientes), precisión bf16 y semilla 3407.

Los datos son 745 trazas de vetting con tool calling generadas por Muse Spark Open sobre objetos de interés TESS etiquetados, conservadas solo si alcanzaban el resultado de seguimiento y no citaban números inventados. El razonamiento de Spark Open se eliminó; se mantienen las llamadas a herramientas, las respuestas de las herramientas y el dossier final. Se usó `train_on_responses_only`: solo los turnos del asistente (llamadas a herramientas y dossier) contribuyen a la pérdida, mientras que el system prompt, la entrada del usuario y las respuestas de las herramientas están enmascarados. El checkpoint con mejor eval loss se conservó con early stopping de paciencia 3, aunque este nunca se activó porque la eval loss bajó en cada evaluación (de 0,6333 en el paso 11 a 0,5368 en el paso 94). La training loss pasó de 0,8973 (paso 5) a 0,5103 (paso 90), con media de 0,5694 y un tiempo de ejecución de 3.224 segundos en una H100.

## Capacidades

- Generación de texto en inglés con formato estructurado: emite un dossier JSON con `verdict`, `reasons`, `open_questions` y `public_summary` (máximo 3 frases en inglés llano).
- Tool calling acotado: puede invocar hasta cinco herramientas de medición (`centroid_all`, `stellar_radius`, `sector_depths_by_source`, `transit_depths`, `rotation`).
- Razonamiento multi-paso dentro de un flujo de vetting: encadena llamadas a herramientas antes de emitir el veredicto.
- Clasificación de señales en tres clases: `gate2` (un planeta es la mejor explicación), `reject` (eclipsing binary, dip en estrella vecina, variabilidad estelar o ruido) y `flag` (la evidencia no separa las hipótesis).
- Capacidad de visión heredada del modelo base, pero con las capas de visión congeladas durante el ajuste; no se documenta su uso en este adaptador.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documenta modo "thinking" ni etiquetas think en el adaptador; el razonamiento de Spark Open fue eliminado de los datos de entrenamiento.

## Casos de uso

- Vettting automatizado de candidatos TESS: el adaptador recibe un dip periódico y las comprobaciones de código ya ejecutadas, invoca herramientas de medición y devuelve un dossier JSON con veredicto y razones. Es el caso de uso principal y el único validado en la model card.
- Triaje previo al seguimiento espectroscópico: el veredicto `gate2` permite priorizar qué señales merecen tiempo de telescopio, mientras que `reject` descarta falsos positivos con una razón explícita.
- Integración en el agente Tessa: el endpoint OpenAI-compatible servido con vLLM sobre Modal permite sustituir o complementar el ranking XGBoost en el pipeline de vetting.
- Generación de resúmenes públicos: el campo `public_summary` (máximo 3 frases en inglés llano) puede alimentar comunicados o fichas divulgativas sobre candidatos, con la salvedad de que requiere revisión humana.
- Auditoría de decisiones: el campo `reasons` con `check`, `value` y `why` permite trazar por qué se aceptó o rechazó una señal, útil para reproducibilidad científica.
- Investigación sobre adaptación de dominio con datos sintéticos: el par dataset/adaptador publicado (con identificadores estelares anonimizados) sirve como caso de estudio de SFT con tool calling generado por otro modelo.
- Búsqueda de exoplanetas en enanas K y M cercanas: el flujo está diseñado específicamente para curvas de luz de TESS de este tipo de estrellas, donde los dips son pequeños y la variabilidad estelar es un confusor frecuente.

## Benchmarks y rendimiento

Los números proceden del README del repositorio Tessa y describen el sistema completo (Tessa con Glimmer v10 tomando la decisión, más las comprobaciones de código previas y un suelo de ranking XGBoost), no el adaptador aislado. Glimmer v10 y su suelo de ranking se congelaron sobre train y val antes de evaluarse en test.

Split de test retenido (297 planetas, 282 falsos positivos):

| Sistema | Planetas aceptados | Falsos positivos aceptados | Precisión |
|---|---|---|---|
| Tessa (Glimmer v10 decide) | 213 (72%) | 18 (6,4%) | 92% |
| XGBoost en lugar de Glimmer, corte ajustado en val | 211 (71%) | 10 (3,5%) | 95% |
| XGBoost con su corte de v9 (0,32) | 182 (61%) | 6 (2,1%) | 97% |

Sobre las 164 señales de test que también puntuó ExoMiner++ 2.0 de la NASA (70 planetas, 94 falsos positivos):

| Sistema | Planetas aceptados | Falsos positivos aceptados | Precisión |
|---|---|---|---|
| Tessa (Glimmer v10 decide) | 50 | 3 | 94% |
| XGBoost, corte fijado en dev | 55 | 4 | 93% |
| NASA ExoMiner++ 2.0 con umbral 0,5 | 55 | 7 | 89% |

En el survey, de las 432 señales que llegaron al vettedor, Glimmer v10 aceptó 115, y entre ellas están los siete candidatos finales de Tessa. Tres de esos siete quedan por debajo del corte 0,32 que XGBoost usaba por sí solo, de modo que XGBoost solo los habría descartado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 0,4 GB (pesos LoRA en safetensors); el coste real está en el modelo base de 30B.
- Entrenamiento: una H100 en Modal, con QLoRA a 4 bits, batch efectivo 16 y secuencia máxima de 9.000 tokens; el run completo tardó 3.224 segundos.
- Inferencia: el despliegue documentado usa vLLM sobre Modal con el build FP8 `RedHatAI/Muse-Glimmer-30B-FP8-block` y `--enable-lora --lora-modules glimmer-vetter-v10=/ft/glimmer-vetter-v10 --max-lora-rank 16`. No se especifica la VRAM exacta necesaria para el base en FP8.
- VRAM estimada: no disponible de forma explícita; para un modelo de 30B en FP8 el orden de magnitud ronda las decenas de GB, lo que en la práctica requiere GPU de centro de datos (A100 80 GB, H100) o múltiples GPU.
- GPU consumer: no se documenta que quepa en GPU de consumo; el base a 4 bits podría aproximarse en tarjetas de 24 GB solo con cuantizaciones más agresivas, pero no hay datos publicados.
- Opciones de despliegue: vLLM con soporte LoRA (documentado), endpoint OpenAI-compatible. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| glimmer-vetter-v10 (este) | 30B (base) + LoRA r16 | 9.000 tokens de secuencia en entrenamiento | Vetting de señales TESS con tool calling | muse-spark-open-and-apache-2.0 | Hugging Face, 14 descargas |
| Muse Glimmer 30B (base) | 30B | no disponible | Propósito general, multimodal | Apache 2.0 | Hugging Face (Unsloth, RedHatAI FP8) |
| ExoMiner++ 2.0 (NASA) | no disponible (modelo especializado, no LLM) | no aplica | Clasificación de señales TESS | no disponible | Referenciado en el README de Tessa |
| XGBoost (ranking del pipeline Tessa) | no disponible | no aplica | Ranking de candidatos | no disponible | Integrado en el repositorio Tessa |

La comparación relevante es frente a ExoMiner++ 2.0 y al propio XGBoost del pipeline: en el subconjunto de 164 señales, Tessa con Glimmer v10 logra 94% de precisión frente al 89% de ExoMiner++ 2.0 y al 93% de XGBoost, con más planetas aceptados (50 frente a 55 y 55) y menos falsos positivos (3 frente a 7 y 4). No se dispone de comparación con otros adaptadores LoRA de la misma categoría.

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente en inglés y para un dominio muy estrecho (vetting de señales TESS); no debe usarse como modelo de propósito general.
- Requiere el system prompt exacto con el que fue entrenado (`agent/prompts/vetting.v10.md` más la nota XGBoost `SCORE_NOTE` en `finetune/pilot.py`); usarlo con otro prompt degrada la fiabilidad.
- Los benchmarks publicados miden el sistema completo (Tessa con comprobaciones de código y suelo XGBoost), no el adaptador aislado; no deben atribuirse solo al modelo.
- Riesgo de alucinación: aunque los datos de entrenamiento se filtraron para excluir números inventados, el modelo puede emitir valores no respaldados por las herramientas; el dossier debe validarse en producción.
- Sesgos conocidos: no documentados en la información disponible; el dataset está anonimizado en identificadores estelares, pero se desconoce su composición demográfica o instrumental.
- Licencia: combina Muse Spark Open y Apache 2.0; es necesario revisar `LICENSE-MUSE-SPARK-OPEN.md` antes de un uso comercial, ya que las condiciones de la parte Muse Spark Open no se detallan en la información disponible.
- El modelo base se distribuye en 4 bits para entrenamiento y en FP8 para servicio; no hay garantías de equivalencia numérica entre ambas configuraciones.
- Trazas de entrenamiento generadas por otro modelo (Muse Spark Open): posible propagación de errores sistemáticos del generador.
- Ventana de 9.000 tokens en entrenamiento: trazas de vetting más largas pueden truncarse y producir dossiers incompletos.
- Solo 14 descargas y 0 likes en el momento de la ficha: ecosistema de validación muy limitado fuera del repositorio Tessa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rushi-brave/glimmer-vetter-v10
- Dataset de entrenamiento: https://huggingface.co/datasets/rushi-brave/tessa-glimmer-sft-v10
- Repositorio Tessa: https://github.com/Rishi943/tessa
- Modelo base (Unsloth, 4-bit): https://huggingface.co/unsloth/Muse-Glimmer-30B-unsloth-bnb-4bit
- Build FP8 usado en servicio: https://huggingface.co/RedHatAI/Muse-Glimmer-30B-FP8-block
- Licencia Muse Spark Open: https://huggingface.co/rushi-brave/glimmer-vetter-v10/blob/main/LICENSE-MUSE-SPARK-OPEN.md
