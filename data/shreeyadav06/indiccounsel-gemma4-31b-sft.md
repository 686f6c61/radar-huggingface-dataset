# shreeyadav06/IndicCounsel-Gemma4-31B-SFT

## Resumen

IndicCounsel-Gemma4-31B-SFT es un ajuste fino supervisado (SFT) de `google/gemma-4-31B-it`, desarrollado por el usuario `shreeyadav06` en el marco de un proyecto llamado IndicCounsel / SeatSathi orientado a orientación sobre admisiones universitarias en India. El modelo base es Gemma 4 de 31.000 millones de parámetros, y el ajuste se realizó a parámetros completos durante 2 épocas con una tasa de aprendizaje de 3e-6 y tamaño de lote de 8, sobre un conjunto de datos compuesto por 1.500 filas verificadas, 12.000 filas de dominio y 10.000 filas de aumento general generadas con AutoScientist.

Es relevante ahora porque el repositorio se publica como **archivo de metadatos únicamente**: la model card advierte explícitamente de que no se alojan los shards `.safetensors` completos (aproximadamente 62 GB) porque la subida desde Colab falló por tiempo de espera. El autor redirige a un adaptador LoRA ejecutable (`shreeyadav06/IndicCounsel-Gemma4-31B-LoRA`) y a un conjunto de datos público (`shreeyadav06/IndicCounsel-Data`). Por tanto, esta ficha describe un artefacto de trazabilidad de entrenamiento, no un modelo descargable e inferible.

El ajuste reporta una tasa de victoria del 73,96 % en cuatro iteraciones de AutoScientist sobre `v3_indic_counsel_sft_1500.jsonl`. El modelo cubre ocho idiomas: inglés, hindi, kannada, tamil, telugu, maratí, bengalí y malayalam.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de `google/gemma-4-31B-it`); detalles internos no disponibles |
| Parametros totales | 31.000 millones (modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en este repositorio; el adaptador LoRA asociado se verificó en 4 bits sobre Kaggle GPU T4 x2 |
| Idiomas soportados | en, hi, kn, ta, te, mr, bn, ml |
| Licencia | apache-2.0 |
| Formato de pesos | No se alojan pesos. El repositorio contiene solo metadatos de configuración y tokenizador; el adaptador LoRA asociado usa `adapter_model.safetensors` |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a `google/gemma-4-31B-it`, un transformer de 31.000 millones de parámetros con ajuste de instrucciones. La model card no detalla la composición interna (número de capas, dimensión de atención, mecanismo de atención, uso de MoE o de atención lineal), por lo que esos datos figuran como no disponibles.

El entrenamiento documentado es un ajuste fino supervisado a parámetros completos (`Full SFT`) con `n_epochs=2.0`, `lr=3e-6` y `batch_size=8`, ejecutado bajo el identificador de ejecución AutoScientist `d7264e8f-99f2-4b6c-a3ac-d467e488cce2`. El conjunto de datos fue `v3_indic_counsel_sft_1500.jsonl`, con 1.500 filas verificadas mediante un proceso denominado "Blueprint", más 12.000 filas de dominio y 10.000 filas de aumento general generadas por AutoScientist. El resultado reportado por el autor es una tasa de victoria del 73,96 % en 4 de 4 iteraciones de AutoScientist. No se documenta el número total de tokens de entrenamiento, la composición por idioma del dataset ni si hubo etapas de RLHF o DPO posteriores al SFT.

## Capacidades

- Generación de texto y respuesta a instrucciones en ocho idiomas (inglés, hindi, kannada, tamil, telugu, maratí, bengalí y malayalam).
- Orientación sobre admisiones universitarias en India (dominio específico del ajuste, según las etiquetas `college-admissions` y `seatsathi`).
- Ajuste de instrucciones heredado del modelo base `gemma-4-31B-it`.
- Capacidades de razonamiento, código, matemáticas y visión: no disponibles en la información proporcionada para este ajuste.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento (etiquetas think): no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- **Orientación sobre admisiones universitarias en India**: el ajuste está diseñado específicamente para responder consultas sobre procesos de admisión, requisitos y plazos, aprovechando las 1.500 filas verificadas del dominio y las 12.000 filas de contexto adicional. Es el caso de uso principal declarado por el autor.
- **Atención multilingüe a estudiantes**: al cubrir hindi, kannada, tamil, telugu, maratí, bengalí y malayalam además del inglés, el modelo puede atender consultas en la lengua regional del solicitante, algo relevante en un país con alta diversidad lingüística.
- **Evaluación de calidad de ajustes SFT**: el repositorio sirve como registro reproducible de una ejecución AutoScientist con métricas concretas (73,96 % de tasa de victoria, 4 iteraciones), útil para investigadores que quieran replicar o auditar el pipeline.
- **Punto de partida para adaptadores LoRA**: dado que los pesos completos no se alojan, el caso práctico inmediato es descargar y ejecutar el adaptador `IndicCounsel-Gemma4-31B-LoRA` sobre el modelo base, por ejemplo en Kaggle GPU T4 x2 en 4 bits con el script `scripts/kaggle_eval_lora.py`.
- **Generación de conjuntos de datos sintéticos de dominio**: el pipeline descrito (Blueprint + AutoScientist) puede reutilizarse para construir datasets de orientación académica en otros idiomas o regiones.
- **Investigación sobre ajuste completo de modelos de 31B**: el registro de hiperparámetros (2 épocas, lr 3e-6, batch 8) y el aviso sobre el fallo de subida de 62 GB desde Colab documentan un caso real de ingeniería de entrenamiento y distribución de pesos.
- **Auditoría de licencias y trazabilidad**: al declarar `base_model: google/gemma-4-31B-it` y licencia `apache-2.0`, el repositorio permite verificar la cadena de derivación del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es la tasa de victoria del 73,96 % en 4 iteraciones de AutoScientist sobre `v3_indic_counsel_sft_1500.jsonl`, que no es un benchmark estándar (MMLU, HumanEval, GSM8K) y no permite comparación directa con otros modelos.

## Requisitos de hardware

- **VRAM estimada**: no disponible en la información proporcionada. Como referencia del modelo base de 31.000 millones de parámetros, la inferencia en 4 bits requiere del orden de 18-20 GB de VRAM, pero este dato no está confirmado en la documentación del repositorio.
- **GPU recomendadas**: no disponibles. El autor verificó el adaptador LoRA en 4 bits sobre Kaggle `GPU T4 x2`.
- **Cabe en GPU de consumo**: no confirmado. Una GPU de 24 GB como la RTX 4090 podría alojar el modelo base en cuantización de 4 bits, pero no hay verificación en la información disponible.
- **Opciones de despliegue**: el autor proporciona un script de evaluación para el adaptador LoRA (`scripts/kaggle_eval_lora.py --limit 40 --out lora_eval.jsonl`) ejecutable en Kaggle T4 x2. No se documentan configuraciones para vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros modelos de orientación académica ni con otros ajustes de Gemma 4 de 31B. Como referencia estructural, el único punto de comparación explícito es el propio modelo base `google/gemma-4-31B-it`, del que este repositorio es un ajuste fino supervisado.

## Limitaciones y advertencias

- **No contiene pesos**: el repositorio aloja solo metadatos de configuración y tokenizador. Los shards `.safetensors` de aproximadamente 62 GB no están disponibles porque la subida desde Colab falló por tiempo de espera (`ReadError`) antes de un bloqueo accidental de la cuenta Adaption el 13 de diciembre de 2026. No es posible ejecutar inferencia con este repositorio tal cual.
- **Dependencia de un adaptador externo**: el uso práctico requiere descargar `shreeyadav06/IndicCounsel-Gemma4-31B-LoRA` y el modelo base `google/gemma-4-31B-it`.
- **Sesgos conocidos**: no documentados. Al tratarse de un ajuste sobre datos de admisiones universitarias en India, es esperable un sesgo hacia ese dominio y hacia las instituciones cubiertas en el dataset, pero no hay análisis publicado.
- **Riesgo de alucinación**: no evaluado en la información disponible. En un dominio normativo como las admisiones universitarias, las respuestas inventadas sobre plazos o requisitos serían especialmente problemáticas.
- **Limitaciones de contexto e idioma**: la longitud de contexto no está documentada. El modelo declara ocho idiomas, pero no se especifica el nivel de competencia por idioma ni la composición lingüística del dataset de ajuste.
- **Licencia**: el repositorio declara `apache-2.0`, pero el modelo base es `google/gemma-4-31B-it`, sujeto a los términos de licencia de Gemma. Conviene verificar la compatibilidad de la licencia declarada con la del modelo base antes de uso comercial.
- **Madurez del artefacto**: 28 descargas, 0 likes y una model card centrada en el aviso de archivado. No hay evidencia de validación independiente ni de uso en producción.
- **Trazabilidad del resultado**: la tasa de victoria del 73,96 % proviene de AutoScientist, una métrica interna del pipeline del autor, no de un benchmark público reproducible de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shreeyadav06/IndicCounsel-Gemma4-31B-SFT
- Adaptador LoRA ejecutable: https://huggingface.co/shreeyadav06/IndicCounsel-Gemma4-31B-LoRA
- Conjunto de datos y benchmark: https://huggingface.co/datasets/shreeyadav06/IndicCounsel-Data
- Repositorio de código y reproducción: https://github.com/shreeyadav06/IndicCounsel-LLM
- Modelo base: `google/gemma-4-31B-it` (referenciado en la model card; sin URL explícita en la información proporcionada)
