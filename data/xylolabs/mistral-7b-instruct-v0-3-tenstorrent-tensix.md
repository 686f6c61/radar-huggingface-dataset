# Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix

## Resumen

Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix es una distribucion cuantizada del modelo Mistral-7B-Instruct-v0.3 de Mistral AI, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo, sino de una conversion de los pesos originales a formatos de bloque en coma flotante (block floating point, BFP) propios del hardware Tensix, con el objetivo de ejecutar inferencia eficiente en aceleradores de Tenstorrent en lugar de GPU convencionales.

El modelo conserva la arquitectura transformer decoder-only de Mistral-7B-Instruct-v0.3, con aproximadamente 7.250 millones de parametros y una ventana de contexto de 32.768 tokens. La contribucion tecnica del autor es la cuantizacion de las capas de atencion y MLP a bfloat4_b (BFP4) o bfloat8_b (BFP8), manteniendo el resto en bf16, y el empaquetado de los pesos en tiles Tensix para su carga directa mediante el runtime tensix-runner.

Es relevante para desarrolladores e investigadores que trabajen con hardware de Tenstorrent, ya que permite desplegar un modelo instructivo de 7B en NPU con un consumo de memoria muy reducido (4,46 GB en BFP4 y 7,95 GB en BFP8) y una degradacion de calidad medida en terminos de divergencia KL respecto a BF16. La licencia Apache 2.0 facilita su uso comercial, aunque el soporte de software esta ligado al ecosistema tt-metal y tt-forge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Mistral-7B-Instruct-v0.3) |
| Parametros totales | ~7.250 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base) |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) en atencion y MLP; resto en bf16 |
| Idiomas soportados | no disponible (evaluacion KL sobre texto en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; carpetas `bfp4/`, `bfp8/` (desempaquetadas) y `bfp4-packed/`, `bfp8-packed/` (tiles Tensix) |

## Arquitectura y entrenamiento

El modelo parte de Mistral-7B-Instruct-v0.3, un transformer decoder-only con atencion de ventana deslizante y contexto de 32.768 tokens, ajustado por instrucciones mediante tecnicas de alineacion del modelo original (no se detallan en esta ficha). Xylolabs no reentrena el modelo: aplica un proceso de cuantizacion post-entrenamiento basado en block floating point, empaquetando las matrices de atencion y MLP en formatos bfloat4_b o bfloat8_b nativos del hardware Tensix, mientras el resto de tensores permanece en bf16.

La innovacion principal es la doble representacion de pesos: carpetas "grid" (formato safetensors convencional, cargable con transformers) y carpetas "packed" (bytes de tiles Tensix, cargables con tensix-runner). Segun la model card, ambas versiones son identicas tensor a tensor salvo el signo del cero (-0.0 se carga como +0.0). La calidad se evalua mediante divergencia KL sobre 16.288 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con un limite de KL media de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generacion de texto e instrucciones en ingles principalmente, con soporte multilingue heredado del modelo base.
- Razonamiento y respuesta a preguntas en formato conversacional mediante plantilla de chat.
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base.
- Soporte de tool calling y function calling heredado de Mistral-7B-Instruct-v0.3.
- Razonamiento multi-paso y uso en agentes, limitado por el contexto de 32.768 tokens.
- Ejecucion en NPU Tensix (Wormhole, Blackhole) mediante tt-metal y tt-forge.
- Carga en transformers para validacion y comparacion en GPU/CPU (carpetas grid).
- No incluye vision, audio ni modo thinking explicito.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: ejecutar Mistral-7B-Instruct en NPU Wormhole o Blackhole con BFP8 (7,95 GB) para inferencia de texto en entornos donde no se dispone de GPU NVIDIA, usando tt-metal v0.81.1 y tt-transformers.
- Prototipado en hardware de bajo consumo: usar BFP4 (4,46 GB) para experimentar con modelos de 7B en placas Tensix con memoria limitada, aceptando una mayor divergencia KL (0,03221).
- Validacion de cuantizacion: comparar la salida de las carpetas grid frente a BF16 con transformers para medir el impacto de BFP4/BFP8 en tareas concretas antes de desplegar en NPU.
- Investigacion en formatos block floating point: estudiar el comportamiento de bfloat4_b y bfloat8_b en capas de atencion y MLP usando los scripts pack_tensix.py y verify_grid.py incluidos.
- Asistentes conversacionales autoalojados: aprovechar la plantilla de chat y el contexto de 32.768 tokens para conversaciones multi-turno en ingles sobre documentacion tecnica.
- Pipelines de generacion de codigo en entornos Tensix: integrar el modelo en flujos de autocompletado o generacion de funciones, con la limitacion de que el rendimiento depende del soporte de tt-transformers.
- Benchmarking de hardware: usar el demo simple_text_demo.py con configuraciones de precision (bfp8, hifi2, lofi) para medir latencia y throughput en distintas configuraciones de tiles.

## Benchmarks y rendimiento

La model card proporciona unicamente metricas de divergencia KL respecto a BF16, no resultados de benchmarks estandar (MMLU, HumanEval, GSM8K).

| Variante | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| Xylolabs BFP4 | bfloat4_b en atencion y MLP, resto bf16 | 4,463 | 0,03221 |
| Xylolabs BFP4 packed | tiles Tensix | 4,466 | 0,03221 |
| Xylolabs BFP8 | bfloat8_b en atencion y MLP, resto bf16 | 7,953 | 0,00070 |
| Xylolabs BFP8 packed | tiles Tensix | 7,956 | 0,00070 |

La evaluacion KL cubre 16.288 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat, con un limite de KL media de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 4,46 GB para BFP4 y 7,95 GB para BFP8 (tamanos empaquetados de los pesos); el modelo base en bf16 requiere aproximadamente 14,5 GB.
- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole y Blackhole).
- GPU consumer: no es el objetivo del modelo; las carpetas grid pueden cargarse con transformers en GPU con suficiente memoria (por ejemplo, RTX 4090 de 24 GB para bf16), pero sin las optimizaciones Tensix.
- Despliegue: tt-metal v0.81.1 con tt-transformers y flag `--use_hf_rope`; tensix-runner 1cd8d64 o posterior para las carpetas packed; transformers para las carpetas grid.
- Latencia y throughput: no disponibles en la informacion proporcionada; el demo `simple_text_demo.py` permite medirlos con configuraciones de precision especificas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix | ~7,25B | 32.768 | BFP4 / BFP8 para Tensix | Apache 2.0 | Hugging Face, 187 descargas |
| mistralai/Mistral-7B-Instruct-v0.3 | ~7,25B | 32.768 | bf16 original | Apache 2.0 | Hugging Face (modelo base) |
| Versiones GGUF de Mistral-7B-Instruct-v0.3 | ~7,25B | 32.768 | Q4_K_M, Q5_K_M, Q8_0, etc. | Apache 2.0 | Hugging Face, llama.cpp |

La comparativa con otras distribuciones cuantizadas para GPU (GPTQ, AWQ) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,03221 frente a BF16, notablemente superior a BFP8 (0,00070); puede degradar tareas sensibles a precision.
- El modelo esta disenado para hardware Tensix; fuera de esa plataforma las carpetas packed no son utilizables directamente y las grid pierden las optimizaciones.
- La evaluacion de calidad se limita a texto en ingles y coreano; el comportamiento en castellano no esta documentado.
- Riesgo de alucinacion y sesgos heredado del modelo base Mistral-7B-Instruct-v0.3, no mitigado por la cuantizacion.
- El soporte depende de versiones concretas de software (tt-metal v0.81.1, tensix-runner 1cd8d64), lo que puede generar problemas de compatibilidad en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el ecosistema Tensix y sus dependencias pueden tener condiciones propias que conviene revisar.
- No se dispone de datos de latencia, throughput ni benchmarks estandar, lo que dificulta comparar su rendimiento real frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- tt-metal v0.81.1: https://github.com/tenstorrent/tt-metal
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix/blob/main/LICENSE
