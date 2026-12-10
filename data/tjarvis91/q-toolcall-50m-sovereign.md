# tjarvis91/Q-ToolCall-50M-Sovereign

## Resumen

Q-ToolCall-50M-Sovereign es un checkpoint de investigación de la familia de especialistas Qovaryx, desarrollado por el autor de Hugging Face `tjarvis91` (J.E. Herizon LLC, que opera como JE Horizon). Su tarea prevista es redactar el nombre de una herramienta y sus argumentos en un formato de texto estructurado, es decir, un borrador de tool call. El nombre del repositorio es un identificador histórico y el propio autor lo clasifica, a fecha de 9 de diciembre de 2026, como un artefacto de investigación exploratoria archivado que no se ejecuta en ningún instalador de escritorio en producción.

El modelo es un decoder personalizado de 50 millones de parámetros, con anchura 512, 12 capas y un vocabulario de 32.000 tokens, afinado a partir de `tjarvis91/qovaryx-50m-scratch-base`. No es una publicación estándar de Transformers `AutoModel`: requiere cargar la clase `FinanceDecoder` y `DecoderConfig` desde el paquete fuente `bleeding_edge.model.decoder`, que no se incluye en el repositorio. Su relevancia es, por tanto, documental y metodológica más que práctica: sirve como ejemplo de ficha de evaluación interna de alcance muy limitado y de las cautelas que el propio autor aplica a sus resultados.

La licencia declarada es Apache-2.0, el idioma soportado es únicamente inglés y el repositorio ocupa 0,2 GB. El autor insiste en que la clasificación o la generación de texto estructurado no constituyen una señal de trading ni una recomendación de inversión, y que la aplicación Qovaryx 3.1.22.0 distribuida en Microsoft Store es un rebalanceador determinista de carteras de ETF sin IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder personalizado (`FinanceDecoder`), anchura 512, 12 capas |
| Parametros totales | 50M (aproximado, segun nombre del repositorio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`pytorch_model.pt`), mas `config.json`, `tokenizer.json` y `release.json` |

## Arquitectura y entrenamiento

La configuración describe un decoder de tipo transformer con anchura 512, 12 capas y vocabulario de 32.000 tokens. El checkpoint se obtiene por afinado (finetune) del modelo base `tjarvis91/qovaryx-50m-scratch-base`. El autor advierte que el modelo base público inicializado aleatoriamente con nombre similar es un artefacto separado y que su vocabulario y pesos no son intercambiables con esta release; por tanto, configuración y tokenizer deben usarse conjuntamente con este checkpoint concreto.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineación. El cargador histórico importa `FinanceDecoder` y `DecoderConfig` desde `bleeding_edge.model.decoder`, un paquete fuente que no se incluye en el repositorio; el runtime compilado de Q-Office-Suite no sustituye a una instalación del paquete fuente. No se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto estructurado: redacción de nombres de herramientas y argumentos en un formato de texto definido, que es la tarea prevista declarada.
- Clasificación y salida de texto estructurado de ámbito estrecho, según la descripción del autor.
- Soporte de tool calling: únicamente como borrador de la llamada; el autor subraya que una salida del modelo no autoriza la ejecución de ninguna herramienta y que debe validarse el esquema y los permisos antes de su uso.
- Capacidades multilingües: limitadas al inglés, según el campo `language`.
- No se documentan capacidades de razonamiento multi-paso, agentes autónomos, visión, audio ni modo de pensamiento.
- No se documentan etiquetas think en la model card.

## Casos de uso

- Prototipado de esquemas de tool call: usar el checkpoint para generar borradores de nombre y argumentos en un formato estructurado y validarlos contra un JSON Schema antes de cualquier ejecución, dado que su tarea prevista es exactamente esa.
- Investigación sobre modelos de muy bajo coste computacional: servir de referencia para estudiar qué rendimiento se obtiene con un decoder de 50M y 12 capas en tareas de texto estructurado acotadas.
- Evaluación de pipelines de validación: emplear las salidas del modelo como entradas sintéticas para probar validadores de esquema y comprobadores de permisos, ya que el autor insiste en que la salida no autoriza la ejecución.
- Docencia y reproducción metodológica: ilustrar cómo se documenta un artefacto de investigación archivado, con intervalos de confianza binomiales correctos (Clopper-Pearson) en lugar de cotas degeneradas.
- Pruebas de integración de cargadores personalizados: validar la carga de `FinanceDecoder` y `DecoderConfig` desde el paquete fuente en entornos controlados, teniendo en cuenta que no es un `AutoModel` estándar.
- Comparación de tokenizers: estudiar el comportamiento de un vocabulario de 32.000 tokens en la generación de estructuras cortas y muy restringidas.
- No es adecuado para atención al cliente, generación de código en producción, razonamiento matemático, análisis financiero ni recomendación de inversión, según las propias advertencias del autor.

## Benchmarks y rendimiento

| Metrica | Resultado | Conjunto | Notas |
|---|---|---|---|
| json_content | 60 / 60 (media 1.000) | Fixture interno de retencion, n = 60 | Bootstrap degenerado de varianza cero; no citar 1.0 como cota de confianza |
| Intervalo de confianza 95% (Clopper-Pearson, bilateral) | [0,940, 1,000] | Mismo fixture, n = 60 | Calculo exacto indicado por el autor |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor advierte que un fixture interno de n = 60 no establece rendimiento en entradas arbitrarias, documentos desconocidos, esquemas distintos o flujos desplegados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño (50M parámetros, repositorio de 0,2 GB), la inferencia en FP32 requeriría del orden de 0,2 GB de pesos, aunque no se documentan requisitos oficiales.
- GPU recomendadas: no disponible; por tamaño cabría en cualquier GPU consumer moderna, pero el autor no publica recomendaciones.
- GPU consumer: previsiblemente cabe en GPU consumer de gama baja, si bien no hay confirmación oficial ni instrucciones de despliegue.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el cargador histórico requiere el paquete fuente `bleeding_edge.model.decoder`, no incluido en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Q-ToolCall-50M-Sovereign | 50M | no disponible | Borrador de tool call en texto estructurado | Apache-2.0 | Checkpoint PyTorch con cargador personalizado, archivado |
| tjarvis91/qovaryx-50m-scratch-base | 50M (aproximado) | no disponible | Modelo base inicializado desde cero | no disponible | Artefacto separado, pesos no intercambiables |
| Alternativas comerciales de tool calling (p. ej. modelos frontier con function calling) | no disponible | no disponible | Tool calling general | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoría; el autor no publica comparaciones con otros modelos.

## Limitaciones y advertencias

- Artefacto de investigación archivado: no se ejecuta en ningún instalador de escritorio en producción y no hay declaración de disponibilidad para producción.
- Evaluación muy limitada: el único resultado publicado es 60/60 sobre un fixture interno de n = 60, con intervalo Clopper-Pearson de [0,940, 1,000]; no establece rendimiento en entradas arbitrarias, documentos desconocidos, esquemas distintos ni flujos desplegados.
- El bootstrap original produjo un intervalo degenerado de varianza cero; el autor pide explícitamente no citar 1.0 como cota de confianza.
- Clasificación no equivale a señal de trading: las salidas de texto estructurado o clasificación no constituyen señal de trading ni recomendación de inversión.
- Una salida del modelo no autoriza la ejecución de ninguna herramienta; hay que validar esquema y permisos antes de usar.
- Dependencia de un paquete fuente no incluido (`bleeding_edge.model.decoder`); el runtime compilado de Q-Office-Suite no es sustituto.
- No es una release estándar de Transformers `AutoModel`, lo que complica su integración en ecosistemas habituales.
- Idioma limitado al inglés.
- La licencia Apache-2.0 no certifica la procedencia ni la licencia de cada ejemplo de entrenamiento histórico, componente de runtime o dependencia downstream, según el propio autor.
- No se documentan sesgos conocidos ni tasas de alucinación; por el tamaño y el alcance, el riesgo de generalización indebida es alto.
- El nombre del repositorio es un identificador histórico y puede inducir a error sobre el estado real del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjarvis91/Q-ToolCall-50M-Sovereign
- Modelo base: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base
- Registro canónico de superficies y autoridad: https://jehorizon.com/status/
- Rebalanceador de ETF Qovaryx distribuido: https://jehorizon.com/qovaryx/
- Notas de investigación públicas: https://github.com/thron-j/qovaryx-ai-research
- Información de la empresa JE Horizon: https://jehorizon.com/llms.txt
- Metodología del rebalanceador: https://jehorizon.com/qovaryx/methodology/
- Aplicación en Microsoft Store: https://apps.microsoft.com/detail/9PM4GV91FGFC
- Discord de la comunidad (no soporte oficial): https://discord.gg/PtuHZDv5ju
- Soporte: support@jehorizon.com
