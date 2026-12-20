# yhavinga/gemma-4-31b-translate-en-nl

## Resumen

`gemma-4-31b-translate-en-nl` es un modelo de traduccion especializado en la direccion ingles → neerlandes, desarrollado por el usuario de Hugging Face `yhavinga` a partir del checkpoint base pretrained `google/gemma-4-31B`. No es un chatbot de proposito general: su objetivo es producir neerlandes idiomatico que parezca escrito originalmente en ese idioma, evitando calcos sintacticos del ingles y el "translationese" burocratico, mientras preserva estrictamente hechos, nombres, cifras, saltos de parrafo, citas, encabezados Markdown y bloques de codigo.

El modelo parte de la arquitectura Gemma 4 multimodal (acepta imagen y texto como entrada, aunque su entrenamiento se ha centrado en traduccion textual) con 31.273.088.876 parametros totales, de los cuales 30.7B corresponden al modelo de lenguaje y el resto al codificador de vision congelado heredado del checkpoint original. Se entreno de extremo a extremo en precision maestra `float32` sobre TPU v4-32 con MaxText (Flax NNX), en un pipeline de cuatro etapas que incluye preentrenamiento continuado, SFT dual-mode, optimizacion de preferencias ponderada por diferencias (`Diff-WPO`) y RL online con `Dr. GRPO`.

Su relevancia radica en dos aspectos: por un lado, demuestra un flujo de entrenamiento completo y reproducible sobre TPU con MaxText para especializar un modelo grande en una tarea de traduccion unidireccional; por otro, introduce un esquema "dual-mode" en el que un mismo checkpoint puede operar en modo directo sin razonamiento (Mode A) o con un plan interno de traduccion (Mode B), con mejoras medibles de calidad a costa de latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Gemma 4 (`Gemma4ForConditionalGeneration`), con modelo de lenguaje y vision tower congelado |
| Parametros totales | 31.273.088.876 (30.7B en `model.language_model.*`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenamiento con `seq_len = 4.096`) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor menciona compatibilidad con `llama.cpp`) |
| Idiomas soportados | en, nl |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | safetensors (repo de 62,6 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 4 de `google/gemma-4-31B`, un transformer multimodal con torre de vision y modelo de lenguaje. El autor congela los pesos del codificador de vision (`model.vision_tower.*`, `model.embed_vision.*`) para mantener compatibilidad directa con `Gemma4ForConditionalGeneration` / `AutoModelForCausalLM` en `transformers`, `vLLM` y `llama.cpp`, y actualiza de extremo a extremo los 30.7B parametros del modelo de lenguaje en `float32` sobre Cloud TPU v4-32 con MaxText (Flax NNX).

El entrenamiento se estructuro en cuatro fases. Primero, un preentrenamiento continuado con 2.280B tokens unicos a `seq_len = 4.096` sobre prosa neerlandesa contemporanea y material bilingue en-ingles/neerlandes, con cooldown WSD, que elevo la precision gramatical normalizada por longitud en BLiMP-NL del 89,87% al 91,56% (100% en seis fenomenos sintacticos) y redujo la perplejidad entre un 5,1% y un 6,2% en ensayos y prosa narrativa no vistos. Despues, un SFT dual-mode en dos etapas con curriculum `disjoint_50_50`: anclaje al neerlandes nativo mediante back-translation (pasajes nativos de alto MTLD emparejados con retrotraducciones al ingles refinadas en dos pasadas, mas 5.956 guardas estructurales para Markdown, bloques de codigo, no ejecucion de imperativos y consistencia de tratamiento `u`/`je`) y reescritura con tarjeta de estilo a ciegas de la fuente sobre 30.229 pasajes en ingles, filtrados con un discriminador de prosa neerlandesa de 31B. La tercera fase aplica `Diff-WPO`, una optimizacion de preferencias offline ponderada por tokens (`beta = 0.25`, `w_diff = 4.0`, `w_shared = 0.25`) concentrada en tramos de edicion lexica y sintactica, detenida en el pico de calidad verificado a 0.5 epocas sobre 23.744 pares. La cuarta fase es un `Dr. GRPO` online con `G = 6` rollouts por prompt a `T = 0.8` y `kl_beta = 0.04`, combinando un verificador atomico de fidelidad proposicional con un reward model de estilo neerlandes simetrizado y proteccion de terminacion `<turn|>`.

Una innovacion destacable es el esquema dual-mode controlado por `enable_thinking` en `tokenizer.apply_chat_template(...)`: en Mode A se suprime el canal de razonamiento y se emite la traduccion directamente; en Mode B se genera un plan interno de traductor en neerlandes de unas 70-110 palabras (registro, tratamiento, ritmo de frases, 2-4 construcciones inglesas a reestructurar) antes de la traduccion final. Sobre 250 documentos de benchmark multiparrafo, Mode B supera a Mode A en 165 frente a 85 (66,00%, p = 4,7 x 10^-7), con mayores ganancias en dialogo conversacional (76,0%) y prosa literaria/narrativa (70,0%).

## Capacidades

- Traduccion unidireccional ingles → neerlandes de documentos y textos multiparrafo.
- Produccion de neerlandes idiomatico, evitando calcos de orden de clausulas del ingles y registro burocratico simplificado.
- Preservacion estricta de hechos, nombres propios, cifras, saltos de parrafo, citas incrustadas, encabezados Markdown y bloques de codigo cercados.
- Modo de razonamiento opcional (Mode B) con plan interno de traduccion; modo directo sin razonamiento (Mode A) para baja latencia.
- Consistencia de forma de tratamiento (`u` frente a `je`) en conversaciones multiturno.
- No ejecucion de imperativos presentes en el texto fuente (guardas estructurales entrenadas).
- Entrada multimodal imagen-texto por herencia de la arquitectura Gemma 4, aunque el entrenamiento se ha centrado en texto.
- Generacion de texto conversacional y compatible con plantilla de chat (`chat_template.jinja` de Gemma 4).
- Compatibilidad con tool calling / function calling: no disponible como capacidad entrenada especifica; el modelo no se presenta como asistente general.

## Casos de uso

- Traduccion por lotes de documentacion tecnica: el modelo puede procesar grandes volumenes de documentacion en ingles y generar neerlandes en Mode A con latencia minima, preservando encabezados Markdown y bloques de codigo gracias a las guardas estructurales entrenadas.
- Localizacion de articulos editoriales y prensa: para textos largos y narrativos, Mode B produce neerlandes idiomatico con mejor ritmo de frases, adecuado para publicacion editorial donde se requiere que el texto parezca escrito originalmente en neerlandes.
- Traduccion de actas y documentos parlamentarios: el modelo se entreno con datasets de actas de la Tweede Kamer (`yhavinga/handelingen-tweede-kamer-bt-en-nl-gemma4`, `yhavinga/dutch-handelingen-modern`), por lo que es adecuado para traducir actas y documentos institucionales manteniendo terminologia y cifras.
- Atencion al cliente multilingue en neerlandes: con consistencia de tratamiento `u`/`je` entrenada, puede integrarse en flujos conversacionales donde se traduce contenido en ingles a neerlandes respetando el registro formal o informal del cliente.
- Traduccion de documentacion de producto y contratos: la preservacion estricta de cifras, nombres y citas incrustadas lo hace apto para material donde la fidelidad factual es critica, con verificacion adicional en produccion.
- Traduccion de dialogos y guiones: Mode B obtiene su mayor ganancia en dialogo conversacional (76,0% de preferencia sobre Mode A), lo que lo hace util para subtitulado, doblaje o guiones que requieren naturalidad oral.
- Pipeline de traduccion asistida con revision humana: la separacion entre Mode A (borrador rapido) y Mode B (traduccion planificada) permite usarlo como primera pasada en herramientas de traduccion asistida, reservando Mode B para segmentos de mayor visibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta metricas internas del entrenamiento y evaluaciones propias, no benchmarks publicos estandar:

| Metrica | Resultado | Contexto |
|---|---|---|
| BLiMP-NL (precision normalizada por longitud) | 89,87% → 91,56% | Tras preentrenamiento continuado; 100% en seis fenomenos sintacticos |
| Reduccion de perplejidad | 5,1% - 6,2% | Sobre ensayos y prosa narrativa neerlandesa no vistos |
| Mode B frente a Mode A | 165 - 85 (66,00%, p = 4,7 x 10^-7) | 250 documentos multiparrafo de benchmark |
| Mode B frente a Mode A en dialogo | 76,0% | Subconjunto conversacional |
| Mode B frente a Mode A en prosa literaria | 70,0% | Subconjunto narrativo |

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: aproximadamente 63 GB (cifra indicada por el autor en la model card).
- GPU recomendadas: 1x H100 80GB o 1x A100 80GB; alternativa con 2x GPU de 48GB usando `device_map="auto"`.
- No cabe en GPU de consumo (RTX 4090 de 24GB) en precision completa; requeriria cuantizacion, no documentada en la informacion disponible.
- Opciones de despliegue: `transformers`, `vLLM` y `llama.cpp` (mencionados por el autor como compatibles), con `generation_config.json` de turno unico (`eos_token_id = [1, 106, 50, 105]`) y `chat_template.jinja` de Gemma 4 incluidos.
- Latencia y throughput estimados: no disponibles. Cualitativamente, Mode A elimina la latencia de tokens de razonamiento y Mode B anade un plan interno de 70-110 palabras.
- Entrenamiento realizado sobre Cloud TPU v4-32 con MaxText (Flax NNX), lo que indica soporte de despliegue en TPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yhavinga/gemma-4-31b-translate-en-nl` | 31,27B | no disponible | Traduccion en → nl especializada | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| `google/gemma-4-31B` (base) | 31B (aproximado, no disponible exacto) | no disponible | Modelo multimodal general | Gemma 4 license | Hugging Face, checkpoint base |
| Modelos de traduccion neuronal dedicados (p. ej. familia NLLB/M2M) | no disponible | no disponible | Traduccion multilingue general | no disponible | no disponible |

La comparativa con alternativas de traduccion especificas en → nl no esta disponible en la informacion proporcionada. El unico punto de referencia claro es el checkpoint base `google/gemma-4-31B`, del que este modelo deriva por fine-tuning completo del modelo de lenguaje; frente a el, el modelo especializado anade entrenamiento en neerlandes idiomatico y el esquema dual-mode, a costa de perder generalidad como asistente.

## Limitaciones y advertencias

- Es un traductor unidireccional en → nl: no debe usarse para nl → en ni para traduccion a otros idiomas.
- No es un chatbot de proposito general; su uso fuera de traduccion no esta respaldado por el entrenamiento.
- Riesgo de alucinacion y de omisiones sutiles en contenido factual: aunque se entreno con penalizaciones de omision y un verificador de fidelidad proposicional, no hay garantia de fidelidad absoluta en documentos criticos.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el entrenamiento se sesga hacia prosa neerlandesa contemporanea de alta diversidad lexica (MTLD alto), lo que puede penalizar registros muy tecnicos o coloquiales no representados.
- Limitaciones de contexto: la longitud de contexto efectiva no se documenta; el entrenamiento uso `seq_len = 4.096`, por lo que documentos mas largos pueden requerir troceado.
- Restricciones de licencia: el campo `license` es `apache-2.0`, pero la model card enlaza a la licencia de Gemma 4 (`https://ai.google.dev/gemma/docs/gemma_4_license`); conviene verificar las condiciones de uso comercial aplicables al modelo base antes de desplegarlo en produccion.
- El repositorio incluye el codificador de vision congelado, lo que incrementa el tamano del repo (62,6 GB) aunque la tarea sea textual.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria independiente.
- La cuantizacion no esta documentada; desplegar en hardware de consumo requeriria convertir pesos y validar la calidad resultante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yhavinga/gemma-4-31b-translate-en-nl
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Dataset de back-translation de prosa neerlandesa: https://huggingface.co/datasets/yhavinga/dutch-prose-refined-bt-en-nl-gemma4
- Dataset FineWeb-2 back-translated: https://huggingface.co/datasets/yhavinga/fineweb-2-bt-en-nl-gemma4
- Dataset de actas de la Tweede Kamer: https://huggingface.co/datasets/yhavinga/handelingen-tweede-kamer-bt-en-nl-gemma4
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset de actas modernas neerlandesas: https://huggingface.co/datasets/yhavinga/dutch-handelingen-modern
