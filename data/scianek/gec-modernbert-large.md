# scianek/gec-modernbert-large

## Resumen

gec-modernbert-large es un modelo encoder-only especializado en corrección gramatical automática (Grammatical Error Correction, GEC) mediante etiquetado de secuencias (sequence tagging). Lo desarrolla el usuario scianek como parte de una tesis de ingeniería en la Universidad AGH de Cracovia (Facultad de Informática de Ciencias), centrada en el diagnóstico automatizado de transferencia L1. El modelo parte de answerdotai/ModernBERT-large y se afina en una sola etapa sobre el corpus destilado cLANG-8, siguiendo el paradigma GECToR con un vocabulario de 5.000 transformaciones de edición.

El modelo resuelve la tarea de detectar y corregir errores gramaticales en inglés mediante predicción de etiquetas de edición token a token, en lugar de generación libre. Con 399.911.820 parámetros, es un modelo compacto que prioriza el throughput (2.822 tokens/s según la model card) frente a enfoques generativos más pesados. Su relevancia radica en que ofrece una alternativa eficiente y de licencia MIT para pipelines de corrección gramatical en producción, con métricas publicadas en CoNLL-2014 y BEA-2019.

La ficha se basa exclusivamente en la información disponible en la model card y los metadatos del repositorio de Hugging Face. Cualquier dato no presente en esa información se marca explícitamente como no disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-only transformer (ModernBERT-large) con cabecera de etiquetado de secuencias para GEC (paradigma GECToR) |
| Parámetros totales | 399.911.820 |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (entrenamiento con `max_length=80` según la model card) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 1,6 GB |
| Modelo base | answerdotai/ModernBERT-large |
| Corpus de entrenamiento | cLANG-8 (~2,4 M pares, `keep_ratio=0.1`) |
| Vocabulario de ediciones | 5.000 transformaciones (`$KEEP`, `$DELETE`, `$APPEND_*`, `$REPLACE_*`, `$TRANSFORM_*`) |
| Métrica principal | F0.5 |
| Pipeline de Hugging Face | no disponible |

## Arquitectura y entrenamiento

El modelo es un encoder-only basado en ModernBERT-large, adaptado como etiquetador de secuencias para GEC. En lugar de generar la frase corregida de forma autorregresiva, predice una etiqueta de edición por token sobre un vocabulario de 5.000 transformaciones (mantener, borrar, añadir, reemplazar y transformar). Este enfoque sigue el paradigma GECToR y permite correcciones rápidas y deterministas al estilo de un tagger, con la ventaja de que el número de tokens de salida coincide con el de entrada.

El entrenamiento se realizó en una sola etapa sobre el corpus destilado cLANG-8 (~2,4 M pares con `keep_ratio=0.1`), con un esquema de dos fases: un epoch en frío con `lr=1e-3` y encoder congelado, seguido de un ajuste fino con `lr=1.0e-5`, batch efectivo de 256, precisión `bf16` y `max_length=80`. Se aplicó early stopping con paciencia 4 sobre la métrica F0.5 en el split de desarrollo de BEA-2019. No se menciona en la información disponible el uso de RLHF, DPO ni datos adicionales de preferencias.

## Capacidades

- Corrección gramatical automática en inglés mediante etiquetado de secuencias token a token.
- Detección y aplicación de ediciones tipificadas: borrado, inserción, reemplazo y transformaciones morfológicas.
- Salida de frase corregida a través de la API `Predictor` del paquete `gec-tagger`.
- Procesamiento eficiente con throughput declarado de 2.822 tokens/s en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo no es generativo).
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Corrección de textos académicos y ensayos en inglés: el modelo aplica ediciones gramaticales sobre redacciones de estudiantes, útil para plataformas de aprendizaje de idiomas que necesitan feedback inmediato con bajo coste computacional.
- Preprocesado de corpus para NLP: limpieza gramatical de grandes volúmenes de texto antes de entrenar otros modelos, aprovechando el throughput de 2.822 tokens/s y su naturaleza de tagger determinista.
- Diagnóstico de transferencia L1 en contextos educativos: al estar desarrollado en una tesis sobre diagnóstico automatizado de transferencia L1, encaja en herramientas que analizan patrones de error de hablantes no nativos.
- Integración en editores de texto y correctores en línea: la API `Predictor` permite llamadas síncronas por frase, adecuada para sugerencias de corrección en tiempo real en aplicaciones web.
- Evaluación automatizada de exámenes de inglés: aplicación de corrección gramatical consistente sobre respuestas abiertas, con métricas F0.5 publicadas en CoNLL-2014 y BEA-2019 para calibrar umbrales.
- Generación de datos sintéticos de errores gramaticales: el vocabulario de ediciones permite invertir transformaciones para introducir errores controlados en corpus de entrenamiento.
- Moderación de calidad de contenido generado: filtrado de textos producidos por otros sistemas antes de su publicación, usando la tasa de edición como señal de calidad gramatical.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Benchmark | Precisión | Recall | F0.5 | Throughput |
|---|---|---|---|---|
| CoNLL-2014 (test, M2) | 72,93 | 46,11 | 65,33 | 2.822 tok/s |
| BEA-2019 (dev, ERRANT) | 64,60 | 40,79 | 57,85 | 2.822 tok/s |

No se han publicado en la información disponible resultados comparativos adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones directas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 399,9 M de parámetros, en `bf16` el peso ronda los 0,8 GB y en `fp32` unos 1,6 GB, por lo que cabría en GPUs de consumo con holgura (cálculo orientativo a partir del número de parámetros, no confirmado en la model card).
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cualquier GPU con al menos 2-4 GB de VRAM libre debería ser suficiente para inferencia en precisión reducida.
- ¿Cabe en consumer GPU? Sí, por el tamaño del modelo; no se especifican modelos concretos en la documentación.
- Opciones de despliegue: el paquete oficial es `gec-tagger` (`pip install git+https://github.com/scianek/gec-tagger.git`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 2.822 tokens/s según la model card; la latencia por frase no se detalla.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos GEC (como GECToR original, T5-based GEC o modelos de la familia BART para corrección). Los únicos datos comparativos son los benchmarks propios del modelo frente a los conjuntos de evaluación estándar CoNLL-2014 y BEA-2019, no frente a otros sistemas.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se ha validado para otros idiomas.
- Es un tagger de ediciones, no un generador libre: no puede reescribir frases completas ni reformular más allá de las transformaciones de su vocabulario de 5.000 ediciones.
- El recall es notablemente inferior a la precisión (46,11 frente a 72,93 en CoNLL-2014), lo que indica que deja pasar errores que no corrige.
- Entrenado con `max_length=80`; secuencias más largas pueden requerir truncamiento o segmentación, con riesgo de perder contexto.
- Riesgo de alucinación bajo en el sentido generativo, pero posible sobrecorrección o correcciones espurias en dominios alejados del corpus cLANG-8.
- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse sobre cLANG-8 (corpus de aprendices), puede reflejar sesgos de ese dataset.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las condiciones del modelo base (answerdotai/ModernBERT-large) y del corpus cLANG-8.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación comunitaria ni de mantenimiento continuo.
- No se documentan procesos de RLHF ni evaluación de sesgos, toxicidad o robustez adversarial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scianek/gec-modernbert-large
- Repositorio del paquete de inferencia: https://github.com/scianek/gec-tagger
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
