# Yooniel/gemma-3-12b-it-nla-L40-wildchat

## Resumen

Gemma-3-12B-IT NLA @ block 40 — WildChat-adapted es un adaptador de interpretabilidad construido sobre `google/gemma-3-12b-it`, no un modelo de lenguaje generativo al uso. Implementa un autoencoder en lenguaje natural (NLA): un par de módulos entrenados para verbalizar y reconstruir activaciones internas del transformer en un punto concreto de la red, en este caso la salida del bloque 40 de 48. El objetivo es traducir el estado oculto de 3840 dimensiones a texto legible y volver a proyectarlo, de modo que la fidelidad de la reconstrucción (FVE, fracción de varianza explicada) sirva como métrica de cuánta información semántica preserva la verbalización.

El autor, Yooniel, parte del release previo de `achand45/gemma-3-12b-it-nla-L40`, entrenado sobre activaciones de texto web (FineFineWeb), y lo continúa con 400 pasos adicionales de GRPO on-policy sobre activaciones conversacionales de WildChat-1M. El problema que aborda es el desajuste de distribución: un verbalizador ajustado a texto web pierde rendimiento cuando se le presentan activaciones de diálogo. Este adaptador cuantifica esa caída y cuánto de ella recupera el aprendizaje por refuerzo.

Forma parte de un estudio de tres profundidades (bloques 24, 32 y 40) ejecutado sobre el mismo corpus y el mismo conjunto de documentos reservados, lo que permite comparar directamente. Es relevante para investigadores en interpretabilidad mecanicista que necesiten verbalizadores fiables sobre activaciones de conversación, y como evidencia empírica de que la transferencia entre dominios cuesta aproximadamente 13 puntos porcentuales de FVE, de los que el RL recupera algo más de la mitad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder en lenguaje natural (NLA) sobre Gemma 3 12B IT; adaptadores LoRA para el verbalizador (AV) y crítico co-entrenado para el reconstructor (AR) |
| Parametros totales | No disponible (adaptador PEFT; el modelo base Gemma 3 12B IT tiene 12 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no declarada en la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, entrenamiento en precisión completa) |
| Idiomas soportados | No disponible (el corpus WildChat-1M es predominantemente conversacional multilingüe, pero la model card no declara lista de idiomas) |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA); metadatos en `rl_wildchat/nla_meta.yaml` |

## Arquitectura y entrenamiento

El sistema consta de dos componentes. El verbalizador (AV) es una línea LoRA con r=128 y rsLoRA, continuada desde el adaptador del modelo padre mediante `--av-adapter`; recibe la activación del bloque 40 y genera una descripción textual. El reconstructor (AR) es el crítico co-entrenado del release anterior, con 41 capas y la RMSNorm final eliminada, que toma el texto generado y predice la activación original. La extracción opera sobre la salida del bloque 40 de 48, es decir `hidden_states[41]` en terminología de Hugging Face, con `d_model = 3840`. La normalización es cruda (`norm: none`): la pérdida reescala cada fila a norma L2 igual a la raíz de 3840, 61.9677, de modo que la magnitud se descarta y la FVE mide únicamente la dirección de la reconstrucción. El marcador de inyección es el carácter ㈜ (U+321C), token id 246566.

El entrenamiento continúa desde `rl_vllm/iter_000400` del modelo padre con 400 pasos de GRPO on-policy sobre WildChat-1M, con lr 1e-4, lr del crítico 8e-5, KL β=0.01 con estimador k3, tamaño de grupo 8, temperatura 1.0 y 256 tokens nuevos como máximo. Se usaron 128 prompts por lote frente a los 256 del padre, lo que reduce el cómputo por paso equivalente a la mitad y hace que la FVE absoluta no sea directamente comparable con las cifras publicadas del padre, aunque sí con los hermanos de bloques 24 y 32, que emplearon el mismo 128. El entrenamiento consumió 18 horas y 39 minutos en 4×H100, a unos 166 segundos por paso, sin gradientes no finitos, sin colapso de formato y sin OOM. La entropía subió de 1.94 a aproximadamente 2.2 y se estabilizó; la KL respecto a la referencia SFT creció suavemente de 0.93 a cerca de 1.08.

## Capacidades

- Verbalización de activaciones internas: convierte el estado oculto del bloque 40 en texto natural legible por humanos.
- Reconstrucción de activaciones: el crítico AR proyecta el texto de vuelta al espacio de 3840 dimensiones, permitiendo medir la fidelidad de la verbalización.
- Extracción estructurada con tasa del 100 % en las 40 evaluaciones sobre el conjunto reservado, gracias al marcador de inyección U+321C y al contrato de extracción definido en el sidecar.
- Adaptación a activaciones conversacionales: mejora la fidelidad sobre diálogo respecto al modelo padre entrenado en texto web.
- Capacidades heredadas del modelo base Gemma 3 12B IT en la medida en que los adaptadores LoRA las preservan, aunque el uso previsto es el análisis de representaciones, no la generación.
- No se declaran capacidades de tool calling, agentes, visión ni modo de razonamiento para este adaptador; no disponibles.

## Casos de uso

- Investigación en interpretabilidad mecanicista: analizar qué información semántica del bloque 40 de Gemma 3 12B es verbalizable y cuál se pierde en la traducción a lenguaje natural, usando la FVE como medida cuantitativa de fidelidad.
- Auditoría de representaciones en dominios conversacionales: aplicar el verbalizador a activaciones extraídas de diálogos reales de WildChat para inspeccionar qué conceptos activa el modelo al responder en conversación, algo que el padre entrenado en texto web captura peor.
- Estudio comparativo por profundidad: junto con los hermanos de bloques 24 y 32, permite trazar cómo varía la verbalizabilidad a lo largo de la red y comprobar que el bloque 32 destaca de forma consistente (64,3 % de FVE frente a 55,6 % y 53,9 %).
- Detección de contenido latente en conversaciones: verbalizar activaciones de turnos concretos para identificar temas, intenciones o sesgos que no aparecen explícitamente en la superficie del texto generado.
- Metodología de evaluación de NLA: servir como referencia reproducible para medir la caída de transferencia entre dominios (unos 13 puntos porcentuales) y la recuperación mediante RL (+7,8 puntos), con protocolo de partición por documento para evitar fugas.
- Docencia y divulgación: demostrar de forma tangible cómo un modelo puede describir con palabras sus propios estados internos y hasta qué punto esa descripción es fiel, usando las cifras de FVE y la línea base de predicción de la media (0,0400).

## Benchmarks y rendimiento

Evaluación sobre conjunto reservado y disjunto por documento, con muestreo a temperatura 1.0. La FVE se mide contra la línea base de predecir la media, que en este conjunto es 0,0400.

| Metrica | Valor |
|---|---|
| FVE reservada en el paso 400 (inicio) | 46,1 % |
| FVE reservada en el paso 790 (final) | 53,9 % |
| Mejor evaluación individual | 55,8 % en el paso 690 |
| Media de las 10 últimas evaluaciones | 54,2 % (rango 53,5–54,8) |
| Tasa de extracción | 100 % en las 40 evaluaciones |
| Ganancia respecto al inicio | +7,8 puntos porcentuales |

Comparación entre profundidades del mismo estudio:

| Profundidad | Padre en FineFineWeb | Inicio en chat | Final en chat | Ganancia | Media final 10 |
|---|---|---|---|---|---|
| Bloque 24 | ~60,9 % | 46,5 % | 55,6 % | +9,1 pp | 54,7 % |
| Bloque 32 | ~68,6 % | 55,1 % | 64,3 % | +9,2 pp | 63,6 % |
| Bloque 40 (este) | ~59,0 % | 46,1 % | 53,9 % | +7,8 pp | 54,2 % |

Advertencia del autor: la FVE no es comparable en escala absoluta entre profundidades, porque la línea base de predecir la media difiere (0,0400 en el bloque 40, 0,0299 en el 32 y 0,0049 en el 24). El `ar_mse` crudo de este modelo es de aproximadamente 0,019 frente a 0,0027 del bloque 24, un orden de magnitud de diferencia que solo se iguala al dividir por la línea base. Las ganancias, medidas cada una contra su propia línea base, son la magnitud comparable. Además, la variabilidad de evaluación ronda los 5 puntos, por lo que diferencias menores no son significativas: la comparación con el hermano de bloque 24 debe leerse como empate.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El repositorio ocupa 64,3 GB, lo que sugiere pesos en precisión alta del modelo base más los adaptadores; la inferencia realista requiere cargar Gemma 3 12B IT completo junto con los adaptadores.
- GPU recomendadas: el entrenamiento se realizó en 4×H100. Para inferencia del modelo base de 12 mil millones se recomienda A100 80 GB o H100, y es viable en GPUs de 24 GB con cuantización del base.
- Cabe en GPU de consumo: probablemente sí con cuantización del modelo base en 8 o 4 bits, aunque no se han publicado requisitos ni recetas de cuantización para este adaptador.
- Opciones de despliegue: la librería declarada es PEFT, por lo que la carga estándar es mediante `transformers` con `peft`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles. Como referencia, el entrenamiento GRPO corrió a unos 166 segundos por paso en 4×H100 con 128 prompts por lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FVE en chat | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (bloque 40, WildChat) | Adaptador sobre 12B | No disponible | 53,9 % (54,2 % media final) | Gemma | Hugging Face |
| `Yooniel/gemma-3-12b-it-nla-L32-wildchat` | Adaptador sobre 12B | No disponible | 64,3 % (63,6 % media final) | Gemma | Hugging Face |
| `Yooniel/gemma-3-12b-it-nla-L24-wildchat` | Adaptador sobre 12B | No disponible | 55,6 % (54,7 % media final) | Gemma | Hugging Face |
| `achand45/gemma-3-12b-it-nla-L40` (padre) | Adaptador sobre 12B | No disponible | 46,1 % al inicio; ~59 % en texto web | Gemma | Hugging Face |

Las tres profundidades comparten corpus, conjunto reservado y procedimiento, por lo que la comparación es directa. El bloque 32 lidera por unos 9 puntos, ventaja que ya existía en el release padre sobre texto web y que no crea la adaptación a chat. Los bloques 24 y 40 quedan estadísticamente empatados tras el ajuste.

## Limitaciones y advertencias

- No es un modelo generativo para producción: es un adaptador de interpretabilidad cuyo propósito es verbalizar y reconstruir activaciones internas, no responder consultas de usuarios.
- La FVE mide solo dirección, no magnitud, porque la pérdida reescala cada fila a norma L2 fija de 61,9677. No debe interpretarse como calidad de reconstrucción absoluta.
- La FVE no es comparable entre profundidades: las líneas base difieren (0,0400 aquí frente a 0,0299 y 0,0049 en los otros bloques), y el `ar_mse` crudo varía en un orden de magnitud.
- Variabilidad de evaluación de aproximadamente 5 puntos con temperatura 1.0; el autor advierte que diferencias menores no son significativas, incluida la comparación con el bloque 24.
- Continuación no homogénea con el padre: se usaron 128 prompts por lote frente a 256, con la mitad de prompts vistos por paso equivalente y gradientes más ruidosos. La FVE absoluta no es directamente comparable con las cifras publicadas del padre.
- La tasa de extracción en pasos de entrenamiento bajó al 98–99 % al final del run por muestras mal formadas bajo rollouts a temperatura 1.0, aunque todas las evaluaciones reservadas mantuvieron el 100 %.
- Licencia Gemma: el uso comercial está sujeto a los Gemma Terms of Use, que imponen restricciones y obligaciones de atribución; conviene revisarlos antes de cualquier despliegue.
- No se declaran idiomas soportados ni sesgos conocidos; el corpus WildChat-1M puede introducir sesgos propios de conversaciones reales de usuarios.
- Riesgo de alucinación en el verbalizador: la descripción textual puede no corresponder fielmente a la activación, y la FVE es precisamente la medida de hasta qué punto eso ocurre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yooniel/gemma-3-12b-it-nla-L40-wildchat
- Modelo padre: https://huggingface.co/achand45/gemma-3-12b-it-nla-L40
- Hermano bloque 24: https://huggingface.co/Yooniel/gemma-3-12b-it-nla-L24-wildchat
- Hermano bloque 32: https://huggingface.co/Yooniel/gemma-3-12b-it-nla-L32-wildchat
- Dataset WildChat-1M: https://huggingface.co/datasets/allenai/WildChat-1M
- Modelo base: https://huggingface.co/google/gemma-3-12b-it
- Licencia Gemma: https://ai.google.dev/gemma/terms
