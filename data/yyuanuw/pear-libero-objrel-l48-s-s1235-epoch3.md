# yyuanuw/PEAR-LIBERO-objrel-L48-S-s1235-epoch3

## Resumen

PEAR-LIBERO-objrel-L48-S-s1235-epoch3 es un checkpoint de investigación publicado en Hugging Face por el usuario `yyuanuw`, correspondiente a la ejecución `objrelsuccL48_s1235` (época 3) de una política PEAR entrenada sobre el benchmark de robótica manipulativa LIBERO, con pérdidas de predicción de observación y *rejection sampling*. El modelo se apoya en la arquitectura `qwen3_5` según los metadatos del Hub y exporta pesos en formato safetensors con 27.356.728.560 parámetros totales, lo que lo sitúa en la clase de modelos de ~27B.

No es un modelo de propósito general: es un *policy checkpoint* pensado para evaluarse con el arnés PEAR en los entornos LIBERO-Plus/PRO (configuración ext3500_p3k) y a bajo esfuerzo de razonamiento. Solo contiene pesos (sin estado del optimizador), por lo que no permite reanudar el entrenamiento sin reconstruir el estado completo.

Su relevancia es acotada pero clara para la comunidad de robótica y agentes encarnados: los checkpoints de políticas sobre LIBERO basados en modelos lingüísticos grandes son escasos y permiten reproducir experimentos de aprendizaje por imitación con predicción de observaciones. El autor advierte que es un artefacto de investigación, sin licencia ni idiomas declarados en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en `qwen3_5` (según tag del Hub); política para LIBERO con pérdidas de predicción de observación |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (solo pesos, sin estado del optimizador) |

## Arquitectura y entrenamiento

La model card identifica el checkpoint como un export de Hugging Face de la ejecución `objrelsuccL48_s1235`, época 3. El nombre sugiere una configuración con 48 capas (`L48`) y variante `S`, aunque el autor no documenta el significado exacto de esas etiquetas. La arquitectura base indicada en los tags del Hub es `qwen3_5`, y el modelo se enmarca en PEAR LIBERO, una política fine-tuned con pérdidas de predicción de observación y *rejection sampling*.

No se aportan en la información disponible datos sobre volumen de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas específicas. La única indicación de uso es la recomendación de evaluar con el arnés PEAR a bajo esfuerzo de razonamiento sobre LIBERO-Plus/PRO (ext3500_p3k). El repo ocupa 54,7 GB para 27.356.728.560 parámetros, consistente con pesos en precisión de 16 bits (unos 54,7 GB de tensores), sin cuantizaciones publicadas.

## Capacidades

- Inferencia de políticas para tareas de manipulación robótica en los entornos LIBERO (LIBERO-Plus/PRO), orientada a la ejecución de acciones a partir de observaciones.
- Entrenamiento específico con pérdidas de predicción de observación, lo que añade un objetivo auxiliar sobre el estado futuro de la escena.
- *Rejection sampling* aplicado durante el ajuste como parte del pipeline PEAR.
- Evaluación prevista a bajo esfuerzo de razonamiento, lo que sugiere soporte para las etiquetas think del modelo base, aunque el autor no lo detalla.
- Capacidades de chat, generación de texto general, *tool calling*, multilingüismo, visión o audio: no disponibles en la información proporcionada; se trata de un checkpoint especializado en política, no de un modelo instructivo genérico.

## Casos de uso

- Replicación de experimentos LIBERO: cargar el checkpoint y ejecutar el arnés PEAR sobre la suite LIBERO-Plus/PRO (ext3500_p3k) para obtener métricas comparables con el run `objrelsuccL48_s1235` en época 3.
- Investigación en aprendizaje por imitación con predicción de observaciones: emplear el checkpoint como punto de partida para ablaciones sobre pérdidas auxiliares de predicción del estado de la escena.
- Evaluación de *rejection sampling* en políticas robóticas: comparar la política resultante frente a variantes sin *rejection sampling* en las mismas tareas de manipulación.
- Estudios de escalado de capas en políticas basadas en LLM: con 48 capas y ~27B parámetros, sirve para analizar el efecto del tamaño en tareas objeto-relación (`objrel`).
- Base para *fine-tuning* posterior en dominios robóticos cercanos: al exportar solo pesos, permite continuar el ajuste con otro optimizador o esquema de pérdidas.
- Generación de trayectorias candidatas para análisis cualitativo: inspeccionar la política en episodios cortos de LIBERO a bajo esfuerzo de razonamiento para depurar modos de fallo antes de distribuir inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~55 GB en FP16/BF16 (27,36B parámetros); no se publican cuantizaciones oficiales del checkpoint.
- GPU recomendadas: A100 80GB o H100 80GB para cargar el modelo en precisión completa; H200 o configuraciones multi-GPU para mayor margen de memoria.
- Cabe en GPU de consumo (RTX 4090 24 GB, RTX 5090 32 GB) únicamente mediante cuantización externa (p. ej. 4 bits, no oficial del repositorio).
- Opciones de despliegue: el autor indica evaluación con el arnés PEAR; no consta soporte documentado para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y *throughput*: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados ni descripciones de políticas PEAR o LIBERO alternativas para comparar parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Artefacto de investigación: la model card lo etiqueta explícitamente como *checkpoint* de un run concreto (`objrelsuccL48_s1235`, época 3), no como modelo final.
- Solo contiene pesos: sin estado del optimizador, no permite reanudar el entrenamiento tal cual.
- Licencia no disponible: no existe autorización explícita de uso comercial en el Hub; debe considerarse uso restringido a investigación hasta aclaración del autor.
- Idiomas y contexto no declarados: no se puede asumir capacidad multilingüe ni ventana de contexto concreta.
- Evaluación condicionada: el autor recomienda un arnés (PEAR) y una configuración específicos (LIBERO-Plus/PRO, ext3500_p3k, bajo esfuerzo de razonamiento); métricas fuera de ese montaje no son extrapolables.
- Riesgo de alucinación y sesgos: no documentados; en una política de manipulación, los modos de fallo más relevantes son acciones inválidas o inestables más que alucinación textual.
- Descargas y likes a 0 y creado el 2026-12-31: no existe validación comunitaria ni evidencia independiente de reproducibilidad.
- Requisito de memoria elevado (~55 GB en 16 bits), que excluye inferencia directa en GPU de consumo sin cuantización no oficial.

## Enlaces

- [Hugging Face: yyuanuw/PEAR-LIBERO-objrel-L48-S-s1235-epoch3](https://huggingface.co/yyuanuw/PEAR-LIBERO-objrel-L48-S-s1235-epoch3)
