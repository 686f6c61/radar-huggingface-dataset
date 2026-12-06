# Zesearch/Zevo-Legal-L3

## Resumen

Zevo-Legal-L3 es un adaptador LoRA de tipo SFT para el modelo base meta-llama/Llama-3.1-8B-Instruct, especializado en tareas de razonamiento juridico en ingles. Lo desarrolla Zesearch dentro de su linea Zevo, un sistema de "evolucion autonoma de modelos" en el que el propio sistema elige datos, metodo de entrenamiento y detalles de ejecucion a partir de un modelo base indicado por el usuario. En este caso, la iteracion seleccionada es la 8 y el metodo de la etapa seleccionada es SFT (supervised fine-tuning).

El modelo resuelve el problema de adaptar un LLM generalista de 8.000 millones de parametros a preguntas de opcion multiple y tareas de retencion de casos juridicos, sin necesidad de reentrenar los pesos completos: se distribuye unicamente como adaptador PEFT (0,4 GB de repositorio) que se carga sobre el modelo base original. Su relevancia es doble: por un lado, ofrece un punto de partida para investigacion en derecho asistido por IA; por otro, sirve como ejemplo publico de un pipeline de evolucion automatica de modelos con journal de ejecucion abierto.

La ficha tecnica se limita a lo declarado en la model card: no hay informacion publica sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni detalles de la arquitectura mas alla de heredar la de Llama 3.1 8B Instruct. Las cifras de benchmark publicadas son las del suite de evaluacion propio del autor y deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.1 8B Instruct) + adaptador LoRA |
| Parametros totales | 8.000 millones (modelo base); el adaptador LoRA no declara su numero de parametros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Llama 3.1 8B Instruct soporta 128.000 tokens, pero el autor no lo confirma para este adaptador) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base y del runtime) |
| Idiomas soportados | ingles (en) |
| Licencia | llama3.1 (sujeta a los terminos del modelo base de Meta) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar los pesos del modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre meta-llama/Llama-3.1-8B-Instruct, un transformer decoder-only de 8.000 millones de parametros con atencion causal estandar y RoPE. El repositorio contiene solo el adaptador LoRA, no una copia de los pesos base; el autor indica explicitamente que debe cargarse el modelo base exacto indicado. El checkpoint publicado es el retenido por validacion de la ejecucion, que no tiene por que coincidir con la ultima iteracion entrenada (la seleccionada es la 8), y los resultados de test se evaluaron de forma independiente sin usarse para elegir el checkpoint.

El metodo de entrenamiento de la etapa seleccionada es SFT (supervised fine-tuning), dentro de un proceso de "evolucion autonoma" en el que Zevo decide datos, metodo y ejecucion. No se publican en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.); el interes tecnico esta en el pipeline de seleccion automatica de checkpoints y en la evaluacion por suites separadas de validacion y test.

## Capacidades

- Generacion de texto conversacional en ingles con rol de asistente juridico.
- Razonamiento juridico para preguntas de opcion multiple: identificar la regla o doctrina aplicable, aplicarla a los hechos y descartar opciones competidoras.
- Retencion de casos y holdings juridicos (evaluado con CaseHOLD).
- Conocimiento juridico general medido con MMLU-Law y MMLU-Pro-Law.
- Soporte de chat template de Llama 3.1 con mensajes de sistema, usuario y asistente.
- Formato de respuesta forzado: el ejemplo de la model card termina con una linea `Final Answer: <LETTER>`, lo que facilita el parseo automatico en evaluaciones.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se declara soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Evaluacion academica de modelos juridicos: el adaptador permite reproducir el protocolo de benchmark del autor (MMLU-Law, MMLU-Pro-Law, CaseHOLD) sobre el modelo base Llama 3.1 8B Instruct y comparar con el baseline y la referencia humana declarados.
- Investigacion en evolucion automatica de modelos: el journal publico de la ejecucion permite estudiar como el sistema Zevo selecciona datos, metodo e iteraciones, y como la seleccion por validacion afecta al rendimiento en test.
- Asistente de estudio para derecho en ingles: con el system prompt de la model card, el modelo explica la regla aplicable y descarta opciones, lo que resulta util como herramienta de repaso de preguntas tipo test.
- Clasificacion y respuesta a preguntas de opcion multiple en pipelines de evaluacion: el formato `Final Answer: <LETTER>` facilita la integracion en harnesses automaticos de scoring.
- Prototipado de recuperacion de jurisprudencia: combinado con un sistema RAG sobre textos legales, el adaptador puede usarse para redactar respuestas breves citando la doctrina aplicable (siempre con revision humana).
- Base para fine-tuning adicional: al ser un adaptador LoRA ligero (0,4 GB), sirve como punto de partida para experimentos de especializacion juridica sin reentrenar los 8B parametros completos.
- Demostracion de despliegue PEFT: util para equipos que quieran validar el flujo de carga `PeftModel.from_pretrained` sobre Llama 3.1 en entornos de investigacion.

## Benchmarks y rendimiento

Los datos publicados por el autor son porcentajes sobre su suite de evaluacion. Las suites de validacion y test usan conjuntos distintos y no son intercambiables.

| Benchmark | Validacion (%) | Test (%) |
|---|---:|---:|
| MMLU-Law | 50,00 | 58,90 |
| MMLU-Pro-Law | 25,14 | 32,14 |
| CaseHOLD | 82,43 | 82,96 |
| Promedio de la suite | 52,52 | 58,00 |

| Comparacion (test) | Puntuacion (%) |
|---|---:|
| Baseline inicial (comparacion del paper) | 51,27 |
| Referencia humana (checkpoint de referencia, no precision humana) | 48,63 |
| Zevo-Legal-L3 (test) | 58,00 |

El autor advierte que las comparaciones pueden implicar modelos base distintos y que el baseline de Medicine L2 marcado queda excluido del promedio. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador requiere cargar el modelo base Llama 3.1 8B Instruct. En precision completa (fp16/bf16) se necesitan aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits, unos 8-10 GB; en 4 bits, unos 5-6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para evaluacion a precision completa y lotes grandes; RTX 4090 (24 GB) o RTX A6000 (48 GB) para inferencia en fp16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 12-24 GB usando cuantizacion (por ejemplo, RTX 3090, RTX 4090, RTX 4070 Ti Super) y el modelo base cuantizado; el adaptador LoRA en si es ligero (0,4 GB).
- Opciones de despliegue: transformers + peft (flujo documentado por el autor), vLLM con soporte de adaptadores LoRA, TGI con adaptadores, llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zevo-Legal-L3 | 8B (base) + LoRA | no disponible | Adaptador juridico SFT sobre Llama 3.1 8B Instruct | llama3.1 | Hugging Face (adaptador) |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128.000 tokens | LLM generalista con instrucciones | llama3.1 | Hugging Face |
| Modelos juridicos especializados de 7-8B (por ejemplo, variantes legales de Llama o Mistral) | 7-8B | variable | Fine-tuning completo o adaptadores sobre base juridica | variable | Hugging Face |

La comparativa se limita a la categoria y al modelo base; no se dispone de datos publicos de benchmarks de alternativas juridicas concretas en la informacion proporcionada para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo se publica para investigacion sobre evolucion autonoma de modelos y que las puntuaciones no garantizan fiabilidad en entradas arbitrarias.
- No es un sustituto del juicio profesional juridico; cualquier uso en produccion requiere revision por parte de un profesional cualificado.
- Riesgo de alucinacion: el modelo puede generar reglas, citas o holdings inexistentes; el formato de respuesta forzado reduce la ambiguedad pero no elimina el error.
- Sesgos: no se documentan sesgos especificos, pero al heredar el modelo base y entrenarse sobre datos no publicados, pueden persistir sesgos del corpus juridico y del preentrenamiento de Llama 3.1.
- Limitacion de idioma: solo ingles declarado; no se garantiza rendimiento en castellano ni en otros idiomas.
- Limitacion de contexto: la model card no confirma la ventana de contexto efectiva del adaptador, aunque el modelo base soporta 128.000 tokens.
- Restricciones de licencia: uso sujeto a la licencia llama3.1 de Meta y a los terminos del modelo base; el acceso al modelo base requiere aceptar sus condiciones en Hugging Face.
- El repositorio contiene solo el adaptador, no los pesos base; un despliegue incorrecto (cargar otro modelo base) invalida los resultados.
- El checkpoint publicado es el seleccionado por validacion, no necesariamente el de mejor rendimiento en test.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zesearch/Zevo-Legal-L3
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Ejecucion publica (journal): https://console.zevoai.dev/runs/9bc84820-7f7f-4b41-a349-685e834b2992?from=public
- Coleccion Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Coleccion Legal: https://huggingface.co/collections/Zesearch/zevo-legal-6b14a9ed55c6efc2c72165ff
