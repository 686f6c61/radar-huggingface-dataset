# positron-ai/Qwen_Qwen3.8-27B-ingest-best-gptq

## Resumen

positron-ai/Qwen_Qwen3.8-27B-ingest-best-gptq es una cuantizacion GPTQ de 4 bits del modelo Qwen/Qwen3.8-27B, publicada por Positron AI el 27 de octubre de 2026 y actualizada el 30 de diciembre de 2026. El artefacto pesa 20,0 GB en el repositorio de Hugging Face y esta etiquetado como compatible con endpoints, con licencia Apache 2.0 heredada del modelo base. Su proposito es ofrecer una build de inferencia en GPU de menor huella de memoria que el original en bf16, manteniendo una alta fidelidad token a token respecto a este.

El modelo base pertenece a la familia Qwen3.5/Qwen3.8 con 27.000 millones de parametros nominales, segun el identificador del modelo base, y esta etiquetado como image-text-to-text, text-generation y conversational bajo la libreria transformers. La cuantizacion emplea GPTQ con pesos de 4 bits, grupo de 64, cuantizacion simetrica y sin desc_act, calibrada con 512 muestras de longitud 8192 de un conjunto mixto multidisciplinar mediante GPTQModel 7.6.0, transformers 5.12.1, torch 2.10.0 y CUDA 12.8.

Su relevancia actual reside en la evaluacion de fidelidad publicada por Positron AI: divergencia KL media de 0,0365 nats por token respecto del bf16 original, percentil 95 de 0,160 y una tasa de coincidencia top-1 del 93,5% sobre 12.000 posiciones generadas con decodificacion greedy en 12 prompts que cubren codigo, ingles tecnico y cientifico, chat multi-turno, arabe, chino, japones y espanol. Estas cifras miden acuerdo con el original, no precision en tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5/Qwen3.8 (tags: qwen3_5); detalles internos no disponibles |
| Parametros totales | 27.000 millones (segun identificador del modelo base; no verificado en el repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada; la calibracion se realizo con secuencias de 8192 tokens |
| Tipos de cuantizacion | GPTQ 4 bits, grupo 64, simetrica, desc_act desactivado, damp 0,05, activaciones sin cuantizar |
| Idiomas soportados | no disponibles oficialmente; la evaluacion de fidelidad cubre arabe, chino, japones y espanol, ademas de ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizados en formato GPTQ); tamano del repo 20,0 GB |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion derivada de Qwen/Qwen3.8-27B, no un modelo entrenado desde cero. La model card no describe la arquitectura interna del base mas alla de las etiquetas de la familia (qwen3_5) y de las modalidades declaradas (image-text-to-text, text-generation, conversational), por lo que no hay datos disponibles sobre numero de capas, atencion, atencion lineal ni composicion del dataset de preentrenamiento o sobre fases de RLHF o DPO.

El proceso documentado es exclusivamente de cuantizacion: GPTQModel 7.6.0 con transformers 5.12.1, torch 2.10.0 y CUDA 12.8, grupo de 64, cuantizacion simetrica, sin desc_act, damp del 0,05, 512 muestras de calibracion de un conjunto universal mixto y longitud de secuencia 8192. La fidelidad se midio en hardware FPGA de Positron AI con el runtime tron el 12 de diciembre de 2026, generando respuestas greedy para 12 prompts fijos y comparando 12.000 posiciones; la divergencia KL es KL(original || esta build) sobre el vocabulario completo, promediada por prompt y luego entre prompts.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y generacion de codigo: la propia evaluacion incluye prompts de codigo y de ingles tecnico y cientifico.
- Procesamiento de entradas de imagen y texto (pipeline declarado image-text-to-text), aunque la model card no detalla tareas de vision concretas.
- Cobertura multilingue observada en la evaluacion: arabe, chino, japones, espanol e ingles.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- Tool calling, function calling, agentes y modos de razonamiento: no disponibles en la informacion proporcionada.
- Cuantizacion: pensado para inferencia en GPU con pesos de 4 bits y activaciones sin cuantizar.

## Casos de uso

- Inferencia general en GPU con presupuesto de memoria ajustado: la build GPTQ de 4 bits reduce la huella del repositorio a 20,0 GB frente al original en bf16, lo que permite desplegar el modelo de 27.000 millones de parametros en aceleradores donde el bf16 no cabe, con un acuerdo top-1 del 93,5% respecto del original.
- Pipelines de chat de produccion: el base esta etiquetado como conversational y text-generation, y la fidelidad se verifico sobre prompts de chat multi-turno con 12.000 posiciones evaluadas, lo que lo hace util como sustituto directo del original cuando el presupuesto de VRAM es limitado.
- Asistentes de codigo y documentacion tecnica: los prompts de evaluacion incluyen codigo e ingles tecnico y cientifico; la build conserva el comportamiento del original con una divergencia KL media de 0,0365 nats por token, suficiente para tareas de generacion de codigo que requieren alta similitud con el modelo de referencia.
- Atencion multilingue para mercados de habla hispana, arabe, china y japonesa: el informe de evaluacion declara explicitamente prompts en arabe, chino, japones y espanol, de modo que se ha verificado el comportamiento del modelo cuantizado en esos idiomas frente al bf16.
- Despliegue con vLLM/TGI mediante endpoints compatibles: el tag endpoints_compatible y el formato safetensors GPTQ con activaciones sin cuantizar encajan con servidores de inferencia GPU que consumen checkpoints GPTQ.
- Prototipado y evaluacion comparativa: la model card recomienda comparar esta build frente al original y frente a otros formatos cuantizados antes del despliegue, por lo que sirve como candidato en experimentos de seleccion de formato cuantizado dentro de un mismo servidor.
- Aplicaciones multimodales ligeras: el tag image-text-to-text indica que el base admite entradas de imagen junto a texto; util para tareas donde ya se dispone de una descripcion textual generada por otro componente y se quiere el modelo como capa de razonamiento, aunque no se documentan tareas de vision específicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo publica metricas de fidelidad frente al modelo original:

| Metrica de fidelidad | Esta build |
|---|---|
| Divergencia KL media respecto al original (nats por token, menor es mejor) | 0,0365 |
| Divergencia KL percentil 95 (media de los valores por prompt) | 0,160 |
| Coincidencia top-1 de token con el original | 93,5% |

Estas cifras se midieron sobre estas mismas pesos, en hardware FPGA de Positron AI con el runtime tron, el 12 de diciembre de 2026, con 12 prompts fijos (codigo, ingles tecnico y cientifico, chat multi-turno, arabe, chino, japones y espanol) y 12.000 posiciones. La propia model card advierte de que describen el acuerdo con el original, no la precision en una tarea, y que no deben compararse con divergencias KL medidas sobre otros textos o promediadas de otra forma, como los resultados de llama.cpp sobre WikiText.

## Requisitos de hardware

- No se declaran requisitos de VRAM ni GPU objetivo en la model card (los campos Target runtime y Hardware target figuran como n/a).
- El tamaño del repositorio es de 20,0 GB; el modelo se publica en pesos GPTQ de 4 bits, por lo que la memoria necesaria para los pesos ronda esa cifra y debe sumarse el espacio de cache KV y activaciones segun la longitud de contexto, que no se documenta.
- No hay GPU recomendadas publicadas (A100, H100, RTX 4090 u otras); no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada. Con 20,0 GB de pesos cuantizados, encaja en tarjetas con al menos 24 GB de VRAM solo si el contexto se mantiene corto, pero este dato es una estimacion de entorno y no una recomendacion del autor.
- Opciones de despliegue: la libreria declarada es transformers y el artefacto esta marcado como endpoints_compatible. Compatibilidad con vLLM, llama.cpp, Ollama o TGI no disponible en la documentacion; el formato GPTQ con activaciones sin cuantizar es el habitual en servidores GPU, pero no se verifica aqui.
- Latencia y throughput: no disponibles. La evaluacion se realizo en hardware FPGA con el runtime tron, sin cifras de velocidad publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| positron-ai/Qwen_Qwen3.8-27B-ingest-best-gptq | 27.000 millones (nominal) | no disponible | KL media 0,0365 nats/token; top-1 93,5% frente al bf16 original; sin benchmarks de tareas | Apache 2.0 | Hugging Face, 152 descargas, 0 likes |
| Qwen/Qwen3.8-27B (modelo base) | 27.000 millones | no disponible en la informacion proporcionada | Referencia bf16 de la comparacion de fidelidad; sin cifras de tareas en esta ficha | Apache 2.0 | Hugging Face (referenciado como base_model) |
| Otras cuantizaciones de Qwen/Qwen3.8-27B (GGUF, AWQ, etc.) | 27.000 millones | no disponible | no disponible | Apache 2.0 (heredada) | no disponible en la informacion proporcionada |

No se dispone de datos de modelos comparables de terceros en la informacion proporcionada; la model card recomienda comparar esta build contra el original y contra otros formatos cuantizados antes de desplegar.

## Limitaciones y advertencias

- Las metricas publicadas (KL y coincidencia top-1) miden acuerdo con el modelo original en 12 prompts y 12.000 posiciones, no precision en tareas; no sirven como sustituto de benchmarks de evaluacion.
- Las cifras de KL dependen del texto y del metodo de promediado; la propia model card prohibe compararlas con resultados de llama.cpp sobre WikiText u otras mediciones.
- La cuantizacion introduce degradaciones acumulativas: percentil 95 de KL de 0,160 frente a la media de 0,0365 indica colas de divergencia en algunos prompts o posiciones.
- Sesgos conocidos: no disponibles en la informacion proporcionada. Al derivar del modelo base, hereda los sesgos de este.
- Riesgo de alucinacion: no evaluado en la model card; el modelo base es un generador de texto conversacional sin datos de calibracion de factualidad publicados.
- Longitud de contexto no documentada; la calibracion a 8192 tokens no garantiza estabilidad en contextos mas largos.
- Idiomas: no hay lista oficial de idiomas soportados, solo los observados en la evaluacion (arabe, chino, japones, espanol, ingles).
- Licencia Apache 2.0 en el artefacto, con la advertencia de que se siguen aplicando la licencia y las restricciones de uso del modelo original.
- Compatibilidad de runtime no garantizada fuera de transformers y de los endpoints compatibles; los campos Target runtime y Hardware target figuran como n/a.
- Se trata de un artefacto de terceros (positron-ai) sobre el modelo de Qwen; la trazabilidad de la calibracion se basa en la declaracion del autor (conjunto universal mixto, 512 muestras, longitud 8192).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/positron-ai/Qwen_Qwen3.8-27B-ingest-best-gptq
- Modelo base referenciado: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper, blog, repositorio de codigo y demos: no disponibles en la informacion proporcionada.
