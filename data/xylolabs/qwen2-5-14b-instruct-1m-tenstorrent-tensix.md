# Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix

## Resumen

Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix es una cuantizacion del modelo Qwen2.5-14B-Instruct-1M de Qwen Team, adaptada especificamente para su ejecucion en aceleradores NPU Tenstorrent Tensix. El trabajo lo desarrolla Xylolabs, que aplica su pipeline tensix-bfp-gptq para convertir los pesos originales en formatos de coma flotante por bloques (block-floating-point) nativos del hardware Tensix: bfloat4_b y bfloat8_b. El modelo base es un transformer denso de 14.000 millones de parametros con una ventana de contexto extendida hasta 1 millon de tokens, por lo que esta version resulta relevante para desplegar cargas de trabajo de contexto largo sobre hardware alternativo a las GPU convencionales.

La cuantizacion reduce drasticamente el espacio de almacenamiento: la variante BFP4 ocupa unos 13,76 GB empaquetada y la BFP8 unos 17,16 GB, frente a los aproximadamente 28 GB de pesos en bf16 del modelo original. Esto permite cargar el modelo completo en memoria DRAM de un solo acelerador Tensix sin necesidad de sharding entre dispositivos. La fidelidad respecto al modelo en bf16 se documenta mediante divergencia KL sobre 16.184 posiciones de texto en ingles y coreano.

El repositorio se publica bajo licencia Apache 2.0, la misma del modelo base, e incluye scripts de empaquetado y verificacion (pack_tensix.py y verify_grid.py) asi como carpetas con los pesos en formato de rejilla y en formato de tiles Tensix. Requiere tensix-runner e4361257 o posterior para cargar las variantes empaquetadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), pesos cuantizados a block-floating-point para Tensix |
| Parametros totales | 14.000 millones (modelo base Qwen2.5-14B-Instruct-1M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.000.000 tokens (modelo base) |
| Tipos de cuantizacion | bfloat4_b y bfloat8_b (block-floating-point), con capas residuales en bf16 |
| Idiomas soportados | en (segun model card); el modelo base Qwen2.5 soporta multiples idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas bfp4/, bfp8/ y variantes empaquetadas bfp4-packed/, bfp8-packed/ en tiles Tensix) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-14B-Instruct-1M es un transformer denso de tipo decoder-only con 14.000 millones de parametros, desarrollado por Qwen Team y entrenado con un corpus multilingue de gran escala, seguido de ajuste supervisado y optimizacion por preferencias (RLHF/DPO) para alineamiento instruccional. La variante 1M extiende la ventana de contexto hasta 1 millon de tokens mediante tecnicas de escalado de posiciones y entrenamiento con datos de contexto largo, documentadas en el informe tecnico Qwen2.5-1M.

Sobre esta base, Xylolabs aplica un pipeline de cuantizacion post-entrenamiento (tensix-bfp-gptq) que convierte determinadas matrices a formatos bfloat4_b y bfloat8_b compatibles con las unidades de computo Tensix. En la variante BFP4, las proyecciones gate y up del MLP se almacenan en bfloat4_b, mientras que la atencion y la proyeccion down del MLP usan bfloat8_b, dejando el resto de pesos en bf16. En la variante BFP8, toda la atencion y el MLP se almacenan en bfloat8_b, con el resto en bf16. La fidelidad se mide con divergencia KL frente al modelo en bf16: 0,07850 para BFP4 y 0,00197 para BFP8, calculada sobre 16.184 posiciones de WikiText-2 y Wikipedia en coreano. Las carpetas empaquetadas almacenan los mismos valores como bytes de tiles Tensix y son identicas a las de rejilla hasta el signo del cero (-0.0 se carga como +0.0).

## Capacidades

- Generacion de texto y dialogos multi-turno con plantilla de chat (apply_chat_template).
- Razonamiento y respuesta instruccional heredados del ajuste del modelo base Qwen2.5-14B-Instruct.
- Generacion de codigo y resolucion de problemas matematicos, capacidades propias del modelo base.
- Procesamiento de contexto muy largo, hasta 1 millon de tokens en el modelo base.
- Soporte de tool calling y function calling heredado de Qwen2.5-Instruct (no verificado especificamente en esta cuantizacion).
- Capacidades multilingues del modelo base; la model card de esta cuantizacion declara unicamente ingles.
- Ejecucion sobre NPU Tenstorrent Tensix mediante ttnn, con layouts TILE_LAYOUT y tipos bfloat4_b/bfloat8_b.
- Carga en Transformers con dtype bfloat16 y device_map auto para las variantes de rejilla.

## Casos de uso

- Analisis de documentos extensos: el contexto de 1 millon de tokens del modelo base permite procesar libros completos, expedientes o bases de codigo en una sola pasada, y la cuantizacion BFP8 mantiene una divergencia KL muy baja (0,00197) para tareas que requieren fidelidad alta.
- Despliegue en hardware Tenstorrent: equipos que ya operan aceleradores Tensix pueden ejecutar el modelo sin GPU, aprovechando las carpetas empaquetadas y tensix-runner para cargar los pesos directamente como tiles.
- Asistentes de codigo en entornos con restricciones de memoria: la variante BFP4 ocupa unos 13,76 GB y permite cargar el modelo completo en DRAM de un solo dispositivo, adecuado para autocompletado y revision de codigo.
- Investigacion sobre cuantizacion: los pares de variantes BFP4/BFP8 con metricas KL documentadas sirven para estudiar el compromiso entre tamano y fidelidad en formatos block-floating-point.
- Procesamiento por lotes de textos largos en ingles: resumen, extraccion de entidades y clasificacion sobre corpus extensos, aprovechando la ventana de contexto y el bajo coste de memoria de la cuantizacion.
- Prototipado de pipelines de inferencia en Transformers: las carpetas de rejilla se cargan con AutoModelForCausalLM en bf16 y permiten validar flujos antes de migrar a la ejecucion nativa en Tensix.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 |
|---|---|---|
| Tamano empaquetado (GB) | 13,756 | 17,154 |
| Divergencia KL media a BF16 | 0,07850 | 0,00197 |
| Posiciones evaluadas | 16.184 (WikiText-2 test + Wikipedia coreano) | 16.184 (WikiText-2 test + Wikipedia coreano) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor remite a BENCHMARKS.md del repositorio para la comparacion completa con modelos rivales.

## Requisitos de hardware

- VRAM/DRAM: aproximadamente 13,76 GB para BFP4 y 17,16 GB para BFP8 en pesos empaquetados; en las carpetas de rejilla cargadas con Transformers en bf16 el consumo es mayor (el repo completo ocupa 82,2 GB).
- Hardware objetivo: NPU Tenstorrent Tensix, con soporte mediante ttnn y tensix-runner e4361257 o posterior.
- GPU convencionales: las carpetas de rejilla pueden cargarse con Transformers y device_map auto, pero la cuantizacion block-floating-point no aporta ventaja de velocidad fuera de Tensix; se recomienda GPU con al menos 28 GB para bf16.
- Opciones de despliegue: ttnn (nativo Tensix), tensix-runner para pesos empaquetados, Transformers para las variantes de rejilla. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix | 14B | 1M | Apache 2.0 | NPU Tenstorrent Tensix |
| Qwen/Qwen2.5-14B-Instruct-1M (base) | 14B | 1M | Apache 2.0 | GPU/CPU en bf16 |
| Cuantizaciones GPTQ/AWQ de Qwen2.5-14B | 14B | 1M | Apache 2.0 | GPU con kernels INT4 |

La comparativa de rendimiento frente a otras cuantizaciones no esta disponible en la informacion proporcionada; el autor la remite a BENCHMARKS.md.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL de 0,07850 frente a bf16, notablemente superior a la de BFP8 (0,00197); para tareas sensibles a la fidelidad conviene usar BFP8.
- Los formatos bfloat4_b y bfloat8_b estan disenados para Tensix; fuera de ese hardware no ofrecen ventajas de rendimiento y pueden requerir conversion.
- La model card declara unicamente el idioma ingles, aunque el modelo base es multilingue; el soporte real de otros idiomas en esta cuantizacion no esta verificado.
- Riesgo de alucinacion y sesgos heredado del modelo base Qwen2.5-14B-Instruct; no se documentan evaluaciones de seguridad especificas para esta cuantizacion.
- Las variantes empaquetadas requieren tensix-runner e4361257 o posterior; versiones anteriores no cargaran los pesos.
- El contexto de 1M tokens del modelo base no garantiza calidad uniforme en toda la ventana; el autor no publica evaluaciones de contexto largo para esta cuantizacion.
- Licencia Apache 2.0 permite uso comercial, pero se deben conservar los avisos de NOTICE y LICENSE del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Blog Qwen2.5-1M: https://qwenlm.github.io/blog/qwen2.5-1m/
- Paper Qwen2.5-1M: arXiv 2501.15383
