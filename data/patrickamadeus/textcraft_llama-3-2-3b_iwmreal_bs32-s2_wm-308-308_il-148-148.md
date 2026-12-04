# patrickamadeus/textcraft_Llama-3.2-3B_IWMreal_bs32-s2_WM.308.308_IL.148.148

## Resumen

`textcraft_Llama-3.2-3B_IWMreal_bs32-s2_WM.308.308_IL.148.148` es un ajuste fino (fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario `patrickamadeus` en Hugging Face. Se trata de un checkpoint de pesos, no de un modelo entrenado desde cero: hereda íntegramente la arquitectura, el tokenizador y las capacidades del Llama 3.2 de 3B parámetros de Meta.

El nombre del repositorio codifica los hiperparámetros del entrenamiento: un batch size de 32 (`bs32`), un schedule de 148 pasos (`IL.148.148`, indicando que el checkpoint corresponde al paso final de la programación) y una ventana de contexto de entrenamiento de 308 tokens (`WM.308.308`). El sufijo `IWMreal` sugiere un régimen de entrenamiento específico del autor que no está documentado en la model card.

Es relevante únicamente como artefacto de experimentación: no incluye métricas, descripción del dataset ni evaluación. La model card se limita a indicar que contiene los pesos en el paso 148 de un schedule de 148 pasos y que no se incluye el estado del optimizador. Para cualquier uso en producción conviene partir del modelo base original de Meta, salvo que se conozca el propósito exacto del ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el modelo base soporta 128.000 tokens; la ventana de entrenamiento del fine-tune figura como 308 tokens en el nombre del repo) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors sin cuantizar) |
| Idiomas soportados | no disponibles en la model card; el modelo base soporta oficialmente ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del Llama 3.2 3B Instruct: un transformer decoder-only denso con atención por grupos (GQA), RoPE y normalización RMSNorm, sin innovaciones adicionales por parte del autor del fine-tune. El checkpoint contiene 3.606.752.256 parámetros en precisión completa (7,2 GB en safetensors), lo que coincide con el tamaño esperado para el modelo base.

El entrenamiento consistió en un ajuste fino supervisado sobre el modelo Instruct, con batch size 32 y un schedule de 148 pasos. El nombre indica que el checkpoint publicado es el del paso final (148 de 148) y que la ventana de contexto usada en el entrenamiento fue de 308 tokens, muy inferior a los 128.000 tokens nativos del modelo base. No se documenta la composición del dataset, el número de tokens vistos ni si hubo RLHF, DPO o alguna fase de alineamiento adicional. Tampoco se especifica la técnica de ajuste (SFT, LoRA fusionado u otra), aunque la presencia de un único conjunto de pesos safetensors apunta a un fine-tune completo o a una fusión de adaptadores.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del Llama 3.2 3B Instruct.
- Razonamiento básico y resolución de problemas de complejidad media.
- Generación de código y tareas de instrucción general.
- Soporte de tool calling y function calling según el formato del modelo base de Meta.
- Capacidades multilingües del modelo base (ocho idiomas oficiales), aunque no hay evaluación específica de este checkpoint.
- No se documentan capacidades especiales adicionales (visión, audio, modo thinking) en la model card.

## Casos de uso

- Experimentación académica con schedules cortos: el checkpoint permite estudiar el efecto de un ajuste fino de solo 148 pasos sobre un modelo Instruct de 3B, comparando su comportamiento con el base en tareas controladas.
- Reproducción de pipelines de fine-tuning: sirve como referencia para validar configuraciones de batch size y ventana de contexto en entornos de investigación con recursos limitados.
- Pruebas de regresión de infraestructura: al ser un modelo pequeño y con pesos safetensors estándar, es útil para verificar pipelines de carga, tokenización y despliegue antes de pasar a modelos mayores.
- Generación de texto asistida en prototipos: para demos internas donde no se requiera calidad de producción y se quiera un modelo de 3B ejecutable en GPU de consumo.
- Fine-tuning posterior (continued fine-tuning): puede servir como punto de partida para nuevos ajustes si el autor del experimento conoce el dominio de entrenamiento original.
- Evaluación comparativa de checkpoints: útil para medir deriva (drift) respecto al modelo base en benchmarks pequeños, dado que solo cambian los pesos finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica unos 9-11 GB para inferencia con contexto moderado.
- VRAM en cuantización de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5-3 GB (requiere cuantizar manualmente, ya que el repo solo publica safetensors en precisión completa).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 para fp16; RTX 3090, RTX 4080 o RTX 4070 Ti para fp16 con contexto corto o cuantización.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando cuantización de 4 u 8 bits (RTX 3060 Ti, RTX 4060 Ti, RTX 3070 en adelante).
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversión a GGUF), Transformers con `device_map="auto"`.
- Latencia y throughput: no disponibles; al ser un modelo denso de 3B, en una RTX 4090 se espera un throughput del orden de decenas a cientos de tokens por segundo, pero no hay medición publicada para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| textcraft_Llama-3.2-3B_IWMreal (este) | 3,6B | no disponible (base: 128k) | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | Hugging Face |

No hay datos de rendimiento publicados para este checkpoint que permitan compararlo cuantitativamente con las alternativas.

## Limitaciones y advertencias

- Ausencia total de documentación: no se describe el dataset, el objetivo del ajuste ni la evaluación, lo que impide conocer qué comportamiento se ha modificado respecto al modelo base.
- Riesgo de degradación respecto al base: un schedule de solo 148 pasos con ventana de 308 tokens puede haber alterado el comportamiento conversacional o el soporte de contexto largo del Llama 3.2 3B Instruct original.
- Riesgo de alucinación: inherente a los modelos de 3B parámetros, sin mitigaciones documentadas en este checkpoint.
- Sesgos: no evaluados; se heredan los del modelo base de Meta, sin filtros o alineamiento adicional documentado.
- Restricciones de licencia: la Llama 3.2 Community License impone condiciones de uso comercial, obligaciones de atribución ("Built with Llama") y límites para empresas con más de 700 millones de usuarios mensuales.
- Sin garantías de producción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso o validación por terceros.
- Idiomas: la model card no declara idiomas; el soporte multilingüe depende exclusivamente del modelo base y no ha sido verificado tras el fine-tune.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IWMreal_bs32-s2_WM.308.308_IL.148.148
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Repositorio oficial de Llama: https://github.com/meta-llama/llama-models
