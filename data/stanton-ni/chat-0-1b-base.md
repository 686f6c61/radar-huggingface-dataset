# stanton-Ni/chat-0.1B-base

## Resumen

chat-0.1B-base es un modelo de lenguaje causal decoder-only de 100,69 millones de parametros (0,1B) en chino, desarrollado desde cero por Stanton Ni, estudiante de secundaria e investigador independiente, dentro del proyecto chat-0.1B. Resuelve el problema de disponer de un modelo compacto de generacion de texto en chino entrenable e inferible en una unica GPU de consumo profesional: el propio autor lo entreno en una NVIDIA L4 con PyTorch puro, sin frameworks de terceros.

El repositorio contiene un checkpoint intermedio de preentrenamiento (`step_4500.pt`), con aproximadamente 2,36B de tokens vistos de un run de 12B sobre el corpus `chinese-fineweb-edu`. No ha sido sometido a annealing, SFT ni alineacion SimPO, por lo que se trata de un modelo base sin formato conversacional ni instrucciones.

Es relevante porque documenta de forma reproducible el pipeline completo de preentrenamiento de un SLM chino (tokenizador BPE de 16.384 tokens, arquitectura GQA con RoPE, planificador WSD) a coste reducido, y sirve como punto de partida para experimentos de fine-tuning y estudios de escalado en contextos academicos o de recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (GQA 12:4, RoPE, RMSNorm, FFN SwiGLU) |
| Parametros totales | 100,69M (weight tying activado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (solo checkpoint PyTorch en precision de entrenamiento bfloat16; no se han publicado conversiones GGUF/INT8/INT4) |
| Idiomas soportados | chino (zh) |
| Licencia | MIT |
| Formato de pesos | PyTorch checkpoint `.pt` (`latest.pt`, con `model`, `optimizer`, `step`, `model_config`) |

Detalles adicionales de arquitectura: `d_model` 768, `ffn_hidden` 2048, 14 capas, vocabulario de 16.384 tokens mediante BPE chino personalizado (`tokenizer.json`). El directorio de pesos ocupa 2,4 GB e incluye el estado del optimizador.

## Arquitectura y entrenamiento

Modelo decoder-only de tipo Transformer con atencion por grupos de consultas (GQA) en proporcion 12:4 (12 cabezas de consulta, 4 de clave-valor), rotatory positional embeddings (RoPE), normalizacion RMSNorm y capas feed-forward SwiGLU. Emplea weight tying entre la matriz de embedding y la proyeccion de salida, lo que explica que el conteo de parametros se mantenga en 100,69M pese a un vocabulario de 16.384 tokens.

Entrenamiento: dataset `opencsg/chinese-fineweb-edu` empaquetado en `data/edu.bin` (12,00B tokens, `uint16`, deduplicado). El planificador es WSD (Warmup-Stable-Decay) con `lr=6e-4`, `warmup_steps=1000` y `global_batch_size=524.288` tokens por paso. Se entreno en bfloat16 con `torch.compile` sobre 1 NVIDIA L4 a unos 43,5k tokens/s. La curva de perdida registrada es 7,80 (paso 50) → 5,38 (paso 140) → 2,50 (paso 2960) → 2,41 (paso 4400). El checkpoint publicado corresponde al paso 4500 y cubre aproximadamente 2,36B tokens del total previsto de 12B. No hay datos de RLHF, DPO ni SimPO aplicados todavia; el autor menciona SimPO on-policy como fase futura.

## Capacidades

- Generacion de texto en chino en modo continuacion de prompt (modelo base, sin formato de chat).
- Capacidad emergente de modelado gramatical de frases y de patrones de presentacion de entidades, segun los ejemplos de la model card.
- Contexto de 1024 tokens para continuaciones de documentos cortos.
- Tokenizador BPE chino propio de 16.384 tokens, adecuado para corpus en chino simplificado.
- No dispone de tool calling ni de function calling (modelo base no instruido).
- No soporta razonamiento multi-paso ni agentes.
- No tiene modo de razonamiento ni etiquetas think: es un modelo estandar de continuacion.
- Capacidad multilingue limitada al chino: el entrenamiento y el vocabulario estan orientados a `chinese-fineweb-edu`.
- No incorpora vision ni audio.

## Casos de uso

- Investigacion y docencia en preentrenamiento de LLM: el repositorio documenta arquitectura, tokenizador, planificador WSD y curva de perdida, por lo que sirve para reproducir el pipeline completo en una unica GPU L4 y estudiar leyes de escalado a escala 0,1B.
- Punto de partida para fine-tuning en dominios chinos: al ser un modelo base con licencia MIT, puede ajustarse con SFT sobre corpus de un dominio concreto (legal, medico, atencion al cliente) sin coste de licencia y con requisitos de hardware minimos.
- Inferencia local en entornos de bajos recursos: con 100,69M de parametros cabe en CPU o en GPUs de gama de entrada una vez convertido a formatos cuantizados (conversion no publicada, requeriria pasarla a GGUF), lo que permite generar texto en chino en dispositivos modestos.
- Prototipado de tokenizadores y vocabularios en chino: el tokenizador BPE de 16.384 tokens y el binario `edu.bin` en `uint16` son directamente reutilizables para entrenar otros modelos de tamano similar.
- Experimentos de alineacion y post-entrenamiento: el checkpoint intermedio permite comparar tecnicas de annealing, SFT con enmascaramiento de perdida solo en asistente y SimPO on-policy frente a otros modelos base de 0,1B.
- Generacion de texto auxiliar en aplicaciones con restricciones de memoria: continuaciones cortas de hasta 1024 tokens en chino para autocompletado de documentos o generacion de descripciones, siempre que se acepte la calidad de un modelo base no instruido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato cuantitativo de rendimiento es la curva de perdida de entrenamiento reportada por el autor: 7,80 en el paso 50, 5,38 en el paso 140, 2,50 en el paso 2960 y 2,41 en el paso 4400, con una velocidad de entrenamiento de aproximadamente 43,5k tokens/s en 1 NVIDIA L4 (bfloat16 + `torch.compile`).

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma oficial. En bfloat16/fp16, 100,69M de parametros equivalen a unos 0,2 GB de pesos; el repositorio de 2,4 GB incluye el estado del optimizador del checkpoint de entrenamiento.
- GPU de entrenamiento: 1 NVIDIA L4 (el autor reporta unos 43,5k tokens/s con `global_batch_size` de 524.288 tokens por paso).
- Cabe en GPU de consumo: si, siempre que se conviertan los pesos; con 100,69M de parametros no hay limitacion practica de VRAM en GPUs como RTX 3060, RTX 4090 o incluso en CPU, aunque no se han publicado conversiones ni mediciones oficiales.
- Opciones de despliegue: no hay formatos GGUF ni integraciones publicadas. Al ser un checkpoint PyTorch personalizado con `config.py`, requeriria exportacion a safetensors o GGUF para usarlo con vLLM, llama.cpp, Ollama o TGI; `transformers` no esta confirmado en la informacion disponible.
- Latencia y throughput estimados: no disponible para inferencia; solo se conoce el throughput de entrenamiento indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chat-0.1B-base | 100,69M | 1024 | chino | MIT | checkpoint `.pt` intermedio en Hugging Face |
| Qwen2.5-0.5B | 500M | 32.768 | multilingue (incluye chino) | Apache 2.0 (segun model card oficial) | pesos safetensors, GGUF, amplio soporte de frameworks |
| SmolLM2-135M | 135M | 2.048 (segun model card oficial) | ingles principalmente | Apache 2.0 (segun model card oficial) | pesos safetensors y GGUF |

No se dispone de benchmarks del modelo evaluado, por lo que no es posible comparar rendimiento numerico con las alternativas. La diferencia principal es que chat-0.1B-base es un checkpoint de preentrenamiento no alineado y focalizado en chino, mientras que las alternativas citadas son modelos de base publicados con versiones instruidas, cuantizaciones y soporte de ecosistema. Los datos de las alternativas proceden de sus model cards publicas y deben verificarse en cada caso.

## Limitaciones y advertencias

- Estado intermedio: el checkpoint `step_4500.pt` corresponde a unos 2,36B de los 12B tokens previstos; el autor lo declara explicitamente como work in progress.
- Sin instrucciones: no hay annealing, SFT ni SimPO, por lo que no responde a instrucciones ni mantiene formato conversacional.
- Alucinacion y errores factuales: los ejemplos de la model card muestran continuaciones gramaticalmente correctas pero factualmente incorrectas (por ejemplo, atribuye a Liu Cixin una afiliacion erronea). El riesgo de alucinacion es alto.
- Sesgos: dependen del corpus `chinese-fineweb-edu`; no hay documentacion de sesgos especificos.
- Idioma: solo chino; no se garantiza generacion coherente en otros idiomas.
- Contexto corto: 1024 tokens, limitado para documentos largos o conversaciones multi-turno extensas.
- Licencia MIT: permite uso comercial, pero se recomienda conservar el texto de licencia y no hay garantias de idoneidad.
- Uso en produccion: no recomendado sin fine-tuning previo y evaluacion propia de calidad; no hay safetensors, GGUF ni integracion con servidores de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/stanton-Ni/chat-0.1B-base
- Repositorio de codigo: https://github.com/tonton-Ni/chat-0.1B
- Dataset de entrenamiento: https://huggingface.co/datasets/opencsg/chinese-fineweb-edu
