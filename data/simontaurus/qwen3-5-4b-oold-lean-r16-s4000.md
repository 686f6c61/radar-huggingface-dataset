# SimonTaurus/Qwen3.5-4B-oold-lean-r16-s4000

## Resumen

Qwen3.5-4B-oold-lean-r16-s4000 es un adaptador LoRA publicado por SimonTaurus sobre el modelo base unsloth/Qwen3.5-4B, orientado a la extraccion de cantidades con esquema restringido (schema-constrained quantity extraction). No es un modelo completo, sino un conjunto de pesos PEFT (rank 16) que se carga junto al modelo base y modifica su comportamiento en una tarea muy concreta: extraer magnitudes y unidades de texto en prosa conforme a un catalogo de clases y unidades QUDT.

El adaptador se entrena y evalua con el arnes oold-llm-bench, sobre un corpus de documentos de cantidades generados sinteticamente (100 clases, unidades QUDT) y se evalua en Wiki-Measurements con la mitad de clases reservada y prosa humana. La propuesta es deliberadamente estrecha: el autor indica que solo aporta valor en una condicion concreta, cuando el prompt no incluye el catalogo de clases y una gramatica impone la restriccion de formato.

Es relevante ahora como ejemplo de adaptacion parametrica barata (0,1 GB de repo, 1.000 ejemplos, 4.000 pasos) para tareas de extraccion estructurada, y como caso de estudio de que un ajuste fino no sustituye a un buen prompt con catalogo: el modelo base sin ajustar alcanza 0,873 en la misma tarea frente a los 0,505 del adaptador en la condicion medida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.5-4B |
| Parametros totales | no disponible (adaptador LoRA; el base es de 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Rank del adaptador | 16 |
| Modulos objetivo | lista de proyecciones de Qwen |
| Pasos de entrenamiento | 4.000 |
| Ejemplos de entrenamiento | 1.000 |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rank 16 aplicado sobre las proyecciones de atencion y MLP del modelo base Qwen3.5-4B, un transformer decoder-only. No se modifica la arquitectura del base; el adaptador anade matrices de baja dimensionalidad en los `target_modules` correspondientes a la lista de proyecciones de Qwen. El entrenamiento uso 1.000 ejemplos y 4.000 pasos sobre un corpus de documentos de cantidades generados sinteticamente, con 100 clases y unidades QUDT como vocabulario controlado.

La innovacion metodologica esta en la evaluacion, no en el entrenamiento: el adaptador se entrena con prosa generada por maquina y se evalua con prosa humana (Wiki-Measurements, mitad de clases reservada), de modo que el registro linguistico queda fuera del conjunto de entrenamiento y la puntuacion no mide la calidad del generador sintetico. El autor senala que el recuento de parametros no ordena ni la puntuacion base ni la ganancia entre familias de 4B a 32B. No se documentan fases de RLHF o DPO para este adaptador.

## Capacidades

- Extraccion de cantidades y unidades con esquema restringido: dada una gramatica o esquema, produce salidas estructuradas conformes al catalogo de clases y unidades QUDT.
- Generacion estructurada bajo restriccion gramatical: el caso de uso medido es `schema-prose-catalog-flat-enforced`, donde la gramatica impone el formato y el prompt no lleva catalogo.
- Extraccion de informacion en prosa cientifica y de medicion (Wiki-Measurements).
- Capacidades generales de generacion de texto, razonamiento y codigo: heredadas del base Qwen3.5-4B, no evaluadas ni garantizadas por el autor del adaptador.
- Tool calling y function calling: no documentado para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun la metadato del repositorio.
- Modo thinking: no documentado.

## Casos de uso

- Extraccion de magnitudes en articulos cientificos: el adaptador convierte frases en prosa humana en registros estructurados de cantidad y unidad conforme a un esquema, util para poblar bases de datos de mediciones a partir de literatura.
- Normalizacion de unidades en catalogos tecnicos: con una gramatica que imponga el formato de salida, se pueden mapear unidades heterogeneas a QUDT sin incluir el catalogo completo en cada prompt, lo que reduce la longitud del contexto de entrada.
- Pipelines de enriquecimiento documental: integrado en un proceso por lotes que procese fichas tecnicas o informes y emita JSON validado contra esquema, aprovechando que el adaptador se sirve junto al base en vLLM.
- Prototipado rapido de extractores de dominio: con 0,1 GB de pesos y un entrenamiento de 4.000 pasos sobre 1.000 ejemplos, sirve como plantilla para replicar el flujo en otros dominios con esquema propio.
- Evaluacion comparativa de estrategias de restriccion: util en investigacion para medir cuanto aporta una gramatica frente a un catalogo en el prompt, dado que el autor publica ambas condiciones.
- Despliegue con multiples adaptadores: al cargarse como modulo LoRA en vLLM junto al base, permite servir la tarea de extraccion y las capacidades generales del base desde el mismo endpoint, con `--max-lora-rank 16`.

## Benchmarks y rendimiento

| Condicion | Base (unsloth/Qwen3.5-4B) | Este adaptador |
|---|---|---|
| `schema-prose-catalog-flat-enforced` | 0,808 | 0,505 (n=360) |
| Sin ajustar, con lista de clases en el prompt | 0,873 | no aplica |

Los datos provienen de oold-llm-bench sobre Wiki-Measurements, mitad de clases reservada y prosa humana. El adaptador obtiene una puntuacion inferior al base en la condicion medida; el autor lo presenta como una forma de acortar el prompt, no de mejorar la precision. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica para el adaptador; depende del base Qwen3.5-4B y de su cuantizacion. El adaptador anade un overhead minimo (repo de 0,1 GB).
- GPU recomendadas: no documentadas por el autor. Para un base de 4B en precision completa se requiere una GPU con al menos 16-24 GB; con cuantizacion de 4 bits cabe en GPUs de consumo de 8-12 GB.
- GPU de consumo: previsiblemente si, en el rango de 8-12 GB con cuantizacion, aunque no hay mediciones publicadas para este adaptador.
- Despliegue: vLLM con soporte LoRA (`vllm serve unsloth/Qwen3.5-4B --enable-lora --lora-modules oold=OO-LD/Qwen3.5-4B-oold-lean-r16-s4000 --max-lora-rank 16`). El autor advierte que `--max-lora-rank` debe ser al menos el rank o el adaptador se carga sin efecto, y que un adaptador cargado en caliente via `POST /v1/load_lora_adapter` no sobrevive al scale-to-zero.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en la tarea | Licencia |
|---|---|---|---|---|---|
| Qwen3.5-4B-oold-lean-r16-s4000 | LoRA sobre Qwen3.5-4B | 4B (base) | no disponible | 0,505 en `schema-prose-catalog-flat-enforced` | apache-2.0 |
| unsloth/Qwen3.5-4B (base) | Transformer decoder-only | 4B | no disponible | 0,808 en la misma condicion; 0,873 con catalogo en el prompt | no disponible en la informacion |
| Otros adaptadores medidos en oold-llm-bench | LoRA | 4B-32B (dos familias) | no disponible | por debajo del base en la condicion con catalogo | no disponible |

El autor indica que, entre 4B y 32B y en dos familias, el recuento de parametros no ordena ni la puntuacion base ni la ganancia. No se dispone de datos de modelos comparables fuera de los medidos en el mismo benchmark.

## Limitaciones y advertencias

- Rendimiento inferior al base en la condicion medida: 0,505 frente a 0,808. El adaptador no mejora la precision; solo permite prescindir del catalogo en el prompt.
- El catalogo en el prompt vale mas que el ajuste: el base sin ajustar con la lista de clases alcanza 0,873, por encima de todos los adaptadores medidos.
- Solo aporta valor en una condicion concreta (prompt sin catalogo y gramatica que impone la restriccion); fuera de ella, el autor recomienda no usarlo.
- Entrenado con prosa generada por maquina y evaluado con prosa humana: el dominio de entrenamiento es sintetico y el vocabulario esta limitado a 100 clases y unidades QUDT.
- Idioma: solo ingles segun la metadato del repositorio.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser extraccion con esquema, el riesgo principal es la asignacion incorrecta de clase o unidad.
- Restricciones de licencia: apache-2.0, uso comercial permitido; conviene verificar la licencia del modelo base unsloth/Qwen3.5-4B, no detallada en la informacion proporcionada.
- En produccion: el adaptador cargado en caliente no sobrevive al scale-to-zero, y un `--max-lora-rank` inferior al rank lo deja sin efecto de forma silenciosa.
- Solo 5 descargas y 0 likes en el momento de la consulta: sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SimonTaurus/Qwen3.5-4B-oold-lean-r16-s4000
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Benchmark: https://github.com/OO-LD/oold-llm-bench
- Dataset de cantidades: https://huggingface.co/datasets/OO-LD/oold-quantities-lean
- Dataset de esquemas: https://huggingface.co/datasets/OO-LD/oold-quantity-schemas
