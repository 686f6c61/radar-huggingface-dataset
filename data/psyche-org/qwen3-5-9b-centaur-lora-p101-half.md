# psyche-org/qwen3.5-9b-centaur-lora-p101-half

## Resumen

`psyche-org/qwen3.5-9b-centaur-lora-p101-half` es un adaptador LoRA (PEFT) sobre el modelo base `Qwen/Qwen3.5-9B-Base`, desarrollado por la organización `psyche-org`. El adaptador está entrenado durante una época sobre el conjunto de datos `psyche-org/centaur-psych-101-size-half-studies-full-sessions`, compuesto por 91.126 transcripciones de experimentos de comportamiento, con el objetivo de predecir respuestas humanas en dichos experimentos.

La tarea de entrenamiento no es chat genérico: las respuestas humanas se marcan en el texto con la etiqueta `<<response>>` y la pérdida se calcula únicamente sobre los tokens de respuesta. Forma parte de una curva de escalado en la que la misma receta se aplica a conjuntos de entrenamiento anidados (R1, R2 y R3) y a varios tamaños de modelo.

El adaptador se publica junto con snapshots intermedios de los pesos (desde 5M hasta 500M de tokens de entrenamiento), lo que permite analizar la evolución del ajuste a lo largo del entrenamiento. El repositorio ocupa 2,6 GB y se distribuye en formato PEFT/safetensors con la librería `peft`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformador causal `Qwen/Qwen3.5-9B-Base` |
| Parametros totales | No disponible (adaptador LoRA, rango 64 sobre 10 tipos de modulo; el base tiene 9B segun su nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 131.072 tokens por transcripcion durante el entrenamiento |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | PEFT / safetensors (libreria `peft`) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 64, alfa 64, con rsLoRA activado, dropout 0 y 10 tipos de módulos objetivo sobre el modelo base `Qwen/Qwen3.5-9B-Base` (revisión `68c46c4b3498877f3ef123c856ecfde50c39f404`). El entrenamiento se realizó durante una época sobre el dataset `psyche-org/centaur-psych-101-size-half-studies-full-sessions` (revisión `7644bf2d679d8cf94dfb16ada0578d76b62600e9`), con 91.126 transcripciones.

Se ejecutaron 2.848 pasos de optimizador con acumulación de gradiente de 32 y micro-batch de 1, tasa de aprendizaje 5e-05 con schedule lineal y 143 pasos de warm-up, semilla 3407 y normalización de pérdida por paso. En total se procesaron 542.934.789 tokens de entrenamiento, de los cuales 13.873.201 corresponden a tokens de respuesta y 10.413.889 a respuestas individuales. La pérdida se calcula solo sobre los tokens marcados con `<<response>>`. El registro completo de la ejecución está en `training-manifest.json` y `train-audit.json`.

## Capacidades

- Predicción de respuestas humanas en experimentos conductuales, marcando las respuestas con la etiqueta `<<response>>`.
- Generación de texto condicionada por transcripciones largas, con contexto de hasta 131.072 tokens.
- Modelado de sesiones completas de experimentos de psicología conductual.
- Fine-tuning de bajo coste mediante PEFT sobre el modelo base Qwen3.5-9B-Base.
- Disponibilidad de snapshots intermedios (5M, 10M, 20M, 50M, 100M, 200M, 500M tokens) para estudiar la evolución del ajuste.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Simulación de participantes en experimentos conductuales: el adaptador predice respuestas humanas a partir de transcripciones de sesiones, útil para pre-testear diseños experimentales antes de reclutar sujetos.
- Investigación en psicología computacional: permite comparar trayectorias de aprendizaje con los snapshots para analizar cómo el modelo captura patrones de respuesta a lo largo del entrenamiento.
- Generación de datos sintéticos de comportamiento: los investigadores pueden usar las respuestas generadas para ampliar muestras o calibrar modelos estadísticos previos.
- Reproducción y auditoría de experimentos: los metadatos de entrenamiento (`training-manifest.json`, `train-audit.json`) facilitan la trazabilidad, útil en estudios que exigen reproducibilidad.
- Análisis de longitud y composición de respuestas: al modelar transcripciones largas (hasta 131.072 tokens), el adaptador puede evaluar sesiones completas en lugar de turnos aislados.
- Evaluación de encuadres experimentales: comparando respuestas simuladas entre variantes de un mismo protocolo para detectar efectos del diseño antes de ejecutarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador en sí es pequeño (repositorio de 2,6 GB en peft/safetensors), pero requiere cargar el modelo base Qwen3.5-9B-Base junto con él; la VRAM total depende del modelo base y de la cuantización, no disponible.
- GPU recomendadas: no disponibles para este adaptador. El modelo base de 9B sugiere GPU de gama alta (A100/H100 o equivalentes) para contexto completo de 131.072 tokens.
- Uso en GPU de consumo: depende del modelo base y de la cuantización aplicada; no hay datos específicos.
- Despliegue: a través de `transformers` y `peft` con `PeftModel.from_pretrained`; no se documentan integraciones con vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. El caso más próximo sería la propia serie de escalado del mismo autor (mismos datos en conjuntos anidados R1, R2 y R3 y varios tamaños de modelo), cuyos detalles concretos no figuran en la ficha. No disponible.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial sin confirmar los términos del modelo base y del adaptador.
- Idioma no documentado: el adaptador se entrenó sobre transcripciones del dataset indicado; no hay información sobre cobertura multilingüe.
- Sesgos: al entrenarse sobre experimentos conductuales concretos, puede reproducir sesgos de la muestra del dataset (sin datos sobre su composición).
- Riesgo de alucinación en respuestas generadas fuera del dominio de los experimentos de comportamiento.
- Limitación de contexto: la ventana se limitó a 131.072 tokens durante el entrenamiento; entradas más largas requieren gestión específica.
- Es un adaptador PEFT, no un modelo autónomo: debe combinarse con `Qwen/Qwen3.5-9B-Base` en la revisión fijada.
- Los snapshots intermedios pueden no estar disponibles o requerir la subcarpeta correspondiente en `PeftModel.from_pretrained`.
- No se documenta ningún protocolo de evaluación cuantitativo; su idoneidad en producción debe validarse de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/psyche-org/qwen3.5-9b-centaur-lora-p101-half
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base (revisión `68c46c4b3498877f3ef123c856ecfde50c39f404`)
- Dataset de entrenamiento: https://huggingface.co/datasets/psyche-org/centaur-psych-101-size-half-studies-full-sessions (revisión `7644bf2d679d8cf94dfb16ada0578d76b62600e9`)
- Referencia bibliográfica citada en la búsqueda web: https://fr.wikipedia.org/wiki/Psych%C3%A9_(mythologie)
- British Museum (fuente de la búsqueda web): https://www.britishmuseum.org/
