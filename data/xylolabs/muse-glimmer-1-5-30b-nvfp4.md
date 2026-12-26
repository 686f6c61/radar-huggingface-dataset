# Xylolabs/Muse-Glimmer-1.5-30B-NVFP4

## Resumen

Muse-Glimmer-1.5-30B-NVFP4 es una cuantizacion en precision mixta NVFP4 del modelo multimodal Muse Glimmer 1.5 de 30B de Meta Superintelligence Labs, publicada por Xylolabs en diciembre de 2026. El modelo base es un transformer causal denso con un encoder de percepcion dedicado, disenado para flujos agente y programacion, con soporte nativo de entradas de imagen y video y capacidad de contexto largo (se anuncia soporte de 1M+ tokens en el modelo base).

La cuantizacion emplea el formato ModelOpt de NVIDIA con tamano de bloque 16: las capas MLP del modulo de texto usan W4A4 NVFP4 y las capas de atencion y salida usan W4A16 NVFP4. El embedding y el encoder de vision se mantienen en BF16 porque vLLM no puede cargarlos en el layout de 4 y 8 bits del archivo NVFP4 original de Meta.

Su relevancia esta en el despliegue local: reduce el checkpoint a 21,45 GB con perdidas de precision medidas (KL medio de 0,037 en la variante W4A16 y 0,067 en W4A4 frente a BF16), permitiendo servir un modelo de ~30B con soporte de tool calling y razonamiento en una unica NVIDIA DGX Spark mediante vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con encoder de percepcion (vision) |
| Parametros totales | ~29,6B (incluye encoder de vision) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1M+ tokens en el modelo base; 32.768 configurados en el ejemplo de arranque con vLLM |
| Tipos de cuantizacion | NVFP4 (ModelOpt, bloque de 16); W4A4 en MLP de texto, W4A16 en atencion y salida; embedding y encoder de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (layout ModelOpt NVFP4) |

Datos arquitectonicos del modelo base: dimension oculta 6656, 52 capas, patron de atencion [Local, Local, Local, Global] repetido, ventana deslizante de 2048, atencion con gate, 32 cabezas Q y 2 KV (GQA 16:1), dimension de cabeza 128, FFN SwiGLU.

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de 52 capas con dimension oculta 6656 y FFN SwiGLU, combinado con un encoder de percepcion para entrada multimodal. La atencion alterna bloques locales con ventana deslizante de 2048 con bloques globales en un patron de cuatro capas repetido, lo que reduce el coste de atencion en contextos muy largos. Usa GQA con ratio 16:1 (32 cabezas de consulta por 2 de clave-valor) y atencion con gate. El modelo se entreno con datos de contexto extendido para soportar secuencias de mas de un millon de tokens, y emplea destilacion con conciencia de cuantizacion y decodificacion especulativa para acelerar la inferencia local.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. Tampoco se detalla el esquema de entrenamiento del encoder de percepcion. La cuantizacion NVFP4 de Xylolabs se realizo con ModelOpt (bloque de 16) y se evalua con divergencia KL y acuerdo top-1 frente a BF16 sobre ventanas de 512 tokens; en la ultima actualizacion (2026-12-22) el embedding y el encoder de vision pasaron a BF16 y las capas que vLLM fusiona comparten una unica escala.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional.
- Programacion y tareas de codigo en contexto de agente.
- Razonamiento agente multi-paso con trazas de razonamiento mas cortas y secuencias de tool call mas concisas que la version 1.0.
- Soporte de tool calling / function calling mediante parser `muse_glimmer` en vLLM con `--enable-auto-tool-choice`.
- Parser de razonamiento dedicado (`--reasoning-parser muse_glimmer`), es decir, etiquetas think gestionadas por el motor.
- Entrada multimodal nativa de imagen y video a traves del encoder de percepcion (pipeline `image-text-to-text`).
- Manejo de contexto largo: soporte de 1M+ tokens en el modelo base, reforzado con entrenamiento en contexto extendido.
- Decodificacion especulativa soportada para acelerar la inferencia local.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de programacion en IDE o terminal: el modelo puede mantener sesiones largas sobre un repositorio completo gracias a su ventana de contexto extendida, y emitir tool calls para editar archivos, ejecutar tests o consultar documentacion.
- Agentes autonomas de multiples pasos: con tool calling nativo y trazas de razonamiento concisas, es adecuado para pipelines que encadenan busqueda, ejecucion de comandos y verificacion de resultados con menor coste computacional por paso.
- Despliegue local en hardware de borde o estacion de trabajo: el checkpoint NVFP4 de 21,45 GB cabe en una DGX Spark con una sola GPU, lo que permite ejecutar un modelo de 30B en entornos sin acceso a la nube y con requisitos de privacidad.
- Analisis de imagenes y video en flujos de trabajo tecnicos: la entrada multimodal permite describir capturas de pantalla de errores, diagramas de arquitectura o grabaciones de interfaz dentro de una conversacion de depuracion.
- Revision y generacion de codigo en CI/CD: integrado via API compatible con OpenAI de vLLM, puede analizar diffs, generar parches y ejecutar comprobaciones con llamadas a herramientas antes de fusionar.
- Atencion tecnica especializada sobre documentacion extensa: con 1M+ tokens en el modelo base, es viable cargar manuales, especificaciones o registros de incidencias completos y responder preguntas con contexto amplio.
- Prototipado de agentes multimodales en investigacion: al ser Apache-2.0 y estar disponible en formato abierto, sirve como base para experimentar con razonamiento, tool use y percepcion visual sin restricciones de licencia.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente a BF16, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K, etc.), que no estan disponibles en la informacion proporcionada. KL divergence y acuerdo top-1 frente a BF16 sobre 80 ventanas de WikiText-2, 39 de chat y 40 reservadas, de 512 tokens, usando las escalas de peso que aplica vLLM:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 21,45 GB | 0,02527 | 0,05781 | 0,02778 | 0,03695 | 93,20% | 7/7 (BF16 7/7) |
| Xylolabs NVFP4 (W4A4) | 21,45 GB | 0,05326 | 0,09120 | 0,05533 | 0,06659 | 90,39% | 7/7 (BF16 7/7) |

Perplejidad servida en vLLM sobre NVIDIA DGX Spark:

| Configuracion | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4 | pesos y activaciones | 10,4 | 12,0 |
| BF16 | - | 10,1 | 11,7 |

## Requisitos de hardware

- El checkpoint ocupa 21,45 GB en disco (tamano del repo: 21,5 GB), lo que marca el minimo de memoria de pesos en inferencia NVFP4.
- En el ejemplo oficial se sirve en una unica NVIDIA DGX Spark con `--gpu-memory-utilization 0.8`, dejando memoria a la CPU, que en ese equipo es compartida con la GPU. Para GPUs con memoria propia la opcion puede omitirse.
- Requiere una GPU con soporte de NVFP4 (generacion Blackwell o posterior); en arquitecturas anteriores no es aplicable esta cuantizacion.
- Compatible con vLLM a partir de la version 0.35.0rc1.dev1031, con `--quantization modelopt`.
- El embedding y el encoder de vision en BF16 anaden memoria adicional sobre los 21,45 GB del checkpoint.
- Latencia y throughput no disponibles; la model card solo indica que la decodificacion especulativa acelera la inferencia local en hardware de consumo soportado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---:|---|---|---|---|
| Xylolabs Muse-Glimmer-1.5-30B-NVFP4 | ~29,6B densos | 1M+ en base; 32.768 en el ejemplo vLLM | NVFP4 W4A4/W4A16, bloque 16 | Apache-2.0 | 21,45 GB; multimodal imagen y video; tool calling |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | ~29,6B densos | 1M+ | BF16 | Apache-2.0 | Version de precision completa del mismo modelo base; mayor memoria |
| Muse Glimmer 1.0 | no disponible | no disponible | no disponible | Apache-2.0 | Version anterior; la 1.5 mejora agentes, codigo y contexto largo sin aumentar tamano |

No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: KL medio de 0,037 (W4A16) y 0,067 (W4A4), con acuerdo top-1 del 93,20% y 90,39% respectivamente frente a BF16. En tareas sensibles a precision conviene validar frente a la version BF16.
- El archivo NVFP4 original de Meta no puede cargarse en vLLM; este checkpoint es una alternativa de Xylolabs y no un reempaquetado oficial.
- Requiere GPU con soporte NVFP4 y una version concreta de vLLM (0.35.0rc1.dev1031 en el ejemplo), lo que limita el despliegue en entornos con versiones antiguas.
- El soporte nativo de Muse Glimmer 1.5 aun no ha llegado a los motores upstream segun la guia temporal de Meta; algunas funciones pueden depender de parches o forks.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion ni evaluaciones de fidelidad factual.
- Sesgos conocidos e idiomas soportados: no disponibles en la informacion proporcionada.
- Restricciones de licencia: los pesos originales son Apache-2.0, pero el repositorio incluye un USAGE_POLICY.md adicional que debe revisarse antes de uso comercial; los checkpoints cuantizados llevan copyright de Jiyong Youn y Xylolabs Inc.
- El recuento de parametros no esta verificado, por lo que no conviene inferir el tamano de pesos ni la VRAM exclusivamente a partir de el.
- La logica de ventana deslizante de 2048 con capas globales puede degradar la recuperacion de informacion en contextos muy largos; el ejemplo de arranque limita a 32.768 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-NVFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/muse-glimmer-1.5-30b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-NVFP4/blob/main/BENCHMARKS.md
- Datos CSV de precision por tamano: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-NVFP4/blob/main/accuracy-by-size.csv
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Papers referenciados en las etiquetas (identificados por ID arXiv, no verificados): arXiv:2504.13181 y arXiv:2609.19969
