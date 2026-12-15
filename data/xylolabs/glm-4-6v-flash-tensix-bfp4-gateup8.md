# Xylolabs/GLM-4.6V-Flash-Tensix-BFP4-GateUp8

## Resumen

GLM-4.6V-Flash-Tensix-BFP4-GateUp8 es una cuantizacion especifica para hardware Tenstorrent Tensix del modelo multimodal zai-org/GLM-4.6V-Flash, publicada por Xylolabs. No se trata de un modelo nuevo, sino de un empaquetado de los pesos del decodificador de texto y de la cabeza LM en formato block floating point (bfloat4_b y bfloat8_b) con tiles propios de Tensix, pensado para ejecutarse con la herramienta tensix-runner sobre chips Tenstorrent Blackhole y Wormhole.

El repositorio ocupa 9,4 GB e incluye unicamente la ruta de texto del modelo base: el codificador de vision se ha omitido, por lo que la inferencia se limita a generacion de texto a partir de texto, pese a que el pipeline declarado sea image-text-to-text. La cuantizacion combina bfloat4_b en atencion y MLP down, bfloat8_b en MLP gate/up y bf16 en el resto, con una perdida de calidad medida de KL 0,02167 y un Top-1 del 92,8 % sobre 16.256 posiciones de WikiText-2 y Wikipedia en coreano.

Es relevante porque demuestra la viabilidad de servir un modelo de la familia GLM-4.6V en aceleradores Tenstorrent con un consumo medido de 50 W y una eficiencia de 3,931 J/token en Blackhole p300c, un dato poco habitual en el ecosistema open source, donde la mayoria de cuantizaciones se orientan a GPU NVIDIA o a CPU via GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal del modelo base GLM-4.6V-Flash (solo decodificador de texto y LM head en este repo) |
| Parametros totales | no disponible (el recuento del repo no esta verificado y no debe inferirse del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: bfloat4_b, bfloat8_b y bf16 (tiles Tensix); empaquetado bfp4-mix-packed |
| Idiomas soportados | zh, en |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados en tiles Tensix (bfp4-mix-packed); convertible a bf16 para Transformers |

## Arquitectura y entrenamiento

El modelo base zai-org/GLM-4.6V-Flash es un modelo multimodal de la familia GLM-4.6V con arquitectura transformer; este repositorio contiene exclusivamente los pesos del decodificador de texto y de la cabeza LM, empaquetados en tiles Tensix para su ejecucion en hardware Tenstorrent mediante tt-metal, ttnn y tt-forge. El codificador de vision del modelo original no se incluye.

La cuantizacion aplica precision mixta en block floating point: bfloat4_b en las proyecciones de atencion y en el MLP down (con bfloat8_b en las capas 0 a 2), bfloat8_b en las proyecciones gate y up del MLP, y bf16 en el resto de tensores. Segun la model card, la perdida de calidad frente al modelo original es de KL 0,02167 y Top-1 del 92,8 % evaluados sobre 16.256 posiciones en ingles y coreano (WikiText-2 y Wikipedia en coreano). No se dispone de informacion sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto en chino e ingles.
- Razonamiento y respuesta a preguntas de proposito general (la model card muestra el ejemplo "How do tides work?").
- Inferencia en hardware Tenstorrent Tensix (Blackhole y Wormhole) mediante tensix-runner.
- Ejecucion en precision mixta block floating point con paridad greedy 32/32 frente a la ruta de texto de referencia.
- Desempaquetado a bf16 para su uso con Transformers mediante la herramienta tensix_bfp.packed unpack.
- Capacidades de vision: no disponibles en este repositorio, ya que el codificador de vision se ha omitido.
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia de texto en aceleradores Tenstorrent: el modelo esta empaquetado en tiles Tensix y se ejecuta con tensix-runner sobre Blackhole o Wormhole, lo que permite desplegar un LLM de la familia GLM-4.6V en hardware no NVIDIA con un consumo medido de 50 W en Blackhole p300c.
- Evaluacion de cuantizacion block floating point: investigadores que estudian precisiones bfloat4_b y bfloat8_b pueden usar este repo como referencia reproducible, con metricas de KL y Top-1 publicadas sobre WikiText-2 y Wikipedia en coreano.
- Servicio de generacion de texto en ingles y chino: el modelo conserva el soporte de ambos idiomas del modelo base y puede atender consultas generales en un entorno de bajo consumo energetico (3,931 J/token medidos en batch 1).
- Prototipado de pipelines de inferencia en tt-metal/ttnn: el repo sirve para validar integraciones de tt-forge y tensix-runner antes de portar modelos mayores o de anadir el codificador de vision.
- Despliegue en entornos con restricciones de licencia permisiva: al heredar la licencia MIT del modelo base, puede integrarse en productos comerciales sin las restricciones habituales de otros modelos abiertos.
- Conversion y comparacion con Transformers: mediante el desempaquetado a bf16 se puede ejecutar el mismo modelo en GPU o CPU con Transformers y comparar latencias y calidad frente a la ruta Tensix.

## Benchmarks y rendimiento

La model card publica resultados de calidad de la cuantizacion y de rendimiento en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificacion eager, ttnn 0.83.0, paridad greedy 32/32 en la ruta de texto).

| Metrica | Valor |
|---|---|
| Precision | bfp4-mix-packed (bfloat4_b, bfloat8_b, bf16) |
| Tamano | 9,430 GB |
| Mean KL | 0,02167 |
| Top-1 | 92,8 % |
| Conjunto de evaluacion KL | 16.256 posiciones en ingles y coreano (WikiText-2, Wikipedia en coreano) |

| Metrica de rendimiento | Valor |
|---|---|
| Chips | 1 |
| pp512 | 3.934 tok/s |
| tg128 d0 | 11,57 tok/s |
| tg128 d4096 | 11,58 tok/s |
| Consumo | 50,0 W |
| Energia | 3,931 J/token |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en el sentido habitual, ya que el modelo esta disenado para memoria y tiles Tensix, no para VRAM de GPU. El repo ocupa 9,4 GB en disco.
- GPU recomendadas: no aplica para la ruta nativa Tensix. Para la ruta Transformers tras desempaquetar a bf16 se requiere hardware con memoria suficiente para los pesos en bf16, pero no se especifica en la informacion disponible.
- Hardware objetivo: un chip Tenstorrent Blackhole p300c (medido en TT-QuietBox 2, 180 W TDP). Tambien se mencionan Wormhole y Tensix en las etiquetas del repo.
- Cabe en consumer GPU: no disponible; la cuantizacion esta orientada a Tenstorrent, no a GPU de consumo.
- Opciones de despliegue: tensix-runner (commit fc5416c o posterior) para la ruta Tensix; Transformers tras desempaquetar a bf16 con tensix_bfp.packed unpack.
- Latencia y throughput: 3.934 tok/s en prefill (pp512) y 11,57-11,58 tok/s en generacion (tg128 a d0 y d4096) en un Blackhole p300c con batch 1, con 50 W de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/GLM-4.6V-Flash-Tensix-BFP4-GateUp8 | no disponible | no disponible | MIT | Tenstorrent Tensix (Blackhole, Wormhole) | Hugging Face, 113 descargas |
| zai-org/GLM-4.6V-Flash (base) | no disponible | no disponible | MIT | GPU/CPU genericos | Hugging Face |
| Cuantizaciones GGUF de modelos GLM-4.6V | no disponible | no disponible | MIT (heredada) | CPU y GPU de consumo | no disponible en la informacion proporcionada |

La comparativa se limita al modelo base y a la categoria de cuantizaciones; no se dispone de datos de rendimiento de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El codificador de vision se ha omitido: el modelo no puede procesar imagenes pese a que el pipeline declarado sea image-text-to-text.
- Solo soporta chino e ingles; no hay datos sobre otros idiomas.
- La cuantizacion bfloat4_b introduce perdida de calidad (KL 0,02167, Top-1 92,8 %); no se han publicado evaluaciones en tareas de razonamiento, codigo o matematicas.
- La longitud de contexto no esta documentada en la informacion disponible.
- El rendimiento medido corresponde a batch 1 y decodificacion eager; no hay datos de throughput con batching ni de latencia en produccion.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc. Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La licencia MIT se hereda del modelo base; los cambios respecto al original se listan en el archivo NOTICE y se debe citar a zai-org/GLM-4.6V-Flash.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tensix-BFP4-GateUp8
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card, ruta relativa del repo): ./BENCHMARKS.md
