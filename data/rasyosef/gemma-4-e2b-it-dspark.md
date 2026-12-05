# rasyosef/gemma-4-E2B-it-dspark

## Resumen

Gemma-4-E2B-it-DSpark es un modelo borrador (draft model) para decodificacion especulativa disenado para acelerar la inferencia de `google/gemma-4-E2B-it`, que actua como verificador. Lo desarrolla el usuario rasyosef y se entrena con la libreria `speculators` del proyecto vLLM. Su proposito no es generar texto de forma autonoma, sino proponer bloques de 8 tokens que el verificador valida en una sola pasada forward, de modo que la salida final es identica a la del verificador y la aceleracion es sin perdida de calidad.

El modelo tiene 262.394.113 parametros en bfloat16 (unos 0,3B) y emplea un decoder de estilo Qwen3 con 5 capas, atencion GQA y ventana deslizante en las cuatro primeras capas. Se entrena sobre 200.000 muestras filtradas de Open PerfectBlend, Magpie, Nemotron y UltraChat, con respuestas regeneradas por el propio verificador. Su relevancia actual radica en que la decodificacion especulativa se ha consolidado como la tecnica estandar para reducir latencia en produccion, y este borrador ofrece una mejora media de throughput de 2,38x sobre el verificador sin borrador.

La ficha describe un artefacto de infraestructura mas que un modelo conversacional: su valor se mide en longitud de aceptacion y tokens por segundo, no en benchmarks de conocimiento. Esta publicado bajo licencia Apache 2.0 y se distribuye en formato safetensors para su uso con transformers y vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer estilo Qwen3 (modelo borrador para decodificacion especulativa) |
| Parametros totales | 262.394.113 (~0,3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana deslizante de 512 en las 4 primeras capas; atencion completa en la ultima) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, custom_code) |

## Arquitectura y entrenamiento

El borrador es un decoder de 5 capas con hidden size 1536 y MLP de 4096, 12 cabezas de consulta sobre 4 cabezas KV (GQA, dimension de cabeza 128). Las cuatro primeras capas usan atencion de ventana deslizante con ventana 512 y la ultima usa atencion completa. El bloque de borrador es de 8 tokens y el vocabulario del borrador se reduce a 32.000 tokens a partir de los 262.144 del verificador, seleccionados por frecuencia sobre los datos de entrenamiento. El borrador consume estados ocultos auxiliares de las capas 2, 12, 22, 32 y 34 del verificador.

El entrenamiento se realizo durante 4 epocas con learning rate 4e-4 (AdamW, schedule coseno con 4% de warmup) y una funcion de perdida compuesta `{"ce": 0.1, "tv": 0.9}`. Los datos son 200.000 prompts filtrados de Open PerfectBlend, Magpie, Nemotron y UltraChat, con cada respuesta regenerada por el propio verificador, split 96/4 train/validation, prompts preparados a 2560 tokens y longitud de secuencia de entrenamiento de 8192 con hasta 2048 anclas por muestra. Los estados ocultos del verificador se obtuvieron bajo demanda desde un servidor vLLM en ejecucion y se eliminaron tras su uso, en lugar de almacenarse en disco.

## Capacidades

- Propuesta de tokens para decodificacion especulativa: genera bloques de 8 tokens candidatos que el verificador valida en una sola pasada forward.
- Aceleracion sin perdida: la salida es identica a la del verificador `google/gemma-4-E2B-it`, por lo que no introduce degradacion de calidad.
- Aceptacion adaptativa por dominio: mayor longitud de aceptacion en tareas donde el siguiente token es mas predecible (matematicas y codigo).
- Integracion con vLLM: el servidor carga el verificador automaticamente desde la configuracion y expone un endpoint compatible con OpenAI.
- Compatibilidad con endpoints: etiquetado como `endpoints_compatible`.
- No soporta tool calling, agentes ni vision por si mismo; hereda las capacidades del verificador al que acompana.
- Capacidades multilingues: no disponibles de forma explicita; dependen del verificador.

## Casos de uso

- Servicio de inferencia de baja latencia con Gemma-4-E2B-it: desplegar el borrador junto al verificador en vLLM para reducir el tiempo por token en produccion, con una mejora media de 2,38x en throughput y sin alterar las respuestas.
- Razonamiento matematico interactivo: en cargas donde el modelo resuelve problemas paso a paso, la longitud de aceptacion alcanza 5,74 tokens por paso de verificacion y el throughput sube a 709,1 tokens/s en A100, un 4,23x sobre la linea base.
- Generacion de codigo en pipelines de CI/CD: con 4,62 tokens de aceptacion media en HumanEval y 607,1 tokens/s, es adecuado para autocompletado y generacion de tests en herramientas de desarrollo.
- Asistentes conversacionales de alto volumen: en subsets de question, writing y qa el throughput se situa entre 309 y 333 tokens/s, lo que permite atender mas sesiones concurrentes por GPU.
- Resumen y respuesta sobre documentos (RAG): aunque la aceptacion es menor (2,78 en rag, 2,19 en summarization), mantiene ganancias de 1,75x y 1,51x respectivamente, utiles en pipelines de extraccion y sintesis.
- Traduccion automatica por lotes: con 355,2 tokens/s y 2,11x de mejora, reduce el coste por documento en tareas de traduccion masiva.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: sirve como referencia reproducible (junto a MTP y DFlash2) para medir aceptacion y throughput en un mismo entorno vLLM 0.31.0.

## Benchmarks y rendimiento

Longitud de aceptacion media por subset (tokens confirmados por paso de verificacion, suelo 1,0 y techo 9,0 con bloque de 8):

| Subset | Longitud de aceptacion | pos_0 | pos_3 | pos_7 |
|---|---|---|---|---|
| math_reasoning | 5,736 | 86,7% | 61,4% | 36,5% |
| HumanEval | 4,620 | 81,2% | 45,6% | 20,0% |
| tool_call | 3,169 | 68,5% | 24,0% | 5,6% |
| writing | 3,028 | 65,4% | 21,2% | 7,1% |
| question | 3,002 | 65,4% | 20,8% | 6,6% |
| translation | 2,841 | 60,1% | 20,6% | 4,4% |
| rag | 2,783 | 66,5% | 18,0% | 2,2% |
| qa | 2,534 | 60,0% | 14,3% | 1,9% |
| summarization | 2,191 | 57,1% | 8,3% | 0,4% |

Media ponderada global: 3,417 sobre 100.143 pasos de verificacion.

Throughput en una A100 con concurrencia 1 (tokens/s):

| Subset | Baseline | MTP | DFlash2 | DSpark | Speedup DSpark |
|---|---|---|---|---|---|
| math_reasoning | 167,6 | 520,2 | 626,8 | 709,1 | 4,23x |
| HumanEval | 164,9 | 478,5 | 515,5 | 607,1 | 3,68x |
| tool_call | 155,3 | 346,7 | 321,8 | 369,1 | 2,38x |
| translation | 168,2 | 417,4 | 350,1 | 355,2 | 2,11x |
| rag | 153,3 | 270,8 | 243,6 | 268,3 | 1,75x |
| question | 167,3 | 266,8 | 276,8 | 323,9 | 1,94x |
| writing | 166,7 | 265,2 | 270,2 | 333,1 | 2,00x |
| qa | 166,2 | 257,9 | 265,8 | 309,4 | 1,86x |
| summarization | 159,9 | 237,0 | 220,4 | 240,8 | 1,51x |
| Media | 1,00x | 2,08x | 2,10x | 2,38x | 2,38x |

Configuracion de evaluacion: temperatura 1,0, top_p 0,95, top_k 64, vLLM 0.31.0, una sola A100.

## Requisitos de hardware

- VRAM del borrador: aproximadamente 0,5 GB en bfloat16 para los 262M de parametros, mas los estados ocultos del verificador que se consumen durante la decodificacion.
- VRAM total: la del verificador Gemma-4-E2B-it mas el borrador; el ejemplo oficial usa `--gpu-memory-utilization 0.8`.
- GPU recomendadas: A100 (entorno de referencia de los benchmarks); H100 para mayor throughput; cualquier GPU con suficiente VRAM para el verificador.
- GPU de consumo: el borrador en si cabe en GPU de consumo, pero el requisito real lo marca el verificador.
- Despliegue: vLLM (soporte nativo, carga automatica del verificador), con endpoint compatible con OpenAI. La libreria transformers figura como dependencia; no se documentan opciones para llama.cpp u Ollama.
- Latencia y throughput: en A100 y concurrencia 1, entre 240,8 y 709,1 tokens/s segun subset, con una media de 2,38x sobre el verificador sin borrador.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Aceptacion media | Speedup medio | Licencia |
|---|---|---|---|---|---|
| DSpark (este modelo) | Borrador especulativo DSpark | ~0,3B | 3,417 | 2,38x | Apache 2.0 |
| DFlash2 | Borrador especulativo DFlash2 | No disponible | No disponible | 2,10x | No disponible |
| MTP | Borrador multi-token prediction | No disponible | No disponible | 2,08x | No disponible |
| Sin borrador (baseline) | Verificador solo | ~2B (Gemma-4-E2B-it) | 1,0 | 1,00x | No disponible |

DSpark supera a DFlash2 y MTP en siete de los nueve subsets; MTP es mas rapido en translation (417,4 frente a 355,2 tokens/s) y ligeramente en rag (270,8 frente a 268,3).

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona emparejado con el verificador `google/gemma-4-E2B-it` y no puede usarse para generar texto por si solo.
- Dependencia de version: los benchmarks se obtuvieron con vLLM 0.31.0; otras versiones pueden alterar el rendimiento y la compatibilidad.
- Rendimiento variable por dominio: la aceptacion cae a 2,19 en summarization y 2,78 en rag, por lo que la ganancia es menor en tareas de contexto largo y resumen.
- Cobertura de idiomas no documentada: al reducir el vocabulario a 32.000 tokens por frecuencia, el soporte para idiomas poco representados en los datos de entrenamiento puede verse afectado.
- Riesgo de alucinacion: no aplica al borrador en si, ya que la salida final la produce el verificador; los sesgos y alucinaciones son los del modelo base.
- Licencia Apache 2.0 en el borrador, pero el uso comercial esta sujeto tambien a los terminos del verificador Gemma, que deben revisarse por separado.
- Datos de entrenamiento limitados a 200.000 muestras y a cuatro fuentes concretas; el comportamiento fuera de esa distribucion no esta caracterizado.
- No se documentan cuantizaciones oficiales ni soporte para llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rasyosef/gemma-4-E2B-it-dspark
- Verificador: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio de entrenamiento: https://github.com/rasyosef/train-dspark-draft-models
- Libreria speculators: https://github.com/vllm-project/speculators
- Dataset Open PerfectBlend: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Benchmarks de referencia: https://huggingface.co/datasets/RedHatAI/speculator_benchmarks
- Borrador alternativo DFlash2: https://huggingface.co/rasyosef/gemma-4-E2B-it-dflash2
