# sdivyanshu90/effectledger-gemma-270m

## Resumen

EffectLedger-gemma-270m es un adaptador LoRA entrenado por el usuario sdivyanshu90 sobre el modelo base google/gemma-3-270m-it, un transformer decoder-only de 270 millones de parámetros desarrollado por Google DeepMind. El adaptador no busca mejorar las capacidades generales del modelo, sino especializarlo en una tarea de decisión muy acotada dentro de un flujo de recuperación de compras inciertas: elegir entre consultar el estado de una operación, reintentar una compra deduplicada o escalar la incidencia tras un timeout.

El problema que aborda es el de la toma de decisión determinista en agentes transaccionales: dado un contrato sintético y un contexto de fallo, el modelo debe emitir una única acción correcta como palabra clave. El autor reporta que el modelo base acierta 0 de 108 acciones exactas en el conjunto de validación, mientras que el adaptador recargado alcanza 92 de 108 (85,19%) en tres semillas sobre una H100. Se trata, por tanto, de una prueba de concepto de ajuste fino con PEFT más que de un modelo de propósito general.

La relevancia es acotada pero instructiva: demuestra que un modelo de 270M parámetros puede adquirir una política de decisión concreta con solo 96 ejemplos etiquetados de forma procedimental y 368.640 parámetros entrenables de query y value. El adaptador se distribuye bajo los Términos de Uso de Gemma y requiere el tokenizador del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), adaptador LoRA sobre query y value |
| Parametros totales | 270M (modelo base); adaptador LoRA entrenable: 368.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Gemma 3 270M) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Gemma) |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use, incluida la seccion 3.2) |
| Formato de pesos | safetensors (adaptador PEFT); requiere el base google/gemma-3-270m-it |
| Libreria | peft |
| Dataset de entrenamiento | sdivyanshu90/effectledger-recovery-data |
| Revision base | fijada en adapter_config.json |

## Arquitectura y entrenamiento

El adaptador se aplica mediante PEFT sobre el modelo base Gemma 3 270M instruct. Concretamente, se entrenaron 368.640 parámetros LoRA en las proyecciones de query y value, dejando congelado el resto del modelo. El entrenamiento se realizó con la herramienta Halo sobre 96 ejemplos etiquetados de forma procedimental, lo que constituye un conjunto de datos muy reducido y de naturaleza sintética.

El conjunto de validación contiene 36 casos repartidos en seis grupos de compra, cada uno con seis variantes de contrato. Todos los casos comparten una única política y contratos sintéticos. El autor señala que una implementación determinista de la regla enunciada resuelve todos los casos, lo que indica que la tarea es aprendible por reglas y que el adaptador aproxima esa política. No se documentan en la información disponible detalles sobre número de tokens de entrenamiento, composición del corpus, ni uso de RLHF o DPO; el ajuste es supervisado sobre etiquetas de acción.

## Capacidades

- Clasificación de acciones en un flujo de recuperación de compras: consultar estado (lookup), reintentar compra deduplicada (retry) o escalar (escalation).
- Emisión de una única palabra clave de acción como respuesta, lo que facilita el parseo determinista en pipelines.
- Razonamiento de decisión de un solo paso sobre contratos sintéticos y contextos de timeout.
- Especialización inducida por LoRA: el adaptador modifica el comportamiento del base sin alterar sus pesos.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni multilingüismo en la información disponible.
- No se documenta modo de razonamiento extendido ni etiquetas think en la model card.

## Casos de uso

- Recuperación de compras tras timeout: el adaptador decide si consultar el estado de la operación antes de reintentar, evitando duplicados en pasarelas de pago. Es adecuado porque la tarea es exactamente la que se entrenó y el espacio de acciones es cerrado.
- Deduplicación de reintentos en sistemas de pago: dado un identificador de compra y un contrato, el modelo elige retry solo cuando la política lo permite, reduciendo cargos duplicados.
- Enrutado de incidencias a escalado humano: cuando la política indica que no procede ni lookup ni retry, el modelo emite escalation y el sistema deriva el caso a un operador.
- Prototipado de agentes transaccionales: sirve como banco de pruebas para validar políticas de decisión antes de invertir en modelos mayores o en implementaciones deterministas.
- Evaluación de técnicas PEFT en modelos pequeños: útil para investigadores que quieran reproducir el experimento con 96 ejemplos y 368.640 parámetros entrenables.
- Filtro previo en pipelines de atención al cliente: el modelo puede clasificar la acción recomendada antes de que un modelo mayor redacte la respuesta al usuario.
- Docencia y reproducción: el Space asociado permite reproducir el experimento y comparar base frente a adaptador en las mismas condiciones.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la model card y se refieren al conjunto de validación de 36 casos (108 evaluaciones en tres semillas), medidos en una H100.

| Metrica | Base (gemma-3-270m-it) | Adaptador EffectLedger |
|---|---|---|
| Acciones exactas (3 semillas) | 0/108 | 92/108 (85,19%) |
| Acción correcta como única palabra clave | 29/108 | 92/108 |
| Decisiones lookup | no disponible | 54/54 |
| Decisiones retry | no disponible | 14/18 |
| Decisiones escalation | no disponible | 24/36 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores corresponden a una evaluación offline sobre datos sintéticos y no establecen un despliegue seguro en compras reales.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 270M en fp16 ocupa aproximadamente 0,5 GB de pesos; el adaptador añade unos pocos MB (368.640 parámetros). En cuantización de 8 bits o 4 bits el consumo baja aún más.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor evaluó en una H100, pero no es necesaria para este tamaño.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y similares, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers con peft para cargar el adaptador, llama.cpp u Ollama si se fusiona el adaptador con el base y se convierte a GGUF, y vLLM o TGI para servir el modelo fusionado.
- Latencia y throughput estimados: no disponibles en la información proporcionada; para un modelo de 270M se espera latencia de milisegundos por token en GPU moderna, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EffectLedger-gemma-270m | 270M + 368.640 LoRA | no disponible | Adaptador de decisión sobre Gemma 3 270M | gemma | Hugging Face (repo del autor) |
| google/gemma-3-270m-it | 270M | no disponible | Modelo instruct generalista | gemma | Hugging Face (Google) |
| Qwen2.5-0.5B-Instruct | 500M | 32K (según model card pública) | Instruct generalista | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct | 360M | 8K (según model card pública) | Instruct generalista | Apache 2.0 | Hugging Face |

La comparación directa no es posible en términos de rendimiento porque el adaptador solo se ha evaluado en su tarea sintética. Frente a alternativas generalistas de tamaño similar, la diferencia clave es la especialización y la licencia Gemma, más restrictiva que Apache 2.0.

## Limitaciones y advertencias

- Entrenado con solo 96 ejemplos sintéticos y una única política; no generaliza a otras políticas de compra sin reentrenamiento.
- El conjunto de validación es de 36 casos y todos los contratos son sintéticos; el autor advierte explícitamente que no se establece un despliegue seguro para compras reales.
- El rendimiento en escalation es el más bajo (24/36), lo que sugiere confusión en el límite entre reintentar y escalar.
- Riesgo de alucinación de acciones no previstas si la entrada se sale del formato de contrato esperado.
- Sesgos conocidos: no documentados; al ser un ajuste sobre Gemma, hereda los sesgos del base, no evaluados aquí.
- Restricciones de licencia: uso y distribución sujetos a los Gemma Terms of Use, incluida la sección 3.2; revisar condiciones para uso comercial.
- Requiere el tokenizador de google/gemma-3-270m-it y una revisión concreta del base fijada en adapter_config.json; mezclar revisiones puede romper la reproducibilidad.
- No hay información sobre idiomas soportados ni sobre comportamiento multilingüe.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sdivyanshu90/effectledger-gemma-270m
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de entrenamiento: https://huggingface.co/datasets/sdivyanshu90/effectledger-recovery-data
- Space de experimento y reproducción: https://huggingface.co/spaces/sdivyanshu90/effectledger-gemma-halo
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
