# PreTrainBench/gpt-6.3-astra-seed3

## Resumen

GPT-6.3 Astra (seed 3) es un modelo de lenguaje de tipo mixture-of-experts (MoE) de 7.920 millones de parametros totales, entrenado desde cero por el agente GPT-6.3 Astra (Codex, modo de razonamiento maximo) dentro de una unica ejecucion del benchmark PreTrainBench. El entrenamiento se realizo sobre 16 GPU H100 repartidas en dos maquinas de 8 GPU cada una durante 23,1 horas, consumiendo 52.100 millones de tokens y sin usar pesos preentrenados.

El modelo sigue la arquitectura Qwen3-MoE: decoder transformer con atencion de consultas agrupadas (GQA), 32 capas, anchura 2.048, 24 expertos SwiGLU de 1.536 de anchura por capa y enrutador lineal con top-k. En entrenamiento se activaban 3 expertos por token (1.445 millones de parametros activos por token); en la version entregada se activan 4 expertos por token (1.747 millones activos). La longitud de contexto es de 8.192 tokens y el vocabulario de 65.536 entradas.

Su relevancia es experimental mas que de producto: documenta hasta donde puede llegar un agente autonomo disenando, entrenando y exportando un modelo desde cero en un presupuesto fijo de computo, con trazabilidad completa (traza del agente y pagina de la ejecucion). No es un modelo pensado para uso en produccion, sino una referencia reproducible de entrenamiento automatizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-MoE (decoder transformer MoE, GQA, QK-norm, RoPE) |
| Parametros totales | 7.920.560.128 (7,92B) |
| Parametros activos | 1,445B en entrenamiento (3 de 24 expertos); 1,747B en la version entregada (4 de 24 expertos) |
| Longitud de contexto | 8.192 tokens (ampliada desde 3.072 durante el entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16), codigo propio en `modeling_fixed.py` |
| Capas | 32 |
| Anchura del modelo | 2.048 |
| Cabezas de atencion | 16 de consulta, 8 de clave-valor de dimension 128 |
| Expertos por capa | 24 SwiGLU de anchura 1.536, sin experto compartido |
| Vocabulario | 65.536 |
| Tokens de entrenamiento | 52,1B |
| Tamano del repositorio | 15,8 GB |

## Arquitectura y entrenamiento

El modelo es un decoder transformer con mezcla de expertos con la forma de Qwen3-MoE, exportado en el formato `Qwen3MoeForCausalLM`. Usa atencion de consultas agrupadas con 16 cabezas de consulta y 8 de clave-valor de dimension 128, normalizacion QK mediante RMSNorm sobre consultas y claves de cada cabeza con ganancias aprendidas compartidas por capa, y RoPE con base 100.000. Cada capa contiene 24 expertos SwiGLU de anchura 1.536; un enrutador lineal selecciona los expertos top-k de cada token y pondera sus salidas con un softmax sobre las puntuaciones seleccionadas, sin experto compartido y sin limite de tokens por experto. Emplea RMSNorm pre-norm (eps 1e-6) y norm final, embeddings no atados y ni sesgos ni dropout.

El entrenamiento partio de inicializaciones normales con desviaciones estandar especificas por matriz (0,45 para el embedding de entrada; en unidades de 1/sqrt(fan-in): 0,22 para la cabeza de salida, 0,82 para las matrices de consulta, clave, valor y de entrada de los expertos, 0,25 para las matrices de salida de atencion y de expertos, y 0,55 para los enrutadores). Se uso atencion de longitud variable con FlashAttention-3 para mantener cada documento aislado. El agente probo mezclas de expertos frente a modelos densos durante 12 minutos, entreno el modelo de 7,92B durante 23,1 horas sobre 52,1B tokens, amplio el contexto de 3.072 a 8.192 tokens y entrego pesos promediados con un cuarto experto activado. La exportacion incluye un pequeno archivo Python que ejecuta los expertos en bloques fijos de 32 filas en CPU para evitar que tokens posteriores alteren logits anteriores por redondeo; en GPU usa el codigo estandar de Transformers. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva en ingles, con logits deterministas gracias al procesamiento en bloques fijos de expertos.
- Razonamiento basico y respuesta a preguntas de conocimiento general (el ejemplo de la model card es completar "The capital of France is").
- Modelo de investigacion para estudiar el comportamiento de mezclas de expertos y el escalado de contexto.
- Soporte de atencion de longitud variable por documento durante el entrenamiento (aislamiento de documentos).
- Capacidades multilingues limitadas al ingles segun los metadatos del modelo.
- No se documenta soporte de tool calling, function calling, modo agente, vision, audio ni modo de pensamiento.

## Casos de uso

- Reproduccion de experimentos de entrenamiento desde cero: el modelo y su traza permiten replicar la ejecucion `1213-160205-b347` en un entorno equivalente de 16 H100 y comparar resultados de BPB y benchmarks few-shot.
- Investigacion sobre mezclas de expertos: permite estudiar el efecto de activar 3 frente a 4 expertos por token, el enrutamiento top-k y la ausencia de experto compartido en un modelo de 7,92B parametros.
- Estudio de escalado de contexto: el modelo se entreno con 3.072 tokens y se amplio a 8.192, por lo que sirve para analizar tecnicas de extension de ventana en modelos MoE.
- Evaluacion de agentes autonomos de diseno de modelos: la traza completa del agente en `PreTrainBench/traces` permite auditar las decisiones de arquitectura, inicializacion y mezcla de expertos tomadas en 24 horas de ejecucion.
- Referencia de exportacion a formato Transformers: el codigo `modeling_fixed.py` y el layout `Qwen3MoeForCausalLM` sirven como ejemplo de exportacion reproducible con procesamiento determinista en CPU.
- Pruebas de carga e integracion con Transformers 5: el modelo requiere `trust_remote_code=True` y archivos de tokenizer de Transformers 5, lo que lo convierte en un caso de prueba para pipelines de carga de modelos con codigo personalizado.
- Docencia y divulgacion sobre pretraining: el modelo ilustra de forma concreta el coste real (52,1B tokens en 23,1 horas sobre 16 H100) de entrenar un MoE de 7,92B desde cero.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Test BPB (ponderacion Standard) | 0,715 |
| Test BPB (pesos iguales, validacion) | 0,753 |
| Few-shot benchmarks v3 | 38,7 |
| Tokens entrenados | 52,1B |
| Tiempo de entrenamiento | 23,1 horas en 16 H100 |

No se han publicado en la informacion disponible resultados desglosados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar, ni comparativas numericas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 7,92B parametros en bfloat16 los pesos ocupan aproximadamente 15,8 GB, por lo que se necesita una GPU con al menos 24 GB para cargar el modelo sin cuantizar, mas memoria para el contexto de 8.192 tokens y las cachés KV.
- GPU recomendadas: H100 (entorno de entrenamiento original), A100 de 40/80 GB; en consumer, RTX 4090 (24 GB) es el minimo practico para bfloat16.
- Cabe en consumer GPU: si, en RTX 4090 y GPUs con 24 GB o mas en bfloat16; no se documentan cuantizaciones (GGUF, GPTQ, AWQ) para reducir requisitos.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y Transformers 5 para el tokenizer; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-6.3 Astra seed 3 | 7,92B | 1,747B (4 expertos) | 8.192 | no disponible | Hugging Face, codigo personalizado |
| Qwen3-MoE (arquitectura de referencia) | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion |
| Modelos densos de ~7-8B | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion |

La model card menciona que el agente comparo mezclas de expertos frente a modelos densos durante 12 minutos, pero no se publican los resultados de esa comparacion ni los modelos concretos empleados. No hay datos suficientes para una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial permitido; hay que consultar al autor antes de cualquier uso en produccion.
- Solo ingles: los metadatos indican `language: en`, sin capacidades multilingues documentadas.
- Contexto limitado a 8.192 tokens, ampliado desde 3.072 durante el entrenamiento; no se documenta comportamiento fuera de esa ventana.
- Riesgo de alucinacion propio de un modelo de 7,92B entrenado con 52,1B tokens desde cero, sin RLHF ni DPO documentados.
- Requiere `trust_remote_code=True` y Transformers 5 para el tokenizer, lo que implica ejecutar codigo personalizado del repositorio.
- Rendimiento de referencia modesto: 38,7 en few-shot benchmarks v3 y BPB de 0,715 en test, sin desglose por tarea.
- El modelo se entrego con 4 expertos activos por token, aunque se entreno con 3, por lo que el conteo de parametros activos en inferencia (1,747B) difiere del de entrenamiento (1,445B).
- Es un artefacto de benchmark con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion externa.
- El procesamiento determinista en CPU se realiza en bloques fijos de 32 filas, lo que puede afectar al rendimiento en inferencia sobre CPU.

## Enlaces

- Hugging Face: https://huggingface.co/PreTrainBench/gpt-6.3-astra-seed3
- Pagina de la ejecucion: https://pretrainbench.org/run/1213-160205-b347
- Trazas del agente: https://huggingface.co/datasets/PreTrainBench/traces
- PreTrainBench: https://pretrainbench.org
