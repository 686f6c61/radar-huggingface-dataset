# RockTheBoat/poziomka-instruct-OPRD-Link-v03-SFT20k

## Resumen

Poziomka Instruct OPRD-Link v0.3 SFT20k es un ajuste fino de un modelo de lenguaje en polaco con arquitectura MoE (mezcla de expertos) denominado Bailing MoE, desarrollado por el usuario RockTheBoat. Se trata de un modelo "standalone" entrenado para el idioma polaco, derivado de `RockTheBoat/poziomka-instruct-OPRD-Link-White-Conditional-PowerOPD-1000`, sobre el que se aplicó una fase de entrenamiento denominada Run15 (1.000 pasos de "White Conditional" con PowerOPD local) que provocó un colapso en la generación, seguida de una pasada supervisada de recuperación (SFT) sobre 20.000 conversaciones de Polskie Sprawy v8.

El modelo cuenta con aproximadamente 4.119 millones de parámetros según los metadatos del Hub y un tamaño de repositorio de 8,2 GB en formato safetensors. Es relevante como ejemplo de experimento abierto de destilación de conocimiento (knowledge distillation) con refuerzo y ajuste supervisado posterior, con un enfoque específico en polaco y una evaluación de la calidad basada en jueces (Łodyga) y en entropía cruzada de validación (0,61051 sobre 128 conversaciones).

Es un modelo minoritario y de bajo uso (0 descargas, 0 likes en el momento de la consulta), orientado a investigación y experimentación en ajuste de modelos MoE en idiomas de bajos recursos, más que a producción generalista. No se dispone de información pública sobre licencia, longitud de contexto ni cuantizaciones específicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bailing MoE (MoE de tipo bailing_moe, código personalizado) |
| Parametros totales | 4.119.797.632 (aprox. 4,12 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | polaco (pl) |
| Licencia | no disponible |
| Formato de pesos | safetensors (requiere trust_remote_code para el código Bailing) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Bailing MoE, una mezcla de expertos implementada con código personalizado que requiere `trust_remote_code` para su carga. Los metadatos indican un total de 4.119.797.632 parámetros, sin que la model card especifique el número de parámetros activos, el número de expertos ni la longitud de contexto. No hay detalle sobre la composición del dataset de preentrenamiento ni el número de tokens.

El procedimiento de entrenamiento documentado consta de dos fases principales. En primer lugar, Run15 recibió 1.000 pasos de "White Conditional" con PowerOPD local, etapa durante la cual la generación colapsó. En segundo lugar, se restauró la capacidad de generación mediante una pasada supervisada (SFT) sobre 20.000 conversaciones de Polskie Sprawy v8 con calidad ≥50 y modo "thinking" desactivado, utilizando PP8 (probablemente paralelismo de pipeline), routers congelados, tamaño de lote de 64 y 313 pasos del optimizador. La entropía cruzada de validación final fue de 0,61051 sobre 128 conversaciones. También se mencionan tres ejecuciones de Łodyga con puntuaciones de 2,52, 2,51 y 2,39 (media 2,47; primer turno 2,66; segundo turno 2,28), mientras que Run15 obtuvo 2,25. El autor aclara que estos resultados miden el procedimiento de entrenamiento combinado y no aíslan el efecto de la destilación.

No se documenta el uso de RLHF, DPO ni otras técnicas de alineación. La model card no menciona innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en polaco, con un ajuste supervisado orientado a conversaciones multi-turno (SFT sobre Polskie Sprawy v8).
- Conversaciones multi-turno: el procedimiento de evaluación incluye primer y segundo turno, lo que sugiere soporte para diálogo por turnos.
- Destilación de conocimiento integrada: el modelo está marcado con la etiqueta `knowledge-distillation` y la técnica `oprd-link`.
- Modo "thinking" desactivado durante el SFT de recuperación; no se indica soporte activo de modo de razonamiento.
- No hay evidencia documentada de tool calling, function calling, capacidades de agente, visión, audio, matemáticas avanzadas ni generación de código.

## Casos de uso

- Experimentación en destilación de conocimiento: el modelo sirve como objeto de estudio para reproducir el pipeline OPRD-Link (White Conditional + PowerOPD + SFT de recuperación) a partir del código disponible en GitHub.
- Evaluación de modelos MoE en polaco: investigadores interesados en modelos de ~4,1 mil millones de parámetros con arquitectura MoE personalizada (Bailing) pueden usarlo como referencia o línea base.
- Generación de conversaciones de dominio polaco: el SFT sobre Polskie Sprawy v8 (20.000 conversaciones) permite probar diálogos de temática polaca, aunque el alcance de la calidad no está acotado más allá de la entropía de validación.
- Investigación sobre colapso de generación: la model card documenta explícitamente el colapso durante Run15, lo que lo convierte en un caso práctico para estudiar técnicas de recuperación mediante SFT.
- Evaluación comparativa con jueces automáticos: el uso de Łodyga como juez ofrece un ejemplo de metodología de evaluación cualitativa para modelos en polaco.
- Pruebas de carga con código personalizado: el modelo permite probar la integración de la implementación `bailing_moe` en frameworks como transformers con `trust_remote_code`.
- Reproducción de experimentos de routers congelados: el entrenamiento usó routers congelados y PP8, lo que lo hace útil para estudiar estabilidad de mezcla de expertos.

## Benchmarks y rendimiento

La model card presenta métricas internas del experimento, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). No se han publicado resultados de benchmarks estándar en la información disponible.

| Metrica | Resultado |
|---|---|
| Entropia cruzada de validacion (128 conversaciones) | 0,61051 |
| Puntuacion Łodyga (media de tres ejecuciones) | 2,47 (2,52 / 2,51 / 2,39) |
| Puntuacion Łodyga, primer turno | 2,66 |
| Puntuacion Łodyga, segundo turno | 2,28 |
| Puntuacion Łodyga, Run15 | 2,25 |

El autor advierte que estas cifras miden el procedimiento combinado y no aíslan el efecto de la destilación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se documentan cuantizaciones; en FP16/BF16, un modelo de ~4,12 mil millones de parámetros requiere aproximadamente 8-9 GB de pesos, pero esto es una estimación general y no proviene de la información proporcionada).
- GPU recomendadas: no disponible.
- Si cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (varían según el soporte de la arquitectura `bailing_moe` personalizada; requiere `trust_remote_code`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Requiere `trust_remote_code` para la arquitectura Bailing MoE; el propio autor advierte revisar el código incluido antes de habilitarlo y fijar la revisión.
- Licencia no disponible; no se puede confirmar la legalidad de uso comercial sin consultar al autor.
- El entrenamiento documenta un colapso de generación durante Run15 que se mitigó con SFT; la capacidad de generación tras la recuperación no está cuantificada más allá de la entropía de validación.
- Restricción de idioma: entrenado y evaluado en polaco; comportamiento en otros idiomas no documentado.
- Longitud de contexto y parámetros activos no disponibles, lo que dificulta estimar costes de inferencia en producción.
- Los resultados de Łodyga no aíslan el efecto de la destilación, por lo que no deben usarse como evidencia directa de la eficacia del método OPRD-Link.
- Riesgo de alucinación y sesgos: no documentados en la model card.
- Es un modelo con 0 descargas y 0 likes, sin comunidad de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/poziomka-instruct-OPRD-Link-v03-SFT20k
- Modelo base: https://huggingface.co/RockTheBoat/poziomka-instruct-OPRD-Link-White-Conditional-PowerOPD-1000
- Código de entrenamiento y diagnóstico: https://github.com/adamo1139/OPRD-Link
