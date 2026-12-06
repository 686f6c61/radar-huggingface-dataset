# ryugyosoft/Qwen4-35B-A3B-onw

## Resumen

Qwen4-35B-A3B-onw es una conversión del modelo Qwen/Qwen4-35B-A3B de Alibaba Cloud, realizada por el usuario ryugyosoft, para ejecutarse exclusivamente sobre la NPU integrada de los procesadores Intel Core Ultra mediante el motor onw. El modelo original es un transformer híbrido de tipo MoE con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, que combina 30 capas de Gated DeltaNet con 10 capas de atención con compuertas, 256 expertos (8 activos más un experto compartido), hyper-connections de cuatro flujos residuales y embeddings de n-gramas. La conversión preserva la modalidad texto e imagen (pipeline image-text-to-text) y se distribuye en formato OpenVINO con grafos precompilados para NPU.

La relevancia de esta ficha reside en que demuestra la viabilidad de ejecutar un modelo multimodal de 35B parámetros en hardware de consumo sin GPU dedicada, apoyándose únicamente en la NPU de Intel. El repositorio ocupa 31,1 GB e incluye los pesos cuantizados, los 41 segmentos de grafo para NPU, la capa MTP de predicción especulativa, la tabla de embeddings de n-gramas y el encoder visual. El modelo base es de diciembre de 2026 y la conversión se publicó el 5 de diciembre de 2026.

La licencia es Apache 2.0, igual que el modelo original, y los idiomas declarados son japonés e inglés, aunque el modelo base de Qwen es multilingüe por naturaleza. La conversión está pensada para Windows 11 y Ubuntu sobre procesadores Meteor Lake, Arrow Lake, Lunar Lake y Panther Lake.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 30 capas Gated DeltaNet + 10 capas de atención con compuertas, hyper-connections de 4 flujos residuales, embeddings de n-gramas, capa MTP |
| Parametros totales | 35B |
| Parametros activos | ~3B por token (8 de 256 expertos + experto compartido) |
| Longitud de contexto | No disponible explícitamente; QSA aproxima atención dispersa más allá de 2.048 tokens; consumo de ~10 MB por cada 1K tokens de contexto |
| Tipos de cuantizacion | INT4 asimétrico por filas con rotación Hadamard para expertos (GPTQ en gate/up); INT4 GPTQ con escalas de 128 para DeltaNet y experto compartido; INT8 para atención, hyper-connections y capa de salida; embeddings INT4; tabla n-gram IQ4_NL |
| Idiomas soportados | Japonés, inglés (declarados); el modelo base Qwen es multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (`.xml` + `.bin`), `experts.bin`, `shared.bin`, `ple_table.bin`, `vision.xml`, `mtp_vocab.npy` |

## Arquitectura y entrenamiento

La arquitectura del modelo base Qwen4-35B-A3B mantiene la forma de capas de Qwen3.6 (30 capas DeltaNet, 10 capas de atención, MoE de 256 expertos) e incorpora tres innovaciones: hyper-connections que mantienen cuatro flujos residuales paralelos y los mezclan por bloque mediante gates de bajo rango; embeddings de n-gramas en la segunda capa que consultan una tabla de 160 millones de filas indexada por hash de los 2-3 tokens anteriores y añaden 16 filas al residual tras gate y convolución; y una capa MTP (multi-token prediction) con una capa de atención y 256 expertos que predice el siguiente token para decodificación especulativa. La puerta de salida de DeltaNet pasa de silu a sigmoid. La atención dispersa QSA se comporta como atención densa hasta 2.048 tokens y aproxima la atención completa más allá (diferencia KL de 0,007 frente a fp32 hasta 4.000 tokens).

La conversión a onw reentrena la cuantización con especial cuidado porque Qwen4 es muy sensible a la cuantización: un INT4 estándar como el de Qwen3.6 producía una divergencia de 30 veces respecto a fp32. Los expertos se rotan con matriz de Hadamard y signos aleatorios antes de aplicar INT4 asimétrico por filas (KL 0,077 frente a 0,154 con INT4 simétrico por filas), y gate/up se ajustan con GPTQ. DeltaNet y el experto compartido usan INT4 con rotación y GPTQ con escalas de 128, calibrado con unos 4.000 tokens de texto. No se dispone de información sobre el dataset de entrenamiento original ni sobre el proceso de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto conversacional en japonés e inglés.
- Comprensión de imágenes: el ViT de Qwen4 (27 capas, misma estructura que Qwen3.6) procesa entradas de 512×512 píxeles y genera 256 tokens visuales en la NPU.
- Razonamiento multi-paso y conversaciones multi-turno.
- Tool calling / function calling: validado con 9 de 9 llamadas correctas en pruebas con dos herramientas, en japonés e inglés, con y sin modo de pensamiento, en NPU 3720, Panther Lake y Lunar Lake.
- Decodificación especulativa mediante la capa MTP: acierta el siguiente token en ~85% en código, ~70% en inglés y ~60% en japonés, verificando dos tokens por cómputo de NPU.
- Modo de pensamiento (thinking) disponible, según las pruebas de tool calling que distinguen "sin pensamiento / low / con pensamiento".
- API compatible con OpenAI en `http://localhost:8000/v1`.

## Casos de uso

- Asistente conversacional local sin GPU: el modelo se ejecuta íntegramente en la NPU de un Core Ultra, con ~23 GB de memoria de trabajo en Arrow Lake y 13-15 tok/s en Panther Lake, adecuado para portátiles sin tarjeta gráfica dedicada.
- Automatización de atención al cliente en japonés e inglés: el soporte multi-turno y la ventana de contexto con consumo de ~10 MB por 1K tokens permiten conversaciones largas en equipos con 24-64 GB de RAM.
- Procesamiento de documentos con imágenes: el encoder visual integrado permite extraer información de capturas, formularios o diagramas de 512×512 directamente en la NPU, sin enviar datos a la nube.
- Integración en pipelines de desarrollo con tool calling: la tasa de acierto 9/9 en llamadas a funciones y su compatibilidad con la API de OpenAI permiten usarlo como backend local en herramientas de CI/CD o asistentes de código.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local sobre NPU con Apache 2.0, es apto para organizaciones que no pueden enviar datos a servicios externos.
- Prototipado de agentes multi-paso: la capa MTP y el modo de pensamiento permiten razonamiento encadenado con latencia reducida en Panther Lake (hasta +19% de generación con MTP activo).
- Evaluación de modelos multimodales en hardware Intel: útil para investigadores que quieran medir el comportamiento de un MoE de 35B en NPU sin infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de rendimiento medidos por el autor son los siguientes:

| Métrica | NPU 3720 (Arrow Lake) | NPU 5010 (Panther Lake, 64 GB) | NPU 4000 (Lunar Lake, 16 GB) |
|---|---|---|---|
| Generación (chat) | ~5,4 tok/s | ~13-15 tok/s (con MTP) | ~7-8,5 tok/s (expertos desde SSD) |
| Prompt de 2.000 tokens | ~34 s (~60 tok/s) | ~15,5 s (~130 tok/s) | ~77 s (~26 tok/s) |
| KL frente a fp32 | 0,096 | 0,090 | 0,091 |
| Memoria de trabajo | ~23 GB | ~23-26 GB | ~6 GB (4 GB de expertos en memoria) |
| Compilación inicial NPU | ~50 min | ~25 min | ~8-13 min |

La coincidencia del primer candidato es del 89-90% y la precisión en prompts con definiciones de herramientas es unas 10 veces más sensible a la cuantización que el texto plano.

## Requisitos de hardware

- NPU Intel integrada en Core Ultra (Meteor Lake, Arrow Lake, Lunar Lake, Panther Lake); no requiere GPU dedicada.
- Memoria de trabajo: ~23 GB en Arrow Lake, ~23-26 GB en Panther Lake, ~6 GB en Lunar Lake con 16 GB de RAM (expertos leídos desde SSD).
- Crecimiento de memoria: ~10 MB por cada 1K tokens de contexto.
- Almacenamiento: descarga de ~31 GB (11,5 GB corresponden a la tabla de n-gramas).
- Sistemas operativos: Windows 11 o Ubuntu.
- Motor: onw 3.8.0 o superior; primera compilación para NPU entre 8 y 50 minutos según plataforma; arranques posteriores en decenas de segundos.
- Despliegue: ventana de onw, servidor OpenAI-compatible en `localhost:8000/v1`, o cliente Python con el SDK de OpenAI.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que los pesos son grafos OpenVINO específicos de NPU.
- Existe una variante alternativa `Qwen4-35B-A3B-nf4-onw` con DeltaNet y experto compartido en NF4, algo más rápida y precisa en Lunar Lake y posteriores.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-onw | 35B | ~3B | No disponible (QSA >2.048) | Apache 2.0 | NPU Intel Core Ultra |
| Qwen/Qwen4-35B-A3B (base) | 35B | ~3B | No disponible | Apache 2.0 | GPU (fp32/bf16) |
| Qwen4-35B-A3B-nf4-onw | 35B | ~3B | No disponible | Apache 2.0 | NPU Intel (Lunar Lake+) |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo se ejecuta sobre NPU Intel con el motor onw; no es portable a GPU, CPU genérica ni otros runtimes.
- Idiomas declarados limitados a japonés e inglés; el rendimiento en castellano no está verificado.
- Mayor sensibilidad a la cuantización en prompts con definiciones de herramientas (unas 10 veces más que el texto), lo que puede degradar el tool calling en producción.
- El contexto efectivo no está documentado; más allá de 2.048 tokens la atención es aproximada (QSA), con posible pérdida de precisión en contextos largos.
- La decodificación MTP está desactivada en NPU 3720 y cuando los expertos se leen desde SSD, por lo que el rendimiento cae en esos casos.
- El modelo puede alucinar; no se han publicado evaluaciones de sesgo en la información disponible.
- La primera compilación para NPU puede tardar hasta 50 minutos, lo que afecta al despliegue inicial.
- Licencia Apache 2.0 permite uso comercial, pero los pesos derivan de Qwen/Qwen4-35B-A3B de Alibaba Cloud y la tabla n-gram proviene del GGUF de Unsloth; conviene verificar las condiciones de ambos orígenes.
- En equipos con menos de 24 GB de RAM, el prompt se procesa en bloques de 16 tokens, lo que reduce el throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryugyosoft/Qwen4-35B-A3B-onw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor onw: https://huggingface.co/ryugyosoft/onw
- Variante NF4: https://huggingface.co/ryugyosoft/Qwen4-35B-A3B-nf4-onw
- GGUF de Unsloth (origen de la tabla n-gram): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
