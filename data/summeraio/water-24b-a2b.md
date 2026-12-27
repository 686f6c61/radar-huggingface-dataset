# summerAIO/water-24B-A2B

## Resumen
water-24B-A2B es un modelo de lenguaje experimental de tipo masked diffusion (difusion de lenguaje con enmascarado) con arquitectura Mixture-of-Experts, desarrollado por el usuario summerAIO como finetune del checkpoint base summerAIO/diffusion-lfm2.5-24b-a2b, a su vez derivado de la familia LFM2.5 de Liquid AI. Combina un prompt procesado de forma causal con atencion bidireccional dentro del bloque de salida, refinando posiciones enmascaradas en varios pasos de denoising en lugar de generar token a token de forma autoregresiva.

El modelo cuenta con unos 24.000 millones de parametros totales y aproximadamente 2.000 millones activos por token (MoE), en precision BF16, con pesos fusionados (checkpoint merged, sin adaptador LoRA necesario). Soporta cuatro idiomas: ingles, japones, chino y coreano. Su relevancia es fundamentalmente de investigacion: explora si la difusion enmascarada con bloques grandes (1024 posiciones) puede competir con los LLM autoregresivos en tareas de generacion con instrucciones.

El propio autor advierte que el checkpoint es inestable para uso productivo: con bloques largos produce texto repetitivo o incoherente, falla en matematicas, respuestas factuales, seguimiento de instrucciones y uso agentico. Los benchmarks publicados (IFEval con 18-33 % de cumplimiento) confirman un rendimiento bajo en comparacion con modelos autoregresivos del mismo tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Masked diffusion language model con backbone MoE tipo lfm2_moe; atencion causal en el prompt y bidireccional dentro del bloque de salida; embedding de mascara aprendido independiente |
| Parametros totales | ~24B (recuento del autor, no verificado) |
| Parametros activos | ~2B por token (MoE) |
| Longitud de contexto | No disponible como ventana de contexto en el sentido autoregresivo; el bloque de difusion por defecto es de 1024 posiciones refinadas conjuntamente |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en BF16) |
| Idiomas soportados | Ingles, japones, chino, coreano |
| Licencia | lfm1.0 (license: other, con nombre lfm1.0); restricciones no comerciales heredadas del modelo upstream |
| Formato de pesos | safetensors (13 shards e indice de tensores), con codigo custom en el repo (modeling_water.py, generate.py) |

## Arquitectura y entrenamiento
El modelo emplea un esquema de difusion enmascarada sobre un backbone MoE de tipo lfm2_moe. En lugar de decodificar token a token, genera un bloque completo de hasta 1024 posiciones partiendo de una mascara inicial y rellenando progresivamente las posiciones enmascaradas mediante un programador coseno durante N pasos de denoising (4, 8 o los 32 pasos por defecto). El prompt se procesa con atencion causal, mientras que dentro del bloque de salida la atencion es bidireccional; el modelo incorpora un embedding de mascara aprendido de forma separada. Los pesos de atencion vienen fusionados (merged), por lo que no hace falta descargar el modelo padre ni aplicar un adaptador LoRA.

Los datos citados en la model card incluyen FineWeb, FineWeb-2, CohereLabs/aya_dataset, sbintuitions/JSQuAD, SQuAD y KLUE, orientados a textos web multilingues y comprension lectora en los cuatro idiomas soportados. No se especifica el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo fases de RLHF o DPO; tampoco se indica el proceso de fusion (merge) del checkpoint finetune. El autor remite a las utilidades modeling_water.py y generate.py del repositorio, que requieren trust_remote_code para la decodificacion por difusion; sin codigo remoto, la clase nativa de LFM cae en generacion autoregresiva. La decodificacion es solo greedy (sin sampling, beam search ni streaming).

## Capacidades
- Generacion de texto multilingue en ingles, japones, chino y coreano mediante decodificacion por difusion en bloques de hasta 1024 posiciones.
- Razonamiento y matematicas: capacidades muy limitadas (solo una respuesta de MATH-500 a 4 pasos produjo respuesta final extraible; la evaluacion a 8 pasos se interrumpio).
- Seguimiento de instrucciones (IFEval): bajo, con un 18-33 % de cumplimiento estricto.
- Generacion de codigo: no se reportan capacidades ni evaluaciones especificas.
- Tool calling / function calling: no disponible segun el autor (modelo "unreliable for ... agentic use").
- Agentes y razonamiento multi-paso: no recomendado para estos casos de uso.
- Modo thinking: no disponible.
- Vision y audio: no disponible.
- API de chat: usa formato ChatML (etiquetas im_start/im_end).

## Casos de uso
- Investigacion en difusion de lenguajes: el caso principal, comparar decodificacion por difusion enmascarada frente a generacion autoregresiva usando los scripts generate.py y modeling_water.py con distintos block_size y steps (4, 8, 32).
- Experimentos de control de granularidad de denoising: evaluar como afecta al texto el numero de pasos y el tamano del bloque, por ejemplo variando entre 4 y 32 pasos en un mismo prompt y midiendo repeticiones o coherencia.
- Reproduccion de los benchmarks publicados (IFEval y MATH-500) con el checker oficial de Google y seed 0 para replicar las tasas del autor (18,30 % y 31,18 % a 4 pasos, 19,78 % y 32,97 % a 8 pasos).
- Estudio de casos de fallo en generacion no autoregresiva: analizar la tasa de outputs que alcanzan el limite de 1024 tokens (426 de 541 a 4 pasos y 384 a 8 pasos) para entender el comportamiento de parada.
- Prototipado de decodificacion por bloques en entornos de investigacion con un unico A100 80 GB, usando la CLI local incluida sin codigo remoto.
- Generacion de texto simple en cuatro idiomas para pruebas de formato o alineacion con ChatML, siempre con revision humana y sin exponerlo a usuarios finales.
- No es adecuado, segun el propio autor, para atencion al cliente, codigo en produccion, uso agentico, answers factuales ni matematicas.

## Benchmarks y rendimiento
Mediciones del propio autor con checkpoint fusionado, un bloque de 1024 tokens, decodificacion greedy con confianza coseno, batch size 4 y una respuesta por prompt (incluyendo fallos de parada y respuestas mal formadas):

| Benchmark | Pasos | Resultado |
|---|---|---|
| IFEval prompt strict (541 prompts) | 4 | 99/541 (18,30 %) |
| IFEval instruction strict (834 restricciones) | 4 | 260/834 (31,18 %) |
| IFEval prompt strict (541 prompts) | 8 | 107/541 (19,78 %) |
| IFEval instruction strict (834 restricciones) | 8 | 275/834 (32,97 %) |
| MATH-500 | 4 | Solo 1 respuesta con respuesta final extraible |
| MATH-500 | 8 | Evaluacion interrumpida, sin puntuacion parcial |
| Fallos por limite de 1024 tokens (IFEval) | 4 / 8 | 426 / 384 |

No se han publicado resultados de benchmarks de referencia propios comparables con modelos similares en la informacion disponible; la model card solo transcribe la tabla de Liquid AI para los modelos LFM2.5, que no corresponde a este modelo.

## Requisitos de hardware
- Pesos completos: aproximadamente 48 GB en disco (13 shards safetensors en BF16); el ejemplo de referencia se ejecuta en una NVIDIA A100 80 GB.
- VRAM para inferencia en BF16: suficiente un solo dispositivo con memoria para pesos y activaciones, es decir, por encima de 48 GB de pesos mas margen para activaciones; el autor recomienda una unica GPU grande y no especifica requisitos exactos de VRAM.
- GPU recomendadas: NVIDIA A100 80 GB (la usada en la evaluacion). No se documenta soporte para H100, RTX 4090 ni GPUs de consumo; con 24B en BF16 no cabe en una GPU de 24 GB sin cuantizar, y no se proporcionan versiones GGUF o cuantizadas.
- Opciones de despliegue: transformers==5.27.1 con accelerate>=1.10 y safetensors con codigo remoto (trust_remote_code=True) para la generacion por difusion; la CLI generate.py del repo sin codigo remoto; sin codigo remoto la clase nativa LFM usa generacion autoregresiva.
- Latencia y throughput: no se reportan valores numericos de latencia ni throughput; el autor indica que las metricas de throughput por bloque cuentan incluso las posiciones descartadas tras el token de parada y que el throughput por batch no equivale a latencia de una sola peticion.
- Decodificacion limitada: solo greedy; sin sampling, beam search ni streaming.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / bloque | Rendimiento IFEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| water-24B-A2B | ~24B totales / ~2B activos | bloque de difusion de 1024 | 18,30-32,97 % estricto (4-8 pasos) | lfm1.0 no comercial | HF, repo de 48 GB, 0 descargas |
| summerAIO/diffusion-lfm2.5-24b-a2b (padre) | ~24B totales / ~2B activos | no disponible | no disponible | lfm1.0 heredada | HF |
| Modelos LFM2.5 de Liquid AI (referencia) | no disponible | no disponible | no publicado en la ficha | lfm1.0 | HF |
| Otros modelos MoE de ~24B autoregresivos | ~24B totales | no disponible | no disponible | variable | no incluidos en la informacion disponible |

No se dispone de datos comparativos propios con modelos similares dentro de la informacion proporcionada; la model card solo menciona que Liquid AI uso ajustes de muestreo y harness distintos en su tabla, que no corresponde a Water.

## Limitaciones y advertencias
- Inestabilidad en bloques largos: el autor indica que con frecuencia produce texto repetitivo o incoherente.
- Fiabilidad muy baja en matematicas, respuestas factuales, seguimiento de instrucciones y uso agentico; no debe usarse en produccion ni con usuarios finales sin revision.
- Memorizacion y fallo en parada: en IFEval, 426 de 541 outputs a 4 pasos y 384 a 8 pasos alcanzaron el limite de 1024 tokens; el primer token de fin de turno trunca la respuesta devuelta.
- Decodificacion solo greedy; sin sampling, beam search ni streaming, lo que restringe el control de calidad.
- Requiere trust_remote_code con codigo personalizado (modeling_water.py, generate.py) que debe revisarse antes de ejecutarse y fijarse a un commit SHA reproducible.
- Licencia lfm1.0 con restricciones no comerciales heredadas del modelo upstream, aplicables incluso por debajo del umbral de ingresos de LFM; uso comercial restringido.
- Subida en curso en el momento de creacion: pueden faltar shards de pesos o el indice de tensores; 0 descargas y 0 likes en el repositorio.
- Cobertura linguistica limitada a ingles, japones, chino y coreano; sesgos no evaluados ni documentados.
- Recuento de parametros no verificado por el autor del informe; el tamano del repo (48,0 GB) se da solo como referencia de disco.

## Enlaces
- Hugging Face: https://huggingface.co/summerAIO/water-24B-A2B
- Modelo base: https://huggingface.co/summerAIO/diffusion-lfm2.5-24b-a2b
- Paper de referencia (arXiv): https://arxiv.org/abs/2611.02666
- Modelo upstream LFM2.5: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Datasets citados: HuggingFaceFW/fineweb, HuggingFaceFW/fineweb-2, CohereLabs/aya_dataset, sbintuitions/JSQuAD, rajpurkar/squad, klue/klue
- IFEval: https://huggingface.co/datasets/google/IFEval
- MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- Checker oficial IFEval: https://github.com/google-research/google-research/tree/e6890f85757dd84e27ca6df2dd30651dafad28e0/instruction_following_eval
