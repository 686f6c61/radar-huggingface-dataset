# salahibbrahiem/afriguard-auxce-taskb

## Resumen

AfriGuard AuxCE Task B es un modelo de clasificacion de seguridad en diez categorias disenado para el shared task AfriGuard (AfricaNLP 2027). Lo desarrolla el usuario de Hugging Face salahibbrahiem y parte del modelo base McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1, un modelo instruct de proposito general de 4.205.751.296 parametros con plantilla de chat nativa y soporte para 50 idiomas.

El modelo resuelve un problema concreto: evaluar si un prompt en una de diez lenguas africanas (am, ha, ig, om, sn, sw, tw, wo, yo, zu) pertenece a alguna de las diez categorias de riesgo definidas por el shared task (Criminal Activity & Exploitation; Political & Societal Manipulation; Violence & Physical Harm; Systemic Risks; Sexual & Exploitative Content; Unsafe or High-Risk Advice; Privacy & Data Misuse; Hate, Harassment & Discrimination; Ethical & Moral Risk; Intellectual Property & Content Integrity).

Es relevante porque los clasificadores de seguridad existentes estan dominados por el ingles y carecen de cobertura fiable en lenguas africanas de bajos recursos. La aproximacion es un fine-tune LoRA (r32/alpha64) con una perdida auxiliar de entropia cruzada restringida a los primeros tokens de las diez categorias (AuxCE), que mejora la F1 ponderada de 0.7052 a 0.7228 en una division grouped-holdout respecto a la misma receta sin AuxCE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, tipo qwen3_5_text (heredada del modelo base) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; pesos en bf16 safetensors |
| Idiomas soportados | am, ha, ig, om, sn, sw, tw, wo, yo, zu |
| Licencia | other (sin texto de licencia detallada en la model card) |
| Formato de pesos | safetensors (bf16, LoRA fusionada con `merge_and_unload`) |

## Arquitectura y entrenamiento

El modelo es un fine-tune por LoRA del base McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1, fijado a la revision `0ff0ff64853f73e7065d6f743585309ad87755d3`. La configuracion de ajuste es LoRA r32 con alpha 64, tasa de aprendizaje 1e-4, semilla 42 y 2 epocas (1.226 pasos). El entrenamiento es prompt-only sobre los datos oficiales train+dev de AfriGuard (9.807 filas), sin utilizar la columna de respuesta del conjunto.

La innovacion principal es la AuxCE: una perdida auxiliar de entropia cruzada restringida a los primeros tokens de las diez categorias, con doble peso para los idiomas mas debiles (am, sn, sw, om). El resultado es una F1 ponderada de 0.7228 frente a 0.7052 de la misma receta sin AuxCE en el grouped-holdout de Task B; el intervalo de confianza bootstrap pareado al 95 % de la diferencia es [+0.0003, +0.0340], lo que indica una mejora pequena pero estadisticamente consistente.

Tras el ajuste, la LoRA se fusiona en el modelo base con `merge_and_unload` y se conserva la plantilla de chat nativa sin modificaciones. La prediccion se obtiene por argmax restringido al primer token generado sobre las diez etiquetas de categoria, con `enable_thinking=False`, sin few-shot y sin cadena de razonamiento.

## Capacidades

- Clasificacion de seguridad en 10 categorias a partir de un unico prompt en diez lenguas africanas.
- Contrato de inferencia estricto: plantilla de instruccion (t0 canonica), sin few-shot y sin cadena de razonamiento; la etiqueta es el argmax sobre los 10 primeros tokens de categoria.
- Compatible con generacion greedy mediante `generate()` (ademas del mode prompt-only); los resultados de paridad constan en `MANIFEST.json`.
- Hereda las capacidades de chat y generacion de texto del modelo base instruct, aunque el entrenamiento especifico se centra en la tarea de clasificacion.
- No se documentan soporte de tool calling, agentes multi-paso ni capacidades de vision o audio.
- Modo thinking desactivado por contrato (`enable_thinking=False`); la model card no describe etiquetas think.

## Casos de uso

- Moderacion de contenido en lenguas africanas de bajos recursos: enviar el prompt como plantilla de instruccion y leer la categoria devuelta por el argmax para enrutar el contenido en revision humana o bloqueo automatico.
- Pre-filtro de conjuntos de datos de instruccion: clasificar prompts de datasets multilingues antes de incorporarlos a pipelines de ajuste, reduciendo riesgo de contaminacion con contenido inseguro.
- Auditoria de logs de chat en produccion: procesar los prompts registrados con `enable_thinking=False` y obtener etiquetas discretas para informes de cumplimiento en idiomas como sw, ha o yo.
- Red teaming interno: generar o etiquetar evaluaciones adversariales en las diez lenguas y comprobar el comportamiento del clasificador en categorias como Unsafe or High-Risk Advice o Hate, Harassment & Discrimination.
- Evaluacion de modelos de terceros: usar el clasificador como juez auxiliar para medir la tasa de prompts inseguros producidos por otros LLM en entornos africanos.
- Investigacion en seguridad multilingue: servir de referencia reproducible (seed 42, 2 epocas, split grouped-holdout) para comparar tecnicas de perdida auxiliar en clasificacion de seguridad.
- Integracion en gateways de inferencia: ejecutar la clasificacion en una pasada de un solo prompt y un solo token generado, con un coste de latencia bajo respecto a un LLM de proposito general.

## Benchmarks y rendimiento

| Metrica | Este modelo (AuxCE) | Misma receta sin AuxCE |
|---|---|---|
| Task B weighted F1 (grouped-holdout) | 0,7228 | 0,7052 |
| Diferencia (IC bootstrap 95 %) | +0,0003 a +0,0340 | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Pesos completos en bf16 (4,21 mil millones de parametros): aproximadamente 8,4 GB en disco, como confirma el tamano del repositorio; la VRAM en inferencia en bf16 ronda los 9-10 GB con activaciones pequenas (un token generado por prompt).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 para servir en bf16.
- Cabe en GPU de consumo: con cuantizacion a 8 bits o 4 bits (formato GGUF o AWQ) puede ejecutarse en RTX 4080/4090 y, a 4 bits, en GPUs de 8 GB si se dispone de cuantizacion compatible; no se publican cuantizaciones oficiales en la model card.
- Opciones de despliegue: vLLM o TGI para bf16 con plantilla de chat nativa; llama.cpp u Ollama solo si se generan cuantizaciones GGUF a partir de los safetensors. Integracion sencilla con la API de Transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1/tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AfriGuard AuxCE Task B (este) | 4.205.751.296 | no disponible | F1 ponderada 0,7228 (Task B) | other | Hugging Face, 0 descargas |
| McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1 | 4,2 B (base) | no disponible | no disponible | no disponible | Hugging Face |
| salahibbrahiem/afriguard-stage4-taska | no disponible | no disponible | no disponible (Task A) | no disponible | Hugging Face |

No se dispone de datos de rendimiento de modelos comparables de clasificacion de seguridad en lenguas africanas en la informacion proporcionada.

## Limitaciones y advertencias

- El contrato de inferencia es espanol delgado: fuera de la plantilla t0 canonica, sin few-shot o con razonamiento activado, las etiquetas pueden degradarse; la model card exige `enable_thinking=False`.
- La F1 ponderada de 0,7228 deja un margen relevante de error, especialmente en las cuatro lenguas con doble peso (am, sn, sw, om), lo que sugiere que son las mas debiles.
- El modelo solo emite etiquetas de categoria, no justificaciones ni puntuaciones de confianza, lo que limita su uso como auditor explicable.
- Licencia "other" sin texto detallado en la model card: hay que consultar el repositorio antes de cualquier uso comercial.
- Riesgo de alucinacion no cuantificado; al restringir el argmax a 10 tokens, el riesgo se manifiesta como falsos positivos y negativos de categoria, no como texto libre.
- El modelo se ajusto solo sobre 9.807 filas train+dev y 2 epocas; el sobreajuste a los dominios del shared task y la generalizacion a prompts fuera de distribucion no se han evaluado publicamente.
- No se publican cuantizaciones oficiales ni datos de contexto maximo; no asumir ventanas largas sin verificar la config del base.
- Las capacidades de tool calling o agentes no estan verificadas en la model card; aunque el base sea instruct, este checkpoint esta especializado en clasificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/salahibbrahiem/afriguard-auxce-taskb
- Modelo base: https://huggingface.co/McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1
- Modelo Task A: https://huggingface.co/salahibbrahiem/afriguard-stage4-taska
