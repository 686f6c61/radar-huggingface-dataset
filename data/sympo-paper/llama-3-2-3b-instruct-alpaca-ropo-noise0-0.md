# sympo-paper/Llama-3.2-3B-Instruct-Alpaca-ROPO-noise0.0

## Resumen

`sympo-paper/Llama-3.2-3B-Instruct-Alpaca-ROPO-noise0.0` es un ajuste fino de `meta-llama/Llama-3.2-3B-Instruct` publicado por el grupo de investigacion sympo-paper como material reproducible del articulo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo se inicializa desde un checkpoint intermedio (`Llama-3.2-3B-Instruct-Alpaca-SFT`) y se optimiza con ROPO (una variante de optimizacion de preferencias basada en perdidas simetricas) sobre los datos de comparacion de Alpaca de GPT-4-LLM, en el escenario de ruido de etiquetas nulo (noise0.0).

Se trata, por tanto, de un checkpoint de referencia experimental y no de un modelo de proposito general: sirve como linea base "sin ruido" para comparar el comportamiento de ROPO frente a otros metodos de optimizacion de preferencias (DPO, IPO, etc.) bajo distintos niveles de ruido en las etiquetas. Su relevancia es metodologica: permite reproducir los resultados del paper y verificar que el pipeline de entrenamiento (SFT + ROPO) funciona correctamente antes de introducir ruido sintetico en las preferencias.

Arquitectura transformer decoder-only de 3.212.749.824 parametros (aproximadamente 3,2 B), contexto de 128.000 tokens heredado de Llama 3.2, licencia Llama 3.2 Community License y pesos en safetensors. El repo ocupa 6,4 GB y no incluye datos de benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), con GQA y RoPE |
| Parametros totales | 3.212.749.824 (aproximadamente 3,2 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.2; el entrenamiento uso max length 512 y max prompt length 256) |
| Tipos de cuantizacion | No disponible en la model card; al ser safetensors en bfloat16 es compatible con cuantizacion estandar (int8, int4, GGUF) mediante herramientas externas |
| Idiomas soportados | No disponible en la model card (heredados de Llama 3.2: ingles principalmente, con soporte oficial de aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | Llama 3.2 Community License (con Llama 3.2 Acceptable Use Policy) |
| Formato de pesos | safetensors (bfloat16) |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT (finetune de meta-llama/Llama-3.2-3B-Instruct) |
| Metodo de ajuste | ROPO con alpha = 14, beta = 0.1, sin ruido de etiquetas |
| Tamano del repositorio | 6,4 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Llama 3.2, con 3.212.749.824 parametros, atencion con grouped-query attention (GQA) y embeddings rotatorios (RoPE). No incorpora innovaciones arquitectonicas propias: la contribucion del trabajo esta en la funcion de perdida de optimizacion de preferencias, no en la arquitectura.

El entrenamiento parte de `Llama-3.2-3B-Instruct-Alpaca-SFT` (un SFT previo sobre instrucciones Alpaca) y aplica ROPO durante 1 epoca con learning rate 5e-6, 150 pasos de warmup, optimizador AdamW, batch size 64, max length 512, max prompt length 256, precision bfloat16 y semilla 0. Los datos son los de comparacion de Alpaca de GPT-4-LLM (`comparison_data_v2.json`): tres respuestas por instruccion puntuadas por GPT-4, de las que se forma un par de preferencia con la mejor y la peor respuesta (descartando empates). Se reservan 2.000 prompts como split de test. En este checkpoint el ruido de etiquetas es nulo (noise0.0), por lo que las preferencias son las originales sin corromper.

La innovacion tecnica es ROPO (una perdida simetrica para optimizacion de politicas con preferencias ruidosas), disenada para ser robusta frente a etiquetas de preferencia incorrectas. Este checkpoint concreto actua como control sin ruido dentro del estudio experimental del paper.

## Capacidades

- Generacion de texto conversacional en formato chat de Llama 3 (la plantilla de chat se conserva en el tokenizer).
- Razonamiento de proposito general y respuesta a instrucciones, heredados de Llama 3.2-3B-Instruct y reforzados por el ajuste SFT + ROPO.
- Generacion de codigo basica, propia de la familia Llama 3.2 de 3B (sin garantias de rendimiento superior al modelo base).
- Capacidades multilingues heredadas de Llama 3.2 (ingles, aleman, frances, italiano, portugues, hindi, espanol, tailandes), aunque la model card no las declara explicitamente.
- Soporte de tool calling / function calling: no documentado en la model card; heredado potencialmente de Llama 3.2-Instruct pero no verificado para este checkpoint.
- Capacidades de agente y razonamiento multi-paso: no documentadas; el contexto de entrenamiento (512 tokens) es muy inferior al contexto nominal de 128.000 tokens, por lo que el comportamiento en ventanas largas no esta validado.
- No dispone de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Reproduccion de resultados de investigacion: el checkpoint sirve para replicar la linea base sin ruido del paper de ROPO y comparar curvas de recompensa frente a checkpoints con ruido (noise > 0) u otros metodos de optimizacion de preferencias.
- Evaluacion de robustez de metodos de alineacion: al disponer de una version "limpia" de las preferencias, se puede medir la degradacion de otros metodos (DPO, IPO, KTO) cuando se les introduce ruido sintetico y contrastarla con ROPO.
- Estudio de dinamica de entrenamiento: con 1 epoca y 2.000 prompts de test reservados, es util para analizar sobreajuste, colapso de longitud de respuesta y deriva de la politica respecto al SFT inicial.
- Generacion de texto conversacional en ingles para tareas de instruccion sencillas: el modelo responde en formato chat de Llama 3 y puede usarse en prototipos de asistentes con prompts cortos (por debajo de 512 tokens), aunque no es su proposito principal.
- Base para ajustes posteriores: al estar en safetensors y bfloat16, se puede reutilizar como punto de partida para nuevos experimentos de RLHF/DPO con transformers o TRL.
- Docencia y formacion: ejemplo practico de pipeline completo SFT + optimizacion de preferencias con datos publicos de GPT-4-LLM, util en cursos de alineacion de modelos.
- Pruebas de integracion en pipelines de evaluacion automatica: puede servir como modelo de referencia en harness de evaluacion (por ejemplo, lm-evaluation-harness) para validar que el pipeline de inferencia funciona antes de pasar a checkpoints mas grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K, AlpacaEval ni de win-rate frente a otros metodos de optimizacion de preferencias. Los unicos datos experimentales disponibles estan en el articulo asociado (OpenReview, TMLR 2026), no en la ficha del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda entre 8 y 10 GB para secuencias cortas.
- Cuantizacion int8: aproximadamente 3,2 GB de pesos; int4 (GPTQ/AWQ/GGUF Q4): aproximadamente 2 GB, con calidad degradada pero funcional.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para despliegue en produccion; RTX 4090, RTX 3090 o RTX 4080 para inferencia local en bfloat16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bfloat16 (RTX 3060 Ti/3070/4060 Ti 16 GB, RTX 4070, RTX 4090) y en tarjetas de 6-8 GB con cuantizacion int4.
- Opciones de despliegue: transformers (soporte nativo, indicado en la model card), text-generation-inference (tag `text-generation-inference` presente), vLLM, llama.cpp y Ollama mediante conversion a GGUF, y endpoints compatibles (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia cualitativa, un modelo denso de 3,2 B en bfloat16 sobre una RTX 4090 suele generar decenas de tokens por segundo, pero no hay mediciones publicadas para este checkpoint concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo de ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sympo-paper/Llama-3.2-3B-Instruct-Alpaca-ROPO-noise0.0 | 3,2 B | 128.000 (entrenado con 512) | SFT + ROPO (alpha=14, beta=0.1, sin ruido) | Llama 3.2 Community License | Hugging Face, 13 descargas, 0 likes |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 | RLHF de Meta | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT | 3,2 B | 128.000 (entrenado con 512) | SFT sobre Alpaca | Llama 3.2 Community License | Hugging Face (checkpoint previo) |
| Llama-3.2-3B-Instruct ajustado con DPO estandar (referencia generica) | 3,2 B | 128.000 | DPO sobre preferencias similares | Llama 3.2 Community License | Multiples checkpoints comunitarios; no hay uno canonico comparable |

Nota: no se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, contexto, metodo y licencia.

## Limitaciones y advertencias

- Modelo de investigacion: es un checkpoint experimental publicado para reproducir un articulo, no un modelo optimizado para produccion. No se han validado sus capacidades conversacionales ni su seguridad frente al modelo base de Meta.
- Contexto efectivo limitado: aunque la arquitectura soporta 128.000 tokens, el entrenamiento uso max length 512 y max prompt length 256, por lo que el comportamiento con prompts largos no esta garantizado.
- Riesgo de alucinacion: como cualquier modelo de 3,2 B ajustado sobre datos generados por GPT-4, puede producir contenido plausible pero incorrecto; no hay evaluaciones de factualidad publicadas.
- Sesgos: no se han documentado analisis de sesgo para este checkpoint; hereda los sesgos de Llama 3.2 y de los datos Alpaca generados por GPT-4, con posible sesgo hacia el estilo de respuesta de GPT-4.
- Licencia: Llama 3.2 Community License, con restricciones de uso comercial para empresas con mas de 700 millones de usuarios mensuales y sujeta a la Acceptable Use Policy de Llama 3.2. Es obligatorio incluir el aviso "Built with Llama" y cumplir los terminos de la licencia.
- Idiomas: la model card no declara idiomas soportados; aunque Llama 3.2 tiene soporte multilingue oficial, el ajuste sobre Alpaca (mayoritariamente en ingles) puede degradar el rendimiento en otros idiomas.
- Datos de entrenamiento: las preferencias provienen de puntuaciones de GPT-4 sobre respuestas de tres modelos; esto introduce dependencia del modelo juez y posibles sesgos de estilo.
- Sin benchmarks publicados: no hay metricas que permitan afirmar que este checkpoint supere al SFT inicial o al Llama 3.2-Instruct original en tareas generales.
- Repositorio con muy baja traccion (13 descargas, 0 likes) y creado en diciembre de 2026: no hay garantia de mantenimiento ni de soporte.
- Etiquetas think: la model card no menciona modo de razonamiento explicito; no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-ROPO-noise0.0
- Checkpoint SFT previo: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Articulo (OpenReview, TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo del proyecto SymPO: https://github.com/nissymori/SymPO
- Datos de comparacion GPT-4-LLM: https://github.com/Instruction-Tuning-with-GPT-4/GPT-4-LLM
