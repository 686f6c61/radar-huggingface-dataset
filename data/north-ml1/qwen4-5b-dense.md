# North-ML1/Qwen4-5B-Dense

## Resumen

Qwen4-5B-Dense es una derivada comunitaria no oficial del modelo Qwen4-35B-A3B, publicada por el usuario North-ML1 bajo licencia Apache-2.0. No ha sido creada ni respaldada por el equipo de Qwen. Se trata de una conversion estructural sin entrenamiento: parte de un modelo Mixture-of-Experts (MoE) de 56,8B parametros almacenados y lo transforma en un modelo denso de 5,07B parametros mediante poda de expertos y reduccion drastica de la tabla de embeddings de n-gramas.

El proceso consiste en conservar unicamente 16 de los 256 expertos enrutados por capa (seleccionados por masa de enrutamiento) y hacer que todos ellos se ejecuten en cada token con una compuerta softmax, eliminando asi la seleccion top-k. Ademas, la tabla de embeddings n-grama hasheada (PLE) se reduce de 20,5B a 0,25B parametros, y se eliminan la torre de vision y la cabeza de prediccion multi-token (MTP).

Es relevante como caso de estudio de conversion MoE-a-denso sin entrenamiento, pero el propio autor advierte que es mucho mas debil que el modelo base: la perplejidad en held-out es de 39,0 frente a 8,72 del original (4,5 veces peor). No sigue instrucciones en su estado actual y debe tratarse como punto de partida para destilacion o entrenamiento continuado, no como modelo de chat utilizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Qwen4 (30 capas Gated-DeltaNet + 10 capas de atencion indexada, 4 hyper-connections), convertida a densa; sin torre de vision ni cabeza MTP |
| Parametros totales | 5.064.914.051 (4,82B computados por token + 0,25B tabla de lookup n-grama) |
| Parametros activos | No aplica (modelo denso tras la conversion; el base era MoE con ~3B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en bf16 en el repo; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer hibrido de 40 capas: 30 capas Gated-DeltaNet y 10 capas de atencion indexada, con 4-stream hyper-connections. Es un MoE con 256 expertos enrutados por capa (8 activos) mas un experto compartido, una tabla de embeddings n-grama hasheada (PLE) de 20,5B parametros inyectada en la capa 2, una cabeza MTP y una torre de vision, sumando 56,8B parametros almacenados.

La conversion realizada por North-ML1 es puramente estructural, sin entrenamiento ni healing. Primero se calibro con 48 secuencias de 1024 tokens (web, chat, razonamiento y codigo, provenientes de fineweb-edu, ultrachat_200k, OpenThoughts-114k y CodeAlpaca), registrando la masa de enrutamiento por experto y capa. Se conservaron los 16 expertos con mayor masa por capa (que en el base solo acumulan el 20-28% de la masa de enrutamiento, principal fuente de perdida de calidad) y se recortaron las filas del router. Despues se aplico el "un-MoE": `num_experts_per_tok = num_experts = 16`, de modo que todos los expertos conservados se ejecutan en cada token con una compuerta softmax sobre los 16 mas el experto compartido, sin seleccion top-k.

La tabla n-grama se redujo 83 veces (de 20,5B a 0,25B parametros) sin entrenamiento: se fijo `ngram_vocab_size_base` de 10.000.000 a 120.000, de modo que cada una de las 16 cabezas hash tiene ~120k buckets en lugar de ~10M, usando el propio hash del modelo. Cada bucket nuevo toma la fila antigua del n-grama mas frecuente que hashea en el, contado sobre 6M tokens separados de calibracion y evaluacion (29M n-gramas distintos vistos, 99,99% de buckets rellenados). Este relleno midio mejor que una media ponderada por conteo (PPL 39,0 frente a 43,2); eliminar la tabla por completo da PPL 138. Los unicos cambios ademas de la nueva tabla n-grama son recortes; los ids de expertos conservados por capa estan en `unmoe_kept_experts.json`.

## Capacidades

- Generacion de texto a nivel de lenguaje: el modelo produce texto coherente localmente pero no sigue instrucciones en su estado actual (el ejemplo greedy del autor repite el prompt en bucle).
- Razonamiento y codigo: la perplejidad medida sugiere que conserva cierta capacidad en dominios de codigo (PPL 27,32 en el subconjunto de codigo) y razonamiento (13,07), aunque muy degradada respecto al base.
- Soporte de tool calling / function calling: no disponible; no se documenta y el modelo no sigue instrucciones.
- Soporte de agentes y razonamiento multi-paso: no disponible en el estado actual.
- Capacidades multilingues: no disponibles; no se documentan idiomas.
- Capacidades especiales: no dispone de vision (torre eliminada) ni de prediccion multi-token (cabeza MTP eliminada). No hay modo thinking documentado.

## Casos de uso

- Punto de partida para destilacion: el modelo puede usarse como inicializacion para destilar el comportamiento de Qwen4-35B-A3B, aprovechando que conserva la estructura hibrida y parte de los expertos mas usados, con un coste computacional de 4,82B parametros por token.
- Entrenamiento continuado (continued pretraining): dado que no ha recibido healing, un ciclo de entrenamiento sobre datos de alta calidad podria recuperar parte de la calidad perdida por la poda, especialmente en los dominios web y chat donde la PPL es mas alta (157,95 y 41,00).
- Investigacion sobre poda de expertos: sirve para estudiar el impacto de conservar solo el 6,25% de los expertos por capa y como afecta la masa de enrutamiento a la calidad final, con datos de ablacion ya publicados en la model card.
- Estudio de compresion de tablas n-grama: el repositorio documenta el efecto de reducir la tabla PLE 83 veces y distintas estrategias de relleno de buckets, util para investigar embeddings hasheados en modelos hibridos.
- Prototipado en hardware limitado: con 5,07B parametros en bf16 (~10,1 GB) puede ejecutarse en una unica GPU consumer para experimentos de inferencia o fine-tuning ligero, aunque su calidad conversacional es insuficiente para produccion.
- Base para investigacion de alineacion y seguridad: permite comparar como se degradan las capacidades de seguir instrucciones y los comportamientos de seguridad tras una conversion estructural agresiva sin safety tuning adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta perplejidad en held-out (24 secuencias de 1024 tokens, sin entrenamiento):

| Variante | Parametros | PPL | web | chat | reasoning | code |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 56,8B almacenados, ~3B activos | 8,72 | 9,19 | 5,83 | 3,63 | 29,79 |
| 16 expertos + tabla n-grama completa (20,5B) | 25,3B | 30,48 | 95,56 | 29,50 | 12,25 | 24,98 |
| Este modelo: 16 expertos + tabla 0,25B | 5,07B | 39,00 | 157,95 | 41,00 | 13,07 | 27,32 |
| 16 expertos, sin tabla n-grama | 4,82B | 138,2 | 514,6 | 199,6 | 40,2 | 88,5 |
| 32 expertos + tabla completa (no publicado) | 27,3B | 16,46 | 48,02 | 13,27 | 7,73 | 14,89 |

Verificado end-to-end con `transformers` 5.26 `from_pretrained`: PPL 38,97 en el mismo conjunto de evaluacion. El autor advierte que con un conjunto de evaluacion pequeno cabe esperar unos pocos por ciento de ruido.

## Requisitos de hardware

- VRAM estimada para inferencia: ~10,1 GB en bf16 (5,07B parametros); ~5,1 GB en cuantizacion de 8 bits y ~2,5-3 GB en 4 bits, aunque no se publican variantes cuantizadas oficiales.
- GPU recomendadas: cualquier GPU con al menos 12-16 GB de VRAM para bf16 (RTX 4080/4090, A10, L4, A100, H100). Para cuantizacion 4 bits cabria en GPUs de 6-8 GB.
- Cabe en GPU consumer: si, en RTX 3090, RTX 4080, RTX 4090 y superiores en bf16; en GPUs de 8 GB con cuantizacion.
- Opciones de despliegue: `transformers >= 5.26` con soporte nativo `qwen4_moe` (sin codigo remoto). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser una arquitectura hibrida con tabla n-grama, el soporte en estos motores no esta garantizado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-5B-Dense (este modelo) | 5,07B | no disponible | 39,00 | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen4-35B-A3B (base) | 56,8B almacenados, ~3B activos | no disponible | 8,72 | Apache-2.0 | Hugging Face (oficial) |
| Variante 32 expertos + tabla completa (no publicada) | 27,3B | no disponible | 16,46 | Apache-2.0 | No publicada |

No se dispone de informacion sobre otros modelos densos de ~5B comparables en la documentacion proporcionada; los unicos puntos de referencia son el modelo base y las ablaciones internas del autor.

## Limitaciones y advertencias

- Gran perdida de calidad por la poda de 240 de 256 expertos por capa y la reduccion de la tabla n-grama 83 veces, sin healing posterior. La PPL es 4,5 veces peor que la del base.
- No sigue instrucciones en su estado actual: el ejemplo greedy con el prompt "What is the capital of France? Answer in one sentence." produce repeticiones del propio prompt.
- Vision y prediccion multi-token eliminadas; el modelo es solo texto.
- Conjunto de calibracion pequeno (49k tokens), por lo que la seleccion de expertos favorece los cuatro dominios usados (web, chat, razonamiento y codigo).
- No esta safety-tuned mas alla de lo que sobreviva del modelo base.
- Riesgo de alucinacion elevado dada la degradacion de la calidad y la falta de alineacion.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor desaconseja explicitamente su uso como modelo de chat; el modelo base es del equipo Qwen y esta derivada no esta respaldada por ellos.
- Idiomas soportados no documentados; se desconoce el comportamiento multilingue tras la poda.
- No hay soporte documentado en motores de inferencia de alto rendimiento (vLLM, TGI, llama.cpp), lo que limita el despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/North-ML1/Qwen4-5B-Dense
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fichero de expertos conservados: `unmoe_kept_experts.json` (incluido en el repositorio del modelo)
- Tokenizer de compatibilidad: `tokenizer-compat/` en el repositorio del modelo base
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion proporcionada.
