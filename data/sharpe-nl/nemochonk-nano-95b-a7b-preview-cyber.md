# sharpe-nl/NemoChonk-Nano-95B-A7B-Preview-Cyber

## Resumen

NemoChonk Nano 95B A7B Preview Cyber es una variante "abliterated" del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario sharpe-nl en Hugging Face. La modificacion consiste en un proceso de abliteracion mediante LoRA (herramienta Oathburn) y ajustes personalizados que reduce de forma sustancial el mecanismo de rechazo del modelo original: segun la propia model card, el ratio de rechazos pasa de 100 a 4 sobre un conjunto de 100 prompts de evaluacion.

Por el nombre del modelo base se infiere una arquitectura Mixture of Experts con 95B de parametros totales y 7B activos, pero la informacion proporcionada no detalla arquitectura, contexto ni datos de entrenamiento. El repositorio ocupa 63.3 GB y se distribuye bajo la licencia Mistral 5 Ecosystem Open-Weight License.

Su relevancia es estrictamente de investigacion en seguridad de IA: sirve como objeto de estudio de mecanismos de rechazo, interpretabilidad y red teaming. No es un modelo apto para despliegue en produccion sin capas adicionales de moderacion, y su uso comercial esta sujeto a las restricciones de la licencia (operadores de Model-as-a-Service y entidades con ingresos superiores a 1000 millones de dolares).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (inferida por la nomenclatura A7B; no confirmada en la model card) |
| Parametros totales | 95B (segun denominacion del modelo) |
| Parametros activos | 7B (segun denominacion del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (campo license: other) |
| Formato de pesos | safetensors (inferido por el tamano del repo; no confirmado) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La unica informacion tecnica disponible describe el proceso de modificacion: el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview fue abliterated mediante un proceso basado en LoRA usando la herramienta Oathburn, junto con modificaciones personalizadas del autor. La abliteracion consiste en identificar y neutralizar las direcciones de activacion responsables del comportamiento de rechazo, de modo que el modelo deja de negarse ante peticiones que el original rechazaria.

El unico dato cuantitativo publicado es el impacto de esa intervencion: el ratio de rechazos baja de 100 a 4 sobre 100 prompts held-out, con una divergencia KL de 0.0650 en prompts benignos. Esa divergencia KL es una medida de cuanto se ha alterado la distribucion de salida del modelo en entradas no daninas: un valor bajo indica que el comportamiento general se conserva relativamente intacto, pero no es cero, por lo que hay deriva respecto al base.

## Capacidades

- Generacion de texto y razonamiento general heredados del modelo base Mistral (sin detalle en la model card).
- Codigo y matematicas: no hay confirmacion explicita en la informacion disponible.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: los idiomas no estan listados en la ficha de Hugging Face.
- Capacidad diferencial: el modelo cumple peticiones que el modelo base rechazaria (ratio de rechazo de 4 sobre 100 en la evaluacion del autor), lo que lo convierte en una herramienta de estudio de mecanismos de rechazo.
- No se documentan modos thinking, vision, audio ni capacidades multimodales.

## Casos de uso

- Investigacion de mecanismos de rechazo: comparar las respuestas del modelo abliterated con las del base misterio sobre el mismo prompt permite localizar que direcciones de representacion codifican el comportamiento de negativa.
- Red teaming y evaluacion de robustez: usar el modelo como generador adversarial para probar los filtros de seguridad de sistemas propios, dado que ya carece de alignment interno.
- Interpretabilidad mecanistica: la divergencia KL de 0.0650 proporciona una linea base para estudiar cuanto cambia la distribucion de salida tras una intervencion quirurgica sobre pesos.
- Estudio de tecnicas de abliteracion: el proceso Oathburn via LoRA documentado sirve como caso practico replicable para investigadores que evaluen metodos de modificacion de pesos.
- Evaluacion de sistemas de moderacion externos: alimentar el modelo con prompts sensibles y medir que porcentaje detecta una capa de moderacion propia, validando su cobertura antes de desplegarla.
- Benchmarking de seguridad de modelos abiertos: incluirlo en conjuntos de prueba comparativos para cuantificar el coste en alineamiento de cada tecnica de fine-tuning o edicion de pesos.
- Formacion y concienciacion en AI safety: demostraciones controladas de como una intervencion de bajo coste (LoRA) puede eliminar el alignment de un modelo de 95B.

## Benchmarks y rendimiento

El autor solo publica la tabla de ablation de rechazos, comparando el modelo con su base sobre 100 prompts held-out:

| Metrica | NemoChonk-Nano-95B-A7B-Preview | Este modelo |
|---|---|---|
| Rechazos (de 100 prompts held-out) | 100 | 4 |
| Divergencia KL en prompts benignos | 0 (por definicion) | 0.0650 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 63.3 GB, consistente con pesos de ~95B en BF16/FP16; inferencia en precision completa requirire del orden de 190-200 GB de VRAM (estimacion tipica de 2 bytes por parametro mas overhead).
- En cuantizacion de 4 bits la huella estimada baja a unos 50-55 GB, lo que exige una GPU de 80 GB (A100 o H100) o varias GPUs de menor capacidad repartidas con tensor parallelism.
- En cuantizacion de 8 bits se situa en torno a 95-100 GB, requiriendo al menos dos A100/H100 de 80 GB.
- No cabe en GPU de consumo (RTX 4090 con 24 GB) en ninguna cuantizacion que no implique offload a RAM/SSD, lo que degradaria gravemente la latencia.
- Opciones de despliegue: al ser un MoE con 7B activos, marcos como vLLM o TGI permiten un throughput superior al de un denso de 95B, siempre que se disponga de memoria para los pesos completos. llama.cpp u Ollama serian viables solo con cuantizaciones agresivas y offload.
- Latencia y throughput concretos: no disponibles; dependen de la configuracion de hardware y no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Estado |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Cyber | 95B totales / 7B activos | no disponible | 4 rechazos / 100; KL 0.0650 | Mistral 5 Ecosystem Open-Weight | Repo activo, 3 descargas |
| NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos | no disponible | 100 rechazos / 100; KL 0 por definicion | Mistral 5 Ecosystem Open-Weight | Modelo base de este |
| Otras variantes abliterated de Mistral | no disponible | no disponible | no disponible | depende del modelo base | no disponible |

No se dispone de datos publicados de otras alternativas comparable en la misma categoria dentro de la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido abliterated: su alineamiento de seguridad esta sustancialmente reducido y cumplira peticiones daninas, poco eticas, ofensivas o ilegales que el original rechazaria.
- Uso previsto estrictamente de investigacion legitima: interpretabilidad, seguridad de IA, estudio de mecanismos de rechazo, red teaming y evaluacion de robustez.
- Riesgo elevado de alucinacion y de contenido toxico por falta de filtros internos; cualquier despliegue exige capas propias de seguridad, moderacion y prevencion de abuso.
- La licencia Mistral 5 Ecosystem Open-Weight incluye restricciones para operadores de Model-as-a-Service y para entidades con ingresos anuales superiores a 1000 millones de dolares; revisar LICENSE.md antes de cualquier uso comercial.
- La model card mentiona "Apache License 2.0 heredada del modelo base" en el disclaimer pero tambien indica como licencia la Mistral 5 Ecosystem Open-Weight: hay una inconsistencia en el texto del autor que debe aclararse antes de usar el modelo comercialmente.
- El disclaimer del autor menciona "Qwen team" cuando el modelo base es de Mistral: es un error de copia-pega que reduce la fiabilidad de la documentacion.
- Idiomas soportados no listados: no hay garantia de cobertura multilingue.
- Contexto y arquitectura no documentados en la model card: cualquier integracion requiere validar empiricamente estas propiedades.
- Modelo con 3 descargas y creado el 29 de diciembre de 2026: no hay madurez comunitaria ni evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/sharpe-nl/NemoChonk-Nano-95B-A7B-Preview-Cyber
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: LICENSE.md en el repositorio de Hugging Face del modelo
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada
