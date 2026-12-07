# probejie/qr

## Resumen

`probejie/qr` es un checkpoint de ajuste supervisado (SFT) derivado de Qwen3-4B, publicado por el usuario probejie, especializado en reescritura de consultas conversacionales de múltiples pasos sobre el conjunto de datos TopiOCQA. El modelo no es un asistente generalista: está entrenado para emitir, turno a turno, consultas de búsqueda etiquetadas como `intent` o `hyde`, observar los resultados BM25 sobre un índice de 25,7 millones de pasajes de Wikipedia y, finalmente, ordenar sus propias consultas para seleccionar la recuperación que se usará como respuesta.

Con 4.022.468.096 parámetros y un repositorio de 8,1 GB en formato safetensors, se trata de un fine-tune completo de Qwen3-4B con un único epoch sobre 6.860 episodios generados por un modelo profesor (Qwen3.8-27B) y filtrados por acierto gold@10. Su relevancia es acotada pero clara para quien investiga agentes de recuperación: es el punto de partida declarado de las ejecuciones de RL (GRPO con OPD privilegiado) del repositorio de código asociado, y documenta un resultado concreto en dev de TopiOCQA de R@10 48,8 y MRR 34,0.

La ficha se basa únicamente en la model card y en los metadatos de Hugging Face; cualquier dato no presente en esas fuentes se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card; longitud maxima de entrenamiento 8192 tokens |
| Tipos de cuantizacion | no disponible (repo publicado en safetensors sin variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el corpus de entrenamiento es TopiOCQA, en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only denso de 4.000 millones de parametros, y se ajusta mediante SFT completo durante 1 epoch con learning rate 2e-5, batch de 64 y 107 pasos globales (checkpoint `global_step_107`), con longitud maxima de 8192 tokens y una perdida final de 0,498. El identificador del checkpoint es `20261202_qwen3_4b_topiocqa_multistep_ntrank_hit10_sft_e1_lr2e5`.

Los datos de entrenamiento son 6.860 episodios generados por Qwen3.8-27B sobre la mitad de entrenamiento de TopiOCQA, restringidos a las primeras 16.384 consultas. El pipeline de generacion exige al menos 3 consultas por episodio, sustituye el orden del profesor por el orden oraculo y conserva unicamente los episodios en los que alguna consulta alcanza gold@10. La innovacion tecnica no esta en la arquitectura sino en el protocolo: el modelo opera en un bucle de agente con busqueda BM25 intercalada y emite una clasificacion final de sus consultas mediante la etiqueta de cierre con ranking (formato `stop` con indices ordenados). Requiere el harness `CQR_PROMPT=nothink_ih` y `CQR_SELECT=rank`, definido en `verl/utils/cqr_multistep.py` y en el bucle de agente `verl/experimental/agent_loop/cqr_multistep_agent_loop.py`; no usa etiquetas think.

## Capacidades

- Generacion de consultas de busqueda conversacionales en dos modos: `intent` (reformulacion de la intencion del usuario) y `hyde` (documento hipotetico).
- Razonamiento multi-paso con observacion intermedia: emite una consulta, recibe los resultados BM25 y decide la siguiente.
- Ranking de sus propias consultas al final del episodio para seleccionar la recuperacion final.
- Integracion con recuperacion dispersa (BM25) sobre un indice de 25,7 millones de pasajes de Wikipedia.
- Capacidad de ajuste a preguntas de seguimiento en dialogos multi-turno (TopiOCQA).
- Soporte de tool calling generico, agentes y modo thinking: no disponible; el modelo esta restringido al protocolo de busqueda descrito.
- Capacidades multilingues: no disponible.
- Vision o audio: no soportado.

## Casos de uso

- Reescritura de consultas en buscadores conversacionales: el modelo recibe el historial de dialogo y emite una consulta `intent` que resuelve referencias anaforicas y elipsis antes de llamar al motor de busqueda.
- Recuperacion aumentada con generacion de documento hipotetico: emite consultas `hyde` para mejorar el recall en dominios donde la pregunta del usuario y el pasaje relevante comparten poco vocabulario, usando los resultados BM25 como realimentacion.
- Agente de busqueda multi-paso: el bucle permite hasta varias consultas por turno, observando resultados intermedios y decidiendo si reformular; util en pipelines de RAG con preguntas compuestas.
- Investigacion en RL para agentes de recuperacion: sirve como inicializacion de las ejecuciones GRPO y OPD privilegiado del repositorio `probe2/qr`, lo que facilita reproducir y comparar curvas de entrenamiento.
- Evaluacion de sistemas de ranking de consultas: el harness `CQR_SELECT=rank` permite medir R@10 y MRR de forma aislada sobre TopiOCQA dev (2.514 turnos).
- Prototipado de asistentes documentales sobre Wikipedia: con un indice BM25 de 25,7 millones de pasajes, el modelo puede integrarse en un servicio de preguntas y respuestas con trazabilidad de la fuente recuperada.
- Baseline academico para reescritura conversacional: al ser un checkpoint SFT con hiperparametros y datos documentados, resulta util como referencia en comparaciones con modelos de mayor tamano o con enfoques zero-shot.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre TopiOCQA dev oficial (2.514 turnos, decodificacion greedy, harness de ranking):

| Benchmark | Metrica | Resultado |
|---|---|---|
| TopiOCQA dev | R@10 | 48,8 |
| TopiOCQA dev | MRR | 34,0 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 8 GB solo para pesos, mas cache KV; con contexto de 8192 tokens y batch pequeno, entre 10 y 14 GB en funcion de la implementacion.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4-5 GB de pesos; en 4 bits, 2,5-3 GB, aunque el repo no publica variantes cuantizadas y habria que generarlas.
- GPU recomendadas: A100 40/80 GB o H100 para servir con lotes grandes y el bucle de agente completo; L40S o RTX 6000 Ada como alternativa de coste medio.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) sin problema en BF16, y en RTX 3090/4080 (16-24 GB) con margen; en GPUs de 8-12 GB requiere cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), vLLM. llama.cpp u Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput: no disponibles. El coste real depende del bucle de agente y de las llamadas a BM25 entre pasos, no solo del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| probejie/qr | 4,02 B | no disponible (entrenado a 8192) | SFT para reescritura conversacional multi-paso en TopiOCQA | no disponible | Hugging Face, safetensors |
| Qwen/Qwen3-4B (base) | 4,02 B | no disponible en esta ficha | Modelo generalista de proposito general | no disponible en esta ficha | Hugging Face |
| Alternativas especificas de reescritura conversacional | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Modelo altamente especializado: fuera del protocolo `nothink_ih` + `rank` y del dominio TopiOCQA su comportamiento no esta garantizado y probablemente degrade de forma acusada.
- Dependencia de un harness concreto del repositorio `verl`; sin el bucle de agente y el acceso a BM25 sobre el indice de 25,7 millones de pasajes, el modelo no funciona como se describe.
- Entrenado sobre datos generados por un modelo profesor (Qwen3.8-27B) y filtrados por gold@10, lo que puede introducir sesgos del profesor y sobreajuste a los patrones de TopiOCQA.
- Corpus de entrenamiento en ingles y centrado en Wikipedia; el rendimiento en otros idiomas o dominios no esta documentado.
- Licencia no disponible: no se puede asumir uso comercial permitido; es imprescindible verificar los terminos antes de cualquier despliegue en produccion.
- Riesgo de alucinacion en las consultas `hyde`, que son texto generado y pueden introducir terminos no respaldados por el contexto; el ranking final mitiga pero no elimina este riesgo.
- Sin datos publicados de sesgos, robustez adversarial ni evaluacion fuera de TopiOCQA dev.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/probejie/qr
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio de codigo asociado (referenciado en la model card): GitHub `probe2/qr`, con `README.md` y `notes/DATA.md` (secciones 6c/6d)
- Ficheros del harness citados en la model card: `verl/utils/cqr_multistep.py` y `verl/experimental/agent_loop/cqr_multistep_agent_loop.py`
- Conjunto de datos TopiOCQA: no se proporciona enlace directo en la informacion disponible
