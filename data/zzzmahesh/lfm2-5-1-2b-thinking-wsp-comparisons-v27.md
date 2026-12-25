# zzzmahesh/LFM2.5-1.2B-Thinking-WSP-Comparisons-v27

## Resumen

LFM2.5-1.2B-Thinking-WSP-Comparisons-v27 es una variante experimental del modelo LiquidAI/LFM2.5-1.2B-Thinking obtenida mediante edición de pesos, sin gradientes, en una única posición del tensor `model.layers.15.feed_forward.w2.weight`. La publicación corre a cargo del usuario de Hugging Face zzzmahesh, de forma independiente a los autores originales de LFM.

El modelo no introduce entrenamiento adicional del conjunto: parte del checkpoint original y sustituye un tensor mediante un ajuste de margen supervisado aplicado a casos de desarrollo, medido en dos disposiciones de lote distintas. El objetivo del experimento es mejorar decisiones de siguiente token en comparaciones de fragmentos de código, concretamente comparaciones sintéticas en Python y Java.

Sobre 72 comparaciones sintéticas reservadas, los aciertos pasaron de 57 a 65 (Python de 28 a 32, Java de 29 a 33); en la comparación de disposición mixta, de 58 a 65, y en un panel reutilizado de 184 posiciones de expresiones de retorno, de 131 a 132. El p-valor ajustado agrupado es de 0,5 y el propio autor indica que no hay una ventaja general demostrada en programación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (según tag `lfm2` del Hub), transformer causal para generación de texto |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-license-1.0 (etiquetada como "other") |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura y el entrenamiento de LiquidAI/LFM2.5-1.2B-Thinking, revisión `fa4681e33c27d2861d1eacc9d29ccb68840344a0`. La ficha del Hub solo indica explícitamente la familia `lfm2` y 1.170.340.608 parámetros totales; no detalla el número de capas, el tamaño de la ventana de contexto ni la composición del corpus de entrenamiento.

La modificación consiste en un ajuste de margen supervisado sin gradientes (weight-space programming) sobre una única posición de `model.layers.15.feed_forward.w2.weight`. La selección del margen se hizo con casos de desarrollo independientes, controles y comparación de varias variantes de margen en dos disposiciones de lote. Los pesos publicados son los originales congelados de la iteración v27 y el reemplazo incluye una nota de modificación en su cabecera. El autor señala que la pasada extra observada es sensible al tamaño de lote y que ninguno de los modelos del estudio mejoró en los cuatro prompts nativos de herramientas.

## Capacidades

- Generación de texto causal en el formato de transformers (`AutoModelForCausalLM`).
- Modo "thinking" heredado del modelo base, que emplea etiquetas think; la ficha no documenta el formato exacto de salida.
- Comparación y selección de fragmentos de código en los experimentos realizados (Python y Java), con mejora medida en el panel sintético reservado.
- Carga e integración como checkpoint completo o aplicación aislada del tensor reemplazado en el checkpoint base.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- No hay datos en la información disponible sobre tool calling, agentes, visión, audio o soporte multilingüe.

## Casos de uso

- Investigación en edición de pesos: usar este checkpoint como reproducibilidad mínima de un experimento de weight-space programming, aplicando o revirtiendo un único tensor con los hashes SHA-256 documentados.
- Auditoría de métodos de edición de modelos: comparar el comportamiento del checkpoint base y el editado sobre un conjunto de pruebas de comparación de código para evaluar si el cambio puntual generaliza.
- Evaluación de robustez al lote: reproducir las medidas del autor en distintas disposiciones de lote, dado que la pasada extra es sensible al batch.
- Pipeline de pruebas de regresión: integrar el modelo editado en un banco de pruebas junto al base para detectar regresiones en tareas ajenas a las comparaciones de código, como los prompts de herramientas.
- Docencia y demostraciones de edición de pesos: ilustrar cómo un ajuste de margen supervisado en una sola posición de una matriz de feed-forward cambia decisiones de siguiente token sin entrenamiento de gradientes.
- Validación de integridad de artefactos: usar los checksums publicados para verificar la cadena de custodia entre el base, el tensor de reemplazo y el checkpoint final en entornos de despliegue internos.

## Benchmarks y rendimiento

| Evaluacion | Base | Editado | Notas |
|---|---|---|---|
| Comparaciones sinteticas reservadas (72) | 57 | 65 | Python: 28 -> 32; Java: 29 -> 33 |
| Comparacion de disposicion mixta | 58 | 65 | misma tarea |
| Panel de 184 posiciones (expresiones de retorno) | 131 | 132 | panel reutilizado |
| Prompts nativos de herramientas (4) | sin mejora | sin mejora | ninguno de los dos modelos gana |
| p-valor ajustado agrupado | no disponible | 0,5 | sin significacion estadistica |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Tamaño del repo: 2,4 GB en safetensors; 1.170.340.608 parámetros en el checkpoint.
- En fp16/bf16 pesa aproximadamente 2,3 GB; en cuantización de 8 bits, alrededor de 1,2 GB, y en 4 bits, aproximadamente 0,6 GB (estimaciones por tamaño, no publicadas por el autor).
- La licencia oficial no lista cuantizaciones; habría que generarlas con herramientas de terceros.
- Debe caber en GPU de consumo de 4-8 GB con cuantización de 4-8 bits; en fp16 requiere unos 3 GB con margen para el contexto, por lo que se puede ejecutar en GPUs tipo RTX 3060 en adelante de forma estimativa.
- Opciones de despliegue: transformers y servir mediante endpoints compatibles; no hay datos sobre vLLM, llama.cpp, Ollama o TGI para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zzzmahesh/LFM2.5-1.2B-Thinking-WSP-Comparisons-v27 | 1,17B | no disponible | lfm-open-license-1.0 | Hugging Face, 0 descargas |
| LiquidAI/LFM2.5-1.2B-Thinking | 1,17B (base) | no disponible | lfm-open-license-1.0 | Hugging Face, revision fa4681e |
| Alternativa de 1,2B para comparación de código | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No hay evidencia de ventaja general en programación: el autor lo indica expresamente; el p-valor ajustado es 0,5 y la mejora se limita a paneles concretos.
- El modelo no gana en los cuatro prompts nativos de herramientas y no hay datos de tool calling.
- El cambio es estrictamente experimental y la publicación no está vinculada a los autores originales de LFM.
- La licencia LFM Open License v1.0 incluye restricciones de uso comercial en la sección 5; hay que revisar esas condiciones antes de cualquier uso comercial.
- El autor advierte que la pasada extra observada es sensible al tamaño de lote; las cifras pueden no reproducirse en todas las configuraciones.
- No hay información sobre idiomas soportados, sesgos, tasa de alucinación ni longitud de contexto, por lo que no se puede garantizar un uso en producción.
- El checkpoint arrastra del modelo base cualquier limitación conocida de LiquidAI/LFMo, pero no se documenta nada en la ficha proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zzzmahesh/LFM2.5-1.2B-Thinking-WSP-Comparisons-v27
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Revisión base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking/tree/fa4681e33c27d2861d1eacc9d29ccb68840344a0
- Informe completo del autor: https://huggingface.co/zzzmahesh/LFM2.5-1.2B-Thinking-WSP-Comparisons-v27/blob/main/wsp/study.md
- Resultados de desarrollo: https://huggingface.co/zzzmahesh/LFM2.5-1.2B-Thinking-WSP-Comparisons-v27/blob/main/wsp/selection.json
- Checksums de tensores: https://huggingface.co/zzzmahesh/LFM2.5-1.2B-Thinking-WSP-Comparisons-v27/blob/main/wsp.json
- Tensor de reemplazo: https://huggingface.co/zzzmahesh/LFM2.5-1.2B-Thinking-WSP-Comparisons-v27/blob/main/wsp/replacement.safetensors
- Licencia: https://huggingface.co/zzzmahesh/LFM2.5-1.2B-Thinking-WSP-Comparisons-v27/blob/main/LICENSE
