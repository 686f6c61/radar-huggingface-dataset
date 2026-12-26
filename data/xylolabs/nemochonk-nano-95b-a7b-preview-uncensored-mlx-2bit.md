# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit es una cuantizacion a 2 bits en formato MLX de Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored, una variante "abliterated" (refusal-abliterated en dos pasadas) del modelo Mistral 5 Nano Preview, desarrollado por Mistral AI en pretraining conjunto con NVIDIA dentro de la Nemotron Coalition. Se trata de un modelo de mezcla de expertos (MoE) con 95.2B parametros totales y 6.7B activos que acepta texto e imagen como entrada y genera texto, con una ventana de contexto de 1M tokens.

La relevancia de esta ficha concreta es de despliegue: al aplicar una cuantizacion MLX de 2 bits (2.59 bpw) a los pesos y mantener la torre de vision en BF16, el repositorio ocupa 32.5 GB y cabe en memoria unificada de 36 GB de Apple Silicon, algo imposible con los pesos nativos MXFP4. El autor incluye un loader Metal standalone (`mlx_mistral_large5.py`) porque el soporte upstream de `mistral_large5` en `mlx-lm` sigue pendiente. El modelo base mantiene capacidades frontier con solo 6.7B parametros activos, lo que reduce el coste de inferencia a alto volumen.

La variante "uncensored" renuncia a los rechazos del modelo original, con una penalizacion medible de calidad: -1.82 pp en MMLU, -1.21 pp en GSM8K estricto y -0.68 pp en ARC-Challenge frente al modelo base sin modificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia `mistral_large5`) con torre de vision; cuantizacion MLX de 2 bits mixta (2-bit + capas 4/8-bit, 2.59 bpw) |
| Parametros totales | 95.2B (segun la model card del modelo base) |
| Parametros activos | 6.7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 2-bit MLX (objeto de este repositorio, 2.59 bpw) y MXFP4 en el modelo base; pesos de vision en BF16 |
| Idiomas soportados | "no disponible" en la metadata de esta ficha; la model card del base menciona aproximadamente 50 idiomas |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`, en LICENSE.md) |
| Formato de pesos | MLX safetensors (biblioteca `mlx`), tokenizador `tekken.json` |

Datos adicionales del repositorio: pipeline `image-text-to-text`, 32.5 GB de tamano, 320 descargas, creado el 2026-12-18 y actualizado el 2026-12-24. Modelo base: Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored (`b53157c9e7`).

## Arquitectura y entrenamiento

El modelo base es Mistral 5 Nano Preview, un MoE frontier con 95.2B parametros totales y 6.7B activos, preentrenado conjuntamente por Mistral AI y NVIDIA a traves de la Nemotron Coalition. En la model card del base se documenta: ventana de contexto de 1M tokens, precision nativa MXFP4, tokenizador n4-v6 con vocabulario de aproximadamente 262k tokens, entrada multimodal texto + imagen y salida solo texto, y "reasoning effort" ajustable por peticion en tres niveles (low, high, max; por defecto high). No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

Sobre ese base, el autor realizo un proceso de refusal-abliteration en dos pasadas para producir la variante "uncensored". Este repositorio aplica encima una cuantizacion MLX con precision mixta: tokens y pesos aproximados a 2 bits con un promedio medido de 2.59 bpw, y las capas de vision conservadas en BF16. Como `mlx-lm` aun no soporta `mistral_large5`, el repositorio incluye un loader Metal independiente (`mlx_mistral_large5.py`). La cuantizacion no es la de menor perdida: frente a un codificador nativo minimo de 2 bits, el detalle tecnico de las mezclas 4/8-bit explica el incremento de 2 a 2.59 bpw y el coste de los 32.48 GB frente a un ideal de 2 bits puros.

## Capacidades

- Generacion de texto con razonamiento ajustable por peticion: niveles low, high y max (la model card del base indica high por defecto; en evaluaciones del cuantizado se usa low con etiquetas think cerradas).
- Entrada multimodal texto + imagen y salida de texto (pipeline `image-text-to-text`).
- Codigo y matematicas: GSM8K 5-shot reportado en 92.65% estricto / 81.73% flexible para la variante uncensored, y MMLU 81.61%.
- Seguimiento de instrucciones: IFEval 0-shot con 71.72% prompt strict y 79.38% instruction strict en la variante uncensored.
- Contexto extendido de 1M tokens, pensado para documentos largos y sesiones agenticas extensas.
- Multilingue: aproximadamente 50 idiomas segun la model card del base.
- Sin rechazos (abliterated): el autor documenta el impacto de eliminar los refusals en calidad.
- Tool calling / function calling: "no disponible" en la informacion proporcionada; la model card del base no lo menciona explicitamente, aunque el contexto de 1M y la orientacion agentica sugieren compatibilidad, sin confirmacion.
- Capacidades de audio: no disponibles.

## Casos de uso

- Atencion al cliente en produccion: el MoE con 6.7B activos mantiene coste de inferencia bajo a alto volumen (la model card del base cita este escenario), y la ventana de 1M tokens permite conversaciones multi-turno e historiales largos sin truncar contexto.
- Copilotos agenticos de codigo: la variante uncensored permite respuestas sin rechazos en tareas de seguridad ofensiva o考量s relacionados con pentesting, y el nivel de effort ajustable tradea latencia por precision en tiempo de ejecucion.
- Razonamiento sobre documentos extensos: analisis de contratos, informes tecnicos o expedientes de mas de cientos de miles de tokens, con MMLU de 81.61% para tareas de conocimiento general.
- Demos locales en Apple Silicon: el repositorio esta pensado para ejecutarse en Mac con 36 GB o mas de memoria unificada (un M3 Max o M4 Max de 48 GB es un caso real), usando el loader Metal incluido. Adecuado para prototipos y desarrollo sin GPU dedicada.
- Clasificacion y extraccion sobre imagenes: entrada imagen + texto y salida de texto permiten tareas de OCR estructurado, extraccion de campos de facturas o descriptores de capturas de pantalla.
- Generacion de codigo con verificacion numerica: GSM8K estricto de 92.65% la hace usable para problemas de razonamiento cuantitativo en pipelines de validacion automatizada.
- Investigacion sobre abliteration y cuantizacion extrema: el repositorio publica KL y top-1 frente al modelo nativo (WikiText-2, Mistral v15 chat, texto held-out), lo que sirve como referencia reproducible para estudiar el coste de 2 bits + post-entrenamiento.

## Benchmarks y rendimiento

Calidad de la cuantizacion MLX-2bit frente al `mistralai/NemoChonk-Nano-95B-A7B-Preview` nativo sin modificar (64x512? no: 160x512 tokens, incluyendo el shift por abliteration):

| Variante | Tamano | bpw | Mean KL | Wiki KL | Chat KL | Held KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-2bit (2-bit + 4/8-bit) | 32.48 GB | 2.59 | 0.26538 | 0.26702 | 0.21294 | 0.31618 | 80.22% | 7/7 |

Capacidad frente al base sin modificar, evaluado en GGUF MXFP4_MOE con `llama.cpp`, decodificacion greedy (`temperature=0`), `reasoning_effort="low"`, etiquetas think cerradas y `max_length=8192`:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 83.43% | 81.61% | -1.82 pp |
| GSM8K (5-shot) | Strict / Flex | 93.86% / 91.51% | 92.65% / 81.73% | -1.21 / -9.78 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72.78% | 72.10% | -0.68 pp |
| HellaSwag (10-shot) | Acc (norm) | 83.92% | 83.78% | -0.14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 72.64% / 79.26% | 71.72% / 79.38% | -0.92 / +0.12 pp |

Nota de alcance: estos datos de capacidad corresponden al modelo uncensored evaluado en GGUF MXFP4_MOE, no a esta cuantizacion MLX-2bit. Los datos de KL y top-1 si son especificos de la cuantizacion MLX-2bit.

## Requisitos de hardware

- Memoria: el repositorio ocupa 32.5 GB, y la model card indica que cabe en 36 GB de memoria unificada de Apple Silicon con los pesos de vision en BF16. Por tanto, un Mac con 36 GB o mas (por ejemplo, M3 Max/M4 Max con 48 GB) es el minimo realista para esta cuantizacion.
- No cabe en GPU consumer de 24 GB (RTX 3090/4090) ni de 32 GB sin descargar capas a RAM, ya que los pesos son MLX y estan orientados a Metal, no a CUDA.
- Para el modelo base nativo MXFP4 la model card cita 1x H100 o 1x H200 en FP8.
- Inferencia en Mac: `pip install mlx mistral-common huggingface-hub` y uso del loader incluido en el repositorio (`mlx_mistral_large5.py`); no es compatible con `mlx-lm` upstream todavia.
- Despliegue con vLLM, llama.cpp, Ollama o TGI: no aplica a este repo MLX (sus pesos son MLX safetensors). Para despliegues CUDA habria que usar el base o su version MXFP4.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card del base menciona que con 6.7B activos el coste de inferencia a alto volumen es bajo, pero no da cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (MLX-2bit) | 95.2B | 6.7B | 1M | Mistral 5 Ecosystem Open-Weight | MLX safetensors | Hugging Face, 2.59 bpw, 320 descargas |
| Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored (base) | 95.2B | 6.7B | 1M | Mistral 5 Ecosystem Open-Weight | safetensors / GGUF MXFP4_MOE (segun card) | Hugging Face, disponible |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (referencia) | 95.2B | 6.7B | 1M | Mistral 5 Ecosystem Open-Weight | MXFP4 nativo | Hugging Face, "disponible" (card publica del base?) |

No se han identificado en la informacion disponible modelos comparables externos a la familia (como DeepSeek-V3 o Qwen3 con MoE de tamano similar) con benchmark medido en este repositorio; no se publican resultados frente a ellos.

## Limitaciones y advertencias

- La cuantizacion a 2 bits degrada la calidad: KL medio de 0.26538 y top-1 de 80.22% frente al base nativo, con peor valor en texto held-out (KL 0.31618). No es apta para tareas sensibles a la precision exacta.
- La abliteration tiene coste medible: -1.82 pp en MMLU, -1.21 pp en GSM8K estricto y -9.78 pp en GSM8K flexible, -0.68 pp en ARC-Challenge. Las metricas de capacity publicadas son del GGUF MXFP4 uncensored, no de este repo MLX-2bit.
- La variante uncensored elimina los refusals: el autor no garantiza la seguridad del modelo y su uso en produccion exige filtros externos.
- Licencia: Mistral 5 Ecosystem Open-Weight License (`license: other`). Hay que revisar LICENSE.md para condiciones comerciales y de redistribucion; no es una licencia Apache/MIT.
- Soporte limitado: `mlx-lm` no soporta `mistral_large5` todavia; el loader es un script incluido por el autor y no tiene mantenimiento upstream.
- Solo funciona en Apple Silicon (Metal). No hay version CUDA/ROCm de este cuantizado.
- Sesgos: no disponibles; no se ha documentado la composicion del dataset ni el detalle de los datos usados en la abliteration.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factuality ni de tasa de alucinacion.
- Idiomas: la metadata de esta ficha no lista idiomas; la referencia de ~50 idiomas viene de la model card del base. La calidad por idioma no esta verificada.
- Tool calling y agentes: la model card del base no confirma soporte explicito de function calling, aunque el uso agentico esta sugerido por la ventana de 1M tokens.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit
- Modelo base (uncensored, sin cuantizar): https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- `BENCHMARKS.md` (desglose por corpus): https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit/blob/main/BENCHMARKS.md
- Repositorio del loader y utilidades del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Imagenes de resultados: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit/resolve/main/accuracy-mean-kl-dark.png y https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit/resolve/main/accuracy-top1-dark.png
- Paper o blog de Mistral 5 Nano Preview: no disponible en la informacion proporcionada.
- Modelo original de Mistral AI (`mistralai/NemoChonk-Nano-95B-A7B-Preview`): no se incluye URL en la informacion proporcionada, se infiere por el nombre.
