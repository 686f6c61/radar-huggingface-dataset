# Zesearch/Zevo-Law-L1

## Resumen

Zevo-Law-L1 es un adaptador LoRA especializado en derecho en inglés, desarrollado por Zesearch sobre el modelo base meta-llama/Llama-3.1-8B-Instruct. Forma parte del programa Zevo de "evolución autónoma de modelos" en nivel de autonomía L1: el usuario especifica los datos de entrenamiento, el método y el modelo base, mientras que Zevo elige los detalles de ejecución. El checkpoint publicado corresponde a la iteración 3, seleccionada por validación, y se entrenó mediante SFT (supervised fine-tuning).

El modelo está orientado a tareas de razonamiento jurídico, en particular a la respuesta de preguntas legales de opción múltiple siguiendo el formato IRAC (Issue, Rule, Application, Conclusion). Su relevancia radica en que sirve como caso de estudio reproducible de un pipeline de evolución autónoma de modelos: el repositorio incluye el journal del run público y los metadatos de evaluación, y el paper asociado documenta la metodología.

Al tratarse de un adaptador LoRA y no de pesos completos, el repositorio ocupa solo 0,4 GB y requiere cargar el modelo base Llama-3.1-8B-Instruct por separado, con la revisión exacta indicada por el autor (0e9e39f249a16976918f6564b8830bc894c89659). El idioma declarado es únicamente inglés y la licencia es la de Llama 3.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B) con adaptador LoRA |
| Parametros totales | 8B en el modelo base; el adaptador LoRA no reporta su número de parámetros |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Llama 3.1 8B soporta 128K tokens) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización dependería del modelo base) |
| Idiomas soportados | Inglés (en) |
| Licencia | llama3.1 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA), librería peft |

## Arquitectura y entrenamiento

Zevo-Law-L1 no es un modelo entrenado desde cero, sino un adaptador LoRA sobre meta-llama/Llama-3.1-8B-Instruct, un transformer decoder-only denso de 8.000 millones de parámetros. El adaptador se entrenó con SFT (supervised fine-tuning) en la iteración 3 de un run de evolución autónoma de nivel L1, donde Zevo selecciona los detalles de ejecución y el usuario fija los datos, el método y el modelo base.

El checkpoint publicado es el retenido y seleccionado por validación, que no tiene por qué ser la última iteración entrenada. Los resultados de test se evaluaron de forma independiente y no se usaron para la selección del checkpoint. El autor indica que el repositorio contiene pesos de inferencia, ficheros de tokenizer y configuración, y metadatos de evaluación, pero excluye el estado del optimizador y los logs internos de ejecución. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en inglés con foco en razonamiento jurídico.
- Respuesta a preguntas legales de opción múltiple con formato estructurado IRAC (Issue, Rule, Application, Conclusion) y línea final "Final Answer: <letra>", según el prompt de sistema del ejemplo de carga.
- Conversación multi-turno mediante chat template (el tokenizer y el chat template se incluyen en el repositorio).
- Capacidad de razonamiento jurídico evaluada en benchmarks específicos del dominio (CaseHOLD, MMLU-Law, MMLU-Pro-Law).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.
- Capacidades multilingües: no disponibles; el modelo declara únicamente inglés.

## Casos de uso

- Evaluación de pipelines de evolución autónoma de modelos: el adaptador y su run público sirven como referencia reproducible para investigar cómo Zevo selecciona checkpoints y métodos de entrenamiento en tareas de dominio.
- Clasificación y respuesta de preguntas legales de opción múltiple: el modelo está entrenado para emitir una respuesta final con letra y un razonamiento IRAC conciso, útil en prototipos de exámenes o cuestionarios jurídicos en inglés.
- Investigación en fine-tuning con LoRA sobre Llama 3.1 8B: el adaptador es un ejemplo ligero (0,4 GB) de SFT en un dominio especializado, reutilizable como plantilla de carga con PEFT.
- Asistente legal de primera línea para documentación interna: puede generar explicaciones estructuradas de conceptos jurídicos en inglés, siempre con revisión humana y sin sustituir el juicio profesional.
- Benchmarking de modelos legales: sus puntuaciones en CaseHOLD, MMLU-Law y MMLU-Pro-Law permiten comparar adaptadores de dominio frente a baselines y referencias humanas del paper.
- Educación jurídica y generación de material de estudio: el formato IRAC forzado en el prompt de sistema facilita producir explicaciones paso a paso para casos de práctica en inglés.
- Análisis de jurisprudencia en tareas de recuperación y clasificación: CaseHOLD evalúa la capacidad de identificar la holding correcta en textos judiciales, lo que encaja con pipelines de clasificación documental.

## Benchmarks y rendimiento

Los resultados publicados en la model card son porcentajes; las medias de suite ponderan por igual cada benchmark dentro del split. Validación y test usan conjuntos distintos y no son intercambiables.

| Metrica | Valor (%) |
|---|---:|
| Media de suite en validación | 50,80 |
| Media de suite en test | 52,41 |
| Baseline inicial en test (comparación del paper) | 51,27 |
| Referencia humana en test (comparación del paper) | 48,63 |

Benchmarks de validación:

| Benchmark | Valor (%) |
|---|---:|
| CaseHOLD | 60,96 |
| MMLU-Law | 56,47 |
| MMLU-Pro-Law | 34,97 |

Benchmarks de test:

| Benchmark | Valor (%) |
|---|---:|
| MMLU-Law | 60,74 |
| MMLU-Pro-Law | 36,24 |
| CaseHOLD | 60,24 |

Notas del autor: el baseline y la referencia humana siguen las tablas del paper; los baselines compartidos del modelo inicial se promedian entre sus evaluaciones de referencia y se excluye el baseline marcado de Medicine L2; L4 usa el baseline de su modelo base seleccionado. "Human Ref." denota un checkpoint de referencia entrenado por humanos, no precisión humana, y las comparaciones pueden implicar modelos base distintos.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un adaptador LoRA sobre Llama 3.1 8B, los requisitos los marca el modelo base. En FP16/BF16 se estiman aproximadamente 16 GB de VRAM para los pesos más overhead de activaciones y KV cache; en cuantización de 4 bits, del orden de 6-8 GB, aunque la cuantización no está documentada para este adaptador.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para despliegue en servidor; en consumer, RTX 4090 (24 GB) permite FP16 con contexto moderado, y GPUs de 8-12 GB pueden servir con cuantización del base.
- Cabe en consumer GPU: sí, siempre que se cargue el modelo base en cuantización adecuada; el adaptador en sí ocupa 0,4 GB.
- Opciones de despliegue: carga con transformers + peft (ejemplo oficial de la model card), vLLM o TGI con soporte de adaptadores LoRA, y llama.cpp/Ollama si se fusiona o convierte el adaptador sobre el base cuantizado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas directas con modelos de la misma categoría en la información disponible. Como referencia estructural, el modelo se apoya en Llama 3.1 8B Instruct (8B parámetros, contexto de 128K en el base, licencia llama3.1), y sus resultados en MMLU-Law, MMLU-Pro-Law y CaseHOLD pueden compararse con el baseline inicial del paper (51,27% de media en test) y con la referencia humana del paper (48,63%), aunque el autor advierte que estas comparaciones pueden implicar modelos base distintos.

| Modelo | Parametros | Contexto | Media test | Licencia | Formato |
|---|---|---|---|---|---|
| Zevo-Law-L1 | 8B (base) + LoRA | No disponible | 52,41% | llama3.1 | Adaptador PEFT |
| Baseline inicial (paper) | No disponible | No disponible | 51,27% | No disponible | No disponible |
| Human Ref. (paper) | No disponible | No disponible | 48,63% | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo se publica para investigación sobre evolución autónoma de modelos; las puntuaciones describen únicamente la suite evaluada y no garantizan fiabilidad en entradas arbitrarias.
- Los outputs pueden ser incorrectos o sesgados; el autor indica explícitamente que no sustituye el juicio legal profesional.
- Idioma limitado a inglés; no hay soporte multilingüe declarado.
- Licencia llama3.1: el uso está sujeto a la licencia del modelo base y a sus términos en Hugging Face, que requieren aceptar las condiciones upstream para acceder a los pesos base.
- Es un adaptador, no pesos completos: hay que cargar la revisión exacta del base (0e9e39f249a16976918f6564b8830bc894c89659) y usar el tokenizer y chat template del repositorio.
- El checkpoint es una iteración intermedia seleccionada por validación (iteración 3), no necesariamente la última entrenada.
- Riesgo de alucinación en citas o normas jurídicas no verificado en la información disponible; se recomienda validación humana en cualquier uso profesional.
- El repositorio excluye estado del optimizador y logs internos de ejecución, lo que limita la reproducibilidad completa del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zesearch/Zevo-Law-L1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Paper: https://arxiv.org/pdf/2612.22933
- Run público: https://console.zevoai.dev/runs/95bff91d-5d65-4b04-8e60-fa79bae5c5fc?from=public
- Colección Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Colección Law: https://huggingface.co/collections/Zesearch/zevo-law-6b14a9ed55c6efc2c72165ff
