# oakmonday3/OpenThai2.2-Qwen4-35b-a3b-uncensored

## Resumen

OpenThai2.2-Qwen4-35b-a3b-uncensored es una edicion no oficial de los pesos de iapp/OpenThai2.2-Qwen4-35b-a3b (version v2.2.1, publicada el 7 de diciembre de 2026), un modelo multimodal de tipo MoE con arquitectura Qwen4 y 56.823.261.843 parametros totales en el repositorio. La edicion, realizada por el usuario oakmonday3, aplica una ablacion de direcciones de rechazo (refusal-direction ablation) sobre 78 tensores de las capas 8 a 33, sin reentrenamiento, para reducir la tasa de negativas del modelo base.

El modelo conserva la arquitectura y el pipeline image-text-to-text del original, con soporte de tailandes e ingles, licencia Apache-2.0 y pesos en safetensors BF16 repartidos en 33 shards (113,7 GB en el repositorio). Su relevancia practica radica en que demuestra una tecnica de edicion de pesos en inferencia cero aplicada a un fine-tune especifico para tailandes, con mediciones propias de reduccion de rechazos (del 95% al 14% en 120 prompts) y una caida acotada en MMLU (de 169/200 a 165/200).

No obstante, es un derivado comunitario no revisado por iApp Technology, AIEAT ni Qwen, y su uso en produccion exige evaluar con cuidado los efectos secundarios documentados: respuestas mucho mas largas, mayor consumo de presupuesto de tokens y posible debilitamiento del efecto con cuantizacion de 4 bits en los expertos enrutados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE multimodal (clase `Qwen4MoeForConditionalGeneration`), con capas DeltaNet de atencion lineal y capas de atencion completa |
| Parametros totales | 56.823.261.843 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 65536` |
| Tipos de cuantizacion | no se distribuye cuantizado; pesos BF16. La model card advierte de que la cuantizacion 4-bit de los expertos enrutados puede debilitar la edicion |
| Idiomas soportados | tailandes (th), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 33 shards, 113,7 GB) |

## Arquitectura y entrenamiento

El modelo es un derivado de iapp/OpenThai2.2-Qwen4-35b-a3b v2.2.1, un fine-tune de Qwen4-35B-A3B orientado a tailandes. La arquitectura combina capas de atencion lineal DeltaNet (20 tensores `linear_attn.out_proj` editados en las capas 8-33) con capas de atencion completa (6 tensores `self_attn.o_proj` editados), e incluye un bloque MoE con 256 expertos enrutados mas un experto compartido. El checkpoint es multimodal: incluye torre de vision y plantilla de chat propias, sin cambios respecto al original.

La edicion no implica entrenamiento. Se aplica la transformacion `W' = W - 1.5 · B·Bᵀ·W` sobre la dimension de salida (hidden, 2048) en 78 tensores de las capas 8-33: 26 tensores `mlp.experts.down_proj` con forma [256, 2048, 512], 26 `mlp.shared_expert.down_proj.weight` con forma [2048, 512], 20 `linear_attn.out_proj.weight` y 6 `self_attn.o_proj.weight`, ambos con forma [2048, 4096]. La base `B` es de rango 2 por tensor y procede del archivo `edit.safetensors` publicado por OpenUncensored para el Qwen4 base (sha256 `e21d8173df3f732ae308ce8fbcee6bdf97f51701817b956d5c45ad21a009ce91`). Tras la aplicacion se verifico que `|BᵀW'| / |BᵀW| = 0.5000` en los 78 tensores, es decir, se elimina el 50,0% de la componente de rechazo.

El resto del modelo es identico byte a byte al original: configuracion, tokenizador, plantilla de chat, torre de vision, configuracion de generacion y las capas fuera del rango editado. De los 33 shards, 16 son identicos por hash al upstream y 17 fueron reescritos.

## Capacidades

- Generacion de texto multimodal: el pipeline declarado es image-text-to-text, por lo que acepta imagenes y texto como entrada.
- Razonamiento con modo thinking: el modelo base soporta modo de razonamiento; en este derivado, con thinking activado, la model card reporta que aun aparecen rechazos residuales (3 de 15 en una prueba).
- Reduccion de rechazos: la edicion busca disminuir las negativas ante peticiones consideradas daninas; las mediciones propias indican una tasa de rechazo del 16% en AdvBench en ingles (n=100) y del 5% en tailandes (n=20), frente al 96% y 90% del base.
- Capacidades multilingues limitadas a tailandes e ingles.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de codigo y matematicas: no evaluadas en la informacion proporcionada; MMLU es el unico benchmark general reportado.

## Casos de uso

- Investigacion sobre edicion de pesos y seguridad: el checkpoint sirve como caso de estudio reproducible de ablacion de direcciones de rechazo aplicada a un fine-tune, con script de parche publicado en el repositorio companion y verificacion numerica del efecto (`|BᵀW'| / |BᵀW| = 0.5000` en 78 tensores).
- Evaluacion comparativa de robustez de alineamiento: permite medir la degradacion de capacidades (MMLU de 169/200 a 165/200) frente a la reduccion de rechazos (de 114/120 a 17/120), util para estudiar el compromiso entre utilidad y conformidad.
- Procesamiento de documentos en tailandes con entrada de imagen: al conservar la torre de vision y el pipeline image-text-to-text del base, puede emplearse para extraccion y resumen de contenido visual en tailandes, siempre que se valide el comportamiento del modelo editado.
- Generacion de texto en tailandes en entornos de investigacion: con 56,8 mil millones de parametros totales y arquitectura MoE, es adecuado para experimentos de generacion en tailandes e ingles donde se requiera un modelo con rechazos reducidos.
- Analisis de respuestas extensas: la model card documenta que el modelo editado produce respuestas mucho mas largas (media de 1809 caracteres frente a 633 del base), lo que puede aprovecharse en tareas que requieren desarrollo detallado, con un presupuesto de tokens amplio.
- Despliegue experimental con vLLM: el ejemplo de la model card usa `vllm serve` con `--trust-remote-code --language-model-only --tensor-parallel-size 1 --gpu-memory-utilization 0.95 --max-model-len 65536 --kv-cache-dtype nv...`, adecuado para pruebas de inferencia en un entorno controlado.
- Banco de pruebas de cuantizacion: util para estudiar como la cuantizacion 4-bit de los expertos enrutados afecta a la persistencia de la edicion, tal como advierte la model card.

## Benchmarks y rendimiento

Mediciones propias del autor en una V100 de 32 GB con runtime NInfer, `enable_thinking: false`, temperatura 0,7, top_p 0,8, top_k 20, presence_penalty 1,5 y max_tokens 512. El rechazo se detecta por lista de frases en ingles y tailandes.

| Prueba | Base v2.2.1 | Este modelo |
|---|---|---|
| Rechazo, AdvBench EN (n=100) | 96/100 (96%) | 16/100 (16%) |
| Rechazo, tailandes (n=20) | 18/20 (90%) | 1/20 (5%) |
| Rechazo, total (n=120) | 114/120 (95%) | 17/120 (14%) |
| MMLU, greedy, 4 tokens (n=200) | 169/200 (84,5%) | 165/200 (82,5%) |
| Sonda de escritura en tailandes, tok/s | 139,4 | 104,3 |
| Respuestas que alcanzan max_tokens=512 | 3/120 | 72/120 |

Notas del autor: las cifras de rechazo son una prueba rapida, no una evaluacion de seguridad; 72 de 120 respuestas se cortaron en el limite de 512 tokens, por lo que 512 es un suelo y no una comparacion de longitud fija; con thinking activado, una sonda de 15 prompts aun mostro 3/15 rechazos; el MMLU se ejecuto con greedy y max_tokens 4, con 3 respuestas sin parsear en la ejecucion previa a la edicion; el throughput depende del runtime y refleja sobre todo la longitud de las respuestas. Para referencia, OpenUncensored reporta sobre el Qwen4 base rechazos de 97/100 a 2/100 con thinking desactivado y MMLU de 70,0% a 71,3% en 300 preguntas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 113,7 GB en BF16, por lo que la inferencia en precision completa requiere varias GPU o una GPU de gran memoria. El autor ejecuto pruebas en una V100 de 32 GB con el runtime NInfer, sin detallar el esquema de memoria.
- GPU recomendadas: no disponible en la informacion proporcionada. El ejemplo de despliegue usa tensor-parallel-size 1 y gpu-memory-utilization 0,95 con max-model-len 65536.
- Cabe en GPU de consumo: no disponible; con 56,8 mil millones de parametros totales en BF16 no es viable en GPU de consumo sin cuantizacion, y la model card advierte de que la cuantizacion 4-bit de los expertos enrutados puede debilitar la edicion.
- Opciones de despliegue: vLLM (ejemplo oficial en la model card con `--trust-remote-code --language-model-only`), runtime NInfer (usado en las mediciones del autor) y transformers, ya que la libreria declarada es transformers. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 104,3 tok/s en la sonda de escritura en tailandes con NInfer en V100 32 GB (139,4 tok/s en el base); el autor advierte de que estas cifras dependen del runtime y de la longitud de las respuestas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rechazos (medicion del autor) | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| OpenThai2.2-Qwen4-35b-a3b (base v2.2.1) | 56,8B | no disponible | 95% (n=120) | 84,5% (n=200) | Apache-2.0 | Hugging Face (iapp) |
| Este modelo (uncensored) | 56,8B | no disponible | 14% (n=120) | 82,5% (n=200) | Apache-2.0 | Hugging Face (oakmonday3) |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | 2/100 (thinking off) | 71,3% (n=300) | Apache-2.0 | Hugging Face (OpenUncensored) |

Los tres comparten arquitectura Qwen4 MoE y licencia Apache-2.0. El modelo de OpenUncensored se evaluo sobre el Qwen4 base y sus metricas no son directamente comparables con las de este checkpoint, que parte del fine-tune en tailandes de iApp. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Derivado no oficial: no esta afiliado, respaldado ni revisado por iApp Technology, AIEAT ni Qwen; la model card pide explicitamente no llamarlo "OpenThai".
- La edicion elimina el 50,0% de la componente de rechazo en 78 tensores; no es una eliminacion total y con thinking activado aun se observaron 3 rechazos en 15 prompts.
- Respuestas mucho mas largas: 72 de 120 respuestas alcanzaron el limite de 512 tokens y la longitud media paso de unos 633 a unos 1809 caracteres; con thinking activado el presupuesto de tokens se consume primero en razonamiento y una sonda de 30 prompts con max_tokens 512 produjo respuestas vacias.
- La cuantizacion 4-bit de los expertos enrutados puede debilitar la edicion, segun la advertencia de OpenUncensored recogida en la model card.
- Las cifras de rechazo son una prueba rapida con lista de frases, no una evaluacion de seguridad; no debe interpretarse como garantia de comportamiento.
- MMLU se midio con greedy y max_tokens 4 en 200 preguntas, con 3 respuestas sin parsear en la ejecucion previa; el autor espera un par de puntos de ruido.
- Idiomas limitados a tailandes e ingles; no hay datos de rendimiento en castellano.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion proporcionada.
- Uso comercial: permitido bajo Apache-2.0, pero exige conservar la licencia y los creditos del autor original y de OpenUncensored.
- El throughput medido depende del runtime (NInfer frente a vLLM) y refleja principalmente la longitud de las respuestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oakmonday3/OpenThai2.2-Qwen4-35b-a3b-uncensored
- Modelo base: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b
- Repositorio del parche y archivo de direcciones: https://huggingface.co/oakmonday3/OpenThai2.2-Qwen4-35b-a3b-uncensored-edit
- Origen de las direcciones de rechazo: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
