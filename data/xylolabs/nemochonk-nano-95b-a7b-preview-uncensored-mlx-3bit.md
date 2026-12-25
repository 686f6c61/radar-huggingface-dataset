# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit es una cuantizacion en 3 bits (formato MLX) del modelo Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored, a su vez una version "abliterated" del modelo Mixtral de nueva generacion mistralai/NemoChonk-Nano-95B-A7B-Preview, que forma parte de la familia Mistral 5 Nano (NemoChonk) desarrollada conjuntamente por Mistral AI y NVIDIA a traves de la Nemotron Coalition. El modelo original es un mixture-of-experts (MoE) multimodal con 95.200 millones de parametros totales y 6.700 millones activos, disenado para obtener rendimiento de frontera con un coste de inferencia bajo y caber en una sola GPU de clase servidor.

Este repositorio concreto ofrece una version cuantizada para Apple Silicon usando MLX, con pesos en 3 bits y los pesos de vision mantenidos en BF16, lo que reduce el tamano del repositorio a 48,2 GB. Ademas, el autor elimina las capas de rechazo del modelo original mediante un proceso de "abliteration" en dos pasadas. Es relevante porque permite ejecutar un modelo de 95B con contexto de 1 millon de tokens en equipos Apple Silicon, algo que normalmente estaria limitado a GPUs de alta gama.

La ficha se centra en la version cuantizada MLX-3bit, pero incluye comparativa y datos de rendimiento frente al modelo base y la variante sin censura del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Mistral 5 Nano / NemoChonk) |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.000.000 tokens (segun model card del modelo base) |
| Tipos de cuantizacion | 3-bit + 8-bit (MLX); pesos de vision en BF16 |
| Idiomas soportados | Aproximadamente 50 (segun model card del modelo base); no disponible listado explicito |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" en Hugging Face) |
| Formato de pesos | safetensors (MLX) y tekken.json para el tokenizer |

Nota: el tamano del repositorio es de 48,2 GB. La model card indica que el alcance del recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Mixture-of-Experts de Mistral 5 Nano: 95.200 millones de parametros totales con 6.700 millones activos por token, optimizada para mantener coste de inferencia bajo. El tokenizer es n4-v6 con un vocabulario de aproximadamente 262 000 tokens. Es multimodal (entrada de texto e imagen, salida de texto) y soporta un modo de razonamiento configurable ("reasoning effort") con niveles bajo, alto y maximo, con un valor por defecto de alto. Dispone de una ventana de contexto de 1 millon de tokens.

La version del repositorio es un derivado cuantizado en 3 bits y abliterated. Segun la model card, se aplico "2-pass refusal-abliterated", un proceso de abliteracion que elimina direcciones de rechazo en los pesos para reducir el comportamiento de censura del modelo. La model card incluye un script standalone de carga para Apple Silicon Metal (`mlx_mistral_large5.py`), ya que el soporte upstream de `mlx-lm` para la arquitectura `mistral_large5` aun esta pendiente. Los pesos de vision se conservan en BF16 para no degradar las capacidades multimodales. En la cuantizacion MLX-3bit se combinan bloques de 3-bit y 8-bit, con un peso medio de 3,85 bits por peso (bpw).

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si hubo fases de RLHF/DPO en el entrenamiento original, mas alla de la mencion generica a la colaboracion con NVIDIA a traves de la Nemotron Coalition.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (low, high, max).
- Entrada multimodal: texto e imagen, con salida de texto.
- Capacidades de codigo, matematicas e instrucciones complejas (respaldadas por los benchmarks MMLU, GSM8K e IFEval del modelo).
- Soporte de ventana de contexto de 1 millon de tokens, adecuada para documentos largos y sesiones agenticas extendidas.
- Capacidades multilingues en aproximadamente 50 idiomas.
- Comportamiento sin censura en la variante "uncensored", con reduccion de rechazos por abliteracion.
- Diseno para inferencia de bajo coste gracias a 6,7B parametros activos.
- No se menciona de forma explicita el soporte de tool calling / function calling ni de agentes multi-paso en la informacion disponible, aunque el contexto de 1M y la vocacion agentica del modelo base sugieren esa posibilidad.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones de multiples turnos con hasta 1 millon de tokens de contexto, lo que permite mantener historiales largos y documentacion de soporte en la misma ventana, con un coste bajo gracias a sus 6,7B de parametros activos.
- Analisis de documentos largos: procesar contratos, informes tecnicos o libros completos sin necesidad de troceado agresivo, gracias a la ventana de 1M de tokens.
- Asistentes de codigo en produccion: el modelo puede generar y revisar codigo; los benchmarks IFEval y GSM8K lo respaldan para tareas de instrucciones y matematicas, y su footprint reducido en Apple Silicon permite desarrollo local.
- Pipelines de vision-lenguaje: al aceptar imagenes, puede extraer informacion de capturas de pantalla, formularios o diagramas en entornos Apple Silicon.
- Investigacion de modelos abliterados: util para estudios de seguridad, alineacion y comportamiento sin censura, comparando el modelo con su base no modificada (la model card incluye metricas KL y de acuerdo top-1).
- Prototipado en equipos Apple Silicon: desarrolladores con Mac con chip M-series pueden ejecutar un modelo de 95B cuantizado en 3 bits en local, sin depender de GPUs en la nube.
- Razonamiento agentico de larga duracion: su contexto de 1M y el nivel de esfuerzo de razonamiento configurable permiten cadenas de pasos largas y control del compromiso entre latencia y precision.
- Traduccion multilingue: soporta unos 50 idiomas, lo que permite tareas de traduccion y localizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para la version MLX-3bit en terminos de MMLU, HumanEval, GSM8K, etc. Sin embargo, la model card incluye datos de calidad de cuantizacion y comparativas del modelo base (evaluacion en GGUF `MXFP4_MOE`, decodificacion greedy, `reasoning_effort="low"`, max_length 8192).

Calidad de cuantizacion MLX-3bit (respecto a la referencia `mistralai/NemoChonk-Nano-95B-A7B-Preview`):

| Variante | Tamano | bpw | Mean KL | Wiki KL | Chat KL | Held KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-3bit (3-bit + 8-bit) | 48,16 GB | 3,85 | 0,07734 | 0,07160 | 0,06119 | 0,09922 | 89,11% | 7/7 |

Capacidad frente a modelo base:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 83,43% | 81,61% | -1,82 pp |
| GSM8K (5-shot) | Strict / Flex | 93,86% / 91,51% | 92,65% / 81,73% | -1,21 / -9,78 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,78% | 72,10% | -0,68 pp |
| HellaSwag (10-shot) | Acc (norm) | 83,92% | 83,78% | -0,14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 72,64% / 79,26% | 71,72% / 79,38% | -0,92 / +0,12 pp |

Los datos de la model card indican que la cuantizacion MLX-3bit mantiene un acuerdo top-1 del 89,11% y una KL media de 0,07734; la variante uncensored pierde entre 0,14 y 1,82 puntos porcentuales en MMLU, GSM8K, ARC-Challenge, HellaSwag e IFEval respecto al modelo base original.

## Requisitos de hardware

- VRAM/tamano estimado: el repositorio ocupa 48,2 GB (3,85 bpw). No se ha verificado el recuento de parametros; no se debe inferir VRAM a partir de el.
- Plataforma objetivo: Apple Silicon con libreria MLX (Metal). El repositorio incluye un cargador standalone `mlx_mistral_large5.py` porque `mlx-lm` aun no soporta la arquitectura `mistral_large5`.
- Hardware recomendado: no disponible de forma especifica para la version MLX; para el modelo base, la model card indica 1x H100 o 1x H200 en FP8.
- Si cabe en GPU consumer: no disponible. Para Apple Silicon, el tamano de 48,2 GB requiere una Mac con memoria unificada suficiente (no se da cifra exacta en la informacion disponible).
- Opciones de despliegue: MLX (Apple Silicon) como opcion principal; llama.cpp es mencionado para la variante GGUF `MXFP4_MOE` en la evaluacion de la model card, no para esta version MLX-3bit. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de una comparativa de benchmarks con modelos alternativos en la informacion proporcionada. La unica comparacion disponible es del propio modelo base frente a la variante uncensored (ver seccion de benchmarks). El modelo presenta una configuracion MoE de 95,2B totales / 6,7B activos con contexto de 1M, caracteristicas no compartidas por alternativas de tamano similar en la informacion disponible. La model card indica que el modelo base "matches the frontier performance of other open-source frontier models", sin ofrecer nombres ni cifras concretas de comparacion.

## Limitaciones y advertencias

- Licencia: mistral-5-ecosystem-open-weight-license (categoria "other"), con restricciones especificas de uso comercial que el usuario debe revisar en LICENSE.md antes de desplegar en produccion.
- Alucinaciones: como todo modelo de lenguaje, puede generar contenido incorrecto; la variante uncensored y cuantizada presenta una perdida pequena de precision (deltas negativos en benchmarks).
- Sesgos: no se documentan sesgos especificos en la informacion disponible; la abliteracion puede incrementar la probabilidad de generar contenido sensible.
- Contexto e idiomas: la ventana de 1M tokens y los 50 idiomas son datos referidos al modelo base; no se verifica que la cuantizacion 3-bit preserve el rendimiento a contextos muy largos.
- Cargas no oficiales: el soporte upstream de `mlx-lm` para `mistral_large5` esta pendiente, por lo que depende del cargador bundelado en el repositorio.
- Cuantizacion: el 3-bit introduce aproximacion (KL media 0,07734, top-1 89,11%); los pesos de vision en BF16 no se cuantizan, lo que aumenta el tamano.
- Modo uncensored: la eliminacion de rechazos puede afectar a politicas de seguridad y requiere revision de cumplimiento.
- Recuento de parametros sin verificar; la model card advierte explicitamente de no inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit
- Modelo base cuantizado: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Modelo original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- BENCHMARKS.md: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit/blob/main/BENCHMARKS.md
- Repositorio de utilidades (referenciado en logos): https://github.com/XylolabsInc/tensix-bfp-gptq
