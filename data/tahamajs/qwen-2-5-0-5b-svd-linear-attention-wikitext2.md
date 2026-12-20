# tahamajs/qwen-2.5-0.5b-svd-linear-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-svd-linear-attention-wikitext2` es un checkpoint experimental de Qwen2.5-0.5B en el que el autor (tahamajs, vinculado a Hoosha AI) ha sustituido quirurgicamente 18 de las 24 capas de atencion del transformer original por un modulo de atencion lineal factorizada por SVD (`svd_linear_attention`) perteneciente al registro `ATTENTION_REGISTRY` del proyecto NeuralOps. El objetivo es explorar atencion subcuadratica sobre un modelo pequeno (0.5B parametros, hidden_size 896, 14 cabezas de consulta y 2 de clave/valor) sin reentrenar desde cero, mediante destilacion de conocimiento en dos etapas sobre WikiText-2.

El resultado es un modelo de investigacion, no un modelo listo para produccion: la perplejidad final en validacion de WikiText-2 es 3158.09, muy lejos de la del Qwen2.5-0.5B original, aunque supone una recuperacion enorme frente al baseline post-cirugia de 1.207.852,35. Se distribuye bajo licencia MIT, con pesos exclusivamente de atencion (76,62 MB en safetensors) que deben cargarse sobre el modelo base Qwen/Qwen2.5-0.5B aplicando antes la cirugia de atencion.

Su relevancia es metodologica: documenta de forma reproducible (hiperparametros, pasos, tiempos, VRAM pico) como transplantar un mecanismo de atencion alternativo en un LLM existente y recuperar parte de la funcionalidad mediante KD por capas, un flujo util para investigadores que evaluan arquitecturas subcuadraticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder Qwen2 con atencion hibrida: 18/24 capas con `svd_linear_attention` (SVD factorized linear attention con gating de decaimiento exponencial opcional) y 6/24 capas con atencion cuadratica completa en indices [3, 7, 11, 15, 19, 23] |
| Parametros totales | 0.5B (heredados de Qwen/Qwen2.5-0.5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso seq_len=512) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 76,62 MB) mas `config.json` (2,2 KB) y `tokenizer.json` (10,89 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B (hidden_size 896, head_dim 64, 14 cabezas de consulta, 2 cabezas KV, GQA) y aplica el patron de cirugia `hybrid_3_1`: un esquema intercalado 3:1 en el que cada cuarta capa conserva atencion cuadratica completa como "ancla" y las tres restantes se sustituyen por `SVDLinearAttention` mediante el `QwenAttentionAdapter`, que expande las cabezas KV 7x cuando es necesario y respeta el contrato Single-`o_proj`. El modulo soporta causalidad, bidireccionalidad, cross-attention y GQA nativo, y no usa RoPE propio (soportado por el modelo base).

El entrenamiento es una destilacion de conocimiento en dos etapas desde el modelo base: etapa 1 (alineamiento con backbone congelado, 128 pasos, 54,3 s, `lm_head` omitido, MSE y coseno de estados ocultos con peso 0,25) y etapa 2 (KD de representacion multicapa, 293 pasos, 125,8 s, peso 0,50). En total, 421 pasos en 180,4 s con seq_len=512, grad_accum=4 y topk=64, usando autocast FP16 con parametros maestros FP32 y un pico de VRAM de 16.839 MB. La perplejidad causal pasa de 1.207.852,35 (cero-shot tras la cirugia) a 3158,09 en validacion de WikiText-2.

## Capacidades

- Generacion de texto autoregresiva en ingles con arquitectura causal.
- Conversacion multi-turno (pipeline `text-generation`, tag `conversational` heredado del modelo base).
- Atencion subcuadratica en 18 de 24 capas, lo que reduce el coste asintotico frente a atencion cuadratica en secuencias largas (objetivo de investigacion del proyecto).
- Soporte de GQA nativo y cross-attention a nivel de modulo `SVDLinearAttention`.
- Capacidad de razonamiento, codigo o matematicas: no evaluada en la informacion disponible; el modelo esta destilado unicamente sobre WikiText-2 y su perplejidad indica degradacion severa respecto al base.
- Tool calling / function calling: no disponible.
- Modo thinking: no disponible.
- Capacidades multimodales: no disponibles (modelo solo de texto).

## Casos de uso

- Investigacion en atencion subcuadratica: banco de pruebas reproducible para medir el impacto de sustituir atencion cuadratica por atencion lineal SVD en un LLM pequeno, con telemetria completa de KD (perplejidad pre/post, pasos, tiempos, VRAM) que permite comparar variantes del registro `ATTENTION_REGISTRY`.
- Experimentos de cirugia de atencion sobre modelos preentrenados: el patron `hybrid_3_1` y el `QwenAttentionAdapter` sirven como plantilla para transplantar otros mecanismos de atencion (por ejemplo, variantes con decaimiento exponencial) sobre Qwen2.5 sin reentrenar desde cero.
- Estudio de eficiencia memoria/latencia: al conservar solo 6 capas cuadraticas, permite medir el ahorro de memoria y tiempo en secuencias largas frente al Qwen2.5-0.5B original en GPUs consumer, aunque con la advertencia de la calidad degradada.
- Docencia y formacion en destilacion de conocimiento: el flujo de dos etapas (alineamiento con backbone congelado y KD multicapa por MSE/coseno) es un ejemplo didactico de recuperacion de funcionalidad tras una modificacion arquitectonica.
- Validacion de pipelines de carga modular: el modelo sirve para probar la API `load_surgeried_model` de NeuralOps Hub y el flujo manual con `apply_qwen_attention_surgery` + `load_state_dict(strict=False)`.
- Prototipado de decodificacion en entornos de bajo presupuesto: con 0.5B parametros y pesos de atencion de 76,62 MB, cabe en cualquier GPU consumer para pruebas de generacion de texto en ingles, siempre que no se requiera calidad de produccion.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| WikiText-2 Validation Perplexity (final) | 3158.09 | Resultado declarado por el autor, no verificado (`verified: false`) |
| Perplejidad causal pre-KD (Stage 0) | 1207852.35 | Baseline cero-shot tras la cirugia |
| Delta de perplejidad | -1204694.26 | Recuperacion tras la destilacion |
| Pasos totales de optimizacion | 421 | 180,4 s en total; seq_len=512, grad_accum=4, topk=64 |
| VRAM pico de entrenamiento | 16839 MB | FP16 autocast con parametros maestros FP32 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-1,5 GB en FP16 para el modelo de 0.5B, mas overhead de activaciones; los pesos de atencion especificos ocupan 76,62 MB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; el entrenamiento documentado requirio 16.839 MB pico (compatible con RTX 4090, A100, H100).
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores; tambien en CPU con cuantizacion, aunque no se distribuyen pesos cuantizados.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; la carga oficial es via `neuralops.hub.load_surgeried_model` o mediante `transformers` + `apply_qwen_attention_surgery` + `load_state_dict`, lo que implica que los servidores estandar no reconoceran el modulo de atencion sin adaptacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tahamajs/qwen-2.5-0.5b-svd-linear-attention-wikitext2 | 0.5B | No disponible (entrenado con seq_len=512) | 3158.09 (no verificado) | MIT | Hugging Face, pesos solo de atencion |
| Qwen/Qwen2.5-0.5B (modelo base) | 0.5B | 32.768 tokens (segun especificaciones publicas del base) | No disponible en la informacion proporcionada | Apache 2.0 (segun el base) | Hugging Face |
| Otros modelos de atencion subcuadratica de ~0.5B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con el modelo base es la mas relevante: este checkpoint no supera ni iguala al Qwen2.5-0.5B original en calidad (perplejidad de 3158.09 es ordenes de magnitud superior a la de un modelo 0.5B bien entrenado), y su interes es exclusivamente experimental.

## Limitaciones y advertencias

- Calidad muy degradada: la perplejidad de 3158.09 en WikiText-2 indica que el modelo no es apto para produccion ni para tareas que requieran coherencia; es un artefacto de investigacion.
- Pesos incompletos: el repositorio solo contiene pesos de atencion (76,62 MB); es obligatorio descargar Qwen/Qwen2.5-0.5B y aplicar la cirugia antes de cargar, por lo que no funciona con cargadores estandar de `transformers` sin codigo adicional.
- Dependencia de codigo externo: requiere el paquete NeuralOps y el script `scripts/benchmarks/qwen_zoo_train_mix.py` (o la API `neuralops.hub`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Entrenado solo en ingles y solo sobre WikiText-2: no hay evidencia de capacidades multilingues, de codigo, matematicas, tool calling ni agentes.
- Benchmark no verificado: el resultado de perplejidad esta marcado como `verified: false` en el model-index.
- Sin datos de contexto maximo efectivo tras la cirugia: aunque el modulo soporta atencion causal, no se especifica la longitud de contexto soportada ni el comportamiento en secuencias largas.
- Licencia MIT en el repositorio, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0 segun la informacion publica del base); conviene revisar ambas antes de uso comercial.
- Riesgo de alucinacion elevado por la degradacion de la distribucion de probabilidad tras la destilacion parcial.
- Repositorio con muy poca traccion (88 descargas, 0 likes) y creado/actualizado en fechas de 2026; no hay comunidad ni soporte documentado.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-svd-linear-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de benchmarks: https://huggingface.co/Hooshaai/neuralops-results
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
