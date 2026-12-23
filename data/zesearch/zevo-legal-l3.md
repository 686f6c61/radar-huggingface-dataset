# Zesearch/Zevo-Legal-L3

## Resumen

Zevo-Legal-L3 es un adaptador LoRA de tipo SFT (supervised fine-tuning) para el modelo base meta-llama/Llama-3.1-8B-Instruct, publicado por Zesearch dentro de su linea Zevo de modelos generados mediante evolucion autonoma de modelos en nivel de autonomia L3. En este esquema, el sistema Zevo elige de forma autonoma los datos de entrenamiento, el metodo de entrenamiento y los detalles de ejecucion, mientras que el modelo base lo especifica el usuario. El resultado es un adaptador especializado en tareas legales en ingles que se carga sobre los pesos originales de Llama 3.1 8B Instruct.

El modelo resuelve el problema de adaptar un LLM generalista de 8.000 millones de parametros a dominios juridicos sin necesidad de reentrenar los pesos completos: el repositorio ocupa 0,4 GB y contiene unicamente el adaptador, el tokenizador y los ficheros de configuracion, no una copia de los pesos base. Su relevancia actual radica en que documenta de forma transparente el proceso de seleccion de checkpoint (iteracion 8, seleccionada por validacion) y publica resultados en benchmarks legales como MMLU-Law, MMLU-Pro-Law y CaseHOLD, lo que permite auditar tanto el rendimiento como la metodologia de evolucion autonoma descrita en el paper asociado.

La arquitectura subyacente es la de Llama 3.1 8B Instruct (transformer denso con atencion por ventana deslizante y RoPE, contexto de 128.000 tokens), sobre la que se aplica un adaptador PEFT entrenado con SFT. El modelo esta orientado a investigacion y no sustituye el juicio legal profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1 8B Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 8.000 millones en el modelo base; el adaptador LoRA anade parametros no disponibles en la informacion proporcionada |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1 8B Instruct; no se especifica en la model card) |
| Tipos de cuantizacion | No disponible en la model card; al ser un adaptador PEFT, la cuantizacion depende del modelo base (p. ej. 4-bit/8-bit con bitsandbytes) |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.1 (licencia de Llama 3.1, sujeta a los terminos del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base meta-llama/Llama-3.1-8B-Instruct por separado |
| Libreria | peft |
| Tamano del repositorio | 0,4 GB |
| Pipeline | text-generation |
| Iteracion seleccionada | 8 |
| Metodo de entrenamiento | SFT |
| Run ID | 9bc84820-7f7f-4b41-a349-685e834b2992 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado mediante SFT sobre meta-llama/Llama-3.1-8B-Instruct. La arquitectura del modelo base es un transformer denso de 8.000 millones de parametros con atencion grouped-query, RoPE y ventana de contexto de 128.000 tokens. El adaptador se carga con `PeftModel.from_pretrained` sobre los pesos base y modifica un subconjunto de matrices de proyeccion; el repositorio no incluye los pesos base, solo el adaptador, el tokenizador y la configuracion.

El entrenamiento forma parte de un proceso de evolucion autonoma de modelos en nivel L3: Zevo selecciona de manera autonoma los datos, el metodo y los detalles de ejecucion, y el checkpoint publicado es el seleccionado por validacion (iteracion 8), no necesariamente la ultima iteracion entrenada. Los resultados de test se evaluaron de forma independiente y no se usaron para seleccionar el checkpoint. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO adicionales; esa informacion no esta disponible en la documentacion proporcionada. El paper asociado (arXiv:2612.22933) y el registro publico de la ejecucion contienen el diario del experimento y el historial de entrenamiento.

## Capacidades

- Generacion de texto en ingles con enfasis en razonamiento juridico: identificacion de la regla o doctrina aplicable, aplicacion a los hechos y descarte de opciones competidoras.
- Resolucion de preguntas de opcion multiple legales con formato de respuesta estructurado (`Final Answer: <LETTER>`), tal como se muestra en el ejemplo de carga.
- Conversacion multi-turno mediante plantilla de chat (chat template incluido en el repositorio).
- Razonamiento de tipo cadena de pensamiento breve en el dominio legal, segun el prompt de sistema del ejemplo.
- Capacidades generales heredadas del modelo base Llama 3.1 8B Instruct (generacion, codigo, matematicas basicas, multilingue limitado), aunque el ajuste se orienta al ingles y al dominio legal.
- No se documenta soporte explicito de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido (etiquetas think) en la model card.

## Casos de uso

- Asistencia en preguntas de examen o certificacion juridica: el modelo puede responder preguntas de opcion multiple sobre derecho en ingles siguiendo el formato solicitado en el prompt de sistema, con una justificacion breve de la regla aplicable y el descarte de alternativas.
- Clasificacion de holdings y precedentes: con el benchmark CaseHOLD como referencia (82,96 % en test), el modelo es adecuado para tareas de identificacion del holding legal relevante en textos de jurisprudencia en ingles.
- Investigacion academica sobre evolucion autonoma de modelos: el adaptador y el registro publico de la ejecucion permiten reproducir y auditar el proceso de seleccion de datos y checkpoints descrito en el paper.
- Evaluacion comparativa de adaptadores legales: al ser un LoRA de 0,4 GB sobre un base estandar, se puede cargar y comparar frente a otros adaptadores legales sobre el mismo Llama 3.1 8B Instruct con coste de almacenamiento bajo.
- Prototipado de asistentes legales de bajo coste: el modelo cabe en una GPU consumer (ver requisitos) y permite desplegar un asistente de consulta juridica en ingles para entornos de investigacion o demo.
- Generacion de resumenes y analisis de documentos legales en ingles: el contexto de 128.000 tokens del modelo base permite procesar contratos o sentencias largos, aunque la calidad en documentos arbitrarios no esta garantizada por la evaluacion publicada.
- Filtrado y preclasificacion en pipelines de revision documental: como primera etapa de triaje de consultas legales antes de derivar a revision humana.

## Benchmarks y rendimiento

Los resultados publicados en la model card son porcentajes; la media de suite da el mismo peso a cada benchmark dentro de cada split. Validacion y test usan conjuntos distintos y no deben compararse como si fueran intercambiables.

| Metrica | Valor (%) |
|---|---:|
| Media suite de validacion | 52,52 |
| Media suite de test | 58,00 |
| Baseline inicial en test (comparacion del paper) | 51,27 |
| Human Ref. en test (comparacion del paper) | 48,63 |

### Benchmarks de validacion

| Benchmark | Valor (%) |
|---|---:|
| MMLU-Law | 50,00 |
| MMLU-Pro-Law | 25,14 |
| CaseHOLD | 82,43 |

### Benchmarks de test

| Benchmark | Valor (%) |
|---|---:|
| MMLU-Law | 58,90 |
| MMLU-Pro-Law | 32,14 |
| CaseHOLD | 82,96 |

Las comparaciones con baseline inicial y Human Ref. siguen las tablas del paper; los baselines compartidos del modelo inicial se promedian entre sus evaluaciones de referencia, excluyendo el baseline de Medicine L2 marcado, y L4 usa el baseline de su modelo base seleccionado. Human Ref. denota un checkpoint de referencia entrenado por humanos, no precision humana, y las comparaciones pueden implicar modelos base distintos.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0,4 GB, pero requiere cargar el modelo base Llama 3.1 8B Instruct. En fp16/bf16 se estiman aproximadamente 16 GB de VRAM; en cuantizacion 8-bit, unos 8-9 GB; en 4-bit, unos 5-6 GB (estimaciones basadas en el tamano del modelo base, no publicadas en la model card).
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para produccion; RTX 4090 (24 GB) para inferencia en fp16 sin problemas.
- GPU consumer: cabe en RTX 4090 (24 GB) en fp16; en RTX 3090 (24 GB) igualmente; en GPUs de 8-12 GB es necesario cuantizar el base a 4-bit u 8-bit.
- Opciones de despliegue: transformers + peft (metodo documentado en la model card), vLLM con soporte LoRA, TGI con adaptadores, y llama.cpp/Ollama solo si se fusiona el adaptador con el base y se convierte a GGUF (no documentado).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada; la model card solo incluye comparaciones internas con el baseline inicial y el checkpoint Human Ref. del paper, sin nombrar modelos alternativos concretos.

| Modelo | Parametros | Contexto | Rendimiento legal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zevo-Legal-L3 | 8B (base) + LoRA | 128.000 (base) | Test suite 58,00 %; CaseHOLD 82,96 % | llama3.1 | Hugging Face (adaptador) |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo se publica para investigacion sobre evolucion autonoma de modelos; los scores describen la suite de evaluacion reportada y no establecen fiabilidad en entradas arbitrarias.
- Las salidas pueden ser incorrectas o sesgadas; el modelo no sustituye el juicio legal profesional.
- Solo soporta ingles; no hay evaluacion multilingue.
- El acceso al modelo base requiere aceptar los terminos de Llama 3.1 en Hugging Face; el uso comercial esta sujeto a la licencia llama3.1 y a la politica de uso aceptable de Meta.
- El adaptador no incluye los pesos base: es obligatorio cargar exactamente meta-llama/Llama-3.1-8B-Instruct.
- El checkpoint publicado es el seleccionado por validacion (iteracion 8), no necesariamente el ultimo entrenado; los resultados de test no se usaron para su seleccion.
- Las comparaciones del paper pueden implicar modelos base distintos, por lo que no son estrictamente equivalentes.
- El repositorio excluye el estado del optimizador y los logs internos de ejecucion; solo contiene pesos de inferencia, tokenizador, configuracion y metadatos de evaluacion.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento extendido, lo que limita su uso en pipelines agénticos sin trabajo adicional.
- MMLU-Pro-Law en test es 32,14 %, lo que indica margen de mejora en preguntas legales de mayor dificultad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zesearch/Zevo-Legal-L3
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Paper: https://arxiv.org/pdf/2612.22933
- Ejecucion publica: https://console.zevoai.dev/runs/9bc84820-7f7f-4b41-a349-685e834b2992?from=public
- Coleccion Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Coleccion Law: https://huggingface.co/collections/Zesearch/zevo-law-6b14a9ed55c6efc2c72165ff
