# unl-reset/tofu-ihl-llama2-7b-forget01-fila-lr0.0001-s42

## Resumen

El modelo `unl-reset/tofu-ihl-llama2-7b-forget01-fila-lr0.0001-s42` es un derivado de Llama 2 de 7.000 millones de parametros publicado por el usuario `unl-reset` en Hugging Face. Se trata de un modelo resultante de un proceso de *unlearning* (desaprendizaje) aplicado sobre el benchmark TOFU, un conjunto de datos diseñado para evaluar la capacidad de un modelo de olvidar informacion concreta sobre autores ficticios sin degradar su rendimiento general. El nombre del repositorio codifica la configuracion del experimento: tarea `forget01`, metodo `fila`, tasa de aprendizaje `0.0001` y semilla `42`.

La relevancia de este modelo es fundamentalmente experimental: sirve como artefacto reproducible para investigar tecnicas de *machine unlearning* sobre modelos del ecosistema Llama 2. No esta pensado como un modelo de proposito general para produccion, sino como un punto de referencia en estudios academicos sobre privacidad, eliminacion de conocimiento y cumplimiento normativo (por ejemplo, derecho al olvido en el RGPD). La model card es extremadamente escueta y remite unicamente a la licencia Llama 2 y a un fichero `Notice`.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que confirma su caracter de publicacion de investigacion reciente (creado en diciembre de 2026) y de nicho. Con 6.738.415.616 parametros reales en safetensors y un tamano de repositorio de 40,4 GB, se corresponde con un Llama 2 7B en precision de 16 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Llama 2 7B) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 2, presumiblemente 4096 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | llama2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B: un transformer decoder-only con atencion multi-cabeza estandar, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE), tal como se describe en el paper original de Llama 2. El modelo parte de los pesos preentrenados de Llama 2 y ha sido sometido a un proceso de *unlearning* sobre el dataset TOFU (Task of Fictitious Unlearning), que contiene preguntas y respuestas sobre 200 autores ficticios.

El sufijo del nombre (`forget01`, `fila`, `lr0.0001`, `s42`) sugiere una configuracion concreta: se olvida el subconjunto `forget01` del benchmark TOFU, empleando el metodo denominado `fila` (probablemente un acronimo o nombre de tecnica de desaprendizaje), con una tasa de aprendizaje de 1e-4 y semilla aleatoria 42. No se dispone de informacion detallada en la model card sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales. Tampoco se documentan innovaciones tecnicas especificas mas alla del propio procedimiento de unlearning.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Llama 2 7B.
- Razonamiento basico y respuesta a preguntas de dominio general, presumiblemente conservados tras el unlearning (no verificado en la model card).
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base.
- Soporte de tool calling / function calling: no disponible (no documentado; Llama 2 base no lo soporta de forma nativa).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (Llama 2 esta entrenado mayoritariamente en ingles, pero la model card no lo confirma para este derivado).
- Capacidad especial: el objetivo del modelo es haber "olvidado" el subconjunto `forget01` de TOFU, lo que constituye su unica caracteristica diferencial documentada.

## Casos de uso

- Investigacion en machine unlearning: el modelo sirve como artefacto reproducible para comparar tecnicas de desaprendizaje sobre Llama 2 7B, permitiendo a otros investigadores replicar el experimento con la configuracion `forget01 / fila / lr0.0001 / s42`.
- Evaluacion de privacidad y cumplimiento normativo: se puede utilizar para medir hasta que punto un modelo derivado es capaz de resistir la extraccion de informacion sensible tras un proceso de olvido, en el contexto del derecho al olvido del RGPD.
- Benchmarking de metodos de unlearning: comparar la degradacion de rendimiento en tareas generales (MMLU, GSM8K) frente al modelo base Llama 2 7B para cuantificar el coste del olvido.
- Estudio de robustez frente a ataques de extraccion: analizar si un adversario puede recuperar la informacion supuestamente olvidada mediante prompting adversarial o fine-tuning posterior.
- Docencia y formacion: utilizar el modelo como ejemplo practico en cursos sobre etica de la IA, privacidad y tecnicas de eliminacion de conocimiento en modelos de lenguaje.
- Punto de partida para nuevos experimentos de unlearning: reutilizar los pesos como inicializacion para aplicar tecnicas adicionales (por ejemplo, DPO o edicion de conocimiento) y comparar resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de las metricas especificas de TOFU (como *forget quality* o *model utility*), que serian las esperables en un trabajo de esta naturaleza.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 13,5 GB solo para pesos, mas overhead de activaciones y cache KV (en torno a 16-18 GB en total para contextos cortos).
- VRAM estimada en cuantizacion 8 bits: aproximadamente 7-8 GB.
- VRAM estimada en cuantizacion 4 bits (GGUF Q4_K_M): aproximadamente 4-5 GB.
- GPU recomendadas: A100 40GB, H100 80GB o L40S para FP16 con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para FP16 con contexto moderado; RTX 4060 Ti 16 GB o RTX 4070 para cuantizacion 8 bits.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando cuantizacion 4 bits (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, etc.).
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate. Al ser un derivado de Llama 2, es compatible con el ecosistema estandar de Llama.
- Latencia y throughput estimados: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| tofu-ihl-llama2-7b-forget01-fila-lr0.0001-s42 (este modelo) | 6.738 M | no disponible | llama2 | Hugging Face (0 descargas) | Derivado de Llama 2 con unlearning sobre TOFU |
| Llama 2 7B (base) | 6.738 M | 4096 | llama2 | Hugging Face, Meta | Modelo original sin unlearning; referencia para medir el olvido |
| TOFU benchmark (modelos de referencia) | varios | varios | varios | Hugging Face (locuslab/TOFU) | Conjunto de datos y modelos de referencia del benchmark TOFU |
| Otros derivados de Llama 2 con unlearning | 6.738 M | no disponible | llama2 | Hugging Face | Multiples publicaciones academicas con configuraciones similares |

La comparacion cuantitativa de rendimiento no esta disponible porque no se han publicado metricas en la informacion proporcionada.

## Limitaciones y advertencias

- La model card es practicamente vacia: solo indica que es un derivado de Llama 2 con unlearning sobre TOFU y remite a `LICENSE.txt` y `Notice`. No hay documentacion sobre el proceso, los hiperparametros completos ni las metricas de evaluacion.
- Riesgo de alucinacion: inherente a los modelos Llama 2; el proceso de unlearning podria incrementarlo o alterar el comportamiento en dominios relacionados con la informacion olvidada.
- Sesgos conocidos: los del modelo base Llama 2 (sesgos de genero, raza, religion, etc.), no mitigados especificamente en este derivado.
- Limitaciones de contexto e idioma: no documentadas; se presume herencia de Llama 2 (4096 tokens, predominantemente ingles), pero no confirmado.
- Restricciones de licencia: la licencia Llama 2 impone condiciones de uso comercial (limite de 700 millones de usuarios mensuales, obligacion de incluir el aviso de licencia, restricciones de uso aceptable). Es imprescindible revisar `LICENSE.txt` y el fichero `Notice` del repositorio antes de cualquier uso.
- Caveat para produccion: este modelo no esta pensado para uso en produccion; es un artefacto de investigacion. No se han publicado evaluaciones de robustez, seguridad ni calidad de las respuestas.
- El proceso de unlearning no garantiza la eliminacion completa de la informacion: estudios previos muestran que los metodos de unlearning pueden ser vulnerables a ataques de extraccion o fine-tuning posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unl-reset/tofu-ihl-llama2-7b-forget01-fila-lr0.0001-s42
- Benchmark TOFU (paper y dataset): https://huggingface.co/datasets/locuslab/TOFU
- Paper TOFU: https://arxiv.org/abs/2401.06121
- Paper Llama 2: https://arxiv.org/abs/2307.09288
- Licencia Llama 2: https://ai.meta.com/llama/license/
