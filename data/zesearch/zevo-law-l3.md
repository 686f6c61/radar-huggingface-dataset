# Zesearch/Zevo-Law-L3

## Resumen

Zevo-Law-L3 es un adaptador LoRA para el modelo base meta-llama/Llama-3.1-8B-Instruct, especializado en tareas juridicas y publicado por Zesearch (Zevo). Forma parte de un ejercicio de "evolucion autonoma de modelos" en el que el propio sistema Zevo selecciona los datos de entrenamiento, el metodo y los detalles de ejecucion a partir de un modelo base especificado por el usuario. El resultado es un adaptador de bajo rango entrenado mediante SFT (supervised fine-tuning) sobre la iteracion 8 del run, seleccionada por validacion.

El modelo resuelve el problema de adaptar un LLM generalista de 8.000 millones de parametros al dominio legal en ingles, con enfasis en tareas de razonamiento juridico tipo multiple-choice (MMLU-Law, MMLU-Pro-Law) y en la identificacion de la regla o doctrina aplicable (CaseHOLD). Su relevancia actual es doble: por un lado, demuestra un flujo de entrenamiento automatizado y reproducible (el run publico expone el journal del experimento); por otro, ofrece un punto de partida ligero (0,4 GB de adaptador) para experimentacion en NLP juridico sin necesidad de reentrenar el modelo completo.

Al tratarse de un adaptador PEFT, no incluye los pesos del modelo base y requiere descargar y aceptar la licencia de Llama 3.1 en Hugging Face. El modelo esta pensado para investigacion sobre evolucion autonoma de modelos, no para uso en produccion juridica real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B) con adaptador LoRA (PEFT) |
| Parametros totales | 8.000 millones (modelo base); adaptador LoRA de bajo rango (tamano del repo: 0,4 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1 8B Instruct; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador LoRA via PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre meta-llama/Llama-3.1-8B-Instruct, un transformer decoder-only de 8.000 millones de parametros con atención por grupos (GQA) y ventana de contexto de 128.000 tokens. El adaptador es de tipo LoRA de bajo rango y se carga con la libreria `peft` sobre el modelo base, de modo que el repositorio solo contiene los pesos del adaptador, el tokenizer y los ficheros de configuracion y metadatos de evaluacion.

El entrenamiento se realizo mediante SFT (supervised fine-tuning) en la iteracion 8 del run `9bc84820-7f7f-4b41-a349-685e834b2992`, seleccionada por validacion (no necesariamente la ultima iteracion entrenada). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; indica que los datos, el metodo y los detalles de ejecucion fueron elegidos por el sistema Zevo y que el journal completo esta disponible en el run publico. Los resultados de test se evaluaron de forma independiente y no se usaron para seleccionar el checkpoint.

## Capacidades

- Generacion de texto y razonamiento juridico en ingles, orientado a preguntas de opcion multiple y a la aplicacion de reglas y doctrinas.
- Analisis de casos: identificacion de la regla controlante, aplicacion a los hechos y descarte de opciones competidoras (patron de prompt sugerido en la model card).
- Respuesta en formato estructurado con linea final `Final Answer: <LETTER>`, util para evaluacion automatica.
- Soporte de chat multi-turno mediante la plantilla de chat incluida en el repositorio.
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Evaluacion academica de razonamiento juridico: usar el adaptador para responder preguntas tipo MMLU-Law y MMLU-Pro-Law con el prompt de sistema de la model card, comparando resultados con el modelo base sin adaptar.
- Clasificacion de holdings judiciales: aplicar el modelo a tareas tipo CaseHOLD para identificar la regla sostenida en un fragmento de sentencia, aprovechando su entrenamiento especifico en este benchmark (82,96 % en test).
- Investigacion sobre evolucion autonoma de modelos: reproducir o auditar el run publico para estudiar como Zevo selecciona datos y metodos de entrenamiento sobre un modelo base fijo.
- Prototipado de asistentes juridicos de bajo coste: desplegar el adaptador sobre Llama 3.1 8B en una GPU consumer para experimentar con flujos de consulta legal en ingles antes de escalar a modelos mayores.
- Generacion de explicaciones razonadas para revision humana: el formato de salida con analisis conciso y respuesta final facilita la supervision por parte de un jurista en entornos de formacion.
- Benchmarking de adaptadores LoRA en dominio legal: servir como referencia para comparar tecnicas de fine-tuning (SFT frente a otras) sobre el mismo modelo base y el mismo conjunto de evaluacion.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes; validacion y test usan conjuntos distintos y no son comparables entre si):

| Metrica | Validacion (%) | Test (%) |
|---|---:|---:|
| MMLU-Law | 50,00 | 58,90 |
| MMLU-Pro-Law | 25,14 | 32,14 |
| CaseHOLD | 82,43 | 82,96 |
| Media del suite | 52,52 | 58,00 |

Comparaciones de referencia citadas en la model card:

| Referencia | Test (%) |
|---|---:|
| Baseline inicial (comparacion con paper) | 51,27 |
| Human Ref. (checkpoint de referencia disenado por humanos) | 48,63 |
| Zevo-Law-L3 (media del suite en test) | 58,00 |

La model card advierte que las comparaciones con baseline y Human Ref. siguen las tablas del paper, que las medias de baseline se promedian entre evaluaciones de referencia y que las comparaciones pueden involucrar modelos base distintos. No se aportan resultados de MMLU general, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0,4 GB; el modelo base de 8B requiere aproximadamente 16 GB en FP16/BF16, unos 8-10 GB en cuantizacion de 8 bits y unos 5-6 GB en 4 bits (estimaciones estandar para Llama 3.1 8B, no publicadas en la model card).
- GPU recomendadas: A100 40/80 GB o H100 para FP16 con contexto largo; RTX 4090 (24 GB) o A10G (24 GB) para FP16 sin contexto extendido; RTX 3090/4080 (16-24 GB) en cuantizacion.
- Cabe en GPU consumer: si, en GPUs de 16 GB o mas con cuantizacion de 4 u 8 bits, y en 24 GB en FP16.
- Opciones de despliegue: transformers + peft (flujo documentado), vLLM y TGI requieren fusionar el adaptador con el modelo base o usar soporte de adaptadores LoRA; llama.cpp y Ollama requieren convertir el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zevo-Law-L3 | 8B (adaptador LoRA) | 128k (heredado) | Juridico en ingles, SFT | llama3.1 | Hugging Face (requiere aceptar Llama 3.1) |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128k | Generalista, instrucciones | llama3.1 | Hugging Face |
| Modelos juridicos especializados de 7-8B (por ejemplo, variantes legales basadas en Llama o Mistral) | 7-8B | variable | Fine-tuning legal en ingles | variable | Hugging Face |

No se dispone de datos de benchmarks comparables de terceros en la informacion proporcionada para establecer una comparativa cuantitativa fiable frente a otros adaptadores juridicos.

## Limitaciones y advertencias

- El modelo se publica para investigacion sobre evolucion autonoma de modelos; los autores advierten que las puntuaciones no garantizan fiabilidad en entradas arbitrarias.
- No sustituye el juicio profesional juridico; los outputs pueden ser incorrectos o sesgados.
- Solo soporta ingles segun los metadatos; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion en citas normativas, jurisprudencia y hechos, especialmente fuera de los benchmarks evaluados.
- La licencia llama3.1 impone restricciones de uso comercial y requiere aceptar los terminos del modelo base en Hugging Face; el adaptador no incluye los pesos base.
- El checkpoint liberado es el seleccionado por validacion en la iteracion 8, no necesariamente el de mejor rendimiento en test.
- Las comparaciones con baseline y Human Ref. proceden de tablas de paper y pueden involucrar modelos base distintos, por lo que no son estrictamente homogeneas.
- No se documentan sesgos especificos ni evaluaciones de seguridad; el uso en produccion requiere validacion adicional y supervision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zesearch/Zevo-Law-L3
- Run publico del experimento: https://console.zevoai.dev/runs/9bc84820-7f7f-4b41-a349-685e834b2992?from=public
- Coleccion Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Coleccion Law: https://huggingface.co/collections/Zesearch/zevo-law-6b14a9ed55c6efc2c72165ff
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
