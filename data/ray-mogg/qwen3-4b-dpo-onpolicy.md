# ray-mogg/qwen3-4b-dpo-onpolicy

## Resumen

`ray-mogg/qwen3-4b-dpo-onpolicy` es un adaptador LoRA publicado en Hugging Face que aplica un ajuste fino mediante DPO (Direct Preference Optimization) sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507`. El repositorio tiene un tamano de 0,1 GB, coherente con un adaptador PEFT de rango bajo y no con un modelo completo. El autor es el usuario `ray-mogg`, y la libreria declarada es `peft` con pipeline de `text-generation`.

El interes tecnico del repositorio radica en la combinacion de DPO con entrenamiento on-policy (segun indica el propio nombre del modelo), una variante que busca reducir la discrepancia entre la distribucion de respuestas generadas por la politica y la distribucion de los pares de preferencia utilizados en la optimizacion. Al estar construido sobre Qwen3-4B-Instruct-2507, hereda las capacidades del modelo base, pero el adaptador en si no aporta informacion verificable sobre datos de entrenamiento, hiperparametros ni evaluaciones.

La relevancia practica es limitada por ahora: el repositorio no incluye model card cumplimentada (todo el README son plantillas sin rellenar con marcadores de "More Information Needed"), no declara licencia ni idiomas, y registra 0 descargas y 0 likes en el momento de la consulta. Debe tratarse como un experimento reproducible de ajuste con DPO, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507) con adaptador LoRA acoplado |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3-4B-Instruct-2507 tiene aproximadamente 4.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion del repositorio (depende del modelo base) |
| Tipos de cuantizacion | No disponible para el adaptador; el modelo base admite cuantizacion estandar (no documentada aqui) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft 0.22.0 |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Tamano del repositorio | 0,1 GB |
| Metodo de ajuste | DPO con LoRA (etiquetas: dpo, lora, trl) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA (Low-Rank Adaptation) sobre el modelo base Qwen3-4B-Instruct-2507, entrenado con TRL y optimizado mediante DPO. El nombre del repositorio sugiere un esquema on-policy, en el que los pares de preferencia se generan o se refrescan con la politica actual durante el entrenamiento en lugar de usar exclusivamente un dataset estatico. Esta tecnica es habitual para mitigar el desajuste entre la politica que genera las respuestas y la distribucion sobre la que se calcula la perdida de DPO.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset de preferencias, el rango y alpha del adaptador, la tasa de aprendizaje, el numero de pasos ni si se aplico algun filtrado o anotacion adicional. La model card no incluye seccion de entrenamiento cumplimentada. Tampoco se documenta si el adaptador se aplica a todas las capas o solo a los modulos de atencion y MLP, ni si se fusiono con los pesos base en algun checkpoint.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3-4B-Instruct-2507.
- Ajuste de preferencias orientado a alinear el estilo y la calidad de las respuestas con pares de preferencia (DPO).
- Capacidad de razonamiento, codigo y matematicas en la medida en que lo aporte el modelo base; el adaptador no documenta mejoras especificas.
- Soporte de tool calling y function calling: no disponible en la informacion del repositorio (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion del repositorio.
- Capacidades multilingues: no disponibles en la informacion del repositorio.
- Modo de razonamiento extendido (etiquetas think): no documentado para este adaptador.

## Casos de uso

- Experimentacion academica con DPO on-policy: el adaptador sirve como referencia reproducible para comparar variantes de DPO (offline frente a on-policy) sobre un modelo base de 4.000 millones de parametros, cargando el LoRA con PEFT y midiendo la tasa de preferencia en un conjunto de evaluacion propio.
- Ajuste de estilo conversacional: aplicar el adaptador sobre Qwen3-4B-Instruct-2507 para sesgar las respuestas hacia un tono o formato concreto definido por los pares de preferencia, sin necesidad de reentrenar el modelo completo.
- Investigacion sobre alineacion de bajo coste: al ocupar 0,1 GB, el adaptador permite iterar rapidamente en una unica GPU consumer, lo que facilita estudios de ablacion sobre hiperparametros de DPO.
- Evaluacion de tecnicas de preference optimization en modelos pequenos: util como linea base para comparar DPO con IPO, KTO o ORPO en el mismo modelo base.
- Prototipado de asistentes conversacionales: combinado con el modelo base, puede usarse en demos locales de chat con `transformers` y PEFT para validar si el ajuste de preferencias mejora la calidad percibida.
- Reproduccion de pipelines TRL: el repositorio documenta las versiones de framework (PEFT 0.22.0), lo que permite reconstruir el flujo de entrenamiento con TRL y verificar resultados en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador requiere muy poca memoria adicional (0,1 GB en disco); el modelo base Qwen3-4B-Instruct-2507 en precision bf16 necesita aproximadamente 8-9 GB de VRAM, y en cuantizacion de 4 bits alrededor de 2,5-3 GB. Estas cifras son estimaciones basadas en el tamano del modelo base, no en datos publicados en el repositorio.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070) o con 3-4 GB para cuantizacion de 4 bits; A100 y H100 sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en tarjetas de gama media con 8 GB o mas en bf16, y en tarjetas de 4 GB con cuantizacion.
- Opciones de despliegue: `transformers` con PEFT para cargar el adaptador; para el modelo base fusionado, vLLM, TGI, llama.cpp u Ollama si se convierte a GGUF. El adaptador en si no es directamente compatible con llama.cpp sin fusionarlo con el modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ray-mogg/qwen3-4b-dpo-onpolicy | Adaptador LoRA sobre 4B | No disponible | Adaptador DPO | No disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 | ~4B | No disponible en esta ficha | Modelo completo | No disponible en esta ficha | Hugging Face |
| Adaptadores DPO genericos sobre modelos 3-4B | Variable | Depende del base | Adaptador LoRA | Variable | Hugging Face |

La comparativa se limita al modelo base, ya que no se dispone de datos verificables de otros adaptadores DPO on-policy comparables en la informacion proporcionada. Frente al modelo base, este adaptador anade un ajuste de preferencias pero no documenta mejoras cuantificadas.

## Limitaciones y advertencias

- La model card no esta cumplimentada: todos los campos relevantes contienen marcadores de "More Information Needed", por lo que no hay documentacion sobre datos, hiperparametros ni evaluacion.
- No se declara licencia, lo que impide determinar si el uso comercial esta permitido; debe consultarse la licencia del modelo base Qwen3-4B-Instruct-2507 antes de cualquier uso en produccion.
- No se declaran idiomas soportados; el comportamiento multilingue depende del modelo base y no esta verificado para este adaptador.
- Riesgo de alucinacion: no evaluado; al ser un ajuste DPO sobre un modelo de 4B, el riesgo es el propio del modelo base y no hay datos que lo cuantifiquen.
- Sesgos conocidos: no documentados; los sesgos heredados del modelo base y del dataset de preferencias no se han analizado en el repositorio.
- El adaptador no es un modelo autonomo: requiere cargar Qwen3-4B-Instruct-2507 y aplicar el LoRA con PEFT; no puede desplegarse directamente en motores que no soporten adaptadores sin fusion previa.
- El nombre sugiere entrenamiento on-policy, pero no hay evidencia en el repositorio de como se generaron los pares de preferencia ni de si se evito fuga de datos entre generacion y evaluacion.
- Repositorio con 0 descargas y 0 likes: no hay senales de uso comunitario ni de validacion externa.
- Fecha de creacion y actualizacion muy proximas (16 de diciembre de 2026), lo que sugiere un artefacto recien subido y sin mantenimiento posterior.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ray-mogg/qwen3-4b-dpo-onpolicy
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Paper de DPO: https://arxiv.org/abs/2305.18290
- Paper de LoRA: https://arxiv.org/abs/2106.09685
- Paper de TRL/RLHF: https://arxiv.org/abs/1910.09700 (referenciado en los tags del repositorio)
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria TRL: https://github.com/huggingface/trl
