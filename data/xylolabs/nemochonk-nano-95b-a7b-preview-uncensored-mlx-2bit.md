# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit es una cuantizacion en 2 bits para Apple MLX del modelo NemoChonk-Nano-95B-A7B-Preview-Uncensored, una variante "abliterated" (sin mecanismos de rechazo) del Mistral 5 Nano Preview de Mistral AI. El modelo base es un mixture-of-experts (MoE) de 95.2B parametros totales con 6.7B parametros activos, disenado para servir en una unica GPU H100/H200 con una ventana de contexto de 1M de tokens y entrada multimodal de texto e imagen.

Esta publicacion concreta, obra de Xylolabs, reduce el peso a 32.48 GB (2.59 bits por peso) para que quepa en 36 GB de memoria unificada de Apple Silicon, manteniendo los pesos de vision en BF16. Es relevante porque permite ejecutar un modelo de escala frontier en hardware de escritorio Mac, aunque a costa de una degradacion medible en calidad y de la perdida de las salvaguardas de contenido del modelo original.

La ficha se centra en la variante cuantizada MLX-2bit, pero incorpora datos del modelo base (Mistral 5 Nano Preview) proporcionados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, familia mistral_large5 |
| Parametros totales | 95.2B |
| Parametros activos | 6.7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 2-bit MLX (2.59 bpw, mezcla 2-bit + 4/8-bit; pesos de vision en BF16) |
| Idiomas soportados | Aproximadamente 50 idiomas (segun el modelo base); lista exacta no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license: other) |
| Formato de pesos | safetensors (MLX), tokenizer tekken.json |
| Precisión de referencia | MXFP4 (modelo base) |
| Tokenizer | n4-v6, vocabulario ~262k |
| Modalidades | Texto e imagen de entrada, texto de salida |
| Esfuerzo de razonamiento | Low / High / Max (por defecto High) |
| Tamano del repo | 32.5 GB |

## Arquitectura y entrenamiento

El modelo base es un MoE de 95.2B parametros totales con 6.7B activos por token, lo que mantiene un coste de inferencia bajo pese al tamano total. Segun la model card, Mistral 5 Nano Preview es el primer modelo preentrenado conjuntamente con NVIDIA a traves de la Nemotron Coalition. Incorpora entrada multimodal (texto e imagen) y un modo de razonamiento configurable (low, high, max) que permite intercambiar latencia por precision por peticion.

La variante Uncensored se obtuvo mediante "abliteration" en dos pasadas (2-pass refusal-abliterated), una tecnica que modifica los pesos para eliminar la direccion de rechazo aprendida durante el ajuste. La cuantizacion MLX-2bit aplica 2 bits a la mayoria de pesos con capas selectivas en 4 y 8 bits para limitar la perdida, y conserva los pesos de vision en BF16. El autor indica que el soporte upstream de mlx-lm para mistral_large5 aun esta pendiente, por lo que el repositorio incluye un cargador Metal independiente (mlx_mistral_large5.py). No se dispone de datos sobre numero de tokens de entrenamiento ni composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable (low, high, max).
- Entrada multimodal: comprension de imagenes junto a texto (pipeline image-text-to-text).
- Generacion de codigo y matematicas (evaluado en GSM8K e IFEval).
- Ventana de contexto de 1M tokens para documentos largos y sesiones agenticas extensas.
- Capacidades multilingues en aproximadamente 50 idiomas.
- Modo de razonamiento con etiquetas think, controlable por peticion.
- Comportamiento "uncensored": el modelo no aplica los filtros de rechazo del original.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Ejecucion local en Mac de escritorio: el modelo cabe en 36 GB de memoria unificada de Apple Silicon, lo que permite probar un MoE de 95B en un MacBook o Mac Studio sin GPU dedicada.
- Procesamiento de documentos largos: la ventana de 1M tokens permite resumir o consultar contratos, informes o bases de codigo completas en una sola pasada.
- Asistentes de codigo en local: con 6.7B parametros activos la generacion es rapida por token, adecuada para autocompletado y revision en entornos sin conexion.
- Investigacion sobre abliteration y cuantizacion extrema: el repositorio publica curvas de divergencia KL y comparativas frente al modelo nativo, util para estudiar el impacto de 2 bits en MoE.
- Analisis de imagenes y texto combinados: el pipeline image-text-to-text con pesos de vision en BF16 sirve para descripcion de imagenes y extraccion de informacion de capturas o documentos escaneados.
- Flujos agenticos de larga duracion: el contexto de 1M tokens y el razonamiento configurable permiten mantener estado en tareas multi-paso, siempre que se acepte el comportamiento sin filtros.
- Evaluacion de licencias y despliegue experimental: util para equipos que quieren medir el rendimiento real de un MoE frontier cuantizado antes de decidir un despliegue en produccion.

## Benchmarks y rendimiento

Calidad de la cuantizacion MLX-2bit frente al modelo nativo sin modificar (WikiText-2, chat Mistral v15 y texto reservado, 160x512 tokens):

| Variante | Tamano | bpw | Mean KL | Wiki KL | Chat KL | Held KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-2bit (2-bit + 4/8-bit) | 32.48 GB | 2.59 | 0.26538 | 0.26702 | 0.21294 | 0.31618 | 80.22% | 7/7 |

Capacidad frente al modelo base, evaluado en GGUF MXFP4_MOE con llama.cpp, decodificacion greedy, reasoning_effort="low", thinking cerrado y max_length=8192:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 83.43% | 81.61% | -1.82 pp |
| GSM8K (5-shot) | Strict / Flex | 93.86% / 91.51% | 92.65% / 81.73% | -1.21 / -9.78 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72.78% | 72.10% | -0.68 pp |
| HellaSwag (10-shot) | Acc (norm) | 83.92% | 83.78% | -0.14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 72.64% / 79.26% | 71.72% / 79.38% | -0.92 / +0.12 pp |

Nota: los benchmarks de capacidad corresponden a la variante GGUF MXFP4_MOE del modelo Uncensored, no directamente a los pesos MLX-2bit.

## Requisitos de hardware

- Memoria unificada: el autor indica que el modelo cabe en 36 GB de Apple Silicon; el repo ocupa 32.5 GB.
- GPU recomendadas para el modelo base: 1x H100 o 1x H200 en FP8.
- Compatibilidad con GPU consumer: no disponible para esta variante; esta pensada para Apple Silicon via MLX.
- Despliegue: MLX con el cargador incluido mlx_mistral_large5.py; no hay soporte upstream en mlx-lm todavia. Para el modelo base se menciona llama.cpp (GGUF MXFP4_MOE) y vLLM/TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit | 95.2B totales / 6.7B activos | 1M | Mistral 5 Ecosystem Open-Weight | Hugging Face, MLX |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95.2B / 6.7B activos | 1M | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored (sin cuantizar) | 95.2B / 6.7B activos | 1M | Mistral 5 Ecosystem Open-Weight | Hugging Face |

No se dispone de datos de otros modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo: el modelo puede generar contenido sensible o inapropiado sin filtros, lo que implica riesgo en produccion.
- La cuantizacion a 2 bits introduce una divergencia KL media de 0.265 frente al modelo nativo y una tasa de acuerdo top-1 del 80.22%, con degradacion especialmente visible en GSM8K flex (-9.78 pp).
- Riesgo de alucinacion inherente a modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad para esta variante.
- La licencia Mistral 5 Ecosystem Open-Weight License impone restricciones de uso comercial que deben revisarse en LICENSE.md antes de desplegar.
- El soporte de mlx-lm es incompleto: requiere el cargador independiente incluido en el repo.
- El modelo base no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo sin revision humana.
- La lista de idiomas exacta y el soporte de tool calling no estan confirmados en la informacion disponible.
- El recuento de parametros no esta verificado por la plataforma; no debe inferirse VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit
- Modelo base (Uncensored): https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Benchmarks detallados: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit/blob/main/LICENSE.md
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
