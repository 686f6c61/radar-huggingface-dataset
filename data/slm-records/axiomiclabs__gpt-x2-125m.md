# SLM-Records/AxiomicLabs__GPT-X2-125M

## Resumen

GPT-X2-125M es un modelo de lenguaje de 125 millones de parametros desarrollado por Axiomic Labs (publicado en el Hub bajo la cuenta SLM-Records) y entrenado desde cero sobre la arquitectura propietaria T-X2. Es una segunda generacion que sustituye al GPT-X-125M original y que se posiciona como una alternativa eficiente a modelos del mismo orden de magnitud como SmolLM2-135M o MobileLLM-R1-140M-base.

El modelo emplea un transformer decoder-only con RoPE, activacion SwiGLU y atencion con query grouping (GQA), junto con un tokenizador propio de 32K tokens entrenado sobre FineWeb-Edu. Su principal argumento es la eficiencia de datos: alcanza un promedio agregado de 46,72% en su suite interna de benchmarks utilizando 75.000 millones de tokens, frente a los 2 billones de SmolLM2-135M, lo que supone unas 27 veces menos tokens de entrenamiento.

Su relevancia radica en que demuestra que un curriculum de entrenamiento progresivo en cuatro fases, con normalizacion AST del codigo fuente, permite a un modelo de escala 125M igualar a referencias mucho mas costosas en tareas de razonamiento estructurado y aritmetica. Los pesos se publican con licencia Apache 2.0 y se cargan con `trust_remote_code=True` en la libreria `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (T-X2) con RoPE, SwiGLU y GQA; 30 capas |
| Parametros totales | 143.956.032 (etiquetado comercialmente como 125M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (rope_theta = 100.000 orientado a atencion de largo alcance) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion via transformers/bitsandbytes y conversiones a GGUF no confirmadas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,3 GB) |

## Arquitectura y entrenamiento

GPT-X2-125M es un transformer autoregresivo decoder-only de 30 capas. Frente a la version 1 (27 capas), la arquitectura amplia la profundidad reinvirtiendo los parametros liberados al reducir el vocabulario del tokenizador: se pasa del BPE de GPT-2 (50K tokens) a un tokenizador propio de 32K tokens entrenado sobre FineWeb-Edu, con una mejora reportada de aproximadamente un 9% en compresion. Ademas, incrementa `rope_theta` de 10.000 a 100.000 para mejorar la atencion de largo alcance, siguiendo lo validado por SmolLM2. La model card menciona SwiGLU y GQA como componentes de la arquitectura, aunque el detalle de cabezas, dimension de embedding, learning rate y resto del recipe queda truncado en la informacion disponible.

El entrenamiento utilizo un curriculum progresivo en cuatro fases y cuatro fuentes de datos: HuggingFaceFW/fineweb-edu, AxiomicLabs/NPset-python (codigo Python con normalizacion AST), HuggingFaceTB/finemath y mlfoundations/dclm-baseline-1.0. En total, 75.000 millones de tokens. No se menciona en la informacion proporcionada el uso de RLHF, DPO ni etapas de post-entrenamiento con preferencias. Existe un modelo sucesor declarado, `AxiomicLabs/GPT-X2.5-135M`, senalado en el campo `new_version`.

## Capacidades

- Generacion de texto en ingles en flujo autoregresivo con muestreo (temperatura, top-p, penalizacion de repeticion, `no_repeat_ngram_size`).
- Razonamiento estructurado evaluado mediante benchmarks procedurales propios (LogicMark) y generalizacion aritmetica (ArithMark).
- Generacion y procesamiento de codigo Python, favorecido por la normalizacion AST del dataset NPset-python.
- Copia directa de datos matematicos y cientificos por la inclusion de finemath en el curriculum.
- Capacidades multilingues: limitadas al ingles; no hay soporte declarado para otros idiomas.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso explicito: no disponible; el modelo es de tamano 125M sin modo de pensamiento declarado.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Clasificacion y completado de texto en ingles en entornos con recursos muy limitados: el modelo cabe en una sola GPU de consumo y pesa 0,3 GB en safetensors, por lo que se puede servir en una CPU o en una GPU integrada para tareas de etiquetado o filtrado.
- Autocompletado de codigo Python dentro de editores o IDE ligeros: su entrenamiento sobre codigo normalizado con AST y la inclusividad de finemath lo hace util para sugerencias de fragmentos cortos en Python en local, sin dependencia de la nube.
- Generacion de datos sinteticos y aumento de dataset: al ejecutarse en una unica GPU y tener licencia Apache 2.0, se puede usar para ampliar corpus de entrenamiento de modelos mayores generando variaciones de texto en ingles.
- Prototipado educativo e investigacion: sirve como modelo de referencia para estudiar curriculums progresivos de entrenamiento y comparar metodologias de datos en la escala 125M.
- Filtrado y normalizacion de corpus: el modelo se puede aplicar en pipelines de curacion para puntuar o limpiar documentos en ingles procedentes de recoleccion web, dado su bajo coste por token.
- Evaluacion de aritmetica y razonamiento logico basico en juguete: util para experimentos de laboratorio sobre generalizacion de razonamiento estructurado con benchmarks procedurales como LogicMark y ArithMark.
- Servicio de generacion corta en produccion para prompts acotados: con una ventana reducida y coste minimo, encaja en tareas de resumen de frases o reescritura de titulares en aplicaciones con presupuesto de computo estricto.

## Benchmarks y rendimiento

Evaluados de forma zero-shot con un harness interno inspirado en EleutherAI/lm-eval-harness.

| Modelo | HellaSwag | ARC (promedio) | PIQA | LogicMark | Winogrande | ArithMark | Promedio | Tokens de entrenamiento |
|---|---|---|---|---|---|---|---|---|
| SmolLM2-135M | 43,22% | 44,62% | 67,52% | 48,78% | 48,46% | 33,26% | 47,64% | 2T |
| GPT-X2-125M | 40,55% | 39,90% | 66,97% | 49,12% | 49,01% | 34,78% | 46,72% | 75B |
| SmolLM-135M | 42,70% | 43,17% | 67,19% | 43,89% | 50,43% | 32,34% | 46,62% | 600B |
| MobileLLM-R1-140M-base | 33,91% | 37,47% | 62,79% | 45,04% | 50,28% | 46,94% | 46,07% | 4,2T |
| GPT-X-125M (v1) | 36,57% | 38,84% | 65,72% | 43,83% | 50,83% | 30,52% | 44,39% | 15B |
| MobileLLM-125M | 38,90% | 35,50% | 65,30% | 42,04% | 53,10% | 31,16% | 44,33% | 1T |
| GPT-3 (125M) | 33,70% | 35,10% | 64,60% | NA | 52,00% | NA | NA | 300B |
| GPT-2 Medium (355M) | 39,40% | 34,80% | 66,30% | 44,90% | 50,40% | 34,80% | 43,94% | ~10B |
| GPT-2 (124M) | 31,49% | 31,40% | 63,28% | 44,52% | 48,54% | 32,80% | 42,01% | ~10B |
| Pythia-160M | 30,46% | 29,95% | 57,94% | 40,87% | 49,41% | 28,06% | 39,45% | ~225B |
| OPT-125M | 31,39% | 31,53% | 62,02% | 43,81% | 49,96% | 27,48% | 41,03% | 180B |
| GPT-Neo-125M | 30,55% | 31,43% | 61,75% | 45,40% | 49,09% | 29,98% | 41,37% | 300B |

Los benchmarks LogicMark y ArithMark son procedurales y propiedad de Axiomic Labs, por lo que no son directamente comparables con suites publicas como MMLU, HumanEval o GSM8K, que no se reportan en la informacion disponible.

## Requisitos de hardware

- Inferencia en FP16/BF16: aproximadamente 0,29 GB de pesos mas el overhead de activaciones y KV cache; se recomienda un minimo de 1-2 GB de VRAM.
- Inferencia en cuantizacion de 8 bits: alrededor de 0,15-0,2 GB de pesos; en 4 bits, alrededor de 0,08-0,1 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente (GTX 1650, RTX 3050, RTX 4060, etc.); tambien funciona en CPU y en Apple Silicon via Metal.
- GPU de datacenter: A100, H100 y L40S son sobradas para servir el modelo, aunque estan muy sobredimensionadas para este tamano.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por tokenizador y arquitectura personalizados). No hay confirmacion en la informacion proporcionada de soporte en vLLM, llama.cpp, Ollama ni TGI, y el uso de codigo remoto complica la conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un modelo de 30 capas y 144M de parametros, es esperable un throughput alto en GPU de consumo, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Promedio benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-X2-125M | 144M (etiquetado 125M) | no disponible | 46,72% (suite interna) | Apache 2.0 | Hugging Face, `trust_remote_code` |
| SmolLM2-135M | 135M | 8.192 tokens (referencia publica) | 47,64% (misma suite) | Apache 2.0 | Hugging Face |
| MobileLLM-R1-140M-base | 140M | no disponible | 46,07% (misma suite) | Licencia propia (no Apache) | Hugging Face |
| GPT-X-125M (v1) | ~125M | no disponible | 44,39% (misma suite) | Apache 2.0 | Hugging Face |
| Pythia-160M | 160M | 2.048 tokens (referencia publica) | 39,45% (misma suite) | Apache 2.0 | Hugging Face |

La principal ventaja de GPT-X2-125M frente a SmolLM2-135M es el coste de entrenamiento (75B frente a 2T de tokens), mientras que SmolLM2 sigue siendo ligeramente superior en promedio agregado (47,64% frente a 46,72%) y cuenta con un ecosistema de despliegue mucho mas maduro.

## Limitaciones y advertencias

- Modelo exclusivamente en ingles; cualquier uso en castellano o en otros idiomas dara resultados degradados.
- Arquitectura y tokenizador personalizados: requieren `trust_remote_code=True`, lo que supone ejecutar codigo del autor y complica la auditoria y el despliegue en entornos restringidos.
- Tamano de 125M: la coherencia a largo plazo, el cumplimiento estricto de instrucciones y el razonamiento complejo estan fuera de su alcance; el riesgo de alucinacion es alto en tareas factuales.
- No se ha publicado informacion sobre alineamiento (RLHF, DPO o filtros de seguridad), por lo que la salida puede contener contenido no deseado; aplica filtros propios para produccion.
- Ventana de contexto no especificada; el `rope_theta=100000` no garantiza un contexto largo si el entrenamiento no lo cubre.
- Benchmarks LogicMark y ArithMark son internos y procedurales, por lo que su comparacion con suites publicas no es directa; los resultados deben tomarse como orientativos.
- `new_version: AxiomicLabs/GPT-X2.5-135M` indica que existe un sucesor; este modelo puede quedar sin mantenimiento.
- Descargas y likes a fecha de creacion son 0, por lo que no hay validacion de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero no exime de responsabilidad sobre el cumplimiento normativo (GDPR, etc.) si se procesan datos personales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/AxiomicLabs__GPT-X2-125M
- Repositorio del autor en HF: https://huggingface.co/AxiomicLabs/GPT-X2-125M
- Modelo sucesor: https://huggingface.co/AxiomicLabs/GPT-X2.5-135M
- Dataset LogicMark: https://huggingface.co/datasets/AxiomicLabs/LogicMark
- Dataset ArithMark: https://huggingface.co/datasets/AxiomicLabs/ArithMark
- Dataset NPset-python: https://huggingface.co/datasets/AxiomicLabs/NPset-python
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset DCLM baseline: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Visor de la model card (hfviewer): https://hfviewer.com/AxiomicLabs/GPT-X2-125M
