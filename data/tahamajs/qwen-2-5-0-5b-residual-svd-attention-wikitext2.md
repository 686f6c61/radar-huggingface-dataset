# tahamajs/qwen-2.5-0.5b-residual-svd-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-residual-svd-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que el autor (tahamajs / Hoosha AI) ha sustituido quirurgicamente los bloques de atencion del decodificador por el operador `ResidualSVDAttention` (atencion SVD residual de bajo rango) del registro `ATTENTION_REGISTRY` de NeuralOps. El patron de sustitucion es `hybrid_3_1`: 18 de las 24 capas usan la atencion subcuadratica y 6 capas (indices 3, 7, 11, 15, 19 y 23) conservan la atencion cuadratica original como anclas.

Tras la cirugia, el modelo se reentrena mediante destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, split de validacion), reduciendo la perplejidad de 119371.82 a 328.55 en 380 pasos de optimizacion (180.5 s). El resultado es un artefacto de investigacion de 51.37 MB de pesos de atencion (repo de 0.1 GB) que sirve para validar si un operador de atencion alternativo puede recuperar capacidad predictiva sobre un transformer pequeno ya entrenado.

Es relevante ahora porque la atencion subcuadratica es una linea activa de investigacion para reducir el coste cuadratico de la ventana de contexto, y este repositorio ofrece una receta reproducible de "cirugia + destilacion" sobre un modelo abierto pequeno (0.5B) con licencia MIT. No obstante, la perplejidad final (328.55) es muy superior a la del modelo base original, por lo que debe considerarse una prueba de concepto, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2) con atencion hibrida: 18/24 capas con `ResidualSVDAttention` y 6/24 capas con atencion cuadratica completa (patron `hybrid_3_1`) |
| Parametros totales | 0.5B (heredados de Qwen2.5-0.5B; el repo solo publica pesos de atencion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-0.5B; no se especifica en la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors FP16; el autor no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (`en` declarado en la model card) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (51.37 MB) + `config.json` + `tokenizer.json`; requiere cargar el modelo base `Qwen/Qwen2.5-0.5B` y aplicar la cirugia |

## Arquitectura y entrenamiento

La arquitectura parte de `Qwen/Qwen2.5-0.5B` (14 cabezas de consulta, 2 cabezas KV, `head_dim=64`, `hidden_size=896`). El adaptador `QwenAttentionAdapter` reasigna las proyecciones y aplica una expansion 7x de las cabezas KV cuando es necesario, respetando el contrato de `o_proj` unico. El operador `ResidualSVDAttention` soporta atencion causal, bidireccional y cross-attention, pero no soporta GQA nativo ni rotary position embeddings (`supports_rope: N/A`), lo que explica en parte la degradacion de perplejidad respecto al modelo base.

El entrenamiento consiste en una destilacion de conocimiento en dos etapas sobre `wikitext-2-raw-v1`: la etapa 1 (alineamiento con backbone congelado, 115 pasos, 54.2 s) omite `lm_head` y optimiza MSE y coseno por capa con peso 0.25; la etapa 2 (KD multi-capa, 265 pasos, 126.1 s) usa MSE y coseno por capa con peso 0.50. En total, 380 pasos, 180.5 s, `seq_len=512`, `grad_accum=4`, `topk=64`, con autocast FP16 y parametros maestros del estudiante en FP32, alcanzando un pico de 17317 MB de VRAM.

## Capacidades

- Generacion de texto causal autorregresiva en ingles, heredada del modelo base Qwen2.5-0.5B.
- Atencion causal, bidireccional y cross-attention a nivel de modulo (`ResidualSVDAttention`).
- Capacidad de operar con atencion subcuadratica en 18 de las 24 capas, lo que permite estudiar el impacto de operadores alternativos en modelos pequenos.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento en la informacion disponible.
- Capacidades multilingues: solo ingles declarado; no hay evidencia de soporte de otros idiomas.
- El modelo no soporta GQA nativo ni RoPE en las capas sustituidas, lo que limita la fidelidad respecto al modelo base.

## Casos de uso

- Investigacion en atencion subcuadratica: el checkpoint permite medir perplejidad y calidad de generacion de `ResidualSVDAttention` frente a atencion cuadratica completa en un modelo de 0.5B, con una receta reproducible de cirugia y destilacion.
- Validacion de la tuberia NeuralOps: sirve para probar `load_surgeried_model` y el flujo de `apply_qwen_attention_surgery` sobre un modelo abierto pequeno antes de escalar a modelos mayores.
- Experimentos academicos de destilacion de conocimiento: la telemetria publicada (PPL pre-KD 119371.82, post-KD 328.55, 380 pasos) permite reproducir y comparar variantes de KD por capas.
- Prototipado de bajo coste en GPU consumer: al requerir solo 0.5B de parametros y publicar pesos de atencion de 51.37 MB, es viable en tarjetas de gama media para pruebas de concepto.
- Estudio de hibridacion de capas: el patron `hybrid_3_1` con anclas en indices concretos permite analizar que capas toleran mejor la sustitucion por atencion subcuadratica.
- Docencia y divulgacion: ejemplo didactico de sustitucion quirurgica de modulos de atencion y de evaluacion con perplejidad en WikiText-2.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| Perplejidad de validacion | WikiText-2 (`wikitext-2-raw-v1`, split validation) | 328.55 |
| Perplejidad pre-KD (Stage 0) | WikiText-2 | 119371.82 |
| Delta de perplejidad | WikiText-2 | -119043.27 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento alcanzo 17317 MB de pico con FP16 y parametros maestros en FP32. Para inferencia en FP16 de un modelo de 0.5B se espera un consumo del orden de 1-2 GB, aunque el autor no lo documenta.
- GPU recomendadas: no disponible; el entrenamiento se realizo con un pico de 17317 MB, compatible con GPU de 24 GB (RTX 3090/4090, A5000) o superiores (A100, H100).
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 4 GB o mas en FP16, aunque no hay medicion publicada.
- Opciones de despliegue: la model card documenta `neuralops.hub.load_surgeried_model` y la carga manual con `transformers` + `apply_qwen_attention_surgery` + `safetensors`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-residual-svd-attention-wikitext2` | 0.5B | No disponible | 328.55 (declarada por el autor) | MIT | Hugging Face (81 descargas) |
| `Qwen/Qwen2.5-0.5B` (modelo base) | 0.5B | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 (segun el modelo base; no confirmado en la informacion) | Hugging Face |
| Alternativas de atencion subcuadratica en 0.5B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con otros modelos de atencion subcuadratica de la misma categoria; la comparativa se limita al modelo base.

## Limitaciones y advertencias

- La perplejidad final (328.55) es muy elevada en terminos absolutos, lo que indica una degradacion sustancial respecto al modelo base; no es apto para produccion sin un reentrenamiento adicional.
- La destilacion se realizo solo sobre WikiText-2 (dominio enciclopedico en ingles), por lo que la generalizacion a otros dominios e idiomas no esta validada.
- Solo se declara soporte de ingles; no hay evidencia de capacidades multilingues.
- El operador `ResidualSVDAttention` no soporta GQA nativo ni RoPE, lo que puede afectar a la calidad de la atencion en contextos largos.
- Los pesos publicados son solo de atencion (`attention_weights.safetensors`, 51.37 MB); es obligatorio cargar el modelo base `Qwen/Qwen2.5-0.5B` y aplicar la cirugia, lo que introduce dependencia de la version de `transformers` y de NeuralOps.
- La licencia MIT del checkpoint no exime de verificar la licencia del modelo base Qwen2.5-0.5B antes de uso comercial.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`).
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero previsibles dado el tamano (0.5B) y la degradacion de perplejidad.
- El repositorio tiene 81 descargas y 0 likes, lo que sugiere un uso muy limitado y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-residual-svd-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de NeuralOps: https://github.com/tahamajs/NeuralOps
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
