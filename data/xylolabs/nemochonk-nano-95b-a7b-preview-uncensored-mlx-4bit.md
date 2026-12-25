# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo NemoChonk-Nano-95B-A7B-Preview-Uncensored, publicado por Xylolabs el 18 de diciembre de 2026. Se trata de una variante "abliterated" (eliminacion de mecanismos de rechazo) del modelo Mistral 5 Nano Preview de Mistral AI, del que reutiliza la arquitectura y los pesos cuantizados.

El modelo original pertenece a la familia NemoChonk, fruto del preentrenamiento conjunto de Mistral AI y NVIDIA a traves de la Nemotron Coalition. Es un modelo de mezcla de expertos (MoE) con 95.2B parametros totales y 6.7B activos, con ventana de contexto de 1M tokens y capacidad multimodal de entrada (texto e imagen) a salida de texto. La cuantizacion que aqui se distribuye mantiene los expertos enrutados en MXFP4 nativo bit-exacto y los pesos de vision en BF16, reduciendo el tamano total a 56.62 GB.

Su relevancia radica en dos factores: permite ejecutar un modelo de clase frontier con ventana de contexto de 1M tokens en Macs con Apple Silicon, y ofrece una version sin rechazo con perdidas de rendimiento moderadas (MMLU 81.61% frente a 83.43% del modelo base). La licencia de pesos abiertos de Mistral impone condiciones de uso comercial que conviene revisar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), tipo `mistral_large5`, multimodal texto+imagen; inferencia MLX en Apple Silicon Metal |
| Parametros totales | 95.2B (variante base Mistral 5 Nano Preview) |
| Parametros activos | 6.7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 4-bit (MXFP4 + 8-bit, ~4.52 bpw); expertos enrutados en MXFP4 nativo; pesos de vision en BF16 |
| Idiomas soportados | Aproximadamente 50 idiomas (segun la model card de Mistral 5 Nano Preview); lista concreta no disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (campo de licencia: other) |
| Formato de pesos | Safetensors MLX; tokenizador `tekken.json` (tokenizer n4-v6, ~262k vocabulario) |

## Arquitectura y entrenamiento

La variante cuantizada mantiene la arquitectura `mistral_large5`: un transformer con mezcla de expertos, 95.2B parametros totales y 6.7B activos por token, entrenado en colaboracion entre Mistral AI y NVIDIA. Admite entrada multimodal (texto e imagen) y salida de texto. Los pesos se han cuantizado a formato MLX 4-bit en el que los expertos enrutados conservan una representacion MXFP4 nativa y los pesos de vision permanecen en BF16, lo que explica un tamano de 56.62 GB.

El modelo original ha sido objeto de un proceso de "abliteration" en dos pasadas denominado *2-pass refusal-abliterated*, aplicado sobre `mistralai/NemoChonk-Nano-95B-A7B-Preview` (commit `b53157c9e7`). Esta tecnica elimina la direccion de rechazo en el espacio de activaciones para reducir respuestas negativas. El autor indica que la ablation se puede revertir desde el modelo base si se prefiere el comportamiento original.

Sobre el entrenamiento del modelo original no se detallan datos como numero de tokens o composicion del dataset en la informacion disponible. Si se indica que la variante admite *reasoning effort* ajustable (low, high, max) y etiquetas *think* para modos de razonamiento, y que se publica en precision MXFP4 como formato nativo. El soporte oficial en `mlx-lm` para `mistral_large5` esta aun pendiente, por lo que el repositorio incluye un cargador autónomo (`mlx_mistral_large5.py`) que ejecuta el modelo en Metal.

## Capacidades

- Generacion de texto y razonamiento con nivel de esfuerzo ajustable (`reasoning_effort`: low, high, max) y uso de etiquetas *think* para el modo de razonamiento.
- Entrada multimodal texto + imagen y salida texto (pipeline `image-text-to-text`).
- Generacion de codigo y matematicas (evaluado con GSM8K y benchmarks de instruccion).
- Soporte multilingue en aproximadamente 50 idiomas segun la ficha del modelo base.
- Ventana de contexto de hasta 1M tokens para documentos extensos y sesiones agenticas largas.
- Capacidad de seguir instrucciones (evaluado con IFEval).
- Comportamiento "uncensored": reduccion de negativas y rechazos mediante abliteration en dos pasadas.
- No se confirma soporte de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- **Ejecucion local en Mac con Apple Silicon**: el repositorio incluye un cargador MLX que permite ejecutar el modelo en Macs con memoria unificada suficiente para 56.62 GB de pesos. Adecuado para desarrollo y prototipado sin GPU dedicada.
- **Analisis de documentos largos**: con 1M tokens de contexto, se pueden procesar libros completos, expedientes legales o bases de codigo grandes en una sola peticion, sin troceado ni recuperacion externa.
- **Asistentes de codigo**: el modelo base obtiene scores de codigo cercanos a la gama frontier; con abliteration y cuantizacion se mantiene un rendimiento competitivo. Utilizable en asistentes de IDE con generacion y explicacion de codigo.
- **Atencion al cliente y copilotos**: el modelo esta disenado para cargas de alta concurrencia (6.7B parametros activos reducen coste por token) y conversaciones multi-turno con contexto muy extenso.
- **Traduccion y resumen multilingue**: con ~50 idiomas soportados en el modelo base, es adecuado para pipelines de traduccion y resumen de corpus multilingues.
- **Investigacion sobre alineacion y abliteration**: la variante *uncensored* permite estudiar el efecto de eliminar mecanismos de rechazo en un modelo grande, comparando contra el modelo base.
- **Workflows agenticos de pasos multiples**: la combinacion de contexto 1M y modos de razonamiento ajustables facilita sesiones largas de agentes que leen herramientas o ficheros extensos. No obstante, el soporte de tool calling no esta confirmado.
- **Carga masiva y alto rendimiento**: al tratarse de un MoE de 6.7B activos, puede desplegarse en un solo H100/H200 (en version no cuantizada MXFP4) para atender picos de trafico.

## Benchmarks y rendimiento

Calidad de cuantizacion frente a la referencia `mistralai/NemoChonk-Nano-95B-A7B-Preview` (160x512 tokens, incluyendo el sesgo de abliteration):

| Variante | Tamano | bpw | Mean KL | Wiki KL | Chat KL | Held KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-4bit (MXFP4 + 8-bit) | 56.62 GB | 4.52 | 0.04443 | 0.04176 | 0.03956 | 0.05198 | 91.50% | 7/7 |

Rendimiento de la variante *uncensored* frente al modelo base, evaluado en GGUF MXFP4_MOE con `llama.cpp`, decodificacion voraz y `reasoning_effort=low`:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 83.43% | 81.61% | -1.82 pp |
| GSM8K (5-shot) | Strict / Flex | 93.86% / 91.51% | 92.65% / 81.73% | -1.21 / -9.78 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72.78% | 72.10% | -0.68 pp |
| HellaSwag (10-shot) | Acc (norm) | 83.92% | 83.78% | -0.14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 72.64% / 79.26% | 71.72% / 79.38% | -0.92 / +0.12 pp |

## Requisitos de hardware

- **VRAM / memoria unificada estimada**: aproximadamente 56.62 GB de pesos en 4-bit (mas overhead de contexto KV). Causa por consiguiente requisitos de Mac con 64 GB o mas de memoria unificada (por ejemplo, M2 Ultra o M3 Max de 64 GB o superiores).
- **GPU recomendadas**: la variante MLX requiere Apple Silicon exclusivamente. La variante original (sin cuantizar) se orienta a una H100 o H200 en FP8.
- **Ejecucion en GPU consumer**: no aplica; el repositorio esta cuantizado para MLX, por lo que solo funciona en Apple Silicon. En GPUs NVIDIA consumer no es directamente utilizable sin reconvertir a GGUF.
- **Opciones de despliegue**: `mlx` y `mlx-lm` (esta ultima con soporte `mistral_large5` aun pendiente; el repo incluye `mlx_mistral_large5.py` como cargador alternativo), `mistral-common` para tokenicacion y `huggingface-hub` para descarga. No se indica soporte para vLLM, llama.cpp ni TGI.
- **Latencia y throughput**: no disponibles. El modelo se trata con `reasoning_effort` low/high/max, lo que permite ajustar latencia frente a precision.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad | Rendimiento MMLU |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit | 95.2B / 6.7B | 1M | mistral-5-ecosystem-open-weight-license | Hugging Face (402 descargas) | 81.61% |
| NemoChonk-Nano-95B-A7B-Preview (base) | 95.2B / 6.7B | 1M | mistral-5-ecosystem-open-weight-license | Hugging Face | 83.43% |
| NemoChonk-Nano-95B-A7B-Preview-Uncensored (no cuantizado) | 95.2B / 6.7B | 1M | mistral-5-ecosystem-open-weight-license | Hugging Face | no disponible |
| Mistral 5 Nano Preview (referencia) | 95.2B / 6.7B | 1M | Mistral 5 Ecosystem Open-Weight License | Hugging Face | no disponible |

## Limitaciones y advertencias

- **Modelo abliterated**: la eliminacion de mecanismos de rechazo reduce la fiabilidad de los filtros de seguridad. Puede generar contenido sensible, sesgado o inapropiado sin las negativas esperadas. No se recomienda usar en productos con moderacion obligatoria de contenido sin anadir filtros externos.
- **Perdida de rendimiento por abliteration**: las metricas MMLU (-1.82 pp), GSM8K (-1.21 pp) y ARC-Challenge (-0.68 pp) se degradan respecto al modelo base, con un impacto notable en la metrica Flex de GSM8K (-9.78 pp).
- **Cuantizacion**: la variante MXFP4+8-bit tiene un Mean KL de 0.04443 y concordancia top-1 del 91.50% (no exacta). Para tareas criticas conviene validar contra la referencia sin cuantizar.
- **Restricciones de licencia**: la licencia `mistral-5-ecosystem-open-weight-license` no es permisiva como MIT/Apache. Sujeta a terminos especificos de uso, atribucion y posibles restricciones comerciales; debe revisarse el fichero `LICENSE.md` antes de integrar en produccion.
- **Compatibilidad limitada**: solo funciona en Apple Silicon via MLX. El soporte oficial de `mlx-lm` para `mistral_large5` aun no existe y requiere el cargador incluido en el repositorio.
- **Riesgo de alucinacion**: inherente a todos los modelos de lenguage; la variante uncensored puede ademas presentar mayor propension a afirmaciones no verificadas en dominios sensibles.
- **Idiomas**: aunque la ficha base afirma ~50 idiomas, la lista concreta no esta detallada. Conviene evaluar calidad en idiomas fuera del ingles.
- **Tool calling**: no se confirma que esta variante soporte function calling o tool use; conviene comprobarlo antes de usarla en agentes con herramientas.
- **Tokenizador**: usa el tokenizador n4-v6 de Mistral (`tekken.json`), incompatible con tokenizadores estandar de Hugging Face; requiere `mistral-common` para correcta codificacion.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit
- Modelo base no cuantizado: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Modelo Mistral original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio del cargador (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Pagina de Mistral en Hugging Face: https://huggingface.co/mistralai
- Documentacion de MLX: https://ml-explore.github.io/mlx/
- Paquete mistral-common: https://github.com/mistralai/mistral-common
