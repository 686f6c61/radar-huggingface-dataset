# RoosterCogburn77/ft-meta-adapter

## Resumen

`ft-meta-adapter` es un adaptador LoRA de rango 64 y alpha 128 para el modelo base `meta-models/Muse-Glimmer-30B`, desarrollado por el usuario RoosterCogburn77 para la competicion White Circle Halo (pista `ft-meta`). Su proposito es la generacion de consultas SQL de solo lectura a partir de un esquema SQLite y una pregunta en lenguaje natural, con verificacion por ejecucion: una consulta solo cuenta como correcta si se ejecuta y devuelve exactamente las mismas filas que la consulta de referencia, sin credito parcial ni modelo juez.

El adaptador se entrena con GRPO offline sobre el split de entrenamiento de BIRD, partiendo de muestras best-of-N del modelo base y filtrando solo las preguntas informativas (167 de 862 tenian al menos una completion correcta y una incorrecta). El resultado es un incremento medido de +3,33 pp en BIRD dev y +5,33 pp en una sonda de Spider, con intervalos de confianza pareados que excluyen cero en ambas suites.

Es relevante porque demuestra un pipeline de RL verificable por ejecucion sobre text-to-SQL con un adaptador pequeno (766 MB) que se sirve sin fusionar con el modelo base, preservando la funcion exacta que fue evaluada. La licencia es Apache 2.0 y el idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `meta-models/Muse-Glimmer-30B`; rank 64, alpha 128, sobre proyecciones de atencion y MLP de todas las capas |
| Parametros totales | no disponible (adaptador de 766.881.192 bytes en safetensors; el modelo base tiene 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (configurado en el servicio con `--max-model-len 16384`); contexto nativo del base no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en bf16/safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT); incluye `adapter_config.json`, `adapter_model.safetensors`, `chat_template.jinja`, `processor_config.json`, `tokenizer.json`, `tokenizer_config.json` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 128 aplicado sobre las proyecciones de atencion y MLP de todas las capas del modelo base `Muse-Glimmer-30B`, en la revision `1297fd7dfeac4598948a5d15886968435c81c2b7`. El entrenamiento se realizo con PEFT 0.22.0 y el script `scripts/training/grpo/offline.py` de Halo, con la configuracion `ft_meta/configs/offline_grpo_lora_1gpu.yaml`. Se uso una perdida DAPO token-mean, un suelo constante de -3.0 sobre el logaritmo de probabilidad de los tokens de una completion perdedora, un termino KL hacia el modelo base (`kl_beta` 0.015, referencia = politica con adaptadores desactivados), 16 filas acumuladas por actualizacion, learning rate 1.5e-5 con schedule coseno, dos epocas (154 pasos de optimizador) y semilla 42.

El pipeline de datos parte de ocho completions por pregunta del split de entrenamiento de BIRD, cada una puntuada ejecutandola contra la base de datos SQLite de la pregunta. Solo se conservan las preguntas informativas: 167 de 862 tuvieron al menos una completion correcta y al menos una incorrecta. Las filas de entrenamiento son las trazas del propio modelo, nunca planes escritos por otro modelo. El adaptador se entreno directamente sobre el modelo base, sin la etapa supervisada previa de la pista.

Un detalle tecnico relevante: el adaptador no se fusiona con el base. Segun la model card, el LoRA mueve un peso objetivo una mediana de 0,17 a 0,47 de un paso bf16 de ese peso, de modo que una fusion en bf16 cambiaria solo entre el 22 % y el 48 % de los pesos y redondearia los cambios a pasos enteros; el modelo fusionado no seria la funcion evaluada. La medicion esta en la sumision (`ft_meta/README.md`).

## Capacidades

- Generacion de consultas SQL de solo lectura a partir de un esquema SQLite y una pregunta en lenguaje natural.
- Razonamiento con modo de esfuerzo configurable mediante la plantilla `chat_template.jinja` fijada.
- Verificacion por ejecucion: la correccion se define por igualdad de filas devueltas, no por similitud textual.
- Soporte de tool calling y function calling a traves del parser `muse_glimmer` en vLLM.
- Servicio como adaptador LoRA en vLLM con `--enable-lora` y `--max-lora-rank 64`.
- Capacidades multilingues limitadas al ingles segun la model card.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Generacion de consultas SQL en produccion sobre esquemas SQLite: el adaptador recibe el DDL del esquema y la pregunta, y devuelve una unica consulta de solo lectura verificable por ejecucion, lo que encaja en pipelines donde la validacion se hace contra la base de datos real.
- Evaluacion de sistemas text-to-SQL: sirve como punto de comparacion reproducible frente al base, con el mismo comando de evaluacion (`eval_model_cli.py`) y las mismas semillas, temperatura y top-k documentados.
- Asistentes de analitica para equipos de datos: el modelo traduce preguntas de negocio a SQL sobre esquemas conocidos, con la ventaja de que la correccion se mide por filas devueltas y no por juicio subjetivo.
- Investigacion en RL verificable: el adaptador y su configuracion GRPO offline sirven como referencia para experimentos de refuerzo con recompensa por ejecucion en tareas de codigo y consultas.
- Integracion en pipelines CI/CD de calidad de datos: se puede desplegar en vLLM junto al base (`--max-loras 2`) y comparar `base` frente a `grpo_ep2` sobre suites de regresion SQL antes de promover cambios.
- Servicio ligero de adaptador sobre un base grande: al ocupar 766 MB y servirse sin fusionar, permite mantener varias variantes del adaptador sobre el mismo `Muse-Glimmer-30B` en una sola GPU H200, reduciendo el coste de servir versiones alternativas.
- Prototipado de asistentes de bases de datos en entornos controlados: util para validar la viabilidad de text-to-SQL verificado por ejecucion antes de invertir en modelos mayores o en etapas supervisadas adicionales.

## Benchmarks y rendimiento

Resultados publicados en la model card. Decodificacion muestreada con tres semillas (42, 137, 2026) a temperatura 0,7, top-p 0,95 y top-k 20, con tope de 8.192 tokens, en una H200 con vLLM 0.32.0. La tasa de aprobado es la fraccion de generaciones que pasaron, con tres generaciones por pregunta y semilla.

| Punto | Base | Con el cambio | Diferencia | Intervalo 95 % bootstrap pareado | Pares con un solo lado aprobado | McNemar exacto p |
|---|---|---|---|---|---|---|
| BIRD dev, tres semillas | 0,444444 | 0,477778 | +3,33 pp | +0,56 a +7,22 pp | 8 a favor, 2 en contra | 0,109 |
| Spider ood_real probe, tres semillas | 0,813333 | 0,866667 | +5,33 pp | +0,67 a +10,67 pp | 10 a favor, 2 en contra | 0,039 |
| B4 v3 parametric, tres semillas | 0,99537 | 1,0 | +0,46 pp | 0,00 a +1,39 pp | 1 a favor, 0 en contra | 1,0 |
| BIRD dev, greedy | 0,416667 | 0,483333 | +6,67 pp | no disponible | no disponible | no disponible |
| Spider ood_real probe, greedy | 0,82 | 0,82 | 0,00 pp | no disponible | no disponible | no disponible |
| B4 v3 parametric, greedy | 0,986111 | 0,986111 | 0,00 pp | no disponible | no disponible | no disponible |

Lectura: todos los puntos estan en o por encima del base. El intervalo bootstrap pareado (1.000 remuestreos) excluye cero en BIRD dev y en la sonda Spider; el test exacto de McNemar alcanza 0,05 solo en la sonda Spider. Las suites son pequenas (60, 50 y 72 preguntas), por lo que las filas greedy, medidas con una sola semilla, deben leerse como comprobacion de consistencia: coinciden en direccion en BIRD dev y son planas en las otras dos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa 766.881.192 bytes y se sirve sobre un base de 30B, por lo que la VRAM dominante es la del modelo base.
- GPU recomendadas: H200 (utilizada en la evaluacion oficial con vLLM 0.32.0); para el base de 30B en bf16 se requiere una GPU de clase数据中心 con al menos 60-80 GB, aunque el dato exacto no esta documentado.
- Cabe en GPU consumer: no disponible; un base de 30B en bf16 no cabe en GPUs consumer de 24 GB sin cuantizacion, y no se documentan cuantizaciones del adaptador ni del base.
- Opciones de despliegue: vLLM 0.32.0 con `--enable-lora --max-lora-rank 64 --lora-modules grpo_ep2=RoosterCogburn77/ft-meta-adapter --chat-template chat_template.jinja --reasoning-parser muse_glimmer --tool-call-parser muse_glimmer --served-model-name base --max-model-len 16384`; alternativa con transformers y PEFT mediante `PeftModel.from_pretrained(base, "RoosterCogburn77/ft-meta-adapter")`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ft-meta-adapter` (este) | LoRA sobre base 30B | 16.384 tokens configurados | Text-to-SQL verificado por ejecucion con GRPO offline | apache-2.0 | Hugging Face, 0 descargas |
| `meta-models/Muse-Glimmer-30B` (base) | 30B | no disponible | Modelo base de proposito general | no disponible | Hugging Face |
| Alternativas text-to-SQL comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- El adaptador solo genera consultas de solo lectura; no se documenta soporte para escritura, DDL ni transacciones.
- Idioma limitado al ingles segun la model card; no se declara soporte multilingue.
- Las suites de evaluacion son pequenas (60, 50 y 72 preguntas) y el test de McNemar solo alcanza significacion en la sonda Spider; los resultados en BIRD dev no son estadisticamente concluyentes al 5 %.
- Riesgo de alucinacion en esquemas desconocidos: el modelo puede generar columnas o tablas inexistentes; la verificacion por ejecucion mitiga pero no elimina este riesgo en produccion.
- El adaptador no debe fusionarse con el base: la model card advierte que una fusion en bf16 cambiaria solo entre el 22 % y el 48 % de los pesos y redondearia los cambios, por lo que el modelo fusionado no seria la funcion evaluada.
- El repositorio no contiene estado de entrenamiento; solo los seis ficheros del adaptador.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `Muse-Glimmer-30B` tiene licencia no disponible en la informacion proporcionada, lo que puede condicionar el uso comercial del conjunto.
- El modelo tiene 0 descargas y 0 likes en Hugging Face; no hay validacion externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/RoosterCogburn77/ft-meta-adapter
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Dataset de entrenamiento: https://huggingface.co/datasets/RoosterCogburn77/ft-meta-grpo
- Repositorio Halo (scripts de entrenamiento GRPO): no disponible como URL en la informacion proporcionada
- Paper o blog del metodo: no disponible
- Demo: no disponible
