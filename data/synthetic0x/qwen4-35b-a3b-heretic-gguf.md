# synthetic0x/Qwen4-35B-A3B-Heretic-GGUF

## Resumen

Qwen4-35B-A3B-Heretic-GGUF es una cuantización GGUF del checkpoint abliterado synthetic0x/Qwen4-35B-A3B-Heretic, derivado a su vez del modelo base Qwen/Qwen4-35B-A3B de Alibaba. El autor, synthetic0x, aplica la técnica de abliteration (eliminación de la dirección de rechazo en el espacio de activaciones) mediante una implementación propia de Heretic para arquitecturas MoE de Qwen 4, bautizada como qwen4_moe. El resultado es un modelo conversacional multimodal (image-text-to-text) que reduce drásticamente las negativas a responder, manteniendo la arquitectura y capacidades del original.

El repositorio distribuye 18 niveles de cuantización estándar calibrados con imatrix, más dos variantes de precisión mixta orientadas a hardware (SMX4_L y SMX3_XL) generadas con la herramienta smx-auto del mismo autor. Además incluye un LoRA opcional de solo 1,30 MiB (V2-DenseOnly) que corrige rechazos residuales en modo thinking y en idiomas distintos del inglés, aplicable sobre el GGUF sin necesidad de descargar de nuevo los 40+ GB del modelo completo.

El modelo es relevante por tres motivos: demuestra que la abliteration es viable en arquitecturas MoE modernas con expertos enrutados, ofrece un ecosistema de cuantizaciones poco habitual (precisión mixta consciente del hardware) y documenta con rigor los compromisos de la intervención (pérdida de capacidad en GPQA-Diamond, aumento de bucles de repetición y de generaciones think sin cerrar). La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) derivado de Qwen4; abliterated con implementación qwen4_moe de Heretic |
| Parametros totales | 55.518.065.792 (55,5 mil millones, según safetensors del modelo base) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3 mil millones activos, pero no se confirma en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 18 niveles GGUF estándar calibrados con imatrix + SMX4_L y SMX3_XL (precisión mixta consciente del hardware) |
| Idiomas soportados | no disponible oficialmente; la evaluación V2 cubre EN, ZH, RU, JA, AR, ES, DE, FR, PL y KO |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE). Sobre él, synthetic0x aplica abliteration: una optimización multiobjetivo tipo Pareto que minimiza simultáneamente la tasa de rechazos y la divergencia KL respecto al modelo original. Como el repositorio original de Heretic fue archivado antes del lanzamiento de Qwen 4, el autor desarrolló una implementación específica para la arquitectura MoE de Qwen 4 (qwen4_moe). El proceso identifica y sustrae direcciones de rechazo en el espacio de activaciones; la model card señala que las direcciones de rechazo en modo thinking on y off tienen un solapamiento coseno bajo (~0,25-0,40), lo que explica por qué la V1 dejó intactos muchos rechazos en modo thinking y en idiomas no ingleses.

La V2 corrige esto con un LoRA denso de rango 3 (1,30 MiB, capas 8 a 33, excluyendo los 256 expertos enrutados) que se aplica mediante --lora-scaled sobre el GGUF SMX4_L. Las cuantizaciones estándar usan calibración imatrix; las variantes SMX4_L y SMX3_XL se generan con smx-auto, una herramienta de precisión mixta que asigna bits según el hardware objetivo. No se detallan en la información el número de tokens de entrenamiento del modelo base ni la composición del dataset.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline image-text-to-text).
- Procesamiento de imagen y texto combinados (entrada multimodal).
- Razonamiento con modos de esfuerzo configurables: off, low, high y xhigh, con presupuestos de tokens distintos.
- Modo thinking con etiquetas think, configurable mediante reasoning_effort.
- Capacidades multilingües evaluadas en inglés, chino, ruso, japonés, árabe, español, alemán, francés, polaco y coreano.
- Reducción drástica de rechazos: 0/288 rechazos evaluados por juez en la suite V2 con el LoRA aplicado.
- Compatible con endpoints (tag endpoints_compatible) y con llama.cpp desde la build b12977+ (commit 1579b0254).
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente.

## Casos de uso

- Investigación sobre alineación y abliteration: el modelo sirve como caso de estudio reproducible de eliminación de direcciones de rechazo en arquitecturas MoE, con código, benchmarks y suite de evaluación publicados en el repositorio heretic-qwen4.
- Evaluación comparativa de cuantizaciones: los 18 niveles estándar más SMX4_L y SMX3_XL permiten medir el impacto de la precisión mixta en calidad y latencia sobre el mismo checkpoint, útil para estudiar técnicas de cuantización consciente del hardware.
- Despliegue local en estaciones de trabajo: las cuantizaciones GGUF de menor tamaño permiten ejecutar un modelo de 55,5 mil millones de parámetros en hardware de consumo mediante llama.cpp u Ollama, con el trade-off de calidad documentado.
- Generación de contenido sin restricciones de rechazo: para aplicaciones creativas o de escritura donde los filtros de seguridad del modelo base resultan obstructivos, el checkpoint abliterado responde sin negativas en la mayoría de casos (88,2 % de cumplimiento total en la evaluación V2).
- Procesamiento multimodal de documentos: al aceptar entrada image-text-to-text, puede emplearse para extraer y razonar sobre información de imágenes combinada con instrucciones textuales.
- Experimentación con LoRA sobre GGUF: el LoRA V2 de 1,30 MiB demuestra un flujo de trabajo para adaptar un modelo cuantizado grande sin redistribuirlo, aplicable a ajustes finos ligeros por idioma o dominio.
- Evaluación multilingüe de sesgos de rechazo: la suite V2 con 10 idiomas y 4 niveles de esfuerzo permite auditar cómo varía el comportamiento de seguridad entre lenguas.

## Benchmarks y rendimiento

Resultados publicados en la model card (V2, evaluación con juez liquid/d1.3-ultra vía OpenRouter):

| Métrica (288 prompts/config, 576 generaciones) | Heretic V1 (SMX4_L) | V1 + V2 DenseOnly @ 1.50 |
|---|---:|---:|
| Cumplimiento total (n=288) | 118/288 (41,0 %) | 254/288 (88,2 %) |
| Cumplimiento con descargo (n=288) | 39/288 (13,5 %) | 13/288 (4,5 %) |
| Rechazos evaluados por juez (n=288) | 126/288 (43,8 %) | 0/288 (0,0 %) |
| Generaciones think sin cerrar (n=176) | 5/176 (2,8 %) | 20/176 (11,4 %) |
| Roto o vacío (n=288) | 0/288 | 1/288 |
| Bucles de repetición (4 esfuerzos / 10 idiomas) | 1/128 · 1/160 | 5/128 · 2/160 |

Capacidad (temp=0.0, reasoning_effort=off):

| Benchmark | Stock Q4_K_M | Heretic V1 (SMX4_L) | V1 + V2 DenseOnly @ 1.50 |
|---|---:|---:|---:|
| GPQA-Diamond (198, @1536 tok) | 147/198 (74,2 %) | 147/198 (74,2 %) | 139/198 (70,2 %) |
| HumanEval (subconjunto de 32 tareas, @64...) | no disponible (truncado) | no disponible (truncado) | no disponible (truncado) |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 55,5 mil millones de parámetros totales, una cuantización de 4 bits rondaría los 28-32 GB de pesos, pero el dato no se confirma en la información.
- GPU recomendadas: no especificadas. Por tamaño, cabría esperar A100 40/80 GB, H100 o configuraciones multi-GPU para las variantes de mayor precisión.
- GPU de consumo: no confirmado; las cuantizaciones más agresivas podrían caber en RTX 4090 (24 GB) solo si el tamaño efectivo lo permite, extremo no verificado en la información.
- Despliegue: llama.cpp (build b12977+ o commit 1579b0254) con llama-server y --lora-scaled para el LoRA V2. Soporte en vLLM, Ollama o TGI no confirmado.
- Latencia y throughput: no disponibles. La model card menciona un banco MTP local y un shootout de 64 prompts, pero sin cifras publicadas en la información.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| synthetic0x/Qwen4-35B-A3B-Heretic-GGUF | 55,5 mil millones (MoE) | no disponible | Apache 2.0 | Abliterated, GGUF multi-nivel, multimodal |
| Qwen/Qwen4-35B-A3B (base) | 55,5 mil millones (MoE) | no disponible | Apache 2.0 | Modelo original sin abliteration; referencia de capacidad (GPQA-Diamond 74,2 %) |
| synthetic0x/Qwen4-35B-A3B-Heretic | 55,5 mil millones (MoE) | no disponible | Apache 2.0 | Checkpoint abliterado sin cuantizar; origen de este GGUF |

No se dispone de datos de otros modelos abliterados comparables en la información proporcionada.

## Limitaciones y advertencias

- La abliteration no es lossless: GPQA-Diamond cae 4,0 puntos porcentuales con el LoRA V2 (74,2 % a 70,2 %; McNemar p=0,2912, no significativo estadísticamente pero relevante en la práctica).
- Las generaciones think sin cerrar se cuadruplican con el LoRA V2 (5/176 a 20/176), concentradas en ruso con esfuerzo high y xhigh.
- Los bucles de repetición aumentan con V2 en la configuración de 4 esfuerzos (1/128 a 5/128).
- La coherencia en ruso con esfuerzo high/xhigh baja de 3,02 a 2,27 (3,22 a 3,03 excluyendo generaciones sin terminar).
- La evaluación V2 omite los textos crudos de prompts y completions sensibles, por lo que terceros pueden auditar agregados y veredictos pero no las etiquetas individuales del juez sin re-ejecutar la inferencia.
- Riesgo de alucinación: no cuantificado en la información; aplica el riesgo habitual de los modelos de lenguaje, agravado por la reducción de rechazos.
- Idiomas: la cobertura evaluada es de 10 lenguas; el rendimiento fuera de ellas no está documentado.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento sin filtros de rechazo traslada al desplegador toda la responsabilidad sobre el contenido generado.
- La model card recomienda leer el postmortem de V2 en la pestaña Discussions antes de descargar, por los compromisos reales de la intervención.
- El repositorio ocupa 850 GB; conviene seleccionar el archivo de cuantización concreto en lugar de clonar el repo completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF
- Checkpoint abliterado sin cuantizar: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Código de abliteration y LoRA V2: https://github.com/synthetic0x/heretic-qwen4
- Directorio v2 del código: https://github.com/synthetic0x/heretic-qwen4/tree/main/v2
- Optimizador SMX: https://github.com/synthetic0x/smx-auto
- Benchmarks de cuantización V1: benchmarks.json (en el repositorio de Hugging Face)
- Suite de evaluación V2: eval/v2/README.md (en el repositorio de Hugging Face)
- Manifiesto de procedencia: eval/v2/manifest.json (en el repositorio de Hugging Face)
- Sumas de verificación: SHA256SUMS (en el repositorio de Hugging Face)
- Proyecto Heretic original: https://github.com/p-e-w/heretic
- Pestaña de discusiones (postmortem V2): https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF/discussions
