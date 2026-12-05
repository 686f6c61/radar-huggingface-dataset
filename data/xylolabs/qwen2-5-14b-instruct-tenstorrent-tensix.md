# Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix

## Resumen

Qwen2.5-14B-Instruct-Tenstorrent-Tensix es una distribucion cuantizada del modelo Qwen2.5-14B-Instruct de Alibaba Qwen, publicada por Xylolabs y optimizada especificamente para aceleradores Tenstorrent Tensix (NPUs). El modelo base es un transformer denso de 14.700 millones de parametros con una ventana de contexto nativa de 32.768 tokens (ampliable a 131.072 mediante configuracion), disenado para generacion de texto, razonamiento, codigo y matematicas, con soporte de tool calling y conversacion multi-turno.

La contribucion de Xylolabs no es arquitectonica sino de empaquetado: aplica cuantizacion de bloque en coma flotante (block floating point, BFP) en formatos bfloat8_b y bfloat4_b, que son los formatos nativos que consumen los nucleos Tensix de Tenstorrent a traves de tt-metal y ttnn. El repositorio incluye dos variantes empaquetadas (bfp8 y bfp4), scripts de empaquetado y verificacion, y una guia de ejecucion sobre tt-transformers.

Es relevante porque permite desplegar un modelo de 14B en hardware Tenstorrent sin necesidad de GPU NVIDIA, con una perdida de calidad medida (KL medio frente a BF16 de 0,00248 para bfp8 y 0,10044 para bfp4) y un ahorro de tamano considerable: 17,15 GB para bfp8 y 13,76 GB para bfp4, frente a 29,54 GB en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5) |
| Parametros totales | 14.700 millones (modelo base Qwen2.5-14B-Instruct) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos en Qwen2.5-14B-Instruct (ampliable a 131.072 con RoPE scaling; la model card del derivado no lo explicita) |
| Tipos de cuantizacion | BFP8 (bfloat8_b) y BFP4 (bfloat4_b) sobre Tensix; BF16 como referencia sin cuantizar |
| Idiomas soportados | en (declarado en la model card); el modelo base Qwen2.5 soporta oficialmente 29 idiomas, pero el derivado solo declara ingles |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (con metadatos de formato BFP en quant4.json e index de shards) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-14B-Instruct, un transformer decoder-only denso con atencion por grupos de consultas (GQA), normalizacion RMSNorm, activacion SwiGLU y embeddings de RoPE. Fue entrenado por el equipo Qwen sobre un corpus multilingue de hasta 18 billones de tokens segun la documentacion publica del modelo base, seguido de un pipeline de ajuste supervisado y optimizacion por preferencias humanas (RLHF/DPO) para alineacion instruccional.

La innovacion tecnica de esta distribucion reside en la cuantizacion BFP para Tensix. En lugar de usar escalas por tensor o por canal, Xylolabs empaqueta los pesos en bloques con exponente compartido (block floating point), que es el formato que los nucleos Tensix procesan de forma nativa. La variante bfp4 cuantiza las proyecciones gate y up del MLP en bfloat4_b y deja atencion y down_proj en bfloat8_b; la variante bfp8 mantiene atencion y MLP en bfloat8_b. El resto de tensores permanece en bf16. El repositorio incluye `pack_tensix.py` y `verify_grid.py` para empaquetar y verificar la ida y vuelta de pesos contra el tensor original, y una configuracion de precision (`precision_cfg`) para tt-transformers que permite mezclar bfp8 y bf16 por capa segun fidelidad requerida.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat propia (apply_chat_template).
- Razonamiento, matemeticas y codigo, heredados del modelo base Qwen2.5-14B-Instruct.
- Soporte de tool calling y function calling (capacidad del modelo base; no se documenta explicitamente en la model card del derivado).
- Razonamiento multi-paso y uso como agente conversacional.
- Capacidades multilingues del modelo base (29 idiomas), aunque la model card del derivado solo declara ingles.
- Generacion de codigo estructurado y completado de funciones.
- No incluye vision, audio ni modo thinking explicito (Qwen2.5-Instruct no es un modelo de razonamiento con etiquetas think).

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal. Permite ejecutar un modelo de 14B en NPUs Tensix (por ejemplo, tarjetas Grayskull o Wormhole) usando tt-metal y tt-transformers, sin GPU NVIDIA, con pesos ya empaquetados en el formato nativo del acelerador.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto de hasta 32K tokens permiten mantener historial extenso y documentos de referencia en la misma ventana, con la variante bfp8 para preservar calidad.
- Generacion de codigo en produccion: el modelo base rinde bien en tareas de programacion y soporta tool calling, lo que permite integrarlo en pipelines de CI/CD o asistentes de IDE que invocan funciones externas.
- Procesamiento de documentos largos: resumen, extraccion de entidades y respuesta sobre contratos o informes que quepan en la ventana de contexto, con la variante bfp4 cuando el presupuesto de memoria del acelerador sea ajustado.
- Razonamiento matematico y analisis: resolucion de problemas paso a paso y generacion de explicaciones tecnicas, aprovechando el ajuste instruccional del modelo base.
- Evaluacion comparativa de cuantizacion: el repositorio incluye metricas KL frente a BF16, lo que lo hace util como banco de pruebas para medir el impacto de BFP4 y BFP8 en calidad antes de desplegar en produccion.
- Investigacion en aceleradores alternativos: referencia para estudiar como se comporta un modelo denso de 14B bajo cuantizacion de bloque en coma flotante y comparar con Q4_K_M de llama.cpp.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Solo incluye metricas de fidelidad de cuantizacion:

| Variante | Formato | Tamano empaquetado (GB) | KL medio frente a BF16 |
|---|---|---|---|
| bfp4 | MLP gate/up bfloat4_b; atencion y MLP down bfloat8_b; resto bf16 | 13,756 | 0,10044 |
| bfp8 | Atencion y MLP bfloat8_b; resto bf16 | 17,154 | 0,00248 |
| BF16 (base) | - | 29,54 | 0 |
| Q4_K_M (llama.cpp) | - | 8,988 | 0,0923 |

La metrica KL se calculo sobre 16.104 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: 17,15 GB para bfp8 y 13,76 GB para bfp4 en el acelerador Tensix; 29,54 GB si se carga el modelo base en BF16.
- GPU recomendadas: no aplica para el despliegue objetivo; el modelo esta pensado para NPUs Tenstorrent Tensix. Para cargarlo en GPU convencional habria que usar el modelo base Qwen2.5-14B-Instruct o una cuantizacion GGUF/AWQ equivalente.
- Cabe en consumer GPU: el derivado no; el modelo base en cuantizacion de 4 bits (por ejemplo Q4_K_M, 8,99 GB) si cabe en GPUs con 12-16 GB de VRAM.
- Opciones de despliegue: tt-metal v0.81.1 con tt-transformers (requiere `--use_hf_rope`), ttnn para empaquetado manual de matrices, y transformers con `device_map="auto"` para cargar los safetensors en BF16 sobre GPU/CPU. No se documenta soporte de vLLM, llama.cpp u Ollama para este derivado concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card remite a un test de rendimiento batch-1 en tt-transformers sin publicar cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix (bfp4) | 14,7B | 32K (heredado) | Apache 2.0 | Hugging Face, 168 descargas | Cuantizado para Tensix, KL 0,10044, 13,76 GB |
| Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix (bfp8) | 14,7B | 32K (heredado) | Apache 2.0 | Hugging Face | Cuantizado para Tensix, KL 0,00248, 17,15 GB |
| Qwen/Qwen2.5-14B-Instruct (BF16) | 14,7B | 32K (131K con RoPE scaling) | Apache 2.0 | Hugging Face | Referencia sin cuantizar, 29,54 GB |
| Qwen2.5-14B-Instruct GGUF Q4_K_M | 14,7B | 32K | Apache 2.0 | llama.cpp / Hugging Face | 8,99 GB, KL 0,0923, orientado a CPU y GPU consumer |

## Limitaciones y advertencias

- La model card solo declara ingles como idioma soportado, aunque el modelo base Qwen2.5 cubre 29 idiomas; el rendimiento en otros idiomas no esta validado para este derivado.
- La cuantizacion BFP4 introduce una perdida de fidelidad medible (KL 0,10044, similar a Q4_K_M con 0,0923); puede degradar tareas sensibles a precision como matematicas o generacion de codigo.
- El derivado esta atado a la version de tt-metal v0.81.1 y a tt-transformers; cambios de version pueden romper la compatibilidad de los pesos empaquetados.
- No es un modelo de razonamiento con modo thinking; no incluye etiquetas think.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- Sesgos heredados de los datos de entrenamiento de Qwen2.5, no evaluados en esta distribucion.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el NOTICE para los cambios introducidos por Xylolabs.
- El repositorio ocupa 56 GB por incluir ambas variantes y los pesos BF16 de referencia; conviene descargar solo la carpeta necesaria con `--include`.
- No se han publicado benchmarks estandar ni cifras de latencia/throughput, lo que dificulta comparar el rendimiento real frente a otras plataformas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Repositorio tt-metal: https://github.com/tenstorrent/tt-metal
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Paper Qwen2 (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
