# preferedev/gpt-oss-apex

## Resumen

gpt-oss-apex es un ajuste fino (fine-tune) del modelo gpt-oss-20b de OpenAI, empaquetado en BF16 por Unsloth, desarrollado por el usuario independiente preferedev. Se trata de un LoRA de rango 16 entrenado mediante una variante offline de GRPO (Group Relative Policy Optimization) a lo largo de 50 pasos de optimizador, que posteriormente se fusionó en un checkpoint completo BF16. El objetivo declarado es preservar la precisión matemática del modelo base en esfuerzo alto (high effort) reduciendo parte de la cola larga de razonamiento, es decir, generando menos tokens de cadena de pensamiento sin sacrificar aciertos.

El modelo hereda la arquitectura gpt_oss del base: un transformer de 20.914.757.184 parámetros (aproximadamente 20,9 mil millones) con soporte nativo del formato Harmony de OpenAI para respuestas conversacionales y canales de razonamiento. Es relevante porque demuestra que un ajuste fino muy económico (unos 1,55 dólares de cómputo en Modal según el autor) puede mejorar la frontera precisión/tokens en tareas matemáticas, un eje crítico para desplegar modelos de razonamiento en producción con costes controlados.

La ficha se basa exclusivamente en la model card publicada por el autor. No es un modelo oficial de OpenAI y no está afiliado ni respaldado por dicha empresa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer gpt_oss (heredada de openai/gpt-oss-20b) |
| Parametros totales | 20.914.757.184 (~20,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (el base gpt-oss-20b soporta contexto largo; la evaluacion uso hasta 65.536 tokens de salida) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16; el base admite cuantizaciones de la comunidad) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint unsloth/gpt-oss-20b-BF16 (revision 5a6fe4c0c1a86147cb9dc1bb99486e61d12a3c9e), que es el empaquetado en BF16 del openai/gpt-oss-20b. Sobre esa base se aplicó un LoRA de rango 16, alpha 32 y dropout 0.05, dirigido a las proyecciones q, k, v y o. El entrenamiento consistió en 50 pasos de optimizador con una variante offline de GRPO: se generó un cohorte de 459 grupos de problemas exclusivos de entrenamiento con 1.778 completaciones (1.743 correctas, 35 incorrectas, sin filas detenidas por longitud). Dentro de cada grupo, las completaciones correctas recibieron una ventaja fija de acortamiento estricto basada en su longitud relativa (1 − length_position, de modo que las correctas más cortas obtienen mayor ventaja), mientras que las incorrectas recibieron una ventaja fija de −0,5. Los tokens de control de Harmony se protegieron mediante la máscara de pérdida y no se usaron filas de evaluación reservadas para el entrenamiento. El LoRA se fusionó de vuelta en un checkpoint BF16 completo.

La innovación principal es el enfoque de "acortamiento estricto fijo" (fixed strict-shortening), que penaliza la longitud dentro del grupo de respuestas correctas para reducir la cola de razonamiento. El autor también entrenó y evaluó una variante adaptativa con precio dinámico, pero no superó a la variante fija en la frontera precisión/tokens (diferencia de precisión de −0,57 puntos, intervalo pareado del 95 % de −2,41 a +1,26; diferencia de tokens de +21,5 por ítem, intervalo de −609 a +662), por lo que el checkpoint público es la variante fija.

## Capacidades

- Razonamiento matemático de alta exigencia: resolución de problemas paso a paso con esfuerzo de razonamiento alto (high effort) nativo.
- Generación de cadenas de pensamiento (canal de razonamiento) en formato Harmony, con etiquetas think gestionadas automáticamente por la plantilla de chat de Transformers.
- Reducción de la cola larga de razonamiento: frente al base en high effort, usa un 30,76 % menos de tokens de razonamiento de media manteniendo mayor precisión en la evaluación del autor.
- Generación de texto conversacional (pipeline text-generation) con formato de respuestas Harmony.
- Formato de respuesta estructurado: produce respuestas finales en caja (boxed finals) de forma natural en el 95,41 % de las filas evaluadas (831/871).
- Compatibilidad con vLLM y con el ecosistema transformers/unsloth (etiquetas del modelo).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso, visión o audio: no disponibles en la informacion proporcionada.
- Capacidades multilingües: no disponibles en la informacion proporcionada (la evaluación se centra en matemáticas).

## Casos de uso

- Resolución de problemas matemáticos en producción con coste controlado: el modelo mantiene precisión de esfuerzo alto (91,27 % en la evaluación del autor) usando un 30,76 % menos de tokens de razonamiento que el base en high effort, lo que reduce la factura de inferencia en pipelines de cálculo simbólico o verificación de ejercicios.
- Evaluación y benchmarking de modelos de razonamiento: sirve como candidato en estudios comparativos de la frontera precisión/tokens, ya que el autor documenta protocolo, semillas y controles congelados reproducibles.
- Tutoría matemática automatizada: genera soluciones paso a paso con respuesta final en caja, adecuado para sistemas que ya usan el formato Harmony y necesitan respuestas verificables.
- Investigación sobre post-entrenamiento con GRPO offline: el checkpoint y la receta (LoRA rango 16, 50 pasos, ventaja por longitud) son una referencia práctica para experimentos de alineamiento económico.
- Generación de datos sintéticos de razonamiento: la reducción de la cola de tokens abarata la producción masiva de cadenas de pensamiento para destilación o entrenamiento posterior.
- Integración en asistentes conversacionales técnicos: la plantilla de chat de Transformers gestiona el formato Harmony automáticamente, lo que simplifica el despliegue vía pipeline de transformers o vLLM en entornos de investigación.
- Depuración de trazas de razonamiento: el canal completo de cadena de pensamiento permite inspeccionar el proceso interno del modelo (uso previsto solo para depuración, no para mostrarlo a usuarios finales).

## Benchmarks y rendimiento

Evaluación congelada de 871 problemas matemáticos reservados, una semilla de generación por ítem, esfuerzo de razonamiento alto nativo, longitud máxima de salida de 65.536 tokens, temperatura 1,0, top-p 1,0 y penalización de repetición 1,08:

| Modelo | Precisión | Correctas | Tokens de razonamiento medios | Tokens de salida totales medios |
|---|---:|---:|---:|---:|
| Base gpt-oss-20b, medium effort | 85,76 % | 747/871 | 4.066,6 | 4.366,6 |
| apex fixed strict-shortening | 91,27 % | 795/871 | 11.279,8 | 11.569,9 |
| Base gpt-oss-20b, high effort | 89,21 % | 777/871 | 16.291,6 | 16.766,4 |

Desglose por partición:

| Partición | Ítems | Precisión | Tokens de razonamiento medios | Paradas por longitud | Finales de longitud cero |
|---|---:|---:|---:|---:|---:|
| test-ID | 500 | 91,60 % | 10.673,2 | 9 | 11 |
| fresh | 171 | 80,12 % | 23.192,9 | 13 | 15 |
| OOD | 200 | 100,00 % | 2.610,7 | 0 | 0 |
| global | 871 | 91,27 % | 11.279,8 | 22 | 26 |

Frente al base en high effort, el intervalo de confianza pareado del 95 % para la precisión fue de +0,11 a +4,02 puntos, y para el cambio de tokens de razonamiento de −5.697 a −4.328 tokens por ítem. Frente al medium effort, la precisión subió 5,51 puntos (intervalo del 95 % de +3,33 a +7,81), usando más tokens de razonamiento, por lo que no es un clon del medium effort.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: no disponible de forma explícita en la información proporcionada; con ~20,9 mil millones de parámetros, el checkpoint BF16 requiere del orden de 42 GB solo para pesos, más memoria para KV cache y activaciones.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, el BF16 completo no cabe en GPU de consumo de 24 GB sin cuantización.
- ¿Cabe en GPU de consumo? No en BF16 completo; se requeriría cuantización (no documentada en la información proporcionada).
- Opciones de despliegue: transformers (pipeline de text-generation con device_map="auto"), vLLM (etiqueta del modelo) y ecosistema unsloth.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El autor documenta costes de cómputo: unos 1,55 dólares para el tramo de entrenamiento, fusión y gate en Modal, y unos 7,80 dólares para la evaluación de 871 filas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión (eval. del autor, 871 ítems) | Tokens de razonamiento medios | Licencia |
|---|---:|---|---:|---:|---|
| gpt-oss-apex (este) | ~20,9 mil M | no disponible | 91,27 % | 11.279,8 | apache-2.0 |
| gpt-oss-20b, high effort | ~20,9 mil M | no disponible | 89,21 % | 16.291,6 | apache-2.0 |
| gpt-oss-20b, medium effort | ~20,9 mil M | no disponible | 85,76 % | 4.066,6 | apache-2.0 |

Los tres modelos comparten arquitectura y tamaño; la comparación se limita a la evaluación del propio autor. No se dispone de datos de benchmarks frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La evaluación usa una sola semilla de generación por ítem; no es una replicación estadística multi-semilla.
- La partición fresh sigue siendo difícil: 80,12 % de precisión, 13 paradas por longitud y 15 finales de longitud cero.
- El formato está mejorado pero no es perfecto: 40 de las 871 filas evaluadas carecieron de una respuesta final en caja parseable de forma natural.
- El resultado es específico de la distribución matemática evaluada y de los ajustes de generación empleados.
- El modelo sigue usando bastantes más tokens de razonamiento que el medium effort nativo.
- El canal completo de cadena de pensamiento está pensado para depuración y no debe mostrarse directamente a usuarios finales.
- Es un ajuste fino de investigación independiente, no afiliado ni respaldado por OpenAI.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos en la información proporcionada; como modelo de razonamiento, persiste el riesgo general de errores en pasos intermedios.
- Licencia apache-2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base openai/gpt-oss-20b.
- Idiomas soportados y longitud de contexto no documentados; verificar antes de desplegar en producción multilingüe o con contextos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/preferedev/gpt-oss-apex
- Modelo base empaquetado: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Modelo original de OpenAI: https://huggingface.co/openai/gpt-oss-20b
