# SLM-Records/BananaMind__BananaMind-2-Mini

## Resumen

BananaMind-2-Mini es un modelo de lenguaje causal decoder-only de pequeno tamano entrenado desde cero por BananaMind (publicado en el Hub bajo la organizacion SLM-Records). Con 25.178.752 parametros y una ventana de contexto de 4.096 tokens, es el primer modelo de la serie BananaMind 2 y esta pensado como modelo base (no instruct) para experimentacion en el regimen de modelos por debajo de 50M de parametros.

Su interes tecnico esta en dos decisiones de diseno poco habituales en este rango de escala: un tokenizador BPE a nivel de byte con pre-tokenizacion "digit-aware" que mantiene los digitos como tokens independientes (evitando que numeros largos colapsen en tokens unicos), y un curriculum de entrenamiento progresivo de 30.000 millones de tokens que arranca con mezcla mayoritariamente web y deriva hacia datos sinteticos y matematicos en las ultimas fases.

El modelo se distribuye en safetensors con codigo de arquitectura propio (`BananaMind2MiniForCausalLM`), requiere `trust_remote_code=True` y se publica bajo licencia Apache 2.0. Su relevancia actual es como referencia reproducible de eficiencia parametrica: con la cuarta parte de los parametros de Pythia-31M obtiene una media superior en el conjunto ARC Easy / PIQA / ARC Challenge / HellaSwag.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (BananaMind2Mini), GQA con QK norm, SwiGLU, RoPE, RMSNorm |
| Parametros totales | 25.178.752 (según model card; los metadatos del Hub informan de 28.324.480) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (mas codigo Python de arquitectura personalizada) |

Detalles adicionales de arquitectura:

| Parametro | Valor |
|---|---|
| Capas | 14 |
| Hidden size | 384 |
| Intermediate size | 1.024 |
| Cabezas de atencion | 6 (KV heads: 2) |
| Head dim | 64 |
| RoPE theta | 100.000 |
| RMSNorm epsilon | 1e-6 |
| Vocab size | 8.192 |
| Embeddings | atados entrada/salida |
| Tipo de modelo HF | `bananamind2_mini` |
| Paso final de entrenamiento | 55.485 |
| Tokens vistos | 29.999.726.592 |

## Arquitectura y entrenamiento

BananaMind-2-Mini es un Transformer decoder-only denso de 14 capas, dimension oculta 384 y MLP SwiGLU con tamano intermedio 1.024. La atencion usa grouped-query attention con 6 cabezas de consulta y 2 de clave/valor (head dim 64), normalizacion QK y embeddings posicionales rotatorios con theta 100.000; la normalizacion es RMSNorm con epsilon 1e-6 y los embeddings de entrada y salida estan atados. El autor atribuye la inspiracion arquitectonica a AxiomicLabs y a GPT X2 125M. El tokenizador es un BPE a nivel de byte de 8.192 tokens entrenado sobre FineWeb-Edu, con los digitos 0-9 asignados a IDs fijos del 19 al 28 para no fusionar cifras en tokens numericos grandes (por ejemplo, "227" se tokeniza como [21, 21, 26]).

El entrenamiento cubre 30.000 millones de tokens (29.999.726.592 exactos) en 55.485 pasos de optimizador, con longitud de secuencia 4.096, micro batch 12, acumulacion de gradiente 11 y batch efectivo de 132 secuencias (540.672 tokens por paso). Se uso AdamW con betas (0,9; 0,95), pico de learning rate 2,3e-3, 1.750 pasos de warmup, esquema warmup-stable-decay con decaimiento coseno y ratio de decaimiento 0,15, weight decay 0,1 hasta 12.000 millones de tokens y 0,01 despues, gradient clipping 1,0, coeficiente z-loss 1e-4 desactivado tras 12.000 millones de tokens, `torch.compile` activado y semilla 1337. La mezcla de datos no es estatica: comienza con 0B-7,2B dominada por web (60% FineWeb-Edu, 38% DCLM, 1% Cosmopedia-v2, 1% FineMath-4+), transita por una rampa y una mezcla principal (55/32/8/5) y termina en una mezcla final de 50,957% FineWeb-Edu, 20,766% DCLM, 20,043% Cosmopedia-v2 y 8,234% FineMath-4+. No se documenta RLHF, DPO ni ajuste por instrucciones: es un modelo base.

## Capacidades

- Generacion de texto autoregresiva en ingles sobre ventanas de hasta 4.096 tokens.
- Modelo base: continuacion de texto, perplexidad y adaptacion mediante fine-tuning; no esta alineado para seguir instrucciones ni para conversacion multi-turno.
- Manipulacion numerica mas granular que en tokenizadores BPE convencionales, gracias a la tokenizacion digito a digito (util en aritmetica simple y tareas con cifras).
- Exposicion de logits y probabilidades por token, aprovechable para scoring, ranking y evaluacion con `lm_eval`.
- No dispone de tool calling, function calling, modo razonamiento, vision, audio ni capacidades de agente entrenadas.
- Multilingue: no; solo ingles segun la model card.

## Casos de uso

- Fine-tuning para clasificacion o etiquetado de texto corto: con 25M de parametros, ajustar la cabeza de clasificacion sobre el checkpoint base es viable en una unica GPU consumer, y la ventana de 4.096 tokens cubre documentos breves completos sin truncado agresivo.
- Investigacion sobre tokenizacion numerica: el tokenizador digit-aware permite aislar el efecto de la tokenizacion de cifras en tareas aritmeticas comparando contra tokenizadores BPE estandar con el mismo presupuesto de parametros.
- Punto de partida para experimentos de curriculum learning: el autor publica la mezcla por fases (0B-30B), lo que permite replicar o ablar estudios sobre ordenacion de datos sin partir de cero.
- Prototipado de pipelines de generacion en CPU: 25M de parametros en fp32 ocupan unos 100 MB, de modo que la inferencia en CPU con PyTorch es factible para pruebas de integracion, demos y tests de regresion de codigo de entorno.
- Evaluacion comparativa de modelos pequenos: sirve como linea base en benchmarks de 0-shot (ARC Easy, PIQA, ARC Challenge, HellaSwag) dentro del rango de 10-50M de parametros.
- Extraccion de caracteristicas y analisis de representaciones: el modelo, con 14 capas y dimension 384, es lo bastante pequeno para inspeccionar activaciones y mapas de atencion (6 cabezas de consulta, 2 KV) en estudios interpretabilidad con coste minimo.
- Generacion de texto de baja latencia en entornos con restricciones de memoria (edge, contenedores pequenos), siempre que el caso de uso tolere la calidad propia de un modelo de 25M entrenado sobre 30B tokens.

## Benchmarks y rendimiento

Resultados autodeclarados por el autor con `lm_eval`, metrica `acc_norm,none`. La media es el promedio de ARC Easy, PIQA, ARC Challenge y HellaSwag.

| Modelo | Media | ARC Easy | PIQA | ARC Challenge | HellaSwag |
|---|---:|---:|---:|---:|---:|
| BananaMind-2-Mini (25M) | 38,72 | 39,86 | 59,63 | 25,68 | 29,72 |
| Zupra-1.6-50M-Instruct-Ultra-exp | 39,47 | 43,14 | 59,47 | 25,60 | 29,68 |
| BananaMind-1.5-Base | 39,46 | 42,47 | 60,61 | 23,98 | 30,77 |
| MiniBananaMind-v4-9M | 35,07 | 34,97 | 55,39 | 23,04 | 26,87 |
| Pythia-31M | 34,79 | 34,01 | 56,47 | 21,42 | 27,28 |

El autor advierte de que las puntuaciones pueden variar segun la version del harness, la configuracion de ejecucion, el dtype y el entorno de evaluacion.

## Requisitos de hardware

- VRAM estimada en inferencia: el checkpoint completo ocupa aproximadamente 0,1 GB en el repositorio; en bf16 los pesos rondan los 50-60 MB y en fp32 unos 100 MB. Con cache KV para 4.096 tokens (2 KV heads, head dim 64, 14 capas) el pico de memoria en GPU se mantiene muy por debajo de 2 GB, incluso en fp32.
- GPU recomendadas: cualquier GPU con soporte bf16 es suficiente; no se requiere A100 ni H100. Una RTX 4090, RTX 3090, RTX 4080 o incluso una GTX 16xx con 4 GB funcionan sin problemas.
- GPU consumer: cabe con holgura en practicamente cualquier GPU consumer con mas de 1-2 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: carga con `transformers` usando `AutoTokenizer`/`AutoModelForCausalLM` y `trust_remote_code=True` (obligatorio, porque la arquitectura es codigo propio). No hay pesos GGUF publicados, por lo que llama.cpp, Ollama o LM Studio requeririan conversion previa. No se documenta compatibilidad con vLLM ni TGI.
- Latencia y throughput: no disponible; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media (lm_eval) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| BananaMind-2-Mini | 25,18M | 4.096 | 38,72 | Apache 2.0 | Hub, safetensors + codigo custom |
| Zupra-1.6-50M-Instruct-Ultra-exp | ~50M | no disponible | 39,47 | no disponible | Referenciado por el autor, sin ficha propia en esta informacion |
| BananaMind-1.5-Base | no disponible | no disponible | 39,46 | no disponible | Referenciado por el autor |
| MiniBananaMind-v4-9M | ~9M | no disponible | 35,07 | no disponible | Referenciado por el autor |
| Pythia-31M | 31M | 2.048 (serie Pythia) | 34,79 | Apache 2.0 | Publico en EleutherAI |

En terminos de eficiencia parametrica, BananaMind-2-Mini supera a Pythia-31M en las cuatro tareas pese a tener menos parametros, y queda a 0,74 puntos de media de Zupra-1.6-50M-Instruct-Ultra-exp con la mitad de tamano. MiniBananaMind-v4-9M, del mismo linaje, obtiene 3,65 puntos menos de media con un tercio de los parametros.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no esperar respuestas fiables a preguntas directas, formato conversacional ni seguimiento de instrucciones; haria falta fine-tuning (SFT) previo.
- Solo ingles: no hay soporte ni evaluacion en castellano ni en otros idiomas.
- Ventana de contexto limitada a 4.096 tokens, insuficiente para documentos largos o razonamiento multi-paso extenso.
- Alto riesgo de alucinacion y de texto incoherente mas alla de unos pocos cientos de tokens, dado el tamano (25M) y el presupuesto de entrenamiento (30B tokens).
- Sesgos heredados del corpus: FineWeb-Edu (55% de la mezcla final), DCLM, Cosmopedia-v2 y FineMath-4+ estan en ingles y sesgados hacia contenido web educativo; no se documenta ninguna mitigacion de sesgos.
- Requiere ejecutar codigo remoto (`trust_remote_code=True`) al cargar el modelo: implica revisar `configuration_bananamind2mini.py` y `modeling_bananamind2mini.py` antes de usarlo en entornos de produccion.
- Discrepancia de parametros: la model card declara 25.178.752 y los metadatos del Hub 28.324.480; conviene verificar con `model.num_parameters()` antes de comparar con otros modelos.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion y sin garantias; aun asi, la calidad del modelo lo hace inadecuado para tareas de cara al usuario sin adaptacion.
- No hay cuantizaciones oficiales ni pesos GGUF, por lo que el despliegue fuera de `transformers` exige conversion manual y verificacion de la arquitectura personalizada.
- No se documentan evaluaciones de seguridad, toxicidad ni red-teaming.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/BananaMind__BananaMind-2-Mini
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset DCLM baseline 1.0: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Dataset SmolLM corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- No se han publicado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
