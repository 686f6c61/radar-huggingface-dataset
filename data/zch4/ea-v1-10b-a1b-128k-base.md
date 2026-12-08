# zch4/EA-v1-10B-A1B-128K-Base

## Resumen

EA-v1-10B-A1B-128K-Base es un checkpoint base preentrenado desde cero por el desarrollador independiente zch4, correspondiente a la primera version de la familia Expert-Attention Transformer (EA v1). Se trata de un modelo de lenguaje disperso de tipo Mixture-of-Experts (MoE) con 10.338.680.576 parametros totales y aproximadamente 923 millones de parametros activos sin contar embeddings (1.079B con el embedding atado), entrenado sobre 1.010 billones de tokens con una ventana de contexto nativa de 131.072 tokens (128K). No emplea destilacion de un profesor: es un entrenamiento from scratch, lo que lo convierte en un artefacto de investigacion abierto para estudiar arquitecturas MoE dispersas y escalado de contexto largo.

La innovacion principal es su bloque de "Expert-Attention MoE circular con solapamiento parcial": el estado oculto normalizado de 1024 dimensiones se divide en 4 ventanas circulares de 512 dimensiones con solapamiento del 50 por ciento (stride 256), y cada cabeza enruta de forma independiente dentro de su propio pool de 400 expertos GELU con top_k=8. Ademas, cada 4 capas comparten un mismo pool de expertos, de modo que las 24 capas del modelo se agrupan en 6 pools. El resultado es una forma de MoE con residual estrecho (d_model=1024) en la que la atencion solo representa el 6,8 por ciento de los parametros activos no-embedding (62,9M de 923M).

El modelo se publica bajo licencia Apache-2.0, soporta ingles y chino, y forma parte de una familia de tres checkpoints: este base (1.01T tokens, 128K), un SFT de 2 epocas con "think hibrido" y un Instruct fusionado mediante TIES de tres vias con RLVR. Es relevante ahora porque ofrece un punto de referencia reproducible y abierto para medir el equilibrio entre atencion y FFN en MoE de residual estrecho, asi como para estudiar la fusion de pesos post-entrenamiento y el comportamiento en contexto de 128K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Expert-Attention circular solapada (EA v1), GQA, RoPE |
| Parametros totales | 10.338.680.576 (10,34B) |
| Parametros activos | 0,923B sin embeddings; 1,079B con embedding atado |
| Longitud de contexto | 131.072 tokens (128K) nativos, rope_theta=8.000.000 |
| Tipos de cuantizacion | no disponible (solo se documenta bfloat16 en el quickstart) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere trust_remote_code) |

## Arquitectura y entrenamiento

Cada bloque Transformer de EA v1 sigue el esquema `x += Attn(RMSNorm(x))` seguido de `x += FFN(MoE(RMSNorm(x)))`. La atencion usa 24 capas con GQA de 8 cabezas de consulta y 2 cabezas KV, head_dim=128. El componente MoE es el rasgo distintivo: el estado oculto normalizado de 1024 dimensiones se parte en 4 ventanas circulares de 512 dimensiones con solapamiento del 50 por ciento (stride 256); cada cabeza enruta de forma independiente dentro de su propio pool de 400 expertos GELU con forma 512 -> 1024 -> 512, top_k=8, router_dim=32, sesgo de balanceo de carga sin perdida auxiliar y puertas softmax en FP32; las salidas se pliegan promediando las posiciones solapadas y se aplica despues un FFN residual GELU de 1024 -> 1024 -> 1024. Cada 4 capas comparten un unico pool de expertos (6 pools para 24 capas). El vocabulario es el de Qwen3, con 151.936 entradas y embedding/LM head atados.

El entrenamiento se realizo desde cero sin destilacion de profesor, sobre 1.010 billones de tokens (step 1.491.784) con contexto nativo de 128K. La model card no detalla la composicion del dataset ni si hubo fases de RLHF o DPO en este checkpoint base; el post-entrenamiento se distribuye en los checkpoints SFT e Instruct de la familia. La relacion atencion-FFN resultante (6,8 por ciento de parametros activos en atencion) es un dato de interes para estudiar compromisos de forma en MoE de residual estrecho.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino.
- Razonamiento y conocimiento general medido en MMLU-Redux, C-Eval y CMMLU.
- Razonamiento matematico (GSM8K, MATH-500) y resolucion de problemas de codigo de un solo turno (HumanEval+, MBPP+).
- Seguimiento de instrucciones (IFEval) en modo think-off y think-on.
- Tool calling / function calling de un solo turno (BFCL Live, When2Call).
- Recuperacion en contexto largo de 128K (prueba NIAH en variantes SN/MN/ST/MT).
- Capacidad de "thinking mode" hibrido en los checkpoints SFT e Instruct de la familia (el base no incluye post-entrenamiento).
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Investigacion de arquitecturas MoE: el checkpoint permite reproducir y analizar el enrutado por cabeza y el solapamiento de ventanas en un modelo de 10,34B con 0,92B activos, comparando el equilibrio atencion-FFN con MoE convencionales.
- Estudio de escalado de contexto largo: con 131.072 tokens nativos y rope_theta=8.000.000, sirve para experimentos de recuperacion de informacion en documentos extensos (NIAH) y para medir degradacion con la distancia.
- Base para post-entrenamiento propio: al ser un checkpoint base Apache-2.0, es un punto de partida para SFT, DPO o RLVR propios en ingles y chino sin restricciones de licencia comercial.
- Evaluacion de fusion de pesos: la familia incluye un Instruct fusionado con TIES de tres vias, lo que permite estudiar tecnicas de model merging sobre un mismo backbone.
- Generacion de texto y resumen en ingles y chino: adecuado para tareas de continuacion y resumen de documentos largos donde el contexto de 128K evita trocear el texto.
- Experimentos de tool calling de un solo turno: con BFCL Live en torno al 49,8 por ciento en el checkpoint Instruct, sirve para prototipos de llamada a funciones simples, no para agentes multi-turno complejos.
- Benchmarking academico: util como referencia abierta para comparar recetas de preentrenamiento from scratch frente a modelos destilados del mismo tamano.

## Benchmarks y rendimiento

Resultados publicados en la model card (T=1.0, top_p=0.95, top_k=20; think-off a T=0.0). Se incluyen los tres checkpoints de la familia para contexto; este repositorio corresponde al base, cuyos resultados no se detallan en la tabla.

| Modelo | C-Eval | CMMLU | MMLU-Redux | GSM8K (off/on) | MATH-500 (off/on) | IFEval (off/on) | HumanEval+ | MBPP+ | BFCL Live | When2Call | 128K NIAH (SN/MN/ST/MT) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SFT-2ep | 49,11% | 47,95% | 51,01% | 55,65% / 55,12% | 43,80% / 43,80% | 58,60% / 56,38% | 28,05% | 29,89% | 40,39% | 30,00% | 100/96/68/72 |
| PPO-60 | 49,18% | 48,25% | 50,96% | 55,72% / 56,94% | 43,40% / 44,20% | 60,26% / 63,59% | 28,66% | 29,63% | 43,01% | 32,67% | 100/100/72/68 |
| Instruct (TIES_3way) | 50,67% | 48,01% | 51,14% | 55,72% / 54,13% | 44,60% / 44,80% | 60,63% / 59,70% | 29,27% | 32,28% | 49,78% | 38,67% | 100/96/64/72 |

No se han publicado resultados de benchmarks especificos del checkpoint base en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 20,7 GB solo para pesos (tamano del repo), mas overhead de activaciones y cache KV; con contexto de 128K la cache KV crece de forma significativa (GQA con 2 cabezas KV y head_dim=128).
- GPU recomendadas: A100 40/80 GB, H100 80 GB o H200 para contexto completo de 128K; en consumer, RTX 4090 (24 GB) puede alojar los pesos en bf16 al limite, aunque el contexto largo requerira cuantizacion o offloading.
- Cabe en GPU consumer: si, en RTX 4090/3090 (24 GB) con bf16 justo o con cuantizacion de 8/4 bits; no se documentan cuantizaciones oficiales, por lo que habria que generarlas.
- Opciones de despliegue: transformers con trust_remote_code (soporte oficial documentado); vLLM, llama.cpp, Ollama o TGI requeririan soporte para el codigo custom de expert-attention, no confirmado en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del checkpoint base ni de comparaciones directas con alternativas en la informacion proporcionada. Como referencia estructural, se puede contrastar con MoE de tamano similar, pero sin cifras verificadas:

| Modelo | Parametros totales | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| EA-v1-10B-A1B-128K-Base | 10,34B | ~0,92B | 128K | Apache-2.0 | From scratch, sin destilacion, MoE con expert-attention |
| Alternativas MoE de ~10B | no disponible | no disponible | no disponible | no disponible | Sin datos verificados en la informacion disponible |

## Limitaciones y advertencias

- Es un checkpoint de investigacion, no un modelo frontier: preentrenado sobre 1,01T tokens (~98 tokens por parametro total) sin destilacion, por lo que su calidad esta por debajo de modelos post-entrenados mas grandes.
- Agentes de codigo multi-turno: la model card reconoce un 0-5 por ciento de tasa de exito en benchmarks de edicion de repositorios (OpenCode/OpenHands, 20 tareas) incluso tras SFT multi-harness; el backbone de 0,92B activos esta por debajo del umbral necesario.
- Tool calling limitado a un solo turno: BFCL Live ~49,8 por ciento y When2Call ~38,7 por ciento en el mejor checkpoint de la familia.
- Riesgo de alucinacion: al ser un modelo base sin alineamiento, no hay garantias de veracidad ni de rechazo de peticiones daninas.
- Cobertura idiomatica limitada a ingles y chino; no se documenta soporte de castellano.
- Requiere trust_remote_code por el codigo custom de expert-attention, lo que implica revisar el codigo antes de ejecutarlo en produccion.
- No se documentan sesgos especificos ni composicion del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de post-entrenamiento y de garantias hace recomendable evaluacion propia antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/zch4/EA-v1-10B-A1B-128K-Base
- Repositorio de codigo y scripts de entrenamiento/evaluacion: https://github.com/zch4321/expert-attention-transformer
- Checkpoint SFT: zch4/EA-v1-10B-A1B-128K-SFT
- Checkpoint Instruct: zch4/EA-v1-10B-A1B-128K-Instruct
