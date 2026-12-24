# tahamajs/qwen-2.5-0.5b-primal-attention-wikitext2

## Resumen
`qwen-2.5-0.5b-primal-attention-wikitext2` es un checkpoint derivado de Qwen/Qwen2.5-0.5B en el que se han sustituido 18 de las 24 capas de atencion del decodificador por el operador `primal_attention` (atencion primal mediante SVD asimetrico de kernel), publicado por el autor `tahamajs` dentro del proyecto NeuralOps/Hoosha AI "Attention Surgery Zoo". El modelo conserva el resto del backbone Qwen2.5-0.5B y se ha recuperado mediante destilacion de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), pasando de una perplejidad de 139,84 tras la cirugia a 26,12 en validacion.

Su relevancia es metodologica mas que de uso general: forma parte de un banco controlado que compara arquitecturas de atencion subcuadraticas sobre un mismo modelo base, con pesos de atencion publicados (123,89 MB en safetensors), metricas crudas en el dataset `Hooshaai/neuralops-results` y un leaderboard asociado. Es un modelo de 0,5B parametros, licencia MIT, entrenado solo en ingles y pensado para investigacion reproducible, no para despliegue en produccion como asistente general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen2 con atencion hibrida: 18/24 capas con `primal_attention` y 6/24 capas de atencion cuadratica completa ancla (indices 3, 7, 11, 15, 19, 23); patron `hybrid_3_1` |
| Parametros totales | 0,5B (heredados de Qwen/Qwen2.5-0.5B) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento de destilacion uso `seq_len=512`) |
| Tipos de cuantizacion | No disponible; los pesos de atencion publicados estan en safetensors y el uso de referencia es FP16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (123,89 MB), `config.json` (2,2 KB), `tokenizer.json` (10,89 MB); requiere cargar el backbone Qwen2.5-0.5B y aplicar la cirugia |
| Tamano del repo | 0,1 GB |
| Libreria | neuralops |
| Descargas / likes | 458 descargas, 1 like |

## Arquitectura y entrenamiento
El modelo parte de Qwen2.5-0.5B, un transformer causal denso con 24 capas, `hidden_size=896`, 14 cabezas de consulta y 2 cabezas KV (`head_dim=64`), es decir, atencion con GQA 14:2. La "cirugia" reemplaza las proyecciones de atencion en 18 de las 24 capas mediante `QwenAttentionAdapter`, que expande las cabezas KV 7x donde es necesario y respeta el contrato de `o_proj` unica. El modulo `PrimalAttention` es un operador de atencion subcuadratica basado en SVD asimetrico de kernel en representacion primal; segun la model card admite modo causal, bidireccional y cross-attention, pero no soporta GQA nativo ni RoPE declarado (`supports_rope: N/A`). Se preservan 6 capas de atencion cuadratica como anclas para estabilizar el modelo.

El entrenamiento es una destilacion de conocimiento en dos etapas: etapa 0 (post-cirugia, sin entrenar) con perplejidad causal de 139,84 en WikiText-2; etapa 1 de alineacion con backbone congelado y `lm_head` puenteado, 126 pasos en 54,5 s con MSE y coseno de estados ocultos por capa (peso 0,25); y etapa 2 de destilacion de representaciones multicapa, 288 pasos en 125,4 s con peso 0,50. En total, 414 pasos y 180,1 s con `seq_len=512`, `grad_accum=4` y `topk=64`, alcanzando 26,12 de perplejidad final. El pico de VRAM reportado durante el entrenamiento es de 15.638 MB en FP16 con parametros maestros FP32. No se reporta RLHF ni DPO.

## Capacidades
- Generacion de texto causal autoregresiva en ingles.
- Razonamiento y comprension de lenguaje basicos heredados de Qwen2.5-0.5B (sin evaluacion especifica publicada en esta ficha).
- Soporte de atencion bidireccional y cross-attention a nivel de modulo `PrimalAttention` (util para experimentos de atencion, no para el pipeline estandar de generacion).
- Capacidades conversacionales declaradas por la etiqueta `conversational` del pipeline, aunque el ajuste realizado es sobre modelado de lenguaje en WikiText-2.
- No se documentan tool calling, function calling, modo de razonamiento explicito, vision ni audio.
- No se documenta soporte multilingue: unicamente `en`.

## Casos de uso
- Investigacion comparativa de atencion subcuadratica: el checkpoint permite medir el coste en perplejidad de sustituir 18/24 capas de atencion por `primal_attention` frente a otras variantes del mismo zoo sobre el mismo backbone y dataset.
- Reproduccion de experimentos de destilacion de conocimiento: las metricas de las dos etapas (126 y 288 pasos, tiempos y pesos de MSE/coseno) permiten replicar el protocolo de recuperacion de un modelo cirugiado.
- Pruebas de integracion con la libreria NeuralOps: sirve para validar la API `load_surgeried_model` y el `ATTENTION_REGISTRY` en entornos de desarrollo.
- Estudio de arquitecturas hibridas: la mezcla 3:1 entre capas primal y anclas cuadraticas es un caso concreto para analizar el equilibrio entre eficiencia computacional y calidad de modelado.
- Prototipado de bajo coste en GPU consumer: con 0,5B parametros y pesos de atencion de 123,89 MB, cabe en tarjetas de gama media para pruebas de generacion de texto en ingles.
- Docencia y demostraciones sobre modificacion quirurgica de bloques de atencion en transformers, usando un modelo abierto con licencia MIT.
- Evaluacion de perplejidad en pipelines de investigacion que necesiten un modelo pequeno con baseline conocido (26,12 en WikiText-2 validacion).

## Benchmarks y rendimiento

| Modelo | Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|---|
| qwen-2.5-0.5b-primal-attention-wikitext2 | Causal Language Modeling | wikitext-2-raw-v1 (validacion) | Perplejidad | 26,12 | No (`verified: false`) |

Datos de telemetria del proceso de destilacion:

| Etapa | Valor | Notas |
|---|---|---|
| Perplejidad causal pre-KD (etapa 0) | 139,84 | Baseline zero-shot tras la cirugia |
| Perplejidad causal post-KD | 26,12 | Validacion final |
| Delta de perplejidad | -113,71 | Recuperacion |
| Etapa 1 (alineacion con backbone congelado) | 126 pasos, 54,5 s | `lm_head` puenteado; MSE + coseno (0,25) |
| Etapa 2 (KD multicapa) | 288 pasos, 125,4 s | MSE + coseno (0,50) |
| Total | 414 pasos, 180,1 s | `seq_len=512`, `grad_accum=4`, `topk=64` |
| VRAM pico de entrenamiento | 15.638 MB | FP16 autocast, maestro FP32 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware
- Inferencia en FP16: el backbone Qwen2.5-0.5B ronda 1 GB de pesos; los pesos de atencion publicados son 123,89 MB. VRAM estimada en FP16: aproximadamente 1,2-1,5 GB para pesos, mas overhead de cache KV.
- Entrenamiento/destilacion: 15.638 MB de VRAM pico segun la model card, por lo que requiere GPU con al menos 16 GB.
- GPU recomendadas: para entrenamiento, A100, H100 o RTX 4090 (16 GB o mas). Para inferencia, cualquier GPU consumer con 4 GB o mas (RTX 3060, RTX 4060, RTX 4090) deberia ser suficiente en FP16.
- Despliegue: el uso de referencia es via `neuralops.hub.load_surgeried_model` o `transformers` + `apply_qwen_attention_surgery`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.
- El checkpoint no es autocontenido: exige descargar Qwen/Qwen2.5-0.5B como base y aplicar el script de cirugia antes de cargar `attention_weights.safetensors`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-2.5-0.5b-primal-attention-wikitext2 | 0,5B | No disponible | 26,12 (validacion, no verificado) | MIT | Hugging Face (tahamajs) |
| Qwen/Qwen2.5-0.5B (base) | 0,5B | No disponible en la informacion proporcionada | No disponible | No disponible en la informacion proporcionada | Hugging Face |
| Otras variantes del Attention Zoo (Hoosha AI) | 0,5B | No disponible | No disponible | No disponible | Leaderboard de Hooshaai |
| No disponible (no se identifican alternativas adicionales en la informacion proporcionada) | - | - | - | - | - |

No se dispone en la informacion proporcionada de valores comparativos de perplejidad de Qwen2.5-0.5B base ni de otras variantes del zoo, por lo que la comparacion cuantitativa no puede completarse.

## Limitaciones y advertencias
- Modelo de investigacion: el entrenamiento se limita a WikiText-2 en ingles, por lo que no se garantiza calidad en generacion abierta, conversacion ni tareas de codigo o matematicas.
- Perplejidad de 26,12 marcada como no verificada (`verified: false`) por el autor; conviene reproducirla antes de usarla como referencia.
- Solo ingles (`en`); el rendimiento en castellano no esta evaluado y previsiblemente sera degradado.
- `PrimalAttention` no soporta GQA nativo ni RoPE (`supports_rope: N/A`), lo que exige el adaptador `QwenAttentionAdapter` y limita su portabilidad a otros backbones.
- La carga requiere aplicar la cirugia sobre el backbone base antes de cargar los pesos; el estado guardado no es un modelo completo y un `from_pretrained` directo fallara.
- Riesgo de alucinacion elevado por el tamano (0,5B) y por la destilacion sobre un dataset pequeno de modelado de lenguaje.
- No se documentan sesgos especificos, pero al heredar la arquitectura y el tokenizer de Qwen2.5-0.5B y entrenarse en WikiText-2, es esperable el sesgo del corpus de Wikipedia y del modelo base.
- Licencia MIT permitida para uso comercial, aunque el modelo no esta pensado para produccion.
- La model card incluye una politica de divulgacion de uso de IA (TM-AIP v1.1) que puede afectar a la citacion academica del trabajo.
- El ejemplo de codigo de la model card hace referencia a `Hooshaai/qwen-2.5-0.5b-primal-attention-wikitext2`, mientras que el repositorio real es `tahamajs/qwen-2.5-0.5b-primal-attention-wikitext2`; hay que ajustar el identificador.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-primal-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Leaderboard Attention Zoo: https://huggingface.co/spaces/Hooshaai/Attention-Zoo-Leaderboard
- Metricas crudas: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset de evaluacion: https://huggingface.co/datasets/Salesforce/wikitext
- Politica de uso de IA: https://tahamajlesi.me/ai-policy/
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
