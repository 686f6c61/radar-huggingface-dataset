# orangebreak/anlp-a2-part1-moe-90M

## Resumen

orangebreak/anlp-a2-part1-moe-90M es un modelo de traduccion automatica de arquitectura decoder-only con mezcla de expertos (MoE), publicado por el usuario orangebreak como parte de la tarea 1 de la asignatura Advanced NLP Assignment 2. El repositorio agrupa cinco variantes de la capa feed-forward de un transformer de traduccion, entrenadas todas con un presupuesto identico de 90 millones de tokens, para las direcciones vietnamita-ingles y japones-ingles. Las variantes 1 a 4 mantienen constante el numero de parametros totales, mientras que la variante 5 iguala los parametros activos al modelo denso de referencia.

Se trata de un artefacto academico orientado a comparar empiricamente estrategias de MoE frente a un baseline denso, no de un modelo listo para produccion. El tamano del repositorio (0,7 GB) y la nomenclatura del identificador (90M) apuntan a un modelo de escala reducida, con un tokenizador BPE byte-level compartido de 16 000 entradas. Su relevancia es metodologica: ofrece un conjunto controlado de variantes con el mismo presupuesto de entrenamiento y el mismo tokenizador, lo que permite aislar el efecto de la arquitectura en el rendimiento de traduccion.

La licencia MIT y los idiomas declarados (ingles, vietnamita y japones) delimitan su alcance. No se han publicado resultados de benchmarks en la informacion disponible, y el modelo no cuenta con descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con capas feed-forward en variantes densa y MoE (5 variantes) |
| Parametros totales | 90M (segun nomenclatura del identificador; no se detalla por variante) |
| Parametros activos | Variante 5 iguala los parametros activos del baseline denso; resto no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en), vietnamita (vi), japones (ja) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`final.pt`) con configuracion embebida; tokenizador en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only para traduccion, con cinco variantes que difieren unicamente en el diseno de la capa feed-forward: cuatro de ellas mantienen constante el numero de parametros totales introduciendo componentes de mezcla de expertos, y la quinta ajusta el numero de parametros activos para igualar al baseline denso. Esta ultima configuracion es la que permite una comparacion directa de coste computacional por token frente al modelo denso. No se especifica el numero de expertos, la estrategia de enrutamiento ni el ratio de activacion de cada variante.

El entrenamiento se realizo con un presupuesto fijo de 90 millones de tokens para todas las variantes y con un tokenizador BPE byte-level compartido de 16 000 entradas, lo que garantiza que las diferencias de rendimiento sean atribuibles a la arquitectura y no a la tokenizacion o al volumen de datos. No se detalla la composicion del corpus, el uso de RLHF o DPO, ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Traduccion automatica vietnamita-ingles y japones-ingles, segun la model card.
- Generacion de texto autoregresiva con arquitectura decoder-only.
- Modelo multilingue limitado a los tres idiomas declarados (en, vi, ja).
- Variantes MoE con parametros totales constantes para experimentacion comparativa de eficiencia.
- Variante con parametros activos equiparables al denso para evaluacion de coste por token.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion academica sobre MoE: comparar las cinco variantes con el mismo presupuesto de 90M tokens permite medir el impacto de la mezcla de expertos en calidad de traduccion sin confundir variables.
- Reproduccion de experimentos docentes: el repositorio incluye `results.json` por variante y un tokenizador compartido, lo que facilita replicar el pipeline de evaluacion en un curso de NLP avanzado.
- Prototipado de traduccion vi-en y ja-en en entornos con recursos limitados: el tamano reducido del repositorio (0,7 GB) permite cargar los pesos en una sola GPU consumer para pruebas de concepto.
- Analisis de eficiencia computacional: la variante 5, con parametros activos iguales al denso, sirve para estudiar el equilibrio entre coste de inferencia y calidad en un mismo presupuesto de entrenamiento.
- Estudio de tokenizacion multilingue: el BPE byte-level de 16k compartido entre variantes permite analizar como afecta la cobertura del vocabulario a idiomas con escrituras no latinas como el japones y el vietnamita.
- Base para fine-tuning en dominios especificos: al ser un modelo pequeno con licencia MIT, puede adaptarse a pares de idiomas o dominios concretos con recursos modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; con pesos en FP32 un modelo de ~90M parametros ocupa aproximadamente 0,36 GB, y en FP16 unos 0,18 GB, sin contar activaciones ni cache KV.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente por capacidad de memoria; no se han publicado requisitos oficiales.
- Cabe en GPU consumer: si, con amplio margen dado el tamano del repositorio (0,7 GB).
- Opciones de despliegue: los pesos se distribuyen como `final.pt` (state dict de PyTorch), por lo que la carga requiere codigo propio o PyTorch; no se proporcionan artefactos GGUF para llama.cpp u Ollama ni integracion con vLLM o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| orangebreak/anlp-a2-part1-moe-90M | ~90M | no disponible | en, vi, ja | MIT | `final.pt` |
| Helsinki-NLP/opus-mt-* (familia Marian) | ~70-80M por par | ~512 tokens | pares especificos | CC-BY-4.0 | safetensors, PyTorch |
| facebook/m2m100_418M | 418M | 1024 tokens | 100 idiomas | MIT | PyTorch |
| facebook/nllb-200-distilled-600M | 600M | 1024 tokens | 200 idiomas | CC-BY-NC-4.0 | safetensors |

La comparativa se ofrece como referencia de categoria (traduccion de escala reducida); no se dispone de datos de rendimiento del modelo de orangebreak que permitan una comparacion cuantitativa con estas alternativas.

## Limitaciones y advertencias

- Modelo academico: desarrollado como tarea de asignatura, sin validacion en produccion ni mantenimiento documentado.
- Sin benchmarks publicados: no es posible verificar la calidad de traduccion frente a alternativas establecidas.
- Cobertura linguistica restringida a en, vi y ja; no se declara comportamiento en otros idiomas.
- Longitud de contexto no documentada, lo que impide planificar su uso con documentos largos.
- Riesgo de alucinacion y de traducciones infieles inherente a modelos de esta escala, no cuantificado por el autor.
- Sesgos desconocidos: no se documenta la composicion del corpus de entrenamiento ni procesos de mitigacion.
- Formato de pesos no estandar para despliegue: requiere cargar el state dict manualmente; no hay versiones GGUF, ONNX ni safetensors publicadas.
- Aunque la licencia MIT permite uso comercial, la ausencia de evaluacion y de garantias desaconseja su uso en produccion sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/orangebreak/anlp-a2-part1-moe-90M
