# queelius/muse-glimmer-30b-self-rpsdg-grpo

## Resumen

`queelius/muse-glimmer-30b-self-rpsdg-grpo` es un ajuste fino (fine-tune) del modelo base `meta-models/Muse-Glimmer-30B`, desarrollado por Alexander Richard Towell (queelius) en el contexto de la competición White Circle Halo. El modelo está especializado en dos tareas concretas: cálculo simbólico (resolución de integrales a partir de su derivada) y razonamiento abductivo aplicado a diagnóstico de circuitos (identificación de fallos a partir de pruebas). Se entrenó con el framework Halo 1.3.0 combinando supervisión con ejemplos generados y GRPO offline sobre respuestas muestreadas del propio modelo.

La relevancia del modelo radica en su metodología: el autor genera problemas de integración derivando funciones conocidas y pide al modelo que trabaje hacia atrás, verificando la respuesta mediante diferenciación. Este enfoque de "generación inversa" permite construir datos de entrenamiento con verificación automática y exacta. El checkpoint final es el resultado de fusionar el checkpoint 142 del entrenamiento, con 6.400 respuestas muestreadas, 373 grupos distintos y 616 filas de resampling con 4.862 respuestas, aplicando GRPO offline con rango 64 y peso KL de 0,04.

El modelo se publica bajo licencia Apache 2.0 (heredada del base), con pesos en formato safetensors y compatibilidad con transformers y endpoints. El tamaño del repositorio es de 121,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura del base Muse-Glimmer-30B; detalles específicos no disponibles) |
| Parametros totales | 30B (según denominación del modelo base; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluación usa ventanas de 1.600 y 4.096 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-models/Muse-Glimmer-30B` (revisión `1297fd7dfe`) y se ajusta mediante el framework White Circle Halo 1.3.0. La arquitectura subyacente es la del modelo base, un transformer de 30.000 millones de parámetros; la model card no detalla innovaciones arquitectónicas específicas del base (tipo de atención, uso de MoE, etc.).

El entrenamiento combina dos fases. Primero, supervisión con 1.000 ejemplos de circuitos, 705 integrales, 180 ejemplos de formato y 499 turnos de UltraChat como replay general. Después, GRPO offline: se muestrearon 6.400 respuestas del checkpoint 142, se retuvieron 373 grupos distintos y el resampling produjo 616 filas con 4.862 respuestas. El GRPO offline usó rango 64 y peso KL de 0,04. La metodología de generación de datos se basa en el trabajo de Towell sobre generación inversa: se deriva una función conocida, se pide al modelo la integral y se verifica diferenciando la respuesta, lo que permite una comprobación simbólica exacta sin anotación humana.

## Capacidades

- Generación de texto conversacional en el pipeline `text-generation`.
- Cálculo simbólico: resolución de integrales a partir de su derivada (tarea principal de entrenamiento).
- Razonamiento abductivo: diagnóstico de circuitos e identificación de listas de fallos posibles.
- Razonamiento multi-paso con demostraciones completas de circuitos (proofs).
- Capacidad de seguir instrucciones por paso en tareas de demostración.
- Soporte multilingüe: no disponible (no se declaran idiomas).
- Tool calling / function calling: no disponible.
- Capacidades de visión: no disponible (aunque el tag `image-text-to-text` aparece en los metadatos de Hugging Face, la model card no describe capacidades de visión).
- Modo "thinking": no disponible.

## Casos de uso

- Resolución automática de integrales simbólicas: dado un integrando, el modelo produce la antiderivada; la corrección se verifica diferenciando el resultado. Adecuado porque el entrenamiento se diseñó específicamente con verificación simbólica exacta.
- Diagnóstico de fallos en circuitos: a partir de pruebas y especificaciones, el modelo genera listas de fallos posibles y demostraciones de correctitud. Útil en entornos de verificación formal y análisis de circuitos.
- Generación de problemas de cálculo con respuesta verificable: el pipeline de generación inversa permite crear bancos de ejercicios con solución automática, útil para plataformas educativas.
- Evaluación de razonamiento simbólico en investigación: el modelo sirve como referencia para medir capacidades de cálculo simbólico y razonamiento abductivo frente al base.
- Asistente de depuración de circuitos en flujos de diseño: puede integrarse en pipelines que requieran generar hipótesis de fallo a partir de trazas de prueba.
- Replay conversacional general: el entrenamiento incluye turnos de UltraChat, por lo que el modelo mantiene cierta capacidad conversacional para tareas generales, aunque no es su especialidad.
- Benchmark de métodos de RL sobre modelos de 30B: el checkpoint y la receta (GRPO offline, rango 64, KL 0,04) son reproducibles y sirven como referencia metodológica.

## Benchmarks y rendimiento

| Prueba | Base | Entrenado |
|---|---:|---:|
| Integrales nuevas resueltas (follow-up) | 354 / 480 | 390 / 480 |
| Verificación numérica de las anteriores | 351 | 387 |
| Test principal Halo (420 integrales + 450 circuitos) | 282 / 870 | 528 / 870 |
| Demostraciones completas de circuitos (4.096 tokens) | 103 / 450 | 220 / 450 |
| Listas correctas de fallos posibles (4.096 tokens) | 430 | 338 |
| Demostraciones con instrucciones por paso | 379 | 223 |

Notas de la evaluación: las integrales más difíciles no mostraron mejora. A 1.600 tokens el modelo original agotaba el espacio en 437 circuitos. Se excluyeron dos integrales que coincidían con ejemplos de entrenamiento salvo por un factor constante. Los resultados del seed 999 reutilizan ejemplos de cálculo.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El tamaño del repositorio (121,4 GB) sugiere pesos en precisión alta (probablemente bf16/fp16 para 30B), pero no se confirma el formato exacto ni la cuantización.
- GPU recomendadas: la evaluación oficial se ejecutó con vLLM sobre una NVIDIA H200.
- Cabe en GPU consumer: no disponible (no se especifican cuantizaciones ni requisitos mínimos).
- Opciones de despliegue: vLLM (imagen Halo 1.3.0, rama `work`), transformers (librería declarada), endpoints compatibles.
- Latencia y throughput: no disponibles. La evaluación usó concurrencia 96 con `VLLM_USE_FLASHINFER_SAMPLER=0` y `OMP_NUM_THREADS=4`.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La única comparación directa es contra el modelo base `meta-models/Muse-Glimmer-30B`:

| Modelo | Parametros | Contexto | Licencia | Rendimiento (test principal Halo) |
|---|---|---|---|---|
| Muse-Glimmer-30B (base) | 30B | no disponible | Apache 2.0 | 282 / 870 |
| muse-glimmer-30b-self-rpsdg-grpo | 30B | no disponible | Apache 2.0 | 528 / 870 |

## Limitaciones y advertencias

- Las integrales más difíciles no mejoraron con el entrenamiento; el modelo sigue fallando en los casos de mayor complejidad.
- El rendimiento en listas de fallos posibles de circuitos empeoró (de 430 a 338) y las demostraciones con instrucciones por paso también bajaron (de 379 a 223), lo que indica un posible trade-off del ajuste.
- Riesgo de alucinación: no disponible de forma explícita, pero el modelo es un fine-tune de 30B sin datos de calibración publicados.
- Idiomas soportados no declarados; no se garantiza cobertura multilingüe.
- Licencia Apache 2.0 heredada del base, pero la model card menciona que la política de uso de Meta acompaña la release; conviene revisar ambas antes de uso comercial.
- El modelo está orientado a tareas muy específicas (cálculo simbólico y diagnóstico de circuitos); su uso como asistente general no está validado.
- Los resultados de evaluación provienen de un conjunto generado por el propio autor, con posible solapamiento con datos de entrenamiento (se excluyeron dos integrales por coincidencia).
- El tag `image-text-to-text` en los metadatos no está respaldado por la model card; no asumir capacidades de visión.
- El tamaño de parámetros (30B) no está verificado según el aviso de Hugging Face; no inferir VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/queelius/muse-glimmer-30b-self-rpsdg-grpo
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Dataset de entrenamiento: https://huggingface.co/datasets/queelius/self-rpsdg-muse-glimmer-30b
- Writeup: https://huggingface.co/spaces/queelius/muse-proof-and-calculus
- Código (rama work/rpsdg): https://github.com/queelius/halo/tree/work/rpsdg
- Receta de entrenamiento: https://github.com/queelius/halo/blob/work/rpsdg/configs/offline_grpo_aws_retrain.yaml
- Manifiesto de submission: https://github.com/queelius/halo/blob/work/competition/submission.yaml
- Instrucciones de reproducción: https://github.com/queelius/halo/blob/work/competition/SUBMISSION.md
- Framework Halo 1.3.0: https://github.com/whitecircle/halo/tree/d18283633f241412d888c2d9a3c3858698be38bd
- Trabajo de Towell sobre generación inversa: https://doi.org/10.5281/zenodo.24990069
- UltraChat: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Política de uso del base: https://huggingface.co/meta-models/Muse-Glimmer-30B/blob/1297fd7dfeac4598948a5d15886968435c81c2b7/USAGE_POLICY.md
