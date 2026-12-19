# waitoumiu/BioInteract-Qwen3-8B-Affinity

## Resumen

BioInteract-Qwen3-8B-Affinity es un adaptador LoRA de investigación desarrollado por el usuario waitoumiu sobre el modelo base Qwen/Qwen3-8B. Su propósito es predecir la afinidad de interacción proteína-ARN a partir de pares de secuencias, generando una estimación numérica de pKd. El adaptador se publica como un repositorio PEFT independiente (0,1 GB) que debe cargarse por separado sobre el modelo base, sin apilarlo con otros adaptadores del mismo proyecto.

El modelo resuelve una tarea concreta de biología computacional: dado un par de secuencias (proteína y ARN), estimar su constante de afinidad en escala pKd. Se entrenó con un subconjunto de 1.709 pares de secuencias y se evaluó sobre 214 pares distintos en un conjunto de test reservado, obteniendo un MAE de 0,697 pKd y una correlación de Pearson de 0,721. Es relevante como ejemplo de adaptación de bajo coste (LoRA r=16) de un LLM generalista de 8B a una tarea científica de regresión numérica.

La ficha se basa únicamente en la información pública del repositorio; muchos campos estándar (licencia, idiomas, benchmarks generales) no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder Qwen3-8B |
| Parametros totales | No disponible (adaptador LoRA; base Qwen3-8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | No disponible (adaptador en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la model card indica "Private competition review copy. No additional redistribution license is granted here.") |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

Otros datos del adaptador: rango LoRA 16, alpha 32, dropout 0,05, proyecciones Q/K/V/O, learning rate 0,0001, entrenamiento en BF16, epoch seleccionada 3 de 3. SHA-256 del adaptador: `0b14877f9dcb18ae78fc6dfbe5996aca6cc53588cf6f943017847ab48df07ba2`.

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 y alpha 32 sobre las proyecciones de atención Q, K, V y O del modelo base Qwen/Qwen3-8B, con dropout de 0,05. El entrenamiento se realizó en precisión BF16 con un learning rate de 0,0001, usando Transformers 4.57.6 y PEFT 0.18.1. Se seleccionó la epoch 3 de 3 según el rendimiento en validación.

El conjunto de entrenamiento contiene 1.709 pares de secuencias proteína-ARN. La evaluación se realizó con decodificación greedy y con el modo de razonamiento desactivado (etiquetas think deshabilitadas). El split reserva combinaciones: 210 de los 214 casos de test comparten artículo fuente con el conjunto de entrenamiento y solo tres tienen ambas secuencias no vistas. No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Predicción de afinidad proteína-ARN: genera una estimación numérica de pKd a partir de un par de secuencias.
- Regresión numérica sobre texto estructurado (secuencias biológicas).
- Hereda las capacidades generales del modelo base Qwen3-8B (generación de texto, razonamiento, código), aunque el adaptador está especializado en la tarea de afinidad.
- Modo de razonamiento (thinking) del base: la evaluación se hizo con thinking desactivado; no se documenta el comportamiento con thinking activado.
- Soporte de tool calling / function calling: no documentado para el adaptador.
- Capacidades multilingües: no documentadas.

## Casos de uso

- Predicción de afinidad en cribado computacional: dado un par proteína-ARN candidato, el adaptador devuelve un pKd estimado que puede usarse para priorizar experimentos de laboratorio antes de ensayos húmedos.
- Análisis de variantes de secuencia: comparar el pKd predicho entre secuencias mutantes de una misma proteína o ARN para identificar residuos o regiones que afectan a la unión.
- Priorización en pipelines de diseño de ARN: integrar el adaptador como filtro de regresión dentro de un pipeline que genere candidatos y descarte los de baja afinidad predicha.
- Investigación en interacciones proteína-ARN: usar el modelo como baseline reproducible (MAE 0,697 pKd) en estudios comparativos de métodos de predicción.
- Prototipado académico de adaptación LoRA: servir como referencia de cómo adaptar un LLM de 8B a una tarea científica de regresión con un adaptador de 0,1 GB.
- Exploración de combinaciones de secuencias: evaluar pares que compartan artículo fuente con el entrenamiento, donde el rendimiento está establecido, para tareas de anotación interna.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test reservado (214 pares distintos):

| Metrica | Valor |
|---|---|
| MAE | 0,697 pKd |
| RMSE | 0,885 |
| Pearson r | 0,721 |
| Spearman rho | 0,709 |
| MAE de la media de entrenamiento (baseline) | 0,965 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El adaptador ocupa 0,1 GB; el requisito real depende del modelo base Qwen3-8B (no especificado en la ficha).
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible (depende del base Qwen3-8B y de la cuantización elegida, no documentada).
- Opciones de despliegue: carga mediante PEFT sobre Qwen/Qwen3-8B; no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores LoRA para predicción de afinidad proteína-ARN) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Generalización limitada: 210 de los 214 casos de test comparten artículo fuente con el entrenamiento y solo tres tienen ambas secuencias no vistas; el rendimiento en proteínas o artículos no relacionados no está establecido.
- Sesgo de split: el modelo puede sobreestimar su rendimiento en combinaciones cercanas a las del entrenamiento.
- Riesgo de alucinación numérica: al ser un LLM que genera un número, puede producir estimaciones plausibles pero incorrectas fuera de la distribución de entrenamiento.
- Licencia: la model card indica "Private competition review copy. No additional redistribution license is granted here."; no se concede licencia de redistribución adicional y no se especifica licencia de uso comercial.
- No se documentan idiomas soportados ni longitud de contexto del adaptador.
- No se documenta el comportamiento con el modo de razonamiento (thinking) activado; la evaluación se hizo con thinking desactivado y decodificación greedy.
- El adaptador no debe apilarse con los otros adaptadores del mismo proyecto.
- No se documentan requisitos de hardware ni opciones de despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/waitoumiu/BioInteract-Qwen3-8B-Affinity
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
