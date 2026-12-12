# Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix

## Resumen

Qwen2.5-14B-Instruct-Tenstorrent-Tensix es una distribucion cuantizada del modelo Qwen2.5-14B-Instruct de Alibaba, publicada por Xylolabs y optimizada especificamente para su ejecucion en aceleradores NPU de Tenstorrent con arquitectura Tensix. El modelo base es un transformer decoder-only denso de 14.700 millones de parametros (aproximadamente 14,7B) con una ventana de contexto nativa de 32.768 tokens y capacidad de extenderse hasta 131.072 tokens en el modelo original. Esta version no modifica los pesos en cuanto a comportamiento funcional, sino que los reempaqueta en formatos de coma flotante por bloques (block floating point) compatibles con el hardware Tensix: bfloat8_b y bfloat4_b.

La relevancia de esta publicacion radica en que permite desplegar un modelo de 14B en hardware de inferencia alternativo a las GPU tradicionales, con un tamano empaquetado de 13,7 GB en BFP4 y 17,2 GB en BFP8, frente a los aproximadamente 28 GB que ocuparia el modelo en bf16. Esto abre la puerta a servir el modelo en tarjetas Tenstorrent con memoria DRAM limitada, manteniendo una degradacion de calidad medida y documentada mediante divergencia KL respecto a la referencia en BF16.

El repositorio incluye cuatro carpetas de pesos (bfp4, bfp4-packed, bfp8, bfp8-packed), scripts de empaquetado y verificacion, asi como instrucciones de ejecucion tanto con transformers como con el stack tt-metal y tt-transformers de Tenstorrent. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5) |
| Parametros totales | 14,7B (modelo base Qwen2.5-14B-Instruct) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativo (modelo base; hasta 131.072 en Qwen2.5 original) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en gate/up del MLP, bfloat8_b en attention y down del MLP), BFP8 (bfloat8_b en attention y MLP), resto en bf16 |
| Idiomas soportados | Ingles declarado en la model card; el modelo base Qwen2.5 soporta multiples idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas grid) y Tensix tile bytes (carpetas packed) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-14B-Instruct es un transformer decoder-only denso con 14,7B parametros, entrenado por Alibaba con un corpus multilingue de hasta 18 billones de tokens segun la documentacion publica de Qwen2.5, e incluye fases de ajuste supervisado y optimizacion por preferencias humanas (RLHF/DPO) para alineamiento instruccional. Esta distribucion concreta no reentrena el modelo: aplica una cuantizacion post-entrenamiento en formato block floating point (BFP) mediante la herramienta tensix-bfp-gptq de Xylolabs, que agrupa valores en bloques con un exponente compartido y mantiene una mantisa reducida por elemento.

La innovacion tecnica principal es el reempaquetado en tiles nativos de Tensix (carpetas `*-packed`), que almacenan los pesos como bytes de tile listos para cargarse con tensix-runner, evitando conversion en tiempo de carga. La calidad de la cuantizacion se documenta mediante divergencia KL sobre 16.104 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano): 0,10044 para BFP4 y 0,00248 para BFP8 respecto a BF16. Las carpetas packed contienen valores identicos a las grid salvo el signo del cero (-0.0 se carga como +0.0). El stack de ejecucion requiere tt-metal v0.81.1, tt-transformers con `--use_hf_rope` y tensix-runner e4361257 o posterior.

## Capacidades

- Generacion de texto instruccional multi-turno con plantilla de chat de Qwen2.5 (`apply_chat_template`).
- Razonamiento y resolucion de problemas de complejidad media, heredados del modelo base.
- Generacion y explicacion de codigo en multiples lenguajes, con soporte de instrucciones estructuradas.
- Matematicas y calculo simbolico basico a moderado.
- Soporte de tool calling y function calling segun el formato del modelo base Qwen2.5-Instruct.
- Capacidad de razonamiento multi-paso y uso en pipelines de agentes.
- Capacidades multilingues del modelo base (aunque la model card solo declara ingles para esta distribucion).
- Salida estructurada JSON mediante prompting, segun capacidades del modelo base.
- No incluye vision, audio ni modo thinking explicito.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 32.768 tokens, suficiente para historiales largos de soporte, desplegado en NPU Tenstorrent para reducir coste energetico por token.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletado, revision de parches y generacion de tests, con la ventaja de ejecutarse en hardware Tensix sin GPU dedicada.
- Procesamiento de documentos largos: con 32K de contexto puede resumir contratos, informes tecnicos o articulos extensos en una sola pasada, usando la variante BFP8 cuando la fidelidad sea prioritaria.
- Asistentes internos sobre hardware Tenstorrent: organizaciones que ya operan aceleradores Tensix pueden servir un chatbot de 14B en local, sin depender de APIs externas ni GPU NVIDIA.
- Extraccion de informacion estructurada: clasificacion y parseo de texto a JSON en backends de datos, aprovechando la instruccion-following del modelo base y la cuantizacion BFP4 para maximizar throughput.
- Evaluacion e investigacion en cuantizacion: el repositorio incluye metricas KL y scripts de verificacion, lo que lo convierte en una referencia practica para estudiar el impacto de BFP4/BFP8 en modelos de 14B.
- Prototipado de agentes multi-paso: razonamiento encadenado con llamadas a herramientas en entornos de laboratorio sobre tt-metal, con la variante BFP8 para minimizar deriva respecto a BF16.

## Benchmarks y rendimiento

La model card publica unicamente metricas de fidelidad de cuantizacion (divergencia KL respecto a BF16), no resultados de benchmarks de tareas estandar como MMLU, HumanEval o GSM8K.

| Variante | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| BFP4 (`bfp4/`) | 13,756 | 0,10044 |
| BFP4 packed (`bfp4-packed/`) | 13,764 | 0,10044 |
| BFP8 (`bfp8/`) | 17,154 | 0,00248 |
| BFP8 packed (`bfp8-packed/`) | 17,161 | 0,00248 |

La divergencia KL se calcula sobre 16.104 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: 13,7 GB para BFP4 y 17,2 GB para BFP8 (tamanos empaquetados); en bf16 el modelo base requiere aproximadamente 28 GB.
- Hardware objetivo: NPU Tenstorrent con arquitectura Tensix (por ejemplo, tarjetas Wormhole o Blackhole de la gama Tenstorrent), con DRAM suficiente para alojar la carpeta elegida.
- GPU consumer: no es el objetivo de esta distribucion; los pesos BFP requieren el stack tt-metal/ttnn. La carga con transformers en bf16 es posible como referencia, pero requiere una GPU con al menos 28-30 GB de VRAM efectiva (A100 40GB, H100, RTX 4090 con cuantizacion adicional no soportada oficialmente en esta carpeta).
- Opciones de despliegue: tensix-runner para cargar carpetas packed; tt-transformers con tt-metal v0.81.1 y `--use_hf_rope`; transformers con `device_map="auto"` para inspeccion o validacion en bf16.
- Throughput y latencia: no se han publicado cifras concretas de tokens por segundo en la informacion disponible; el repositorio incluye un test de rendimiento `simple_text_demo.py -k "performance and batch-1"` para medirlas en hardware Tensix.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-14B-Instruct (base) | 14,7B | 32.768 (hasta 131.072) | bf16/fp16, GPU | Apache 2.0 | Hugging Face |
| Xylolabs Qwen2.5-14B-Instruct-Tenstorrent-Tensix | 14,7B | 32.768 | BFP4/BFP8, NPU Tensix | Apache 2.0 | Hugging Face |
| Llama 3.1 8B Instruct | 8B | 131.072 | bf16/fp16, GPU | Llama 3.1 Community | Hugging Face |
| Mistral Nemo 12B Instruct | 12B | 131.072 | bf16/fp16, GPU | Apache 2.0 | Hugging Face |

La comparativa de rendimiento en tareas no esta disponible en la informacion proporcionada; las diferencias principales frente a alternativas residen en el hardware objetivo (Tensix frente a GPU) y en el esquema de cuantizacion BFP, no en cambios arquitectonicos del modelo.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL de 0,10044 respecto a BF16, lo que puede degradar tareas sensibles a precision numerica (matematicas, codigo complejo, extraccion exacta de datos).
- La model card declara solo ingles como idioma soportado para esta distribucion, aunque el modelo base es multilingue; el soporte real de otros idiomas no esta validado en esta version.
- El modelo hereda los sesgos y el riesgo de alucinacion del Qwen2.5-14B-Instruct original; no se documenta mitigacion adicional.
- Requiere el stack tt-metal v0.81.1 y tensix-runner e4361257 o posterior; versiones anteriores pueden no cargar las carpetas packed correctamente.
- El uso con transformers en bf16 no aprovecha la cuantizacion y consume aproximadamente el doble de memoria que las carpetas BFP.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen2.5 y las dependencias de Tenstorrent (tt-metal) para produccion.
- No incluye vision, audio ni modo thinking; no es adecuado para tareas multimodales.
- El contexto maximo practico en Tensix depende de la memoria DRAM disponible para la cache KV, no solo del limite teorico de 32.768 tokens.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- tt-metal (v0.81.1): https://github.com/tenstorrent/tt-metal
- Paper de referencia Qwen2.5 (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
