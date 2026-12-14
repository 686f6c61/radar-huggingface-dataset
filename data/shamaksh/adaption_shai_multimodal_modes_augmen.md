# Shamaksh/adaption_shai_multimodal_modes_augmen

## Resumen

`adaption_shai_multimodal_modes_augmen` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `google/gemma-3-4b-pt` mediante supervisión fina (SFT) con la plataforma AutoScientist de Adaption Labs. No se trata de un modelo completo, sino de un conjunto de pesos de adaptación de rango 16 (alpha 32) que se cargan sobre el modelo base de 4 000 millones de parámetros de Google para especializarlo en una distribución de dominios concreta. El repositorio ocupa 0,2 GB y los pesos se guardan en FP32 sin cuantizar.

El adaptador se entrenó sobre 30 121 filas de datos en formato de instrucción, con una distribución de dominios muy orientada a moda y belleza (25 %), código (23 %), tecnología (9 %), matemáticas (4 %) y ciencia (4 %), entre otros. El autor reporta una tasa de victoria del 71 % frente al modelo base en una evaluación general, aunque no se detallan los benchmarks estándar. Los idiomas declarados son inglés, japonés y latín.

La relevancia de esta ficha es limitada y debe contextualizarse: se trata de un adaptador de nicho, con cero descargas en el momento de la consulta, publicado sin paper ni documentación técnica extensa. Resulta útil como ejemplo de flujo de trabajo de AutoScientist y de adaptación LoRA sobre Gemma 3, pero no como modelo de propósito general para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA sobre el modelo base |
| Parametros totales | 4 000 millones (modelo base); el adaptador LoRA añade un subconjunto de pesos de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Gemma 3 4B, no especificada en la model card) |
| Tipos de cuantizacion | El adaptador se guarda en FP32; el modelo base admite cuantizaciones estándar de Gemma 3 (no detalladas en la card) |
| Idiomas soportados | en, ja, la |
| Licencia | other (hereda las restricciones del modelo base Gemma 3) |
| Formato de pesos | safetensors (PEFT/LoRA, FP32) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-4b-pt`, un transformer decoder-only de 4 000 millones de parámetros. El entrenamiento se realizó con SFT en precisión mixta BF16, manteniendo los pesos LoRA entrenables como maestros FP32 y guardando el adaptador directamente desde esos maestros en FP32 sin cuantización. Los módulos entrenables son `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`, con r=16, alpha=32, dropout 0 y learning rate 1e-5 con scheduler coseno, 2 épocas y 5 evaluaciones intermedias.

El dataset de entrenamiento consta de 30 121 filas en formato de instrucción, con una distribución por dominios que prioriza moda y belleza (25 %) y código (23 %), seguido de tecnología (9 %), matemáticas (4 %), ciencia (4 %), análisis de mercado (4 %) y una larga cola de dominios minoritarios (legal, RR. HH., gobernanza, medicina, viajes, etc.). No se especifica el número de tokens totales ni la composición lingüística del corpus. No se menciona el uso de RLHF o DPO; el único método declarado es SFT. La innovación técnica destacable es el uso de la plataforma AutoScientist para la orquestación del entrenamiento y la evaluación, no una innovación arquitectónica propia.

## Capacidades

- Generación de texto e instrucciones en inglés, japonés y latín, según los idiomas declarados.
- Especialización en dominios concretos: moda y belleza, código, tecnología, matemáticas, ciencia, análisis de mercado, legal, RR. HH. y gobernanza, entre otros.
- Razonamiento de múltiples pasos y respuesta a instrucciones en formato `### Instruction:` / `### Response:` (el modelo base no tiene chat template).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): el nombre del dataset incluye "multimodal", pero la model card no documenta ninguna capacidad multimodal efectiva en el adaptador; se trata de un adaptador de texto sobre `gemma3_text`.
- Modo thinking: no disponible.

## Casos de uso

- Asistente especializado en moda y belleza: el adaptador dedica el 25 % de sus datos a este dominio, por lo que puede emplearse para generar recomendaciones de productos, descripciones de outfits o guías de cuidado personal con un tono más ajustado al corpus de entrenamiento que el modelo base.
- Generación y revisión de código: con un 23 % de datos de código, es adecuado para tareas de autocompletado, explicación de fragmentos y generación de tests en entornos de desarrollo, siempre validando la salida con herramientas externas.
- Soporte técnico de nivel 1: puede gestionar consultas sobre tecnología (9 % del corpus) y derivar casos complejos, usando el formato de instrucción para mantener respuestas estructuradas.
- Análisis de mercado y resúmenes financieros: el 4 % de datos de market-analysis permite generar informes breves y comparativas de productos, útil para equipos de marketing o análisis preliminar.
- Redacción de documentación legal y de RR. HH.: con datos de legal (3 %), hr (3 %) y governance (3 %), puede asistir en la redacción de borradores de políticas internas o cláusulas, siempre con revisión humana obligatoria.
- Tutoría académica y científica: los dominios de ciencia (4 %), matemáticas (4 %) y academic-education (3 %) permiten generar explicaciones paso a paso de conceptos STEM para entornos educativos.
- Atención al cliente multilingüe en inglés y japonés: el adaptador declara soporte para ambos idiomas, por lo que puede integrarse en flujos de soporte para mercados angloparlantes y japoneses, con contexto limitado por la ventana del modelo base.

## Benchmarks y rendimiento

La model card solo reporta una métrica de win rate frente al modelo base en una evaluación general. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Evaluación | Resultado |
|---|---|
| Win rate vs. modelo base (general) | 71 % |

No se detallan los conjuntos de evaluación, el tamaño de la muestra ni la metodología de comparación, por lo que el dato debe interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador FP32 ocupa 0,2 GB; el modelo base Gemma 3 4B requiere aproximadamente 8 GB en BF16, 4-5 GB en cuantización de 4 bits y 2-3 GB en cuantización de 2 bits (estimaciones estándar para 4B, no confirmadas en la card).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para despliegue en BF16 con margen; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para BF16 o cuantización 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y RTX 4070 Ti (12 GB) con cuantización de 4 bits.
- Opciones de despliegue: transformers + PEFT (merge_and_unload), vLLM tras fusionar el adaptador, llama.cpp u Ollama con GGUF generado a partir del modelo fusionado, TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| adaption_shai_multimodal_modes_augmen | 4B (base) + LoRA r=16 | no disponible | other | Hugging Face, 0 descargas |
| google/gemma-3-4b-pt | 4B | no disponible en la card | Gemma license | Hugging Face, ampliamente usado |
| Adaptadores LoRA genéricos sobre Gemma 3 4B | 4B (base) + LoRA | depende del base | variable | Hugging Face, ecosistema PEFT |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada. La comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El adaptador hereda los sesgos del modelo base Gemma 3 y del corpus de entrenamiento, con una sobrerrepresentación de moda y belleza (25 %) y código (23 %) que puede sesgar las respuestas hacia esos dominios.
- Riesgo de alucinación inherente a los modelos de 4B, especialmente en dominios con poca representación en el corpus (medicina 1 %, finanzas personales 1 %, citas 1 %).
- La licencia "other" remite a las condiciones del modelo base Gemma 3; es imprescindible revisar los términos de uso comercial de Gemma antes de desplegar en producción.
- El adaptador se entrenó con el modelo base sin chat template; es necesario usar el formato `### Instruction:` / `### Response:` para obtener resultados coherentes.
- El soporte de latín es declarado pero no está justificado por la distribución del dataset, lo que sugiere un posible desajuste entre idiomas declarados y datos reales.
- No hay información sobre la longitud de contexto efectiva, el comportamiento en conversaciones multi-turno ni la robustez frente a prompts adversariales.
- El repositorio tiene cero descargas y una sola interacción, sin validación comunitaria; no se recomienda su uso en producción sin una evaluación propia.
- El nombre del adaptador incluye "multimodal", pero la model card no documenta capacidades multimodales efectivas; se trata de un adaptador de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shamaksh/adaption_shai_multimodal_modes_augmen
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
- Plataforma Adaption: https://adaptionlabs.ai
- Documentación de PEFT: https://huggingface.co/docs/peft
- Documentación de Gemma 3: https://ai.google.dev/gemma/docs
