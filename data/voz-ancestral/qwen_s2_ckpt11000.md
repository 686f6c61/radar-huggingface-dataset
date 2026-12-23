# voz-ancestral/qwen_s2_ckpt11000

## Resumen

NheengatuMT (checkpoint `qwen_s2_ckpt11000`) es un modelo de traduccion automatica neuronal especializado en nheengatu (`yrl`), una lengua indigena de la familia tupi-guarani hablada en la Amazonia brasileña, y portugues (`pt`). Lo desarrolla el proyecto voz-ancestral mediante ajuste fino del modelo base Qwen/Qwen3.5-2B, de arquitectura transformer densa con aproximadamente 1.882 millones de parametros y licencia Apache-2.0.

El modelo resuelve un problema concreto de las tecnologias del lenguaje para lenguas de bajos recursos: la mayoria de los sistemas multilingues existentes para esta lengua derivan de NLLB, cuya licencia arrastra restricciones no comerciales. Este checkpoint, al partir de Qwen3.5-2B (Apache-2.0), es el unico artefacto del proyecto que puede emplearse para construir un servicio comercial o de produccion.

Su relevancia actual radica en que acompaña al articulo "The Constitution Speaks Nheengatu" (WMT 2026), que documenta un pipeline reproducible de corpus y un sistema abierto de traduccion. El autor advierte explicitamente de que el modelo esta pensado para apoyo a la lectura y la escritura, nunca para traduccion oficial, y de que ningun hablante nativo ha evaluado aun sus salidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5, tipo `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizable con herramientas estandar de transformers/llama.cpp, aunque no se documenta) |
| Idiomas soportados | Nheengatu (`yrl`) y portugues (`pt`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer denso de la familia Qwen3.5 con 1.882 millones de parametros, y se ajusta mediante fine-tuning para tareas de traduccion bidireccional portugues-nheengatu. La ficha del autor no detalla hiperparametros, numero de tokens de entrenamiento ni composicion exacta del corpus, aunque el articulo asociado describe un pipeline reproducible de corpus para la "lingua geral" amazonica y menciona conjuntos de desarrollo juridico y de dominio cercano (`near-domain`), lo que indica que el entrenamiento combino texto legal (la Constitucion brasileña) con registros de uso general.

El checkpoint corresponde a la seed 2 en el paso 11.000. El autor declara que el criterio de seleccion no fue la mediana: entre los tres checkpoints tardios de las tres seeds, se eligio la seed 2 por liderar el conjunto `near-domain`, el registro mas cercano a texto de uso general. Las medias tardias de las tres seeds son 27,67 en juridico pt→yrl y 62,37 en near-domain pt→yrl, por lo que este checkpoint queda por encima de la media de su propio conjunto, un dato relevante al compararlo con otros sistemas.

## Capacidades

- Traduccion bidireccional portugues-nheengatu (`pt` ↔ `yrl`).
- Generacion de texto en portugues y nheengatu, con pipeline `text-generation`.
- Ajuste especifico al registro juridico (constitucional) y a texto de dominio cercano.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento; el modelo es un ajuste fino orientado a traduccion.

## Casos de uso

- Apoyo a la escritura en nheengatu: un hablante o docente puede redactar en portugues y obtener un borrador en nheengatu para revisar y corregir manualmente, aprovechando el ajuste al registro de uso general (`near-domain`, chrF++ 62,97 pt→yrl).
- Lectura asistida de documentos: traduccion de articulos constitucionales o textos legales al portugues (chrF++ 31,61 yrl→pt) para comprender el contenido, siempre con supervision humana y sin valor oficial.
- Creacion de materiales didacticos bilingues: generacion de glosas y borradores de ejercicios en ambos idiomas para escuelas de la region, revisados por docentes hablantes.
- Investigacion en tecnologias del lenguaje de bajos recursos: linea base reproducible para experimentos de MT con `yrl`, al estar documentado el checkpoint, la seed y el paso de entrenamiento.
- Desarrollo de servicios comerciales: es el unico artefacto del proyecto sin la herencia no comercial de NLLB, por lo que puede integrarse en productos de pago o servicios publicos con licencia Apache-2.0.
- Preservacion digital de textos: transcripcion y versionado bilingue de documentos historicos o comunitarios, con revision humana obligatoria por los modos de fallo documentados.
- Evaluacion comparativa de sistemas: uso como referencia en estudios que comparen modelos derivados de NLLB frente a modelos Apache-2.0, dado que el autor declara explicitamente que este checkpoint esta por encima de la media de su conjunto.

## Benchmarks y rendimiento

Resultados de chrF++ en los conjuntos de desarrollo, segun la model card:

| Conjunto | pt→yrl | yrl→pt |
|---|---|---|
| Juridico (legal) | 28,01 | 31,61 |
| Near-domain | 62,97 | 59,86 |

El autor indica que en texto juridico el modelo pierde de forma concluyente frente a un seq2seq de 600M segun la regla del articulo, mientras que en `near-domain` vence. No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB en FP16/BF16 para los 1,88 B de parametros (sin contar overhead de contexto); alrededor de 2-2,5 GB en cuantizacion de 8 bits y 1,2-1,5 GB en 4 bits.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para FP16; A100, H100 o L40S para despliegues con lotes grandes y baja latencia.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores; en cuantizacion 4 bits cabria incluso en GPUs de 4-6 GB.
- Opciones de despliegue: `transformers` (libreria declarada), servidores compatibles con endpoints de Hugging Face, y herramientas estandar como vLLM, TGI, llama.cpp u Ollama si se convierte a GGUF (no documentado por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NheengatuMT Qwen3.5-2B (este) | 1,88 B | No disponible | chrF++ 62,97 near-domain pt→yrl; 28,01 juridico pt→yrl | Apache-2.0 | Hugging Face |
| Seq2seq de 600M del proyecto | 600 M | No disponible | Mejor que este modelo en juridico segun el articulo | No disponible en la informacion | Artefacto del proyecto (no comercial si hereda NLLB) |
| NLLB (derivados del proyecto) | No disponible | No disponible | No disponible | No comercial (herencia NLLB) | No disponible |

El autor menciona siete modelos en el proyecto, pero solo detalla el seq2seq de 600M y la herencia no comercial de NLLB; no hay datos suficientes para una comparativa mas amplia.

## Limitaciones y advertencias

- Ningun hablante nativo ha evaluado las salidas; toda la calidad conocida proviene de metricas automaticas e inspeccion de no hablantes.
- La ortografia producida es una tradicion especifica heredada de las fuentes de entrenamiento; la eleccion ortografica corresponde a la comunidad hablante, y la Academia da Língua Nheengatu no respondio a los contactos.
- La terminologia juridica falla con confianza: en el conjunto de prueba juridico, el 8,7% de los tokens de contenido no aparece en el entrenamiento y ninguno tiene entrada en el glosario.
- Degeneracion en texto largo: bajo decodificacion libre la repeticion empieza hacia las 40 palabras de fuente y se convierte en bucle pasadas las 60; el articulo mide un 1,7% con beam-4 libre, y la decodificacion restringida lo multiplica por cinco.
- La fluencia supera a la adecuacion: produce frases plausibles que la fuente no dice, un modo de fallo peligroso porque no parece un error.
- El modelo es erratico: en una frase produjo el termino mas cercano a la referencia entre los siete modelos del proyecto, segun la model card (texto truncado en la informacion disponible).
- Posicionamiento declarado: apoyo a la escritura y la lectura, nunca traduccion oficial.
- Licencia Apache-2.0 permite uso comercial, pero las advertencias eticas y de calidad siguen aplicando en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/voz-ancestral/qwen_s2_ckpt11000
- Articulo (arXiv): https://arxiv.org/abs/2610.14760
- ACL Anthology: https://aclanthology.org/2026.wmt-main.4/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
