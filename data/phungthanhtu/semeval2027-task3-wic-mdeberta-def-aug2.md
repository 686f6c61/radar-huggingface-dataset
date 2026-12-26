# phungthanhtu/semeval2027-task3-wic-mdeberta-def-aug2

## Resumen
`semeval2027-task3-wic-mdeberta-def-aug2` es un adaptador LoRA de tipo "definition-aware" para la tarea Word-in-Context (WiC), desarrollado por el usuario `phungthanhtu` y publicado en Hugging Face el 26 de diciembre de 2026. Se construye sobre el modelo base `phungthanhtu/semeval2027-task3-wic-mdeberta-6lang`, una implementación multilingüe basada en la arquitectura mDeBERTa-v3, y se entrenó con datos aumentados en sueco para la Subtarea 2 de SemEval-2027 Task 3, que consiste en distinguir entre uso y definición de sentido.

El adaptador resuelve el problema de determinar si una definición se corresponde con el uso observado de una palabra en una oración, mediante un formato de entrada triple (`<word> [SEP] <sentence> [SEP] <definition>`) y clasificación binaria. Su relevancia radica en que forma parte de un sistema fallback para la mencionada tarea: un ensemble de dos cross-encoders con umbral global 0,20 y F1 macro oficial de 0,5802. El modelo está publicado con licencia MIT y pensado exclusivamente para investigación.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | mDeBERTa-v3 (transformer encoder) con adaptador LoRA (r=16, alpha=32, dropout=0,1) en `query_proj`, `key_proj`, `value_proj` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio ocupa 0.0 GB y probablemente solo contiene los pesos del adaptador; no se indican cuantizaciones GGUF/ONNX) |
| Idiomas soportados | sueco (entrenamiento); el modelo base declara 6 idiomas, pero no se detallan |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento
El adaptador se aplica sobre un modelo de clasificación de secuencias mDeBERTa-v3 con dos etiquetas (0/1). El adapter LoRA se inserta únicamente en tres matrices de proyección (`query_proj`, `key_proj`, `value_proj`) con rango 16, alpha 32 y dropout 0,1. La entrada esperada es `"<word> [SEP] <sentence with target marked> [SEP] <definition>"`, lo que permite condicionar la clasificación en la definición además del uso.

El entrenamiento se realizó durante 2 épocas sobre datos aumentados del split `dev` (Subtask 2 en sueco) usando el script `tasks/fine_tune_wic_aug.py`, y se reporta un F1 de validación de aproximadamente 0,656. No se dispone de información sobre número de tokens, composición del dataset, ni si se empleó RLHF o DPO. Tampoco se especifican innovaciones técnicas adicionales más allá del uso de LoRA y del formato de entrada triple.

## Capacidades
- Clasificación binaria de tipo Word-in-Context (uso frente a definición de sentido) para una palabra dada en una oración y una definición candidata.
- Soporte multilingüe heredado del modelo base (seis idiomas declarados en el nombre del modelo base, sin detalle).
- Inferencia como cross-encoder (par clasificación) con adaptador PEFT, cargable vía `peft.PeftModel` sobre `AutoModelForSequenceClassification`.
- Aplicación en un ensemble fallback junto a `subtask2_ft` (promedio de probabilidades, umbral 0,20, F1 macro oficial 0,5802).
- No se describe soporte de tool calling, agentes, multi-step reasoning, visión ni modo de pensamiento explícito.

## Casos de uso
- Evaluación de sistemas de desambiguación léxica en investigación: el adaptador permite comparar el rendimiento de un enfoque basado en cross-encoder frente a un juez LLM en SemEval-2027 Task 3 Subtask 2 para sueco.
- Componente de fallback en pipelines de SemEval: cuando el juez LLM principal falle o devuelva baja confianza, el ensemble `subtask2_ft + wic_mdeberta_def_aug2` con umbral 0,20 puede resolver la decisión binaria.
- Clasificación de definiciones candidatas en diccionarios y glosarios: dado un uso en contexto y varias definiciones, el modelo puntúa cuál encaja mejor.
- Detección de usos atípicos en corpus controlados: entradas con definiciones marcadas permiten filtrar oraciones donde el significado se desvía de la definición canónica.
- Generación de datos de entrenamiento para modelos multilingües: usar el adaptador como etiquetador débil sobre datos suecos aumentados antes de entrenar sistemas mayores.
- Validación de cambios en definiciones de diccionario: comprobar si una actualización de definición modifica la clasificación para usos conocidos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks completos en la información disponible. Los únicos datos reportados por el autor son el F1 de validación aproximado de 0,656 durante el entrenamiento y un F1 macro oficial de 0,5802 para el ensemble completo (no para el adaptador aislado).

| Metrica | Valor |
|---|---|
| F1 validacion (aug dev, 2 epocas) | ~0,656 |
| F1 macro oficial (ensemble completo) | 0,5802 |

## Requisitos de hardware
- VRAM estimada: no disponible. El adaptador LoRA (r=16, alpha=32) tiene un tamaño muy reducido (repo 0,0 GB), pero requiere cargar el modelo base mDeBERTa-v3 completo en memoria.
- GPU recomendadas: cualquier GPU con memoria suficiente para el modelo base (típicamente 2-4 GB FP16 en la clase de ~300M parámetros; no confirmado en la información).
- Cabe en GPU de consumo: sí, presumiblemente en GPUs consumer tipo RTX 3060/4060 en FP16, aunque no se aportan cifras concretas.
- Opciones de despliegue: Hugging Face `transformers` + `peft` (única opción documentada en la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (LoRA sobre mDeBERTa-v3) | no disponible | no disponible | F1 val ~0,656; ensemble 0,5802 | MIT | HF, 10 descargas |
| `subtask2_ft` (componente del ensemble) | no disponible | no disponible | combinado en el ensemble | no disponible | no disponible |
| Juez LLM (sistema principal, no especificado) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- Entrenado únicamente para la Subtarea 2 de SemEval-2027 Task 3 en sueco; no debe aplicarse a otros idiomas sin reentrenamiento ni reajuste del umbral.
- El umbral 0,20 está ajustado a los datos en sueco; reutilizarlo a ciegas en otros idiomas está explícitamente desaconsejado por el autor.
- Es un modelo de investigación pensado como fallback, no como sistema principal de producción.
- No se reportan análisis de sesgos; al derivar de mDeBERTa-v3 puede heredar sesgos del corpus de pretraining.
- El repo tiene un tamaño de 0,0 GB, coherente con un adaptador LoRA, pero no se aportan detalles sobre los pesos base ni su huella de memoria.
- Repositorio con 10 descargas y 0 likes; nivel de revisión de la comunidad muy bajo.
- Riesgo de sobreajuste a los datos aumentados de desarrollo (2 épocas sobre `aug dev`), lo que puede limitar la generalización fuera de la distribución de prueba de SemEval.

## Enlaces
- Hugging Face del adaptador: https://huggingface.co/phungthanhtu/semeval2027-task3-wic-mdeberta-def-aug2
- Modelo base: https://huggingface.co/phungthanhtu/semeval2027-task3-wic-mdeberta-6lang
