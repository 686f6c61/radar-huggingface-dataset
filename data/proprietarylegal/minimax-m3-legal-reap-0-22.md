# ProprietaryLegal/minimax-m3-legal-reap-0.22

## Resumen

MiniMax-M3 Legal REAP 0.22 es un checkpoint derivado de MiniMax-M3 (aproximadamente 428.000 millones de parametros totales y unos 23.000 millones activos en su version original) al que se le han podado expertos enrutados mediante la tecnica REAP, publicada por PLI Labs (la rama de investigacion abierta de Proprietary Legal Intelligence). El resultado es un modelo de mezcla de expertos (MoE) de unos 335.284 millones de parametros totales, en formato BF16 y repartido en 126 shards de safetensors, orientado a investigacion sobre redaccion y revision juridica en ingles.

El checkpoint elimina la torre de vision y el proyector del modelo base, de modo que solo conserva el camino de texto, y reduce la fraccion de expertos enrutados en un 0,22 en 57 capas dispersas, quedando entre 89 y 111 expertos de los 128 originales por capa (el modulo incluido asume 111 si no se adapta). La calibracion se hizo con un conjunto privado de 975 filas en 13 grupos por longitud y tarea, dando mas peso a la redaccion.

La relevancia de esta publicacion es mas metodologica que de rendimiento: el propio autor advierte de que el checkpoint no fue reparado con entrenamiento posterior, de que las comprobaciones de KL y fidelidad en held-out no se llegaron a completar y de que no hay puntuaciones de benchmarks juridicos publicadas. El estado registrado en `reap_prune_status.json` es `SERIALIZED_UNVERIFIED`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa, 60 capas (0-2 densas, 3-59 dispersas), un experto compartido y enrutado sigmoide top-4 |
| Parametros totales | 335.284.628.283 segun el inventario del Hub (estimacion original: unos 330.000 millones) |
| Parametros activos | no disponible (el modelo base declara unos 23.000 millones activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; 4-bit NF4 soportado mediante `BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4")` gracias al formato de expertos separados |
| Idiomas soportados | ingles (en) |
| Licencia | minimax-community (campo `license: other` con `license_name: minimax-community`) |
| Formato de pesos | safetensors en BF16, 126 shards, expertos separados; 670.639.198.956 bytes indexados (unos 624,6 GiB) |

## Arquitectura y entrenamiento

El modelo parte de MiniMax-M3, un MoE de unas 60 capas con atencion dispersa y enrutado top-4 con funcion sigmoide sobre 128 expertos enrutados por capa. La version publicada mantiene intactas las capas densas 0 a 2 y, en las capas 3 a 59, conserva un experto compartido y los expertos enrutados que sobreviven a la poda: la fraccion objetivo eliminada fue de 0,22, con semilla 42 y entre 89 y 111 expertos retenidos por capa segun `reap_adaptive_retained_experts_by_layer` en `config.json`. Los pesos y sesgos del router se recortaron sin renormalizar; la atencion dispersa, las normalizaciones y los embeddings se conservaron. Aunque la configuracion menciona prediccion multi-token (MTP), el indice no lista pesos MTP separados.

La seleccion de expertos combino pesos del router con magnitudes de activacion usando REAP (arXiv:2510.13999). El conjunto de calibracion es privado y consta de 975 filas en 13 grupos por longitud y tarea, incluyendo redaccion, resumenes, revision adversarial, abstenccion y transcripciones largas. El serializador trabajo shard a shard con un buffer de shard mas un tensor en memoria. La conversion base a BF16 no tiene revision upstream fijada documentada; los hashes y recuentos estan en `reap_prune_provenance.json`, y el plan de corte se identifica con el hash `2e71105f68e30c81073623dc613448c24e94c06356d82414b9db86a78dd020c8`.

No hubo entrenamiento de reparacion: el autor indica que el run de recuperacion propuesto no cabia en la memoria de entrenamiento disponible y que las pruebas de KL y fidelidad no se completaron. La torre de vision y el proyector del modelo base estan ausentes.

## Capacidades

- Generacion de texto y conversacion multiturno en ingles (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento orientado a tareas juridicas: redaccion de documentos, resumenes, revision adversarial y abstenccion, segun las tareas usadas en la calibracion.
- Soporte declarado de tool calling / function calling via plantilla de chat del autor.
- Pensamiento multi-paso y modo de razonamiento compatible con las etiquetas think del modelo base (el checkpoint hereda la configuracion de M3, aunque sin pesos MTP separados).
- Capacidades multilingues: no disponible (solo se declara ingles).
- Capacidades de vision: no disponibles (torre de vision y proyector eliminados).

## Casos de uso

- Investigacion sobre tecnicas de poda de modelos MoE: este checkpoint sirve como referencia reproducible de un corte REAP a 0,22 en 57 capas, con plan de corte, semilla y hashes documentados, para comparar estrategias de poda en modelos grandes.
- Redaccion juridica asistida en entornos de investigacion: el modelo puede generar borradores en ingles a partir de transcripciones o hechos, pero cualquier respuesta debe ser revisada por un abogado que verifique cada fuente.
- Resumen de expedientes y transcripciones largas: el calibrado incluyo transcripciones largas y grupos por longitud; el uso adecuado es generar borradores de resumen que luego se contrastan manualmente.
- Revision adversarial de documentos: generar contraargumentos y detectar puntos debiles en borradores, tratando siempre la salida como hipotesis, no como conclusion.
- Abstenccion y senalizacion de evidencia faltante: el modelo fue calibrado en tareas de abstenccion, aunque el autor advierte expresamente de que puede no senalar la falta de pruebas; conviene usar validaciones externas de citacion.
- Pruebas de cuantizacion 4-bit NF4 sobre un MoE de gran tamano: el formato de expertos separados permite experimentar con bitsandbytes y con mascaras dispersas, y validar paridad frente al BF16 en tareas sin componente juridica.
- Evaluacion universitaria o de laboratorio sobre riesgos de poda sin reparacion: comparar las respuestas del checkpoint frente al M3 original en KL, fidelidad de citas y alucinacion, tal como el autor dejo pendiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no hay puntuaciones de benchmarks juridicos para este checkpoint y que las comprobaciones de KL y fidelidad en held-out nunca se completaron. La unica comprobacion publicada es de paridad de forward y de enrutado top-k frente a expertos empaquetados en BF16, que no dice nada sobre precision juridica.

## Requisitos de hardware

- VRAM estimada en BF16: el repo ocupa 624,6 GiB de datos indexados, de modo que la inferencia en BF16 exige un conjunto multi-GPU de al menos unos 700 GB efectivos contando cache KV y activaciones; no cabe en una unica GPU comercial.
- En 4-bit NF4 con bitsandbytes el peso rondaria los 160-170 GB, todavia fuera de GPUs individuales; harian falta al menos 4 x H100 80 GB o 8 x A100 80 GB.
- GPUs recomendadas: H100 80 GB o A100 80 GB en configuraciones de 8 nodos por instancia, o B200/H200 para menor numero de dispositivos; esta estimacion es orientativa y no la publica el autor.
- Consumer GPU: no es viable. No cabe en RTX 4090 (24 GB) ni en ninguna GPU de consumo, incluso en cuantizaciones de 4 bits.
- Opciones de despliegue: transformers con `trust_remote_code=True`, el modulo incluido `modeling_minimax_m3_vl_split.py` y las clases MiniMax M3 VL de Transformers v5.12.0; vLLM, TGI, llama.cpp y Ollama no estan declarados como compatibles en la informacion disponible.
- Latencia y throughput: no disponibles.
- Carga: es obligatorio fijar la anchura de expertos por capa desde `reap_adaptive_retained_experts_by_layer` en `config.json` antes de construir los expertos; el modulo incluido usa una anchura global de 111 y `trust_remote_code=True` por si solo no realiza ese paso. No hay loader independiente incluido.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| MiniMax-M3 Legal REAP 0.22 | 335.000 M (aprox.) | no disponible (base: 23.000 M) | no disponible | minimax-community | Checkpoint podado, `SERIALIZED_UNVERIFIED`, sin benchmarks |
| MiniMaxAI/MiniMax-M3 (base) | 428.000 M (aprox.) | 23.000 M (aprox.) | no disponible | minimax-community | Modelo original con vision, seguro y capacitado |
| Otros prunes legales REAP de PLI Labs | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican modelos comparables adicionales en la informacion proporcionada; la referencia natural es el M3 base del que deriva.

## Limitaciones y advertencias

- El checkpoint no ha pasado entrenamiento de reparacion tras la poda y su estado es `SERIALIZED_UNVERIFIED`; las respuestas fluidas pueden perder hechos, atribuir mal las fuentes o no senalar la falta de evidencia.
- No hay puntuaciones de benchmarks juridicos ni comprobaciones de KL y fidelidad en held-out; la paridad de la que habla el autor solo cubre el forward en BF16 frente a expertos empaquetados.
- Uso prohibido segun el autor: produccion, consejo juridico o presentaciones sin revision. Cualquier evaluacion debe hacerse con abogado revisando cada fuente en documentos largos.
- Licencia MiniMax Community: los productos y servicios comerciales requieren atribucion destacada y una notificacion unica a MiniMax, o autorizacion previa por escrito si los ingresos anuales superan 20 millones de dolares. Hay que conservar los avisos de copyright y permisos.
- Solo ingles; no se declara cobertura de otros idiomas, en particular espanol.
- Sin torre de vision ni proyector: no hay entrada multimodal.
- Sin pesos MTP separados pese a que la configuracion mencione prediccion multi-token.
- Los pesos del router se recortaron sin renormalizar, lo que puede alterar la distribucion de enrutado respecto al modelo base.
- La carga exige un paso previo de anchura adaptativa por capa; sin el, el modulo incluido construye expertos con anchura 111 y fallara o dara resultados incorrectos.
- La conversion base a BF16 no tiene revision upstream fijada documentada.
- La calibracion es privada y solo se describe de forma generica; no se pueden reproducir los resultados de poda.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ProprietaryLegal/minimax-m3-legal-reap-0.22
- Licencia: https://huggingface.co/ProprietaryLegal/minimax-m3-legal-reap-0.22/blob/main/LICENSE
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-M3
- Documentacion de MiniMax M3 VL en Transformers v5.12.0: https://huggingface.co/docs/transformers/v5.12.0/en/model_doc/minimax_m3_vl
- Documentacion REAP en GitHub: https://github.com/ProprietaryLegal/pli-labs/tree/main/reaps
- Paper REAP: https://arxiv.org/abs/2510.13999
- PLI Labs: https://proprietarylegal.ai/labs.html
- Proprietary Legal Intelligence: https://proprietarylegal.ai
- Contacto del autor: nick@proprietarylegal.com
