# shashankx86/Qwen4-35B-A3B-EXL3-v3-24GB-FORECASTER

## Resumen

Qwen4-35B-A3B-EXL3-v3-24GB-FORECASTER es un artefacto auxiliar publicado por el usuario shashankx86 para el motor de inferencia xxq. No es un modelo de lenguaje generativo, sino un predictor de enrutamiento de expertos (forecaster) que estima qué expertos de cada capa MoE va a activar un modelo concreto, Mia-AiLab/Qwen4-35B-A3B-EXL3-v3-24GB, durante las siguientes 64 etapas de decodificación.

Su función es alimentar únicamente la política de admisión de caché de expertos y el intercambio entre VRAM y RAM del motor xxq. Según la model card, los pesos del modelo objetivo, el enrutamiento y las salidas generadas no se modifican. El archivo pesa 5,25 MiB (5.504.983 bytes) y contiene 16 tensores en formato XXQF1 v2, con FP32 plano y checksum SHA-256 embebido.

Es relevante porque permite desplegar un MoE de 40 capas y 256 expertos en GPUs de 24 GB aplicando cuantización EXL3 y una gestión predictiva de la memoria de expertos. La pubicación es reciente (28 de diciembre de 2026), con 0 descargas y 0 likes, y está licenciada bajo MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictor de enrutamiento de expertos para un MoE (modelo objetivo Qwen4-35B-A3B: 40 capas, 256 expertos, top-8) |
| Parametros totales | No disponible (artefacto de 5,25 MiB con 16 tensores; el modelo objetivo es de 35B nominales) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (ventana de predicción de 64 pasos de decodificación) |
| Tipos de cuantizacion | FP32 plano en formato XXQF1 v2 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | XXQF1 v2 (archivo .xxqf1 con checksum SHA-256 embebido) |

## Arquitectura y entrenamiento

El artefacto implementa un predictor de series temporales sobre las decisiones de enrutamiento de un MoE. Según la model card, contiene 16 tensores con un contexto embebido de 64, un ancho de MLP de 64 y tres EMAs de topic. Produce puntuaciones para cuatro horizontes de predicción: +1 token, +2–4 tokens, +5–16 tokens y +17–64 tokens, con pesos por defecto de 1,0 / 0,25 / 0,05 / 0,0 para el score agregado.

El entrenamiento se realizó con la herramienta xxq-forecast, mediante preentrenamiento con prefill y cuatro rondas de ajuste fino en decodificación sobre trazas de enrutamiento y estados ocultos extraídas del checkpoint objetivo. La validación se hizo sobre un conjunto apartado de 16 prompts de 8 dominios, con BCE ponderada: 0,08222 (+1), 0,09869 (+2–4), 0,10872 (+5–16), 0,11710 (+17–64) y 0,09948 ponderada global. El modelo rechaza checkpoints con arquitectura distinta a la de Qwen4-35B-A3B.

## Capacidades

- Predicción de los expertos que activará cada capa MoE en los próximos 64 pasos de decodificación.
- Suministro de puntuaciones para la admisión de caché de expertos y el intercambio VRAM/RAM en el motor xxq.
- Soporte de cuatro horizontes de predicción con pesos configurables.
- Integración directa con xxq mediante el flag `--forecaster` o la variable de entorno `XXQ_FORECASTER`.
- Valores por defecto de margen de admisión: 0,15 con `--dflash2` y 0,06 en el resto de casos.
- No genera texto, no hace tool calling, no ejecuta agentes ni procesa modalidades adicionales.

## Casos de uso

- Despliegue de Qwen4-35B-A3B en GPU de 24 GB: el forecaster identifica con antelación los expertos que se van a usar, de modo que xxq precarga los expertos en VRAM y reduce los fallos de caché durante la generación.
- Inferencia interactiva con `--dflash2`: el margen de admisión de 0,15 permite anticipar la carga de expertos antes de cada paso y suavizar la latencia en conversaciones multi-turno.
- Servidores de inferencia con memoria dividida entre VRAM y RAM: las puntuaciones guían las políticas de swapping, lo que es útil cuando el modelo no cabe íntegro en la GPU.
- Evaluación de políticas de caché: los cuatro horizontes permiten comparar estrategias de admisión y medir el efecto sobre el throughput sin modificar los pesos del modelo.
- Reproducción de benchmarks del motor: el artefacto se usa junto al `BENCHMARK.md` de xxq para validar el rendimiento en distintos entornos de hardware.
- Experimentación con enrutamiento MoE: las trazas y predicciones pueden analizarse para estudiar la localidad temporal de los expertos en un MoE de 40 capas y 256 expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible, porque el artefacto no es un modelo generativo. La model card sí incluye validación del propio predictor:

| Horizonte | BCE de validación (menor es mejor) |
|---|---:|
| +1 token | 0,08222 |
| +2–4 tokens | 0,09869 |
| +5–16 tokens | 0,10872 |
| +17–64 tokens | 0,11710 |
| Ponderada global | 0,09948 |

La model card remite al `BENCHMARK.md` del repositorio xxq para los benchmarks del motor.

## Requisitos de hardware

- VRAM estimada para el forecaster: despreciable; el archivo ocupa 5,25 MiB en FP32.
- VRAM estimada para el modelo objetivo: el nombre del checkpoint indica una variante EXL3 de 24 GB, por lo que el despliegue previsto es una GPU de 24 GB.
- GPUs recomendadas para el modelo objetivo: no disponible en la información proporcionada.
- El forecaster cabe en cualquier GPU consumer; el modelo objetivo requiere una GPU con al menos 24 GB o memoria dividida con RAM.
- Opciones de despliegue: motor xxq, con `xxq serve --model ... --forecaster ...` o la variable `XXQ_FORECASTER`. Requiere una build con soporte XXQF1 v2 (commit `b253d0d` o posterior; no incluido en la release `v0.1.1`). Los valores por defecto recomendados de DFlash2 están en `abc934b` o posterior.
- Latencia y throughput estimados: no disponibles; la model card remite a `BENCHMARK.md` del repositorio xxq.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye artefactos comparables de predicción de enrutamiento MoE para el motor xxq ni resultados de rendimiento comparado con otras políticas de caché.

## Limitaciones y advertencias

- Está acoplado exclusivamente a Qwen4-35B-A3B; xxq rechaza checkpoints con arquitectura distinta.
- Requiere una versión de xxq con soporte XXQF1 v2; no funciona con la release `v0.1.1`.
- No modifica el enrutamiento ni las salidas del modelo, por lo que su beneficio depende por completo de la política de caché del motor.
- El horizonte +17–64 tiene mayor error (BCE 0,11710) y peso por defecto 0,0 en el score agregado; su utilidad práctica es menor.
- La validación se hizo sobre solo 16 prompts de 8 dominios; el poder estadístico es limitado.
- Licencia MIT que cubre el artefacto, pero el modelo objetivo es Apache-2.0 y pertenece al equipo Qwen; el autor declara no estar afiliado al equipo Qwen.
- No hay datos de idiomas, sesgos ni uso comercial más allá de la licencia MIT.
- Repositorio con 0 descargas y 0 likes y tamaño reportado de 0,0 GB: el artefacto es muy reciente y no cuenta con validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/shashankx86/Qwen4-35B-A3B-EXL3-v3-24GB-FORECASTER
- Modelo objetivo: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-v3-24GB
- Motor xxq: https://github.com/xxq-dev/xxq
- Herramienta de entrenamiento xxq-forecast: https://github.com/xxq-dev/xxq-forecast
- Benchmarks del motor: https://github.com/xxq-dev/xxq/blob/main/BENCHMARK.md
