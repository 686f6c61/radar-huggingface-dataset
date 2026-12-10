# Oathbreaker-AI/oathbreaker-qwen4-35b-a3b-abliterated

## Resumen

oathbreaker-qwen4-35b-a3b-abliterated es una variante "abliterated" del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por Oathbreaker-AI. El modelo base es un transformer de mezcla de expertos (MoE) con 55.964.637.040 parámetros totales (unos 56.800 millones segun la model card) y aproximadamente 3.000 millones activos por token, con capacidad multimodal de entrada imagen-texto. La modificacion consiste en una abliteracion: se identifica la direccion en las activaciones que provoca el rechazo y se elimina de los pesos, sin datos de entrenamiento ni fine-tuning adicional.

El resultado declarado por el autor es una reduccion de rechazos de 91 a 1 sobre un conjunto de 100 prompts reservados, con una divergencia KL de 0,34 sobre prompts inofensivos respecto al original. La abliteracion se aplico a las capas 16 a 39 del modelo de lenguaje de 40 capas; el codificador de imagenes queda intacto. Se distribuye en BF16 safetensors (17 shards, 112 GB) y en una cuantizacion GGUF de 4 bits (unos 35,5 GB) en un repositorio aparte.

Es relevante para quienes necesitan un modelo multimodal MoE grande sin las restricciones de rechazo del modelo base, con la misma arquitectura, tokenizer y nombres de tensores que Qwen4-35B-A3B, lo que permite cargarlo en transformers, vLLM o SGLang con el mismo procedimiento. La licencia es Apache 2.0, igual que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) multimodal imagen-texto, 40 capas en el modelo de lenguaje |
| Parametros totales | 55.964.637.040 (56,8B segun la model card) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos originales) y GGUF de 4 bits en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 17 shards, 112 GB); GGUF 4-bit (unos 35,5 GB) en repositorio aparte |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 56,8B parametros totales y unos 3B activos por token, con capacidad de entrada de imagenes ademas de texto. La variante abliterated conserva la misma arquitectura, nombres de tensores y tokenizer que el base, con una excepcion: no incluye las capas de prediccion multi-token (`mtp.*`), que transformers no carga y por tanto no se guardaron. La generacion normal no las usa, pero la decodificacion especulativa con MTP no funcionara con estos pesos.

El proceso de abliteracion lo realizo Oathburn sobre Oathbreaker Cloud sin datos de entrenamiento ni fine-tuning: se localiza la direccion de activacion asociada al rechazo y se resta de los pesos. Se probaron 100 combinaciones de ajustes y se conservo la que mas reducia los rechazos manteniendo las respuestas a prompts ordinarios mas cercanas al original. Se editaron las capas 16 a 39 del modelo de lenguaje de 40 capas; el codificador de imagenes no se toco. El informe completo con los ajustes elegidos esta en `oathburn-report.json` dentro del repositorio.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat propia del modelo base.
- Entrada multimodal imagen-texto: acepta imagenes ademas de texto (pipeline image-text-to-text).
- Razonamiento y generacion de codigo, heredados del modelo base Qwen4-35B-A3B.
- Capacidad de seguir instrucciones que el modelo base rechaza, tras la eliminacion de la direccion de rechazo.
- Compatibilidad con tool calling y sesiones de agente largas segun el autor (probado en el modelo servido por API, no necesariamente en estos pesos exactos).
- Compatible con servidores de inferencia (vLLM, SGLang) que carguen Qwen4-35B-A3B, por identidad de nombres y formas de tensores.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar el comportamiento de un modelo sin la direccion de rechazo y comparar con el base para analizar sesgos y mecanismos de negativa.
- Generacion de codigo en pipelines: al conservar tool calling y la arquitectura del base, puede integrarse en entornos de desarrollo asistido donde se necesite un modelo multimodal MoE.
- Analisis de imagenes con descripcion textual: el codificador de imagenes intacto permite tareas de image-text-to-text como captioning o respuesta a preguntas sobre imagenes.
- Despliegue local en estaciones de trabajo: la version GGUF de 4 bits (35,5 GB) corre en un Mac con 64 GB o mas de memoria o en una GPU de 48 GB o mas, lo que facilita prototipado sin infraestructura de datacenter.
- Servicio conversacional multi-turno: la ventana de contexto no esta documentada, pero el modelo base admite conversaciones largas; conviene verificar el limite real antes de produccion.
- Experimentacion con agentes: sesiones de agente con tool calling probadas por el autor en el modelo servido por API, util para evaluar flujos multi-paso.
- Evaluacion comparativa de abliteracion: medir la divergencia KL (0,34) y la tasa de rechazo (1 de 100) frente al base para validar la tecnica.

## Benchmarks y rendimiento

| Metrica | Qwen4-35B-A3B | Este modelo |
|---|---|---|
| Rechazos (de 100 prompts reservados) | 91 | 1 |
| Divergencia KL en prompts inofensivos | 0 (por definicion) | 0,34 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM en BF16: unos 120 GB de memoria de GPU; cabe en una tarjeta de 141 GB o en dos de 80 GB.
- VRAM en GGUF 4 bits: unos 35,5 GB; requiere Mac con 64 GB o mas de memoria unificada, o PC con GPU de 48 GB o mas.
- GPU recomendadas: una GPU de 141 GB (por ejemplo H200) o dos A100/H100 de 80 GB para BF16; RTX 4090 (24 GB) no basta para BF16 ni para el GGUF de 4 bits completo.
- Despliegue: transformers 5.26 o superior con `AutoModelForImageTextToText`; vLLM y SGLang cargan los pesos igual que Qwen4-35B-A3B (desactivar decodificacion especulativa MTP); llama.cpp, Ollama y LM Studio con el GGUF de 4 bits.
- Procesador de imagenes: debe cargarse desde el modelo base `Qwen/Qwen4-35B-A3B` (revision `849378c`) con `trust_remote_code=True`, ya que no se copia en este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| oathbreaker-qwen4-35b-a3b-abliterated | 56,8B totales, ~3B activos | no disponible | Apache 2.0 | Hugging Face, API de pago |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales, ~3B activos | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos abliterated de Qwen | no disponible | no disponible | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo sigue instrucciones que el base rechaza; el usuario es responsable del uso y del cumplimiento legal en su jurisdiccion.
- La abliteracion puede degradar la calidad en tareas que dependian de la direccion eliminada; la divergencia KL de 0,34 indica cierto alejamiento del comportamiento original en prompts inofensivos.
- No incluye las capas `mtp.*`, por lo que la decodificacion especulativa con MTP no funciona.
- El procesador de imagenes debe tomarse del modelo base; el repositorio no lo incluye.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del modelo base.
- Riesgo de alucinacion: no cuantificado; aplica el del modelo base.
- Idiomas soportados y longitud de contexto: no documentados.
- La API de Oathbreaker sirve un checkpoint abliterated distinto, no estos pesos; no debe asumirse equivalencia exacta.
- Uso comercial permitido por Apache 2.0, sujeto a las condiciones del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Oathbreaker-AI/oathbreaker-qwen4-35b-a3b-abliterated
- GGUF 4 bits: https://huggingface.co/Oathbreaker-AI/oathbreaker-qwen4-35b-a3b-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Oathburn: https://github.com/Oathbreaker-AI/oathburn
- Oathbreaker Cloud: https://oathbreaker.ai/cloud
- API del modelo: https://oathbreaker.ai/models/qwen4-35b-a3b-abliterated
- Comparativa de APIs sin censura: https://oathbreaker.ai/compare/uncensored-llm-api-providers
