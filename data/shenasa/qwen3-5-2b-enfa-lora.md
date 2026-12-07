# shenasa/Qwen3.5-2B-EnFa-LoRA

## Resumen

Qwen3.5-2B-EnFa-LoRA es un adaptador LoRA de traducción bidireccional inglés-persa construido sobre el modelo base Qwen/Qwen3.5-2B. Lo publica el usuario shenasa en Hugging Face bajo licencia Apache-2.0. El adaptador se ha entrenado sobre el subconjunto filtrado con LaBSE (aproximadamente 360.000 pares vistos, en ambas direcciones) del dataset shenasa/English-Persian-Parallel-Dataset-Clean. Su propósito es dotar a un modelo de 2.000 millones de parámetros de una capacidad de traducción especializada sin necesidad de desplegar un sistema dedicado de mayor tamaño.

El interés del modelo reside en su relación entre tamaño y apertura: se entrenó en hardware de consumo (2 GPU NVIDIA T4 durante 8,9 horas en fp16) y el adaptador ocupa apenas 0,1 GB, por lo que puede aplicarse sobre el modelo base y fusionarse con él. No obstante, el propio autor advierte de que no alcanza la calidad de sistemas de traducción dedicados como TranslateGemma-4B o HY-MT1.5-1.8B; su ventaja es el tamaño reducido y la disponibilidad abierta, no la calidad bruta.

El adaptador tiene rango 32 y se aplica sobre todas las capas lineales del transformer. El modelo base Qwen3.5 incorpora capas Gated DeltaNet (atención lineal), lo que exige una versión reciente de transformers y, para acelerar la inferencia, el paquete flash-linear-attention. La ficha se centra en el adaptador y en las capacidades que aporta al modelo base para la tarea de traducción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32, todas las capas lineales) sobre transformer Qwen3.5 con capas Gated DeltaNet |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3.5-2B tiene 2.000 millones (aproximado, segun denominacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3.5-2B) |
| Tipos de cuantizacion | No especificados; el ejemplo de uso emplea fp16 |
| Idiomas soportados | Ingles (en) y persa (fa) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 aplicado sobre todas las capas lineales del modelo Qwen3.5-2B, un transformer con capas Gated DeltaNet (mecanismo de atención lineal con estado recurrente). El entrenamiento se realizó sobre el pool filtrado con LaBSE del dataset shenasa/English-Persian-Parallel-Dataset-Clean, con aproximadamente 360.000 pares vistos en ambas direcciones (inglés→persa y persa→inglés). Se usaron 2 GPU NVIDIA T4 durante 8,9 horas en precisión fp16.

No se documenta en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset, ni si hubo etapas de RLHF o DPO. La innovación técnica destacable es la combinación del adaptador con las capas Gated DeltaNet del modelo base, que requieren transformers reciente y el paquete flash-linear-attention para un rendimiento óptimo. El adaptador puede mantenerse separado o fusionarse con el modelo base mediante merge_and_unload().

## Capacidades

- Traducción bidireccional inglés→persa y persa→inglés mediante instrucciones de chat con plantilla específica.
- Generación de texto condicionada por el modelo base Qwen3.5-2B (capacidades generales heredadas, no evaluadas en esta ficha).
- Salida controlada: el prompt pide únicamente la traducción, sin texto adicional.
- Decodificación greedy configurable (do_sample=False) y penalización de repetición de 1,05 en el ejemplo del autor.
- Soporte de procesamiento por lotes (batch) con padding a la izquierda.
- Modo de pensamiento desactivado en el ejemplo (enable_thinking=False); no se documenta su uso para traducción.
- No se documenta soporte de tool calling, agentes ni visión en la información disponible.

## Casos de uso

- Traducción de documentación técnica: el adaptador traduce párrafos de manuales y guías del inglés al persa manteniendo el formato, con un coste de cómputo bajo al ejecutarse sobre un modelo de 2B.
- Localización de interfaces y cadenas de texto: procesamiento por lotes de cadenas cortas en pipelines de localización, aprovechando la generación determinista (greedy) para resultados reproducibles.
- Traducción de correos y comunicaciones internas: conversión rápida de mensajes persa→inglés para equipos distribuidos, con un modelo que cabe en GPU de consumo.
- Preprocesado de corpus para investigación en PLN: generación de traducciones automáticas de referencia en experimentos de bajo presupuesto, dado que el adaptador es pequeño y abierto.
- Asistencia a la lectura de prensa en persa: traducción de artículos y notas breves al inglés para usuarios que necesitan una primera versión comprensible.
- Prototipado de sistemas de traducción en entornos con recursos limitados: despliegue sobre una única GPU T4 o similar para validar flujos de traducción antes de invertir en modelos mayores.
- Traducción de subtítulos o transcripciones cortas: procesamiento de segmentos de una o dos frases con el límite de 256 tokens nuevos configurado en el ejemplo.

## Benchmarks y rendimiento

Resultados publicados por el autor (COMET-22 ×100 y chrF++), decodificación greedy con penalización de repetición 1,05. EF = inglés→persa, FE = persa→inglés.

| Conjunto | COMET EF | COMET FE | chrF++ EF | chrF++ FE |
|---|---|---|---|---|
| FLORES+ (devtest, 1.012) | 85,07 | 85,48 | 51,30 | 57,33 |
| WMT24++ (960) | 75,75 | no disponible | 47,11 | no disponible |
| MIZAN (1.000 pares)* | 71,26 | 69,50 | 28,56 | 33,74 |
| GlobalVoices (1.000 pares)* | 74,53 | 75,17 | 36,34 | 39,41 |

*Solapamiento parcial con los datos de entrenamiento.

Comparación con sistemas de referencia citados por el autor en FLORES+ (COMET EF / FE) y WMT24++ (COMET):

| Modelo | FLORES+ EF | FLORES+ FE | WMT24++ |
|---|---|---|---|
| TranslateGemma-4B | 87,82 | 87,21 | 83,17 |
| HY-MT1.5-1.8B | 87,28 | 85,79 | 83,73 |
| Qwen3.5-2B-EnFa-LoRA | 85,07 | 85,48 | 75,75 |

El autor señala explícitamente que este modelo no iguala a los sistemas de referencia y que su ventaja es el tamaño y la apertura, no la calidad. Asimismo, advierte de que chrF++ y BLEU favorecen a los modelos entrenados sobre este corpus y recomienda reportar una métrica neuronal.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,1 GB; el modelo base de 2B en fp16 requiere aproximadamente 4-5 GB de VRAM, más overhead de activaciones y caché.
- GPU recomendadas: NVIDIA T4 (usada en el entrenamiento), RTX 3060/4060 con 8 GB o superiores; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16; con cuantización a 4 bits podría reducirse aún más, aunque no se documentan cuantizaciones del adaptador.
- Opciones de despliegue: transformers + peft (ejemplo del autor), con flash-linear-attention para acelerar las capas Gated DeltaNet. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. El autor solo indica que flash-linear-attention mejora la velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | COMET FLORES+ EF/FE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-EnFa-LoRA | 2B (base) + LoRA r32 | No disponible | 85,07 / 85,48 | Apache-2.0 | Abierto en Hugging Face |
| TranslateGemma-4B | 4B | No disponible | 87,82 / 87,21 | No disponible en la informacion | Citado por el autor |
| HY-MT1.5-1.8B | 1,8B | No disponible | 87,28 / 85,79 | No disponible en la informacion | Citado por el autor |

El adaptador compite por tamaño y apertura: es más pequeño que TranslateGemma-4B y similar en parámetros a HY-MT1.5-1.8B, pero queda por debajo en COMET en FLORES+. La licencia Apache-2.0 facilita su reutilización comercial, a diferencia de otros sistemas cuya licencia no se detalla en la información disponible.

## Limitaciones y advertencias

- No se ha realizado evaluación humana; todas las métricas son automáticas (COMET, chrF++).
- El estilo de salida en persa puede resultar literal; los números se escriben con dígitos latinos en el modelo no destilado.
- No evaluado en documentos largos, dialectos ni dominios fuera de los benchmarks.
- Los conjuntos MIZAN y GlobalVoices solapan parcialmente con el corpus de entrenamiento, por lo que sus cifras pueden estar infladas.
- chrF++ y BLEU favorecen a modelos entrenados sobre este corpus; el autor recomienda usar métricas neuronales.
- Es necesario pasar ambos identificadores de fin de secuencia (<|im_end|> y <|endoftext|>) como eos_token_id; de lo contrario, el modelo puede continuar generando tras la traducción.
- Requiere transformers reciente y, para velocidad, flash-linear-attention por las capas Gated DeltaNet.
- Licencia Apache-2.0 heredada del modelo base, apta para uso comercial, pero sin garantías del autor sobre calidad en producción.
- Solo cubre inglés y persa; no se documentan otros idiomas.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/shenasa/Qwen3.5-2B-EnFa-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/shenasa/English-Persian-Parallel-Dataset-Clean
