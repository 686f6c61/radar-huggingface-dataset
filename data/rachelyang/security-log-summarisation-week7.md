# RachelYANG/security-log-summarisation-week7

## Resumen

security-log-summarisation-week7 es un modelo de resumen (summarization) obtenido mediante fine-tuning de google/flan-t5-small sobre registros de seguridad sinteticos. Lo publica el usuario RachelYANG como demostracion practica del curso ISOM5160, con fines exclusivamente docentes y de investigacion. El modelo toma un log de seguridad como entrada y genera una plantilla de resumen en ingles.

Se trata de un modelo encoder-decoder T5 de 76.961.152 parametros (aproximadamente 77 millones), con una ventana de entrada de 512 tokens y una salida maxima de 64 tokens nuevos. El entrenamiento se realizo sobre 400 filas de entrenamiento, 100 de validacion y 50 de evaluacion, extraidas de slices CSV del dataset DaveyD347/sanitized-incident-logs (configuracion `sessions`, licencia CC BY 4.0).

Su relevancia es limitada fuera del aula: no es un modelo de produccion ni un control de seguridad, y el propio autor advierte que las salidas pueden omitir o inventar hechos. Aun asi, resulta util como ejemplo reproducible de un pipeline de fine-tuning de resumen con T5 en CPU y como referencia de evaluacion con ROUGE-L y BERTScore sobre datos sinteticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5, variante flan-t5-small) |
| Parametros totales | 76.961.152 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens de entrada; 64 tokens nuevos de salida como maximo |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32 por defecto) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura T5 estandar en su variante small, con encoder y decoder transformer y el esquema de preentrenamiento de flan-t5-small (ajuste instruccional sobre T5). El fine-tuning se realizo con AutoTokenizer y AutoModelForSeq2SeqLM, learning rate 5e-5, batch size 2, un maximo de 3 epocas, early stopping con paciencia 1, seleccion del mejor checkpoint por validation loss, semilla 42 y ejecucion en CPU.

Los datos de entrenamiento son 400 filas procedentes de slices CSV del dataset DaveyD347/sanitized-incident-logs (configuracion `sessions`), con 100 filas de validacion separadas y 50 de evaluacion no usadas en entrenamiento. Los registros y las referencias de resumen son sinteticos y generados por plantilla, no telemetria real de incidentes. El formato de entrada requiere el prefijo `summarise the security log:\n` y la generacion se hace con 4 beams y sin sampling. No se documenta RLHF, DPO ni ninguna innovacion de decodificacion especulativa.

## Capacidades

- Generacion de resumen extractivo y abstractivo de registros de seguridad en ingles.
- Resumen condicionado por instruccion mediante el prefijo `summarise the security log:\n`.
- Generacion determinista con beam search (4 beams, sin sampling).
- Procesamiento de entradas de hasta 512 tokens, con truncacion automatica de las que exceden ese limite.
- Salida limitada a 64 tokens nuevos, adecuada para resumenes breves tipo plantilla.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Demostracion docente de fine-tuning de resumen: sirve para ilustrar en clase el ciclo completo de preparacion de datos, entrenamiento en CPU y evaluacion con ROUGE-L y BERTScore sobre un modelo T5 pequeno.
- Generacion de borradores de resumen de logs sinteticos: en un entorno de laboratorio se puede usar para convertir registros de ejemplo en resumenes de una linea que sirvan como punto de partida para revisión humana.
- Pruebas de pipeline de resumen: util para validar la integracion de AutoTokenizer y AutoModelForSeq2SeqLM en un flujo de inferencia antes de sustituir el modelo por uno mayor.
- Comparacion de tecnicas de evaluacion: permite contrastar metricas de similitud (ROUGE-L, BERTScore) frente a exactitud factual en un conjunto de 50 filas sinteticas.
- Experimentos de truncacion: dado que las 50 entradas de evaluacion superan los 512 tokens, el modelo sirve para estudiar el impacto de la truncacion en la calidad del resumen.
- Reproducibilidad de experimentos: con semilla 42 y configuracion fija, se puede replicar el entrenamiento para verificar resultados en un entorno controlado.
- Base para fine-tuning posterior: al ser un modelo pequeno con licencia apache-2.0, puede servir como punto de partida para adaptaciones docentes a otros dominios de logs.

## Benchmarks y rendimiento

El model-index de la model card no declara resultados. La unica evaluacion publicada es la observada por el autor sobre 50 filas:

| Modelo | ROUGE-L F1 | BERTScore-F1 |
|---|---:|---:|
| base (flan-t5-small) | 0.0784 | 0.8013 |
| fine_tuned | 0.6368 | 0.9389 |

BERTScore calculado con roberta-large, capa 17, sin reescalado. Las 50 entradas superaron los 512 tokens y fueron truncadas. Las puntuaciones miden similitud con referencias sinteticas de plantilla, no exactitud factual.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (77 M de parametros); en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; el entrenamiento documentado se ejecuto en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) acelera la inferencia.
- Cabe en GPU consumer: si, en todas las gamas actuales, e incluso en CPU.
- Opciones de despliegue: transformers (AutoModelForSeq2SeqLM), llama.cpp no aplica por ser T5, TGI y vLLM segun soporte de la arquitectura T5 en la version correspondiente; Ollama no dispone de soporte nativo documentado para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| security-log-summarisation-week7 | 76,9 M | 512 tokens entrada / 64 salida | ROUGE-L 0.6368, BERTScore 0.9389 en 50 filas sinteticas | apache-2.0 | Hugging Face |
| google/flan-t5-small (base) | 76,9 M | 512 tokens | ROUGE-L 0.0784, BERTScore 0.8013 en el mismo conjunto | apache-2.0 | Hugging Face |
| google/flan-t5-base | 247,6 M | 512 tokens | no disponible en esta informacion | apache-2.0 | Hugging Face |
| google/mt5-small | 300,6 M | 512 tokens | no disponible en esta informacion | apache-2.0 | Hugging Face |

La comparacion con flan-t5-base y mt5-small se ofrece solo como referencia de tamano y familia; no se dispone de resultados de benchmarks de esos modelos sobre este conjunto.

## Limitaciones y advertencias

- Uso exclusivamente docente y de investigacion; no es un control de seguridad ni una prueba de compromiso.
- Las salidas pueden omitir o inventar hechos; se requiere revision humana en cualquier uso.
- La truncacion a 512 tokens puede eliminar evidencia importante: las 50 entradas de evaluacion superaban ese limite.
- Las metricas miden similitud con referencias sinteticas de plantilla, no exactitud factual.
- Fallo conocido documentado: un ejemplo SSH descrito como mantenimiento rutinario sin respaldo en la fuente.
- No subir logs confidenciales a la demo.
- Solo ingles; sin capacidades multilingues.
- Licencia apache-2.0, que permite uso comercial, pero el modelo no esta pensado ni validado para produccion.
- Entrenado sobre datos sinteticos; el rendimiento sobre telemetria real de incidentes no esta evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/RachelYANG/security-log-summarisation-week7
- Modelo base: https://huggingface.co/google/flan-t5-small
- Dataset: https://huggingface.co/datasets/DaveyD347/sanitized-incident-logs
