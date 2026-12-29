# Xylolabs/Mistral-7B-Instruct-v0.3-Mobilint-ARIES

## Resumen
Mistral-7B-Instruct-v0.3-Mobilint-ARIES es un build cuantizado y empaquetado del modelo instructivo Mistral 7B v0.3 de Mistral AI, preparado por Xylolabs para ejecutarse en la NPU Mobilint ARIES (MLA100). El paquete emplea un formato propio `.mxqpack` con pesos en 8 bits, activaciones en 16 bits y salidas en 16 bits, lo que reduce el peso total a 7,45 GB y el uso de DRAM de la NPU a 6,67 GiB.

Su relevancia es acotada pero practica: demuestra la ruta de despliegue de un LLM de 7B sobre aceleracion NPU en lugar de GPU, mediante el runtime `mblt-open-runtime` y el driver `aries-open-driver` en Linux x86-64. El autor reporta 7,95 tok/s de decodificacion, 961 ms hasta el primer token y 23,3 W de consumo durante la decodificacion.

No es un modelo nuevo: hereda la arquitectura y los pesos del Mistral-7B-Instruct-v0.3 original. Lo relevante del artefacto es la cuantizacion especifica y el empaquetado para ARIES, no un entrenamiento adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Mistral-7B-Instruct-v0.3) |
| Parametros totales | 7B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | cuantizacion de pesos W8A16O16 (8 bits pesos, 16 bits activaciones) sobre el modelo base; el repo contiene un paquete `.mxqpack` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (formato propietario para NPU Mobilint ARIES), no safetensors ni GGUF |
| Tamano del repo | 7,4 GB |
| Hardware objetivo | NPU Mobilint ARIES (MLA100) |
| Requisitos de runtime | `aries-open-driver` >= v0.2.0 y `aries-rt` de `mblt-open-runtime` >= v0.7.1, Linux x86-64 |

## Arquitectura y entrenamiento
El modelo base es Mistral 7B Instruct v0.3, un transformer denso de 7.000 millones de parametros. Este repositorio no ejecuta un nuevo entrenamiento: aplica una cuantizacion W8A16 con la transformada Hadamard que aparece en el nombre del fichero (`had_global8`) y empaqueta el resultado en un `.mxqpack` especifico para la NPU Mobilint ARIES (MLA100). La cuantizacion reduce el peso a 7,45 GB frente al original en FP16/BF16.

Los detalles del entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se han detallado en la informacion disponible de este repositorio; corresponden a la model card de mistralai/Mistral-7B-Instruct-v0.3. La innovacion tecnica destacable de este artefacto es el soporte de ejecucion nativo en NPU con cuantizacion W8A16 que preserva la fidelidad del modelo original: el autor reporta una divergencia KL de 0,0013 en WikiText-2 y 0,0008 en chat frente al FP32.

## Capacidades
- Generacion de texto conversacional con el formato de chat de Mistral (`[INST] ... [/INST]`).
- Razonamiento, escritura, generacion de codigo y matematicas heredadas del modelo base.
- Soporte de tool calling y function calling segun lo documentado por Mistral para la v0.3.
- Capacidades multilingues heredadas del modelo base; la lista exacta de idiomas no se proporciona en este repo.
- Modo instruct con prompts estructurados; no se documenta un modo "thinking" ni etiquetas think en esta ficha.
- No incluye vision ni audio: el pipeline declarado es text-generation.
- Ejecucion sobre NPU ARIES con el runtime oficial de Xylolabs.

## Casos de uso
- Inferencia de chat en entornos sin GPU: el modelo se ejecuta sobre una NPU Mobilint ARIES, lo que permite desplegar un LLM de 7B en estaciones de trabajo x86-64 sin tarjeta grafica dedicada, con un consumo de 23,3 W en decodificacion.
- Automatizacion de tareas de redaccion y resumen: usando el formato `[INST]`, se puede integrar en pipelines que generen resumenes o borradores a partir de prompts cortos y medianos.
- Asistencia de codigo en local: el modelo hereda la capacidad de generacion de codigo del Mistral-7B-Instruct-v0.3, y su ejecucion en NPU permite un asistente embebido en la maquina del desarrollador sin enviar codigo a servicios externos.
- Prototipado con tool calling: al mantener el soporte de function calling del modelo base, se puede usar en flujos de agentes sencillos que invoquen herramientas locales.
- Evaluacion de despliegue en NPU: este paquete sirve como referencia para comparar latencia (961 ms hasta el primer token, 7,95 tok/s de decodificacion) y fidelidad numerica (KL 0,0013) frente a alternativas en GPU.
- Investigacion de cuantizacion: la combinacion W8A16 con transformada Hadamard es un caso de estudio reproducible para medir el impacto de la cuantizacion en la precision del modelo (Top-1 97,3% WikiText-2 y 98,8% chat segun el autor).

## Benchmarks y rendimiento
Los unicos datos publicados en el repositorio son de fidelidad y rendimiento del paquete frente al FP32 original:

| Metrica | Valor |
|---|---|
| Tamano del fichero | 7,45 GB |
| DRAM de la NPU | 6,67 GiB |
| KL divergencia WikiText-2 / chat | 0,0013 / 0,0008 (menor es mejor) |
| Top-1 WikiText-2 / chat | 97,3% / 98,8% |
| Velocidad de decodificacion | 7,95 tok/s |
| Primer token | 961 ms |
| Consumo en decodificacion | 23,3 W |

Condiciones: KL medida frente al original FP32 en 256 tokens; velocidad medida con 128 tokens de prompt y 512 tokens generados, con la tarjeta en un dock USB4. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- NPU Mobilint ARIES (MLA100) obligatoria para ejecutar el `.mxqpack`; no hay ruta de ejecucion documentada en GPU convencional.
- Memoria: 6,67 GiB de DRAM de la NPU segun el autor; tamano en disco de 7,45 GB.
- GPU recomendadas: no aplica; el artefacto esta disenado para NPU, no para CUDA ni ROCm.
- Cabe en consumer GPU: no, porque el formato `.mxqpack` no es compatible con llama.cpp, vLLM ni Ollama.
- Opciones de despliegue: `aries-rt` (subcomando `pack-llm`) de `mblt-open-runtime` >= v0.7.1, sobre Linux x86-64, con `aries-open-driver` >= v0.2.0.
- Latencia y throughput: 961 ms al primer token y 7,95 tok/s de decodificacion en las condiciones descritas.
- Consumo: 23,3 W durante la decodificacion, con la tarjeta en un dock USB4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento frente a FP32 | Licencia | Formato | Hardware |
|---|---|---|---|---|---|---|
| Mistral-7B-Instruct-v0.3-Mobilint-ARIES (este) | 7B | no disponible en este repo | KL 0,0013, Top-1 97,3% | Apache 2.0 | `.mxqpack` | NPU ARIES (MLA100) |
| mistralai/Mistral-7B-Instruct-v0.3 | 7B | 32K segun model card publica del modelo base | referencia | Apache 2.0 | safetensors | GPU/CPU |
| Otros paquetes Mistral-7B cuantizados (GGUF, AWQ, GPTQ) | 7B | segun build | no disponible | segun build | GGUF / safetensors | GPU/CPU |
| Alternativas de 7B sobre NPU | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a mostrar que este artefacto es una variante especializada del modelo base; no se dispone de datos de otros paquetes para NPU ARIES.

## Limitaciones y advertencias
- El formato `.mxqpack` no es interoperable: solo se ejecuta con el runtime y el driver de Xylolabs, y solo en Linux x86-64 con hardware Mobilint ARIES.
- La model card no documenta la longitud de contexto efectiva del paquete cuantizado; no asuma la de 32K del modelo base sin verificar el runtime.
- No se especifican los idiomas soportados en este repositorio; conviene validar la calidad en espanol si el uso previsto lo requiere.
- Al ser un modelo instruct de 7B, existe riesgo de alucinacion, sesgos y errores en matematicas y codigo; los resultados de KL y Top-1 miden fidelidad numerica, no calidad linguistica.
- El proyecto es una iniciativa comunitaria independiente: no esta afiliado ni respaldado por Mobilint, y "Mobilint" y "ARIES" son marcas registradas de Mobilint, Inc.
- El paquete tiene 0 descargas y 0 likes, con fecha de creacion en 2026-12-29; es un artefacto muy reciente y de validacion limitada en produccion.
- El consumo de 23,3 W corresponde solo a decodificacion con la tarjeta en un dock USB4; el consumo total del sistema no esta documentado.
- La licencia Apache 2.0 permite uso comercial, promotas y modificaciones, pero el hardware y el runtime asociados tienen sus propias condiciones (driver y runtime de Xylolabs) que deben revisarse.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-Mobilint-ARIES
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Repositorio del driver: https://github.com/XylolabsInc/aries-open-driver
- Repositorio del runtime: https://github.com/XylolabsInc/mblt-open-runtime
- Repositorio de cuantizacion (tensix-bfp-gptq, referenciado en los assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficheros adicionales citados en la model card: `BENCHMARKS.md`, `accuracy-by-size.csv`, `MANIFEST`, `NOTICE` (disponibles en el repositorio de Hugging Face)
