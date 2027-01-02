# Xylolabs/Qwen3.5-9B-Base-EXL3-7.0bpw

## Resumen

Qwen3.5-9B-Base-EXL3-7.0bpw es una cuantizacion EXL3 de 7,0 bits por peso (bpw) del modelo Qwen/Qwen3.5-9B-Base, publicada por Xylolabs y distribuida en formato safetensors compatible con la libreria exllamav3. El modelo base es un transformer denso de Qwen con unos 4.777 millones de parametros por tensor segun los metadatos del Hub, y la cuantizacion reduce el checkpoint a 9,554 GB en dos ficheros safetensors.

La relevancia de esta ficha es de caracter practico: permite ejecutar el modelo base de Qwen3.5-9B en GPUs de gama alta y muy alta con una perdida de fidelidad medida respecto a BF16 muy baja (KL medio de 0,000405 y 98,86 % de acuerdo top-1 en los conjuntos evaluados), lo que lo hace util para despliegues on-premise con TabbyAPI y ExLlamaV3 sin renunciar a la precision del modelo original.

La informacion disponible es limitada: la model card solo documenta el proceso de cuantizacion, el procedimiento de ejecucion y las metricas de fidelidad de la cuantizacion; no se publican datos de entrenamiento, capacidades detalladas ni benchmarks de tareas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.5-9B-Base; detalles de arquitectura no disponibles) |
| Parametros totales | 4.776.971.648 segun metadatos del Hub (tamano del repo: 9,6 GB) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 7,0 bpw; capas de vision elegibles a 6 bpw |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (exllamav3), dos ficheros: `model-00001-of-00002.safetensors` y `model-00002-of-00002.safetensors` |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantizacion post-entrenamiento, no a un modelo entrenado desde cero. El checkpoint deriva de Qwen/Qwen3.5-9B-Base (revision `68c46c4b3498877f3ef123c856ecfde50c39f404`) y se genera con ExLlamaV3 en formato EXL3 a 7,0 bits por peso, con 6 bpw aplicados a las capas de vision consideradas elegibles. El resultado se empaqueta en dos ficheros safetensors con un total de 9,554196 GB.

No se dispone de informacion sobre el corpus de entrenamiento del modelo base, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas del modelo base (atencion lineal, decodificacion especulativa u otras) en la informacion proporcionada. La unica innovacion descrita es la propia metodologia de cuantizacion EXL3 y su evaluacion de fidelidad frente a BF16.

## Capacidades

- Generacion de texto conversacional y de tareas generales de lenguaje (pipeline `text-generation`, etiquetado como `conversational`).
- La model card menciona capas de vision, lo que sugiere soporte multimodal heredado del modelo base, aunque no se detallan las tareas concretas de vision.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (no se listan idiomas en los metadatos).
- Capacidad de modo pensamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue on-premise con TabbyAPI: el checkpoint se carga en el directorio `models` de TabbyAPI y se lanza con `./start.sh --model-name Qwen3.5-9B-Base-EXL3-7.0bpw`. Es el flujo documentado por el autor y el uso principal de este artefacto.
- Inferencia con ExLlamaV3 en GPUs NVIDIA: al estar optimizado para exllamav3 y evaluado en H200, es adecuado para servicios de generacion de texto en entornos con GPU de datacenter.
- Evaluacion de fidelidad de cuantizacion: el checkpoint incluye metricas KL y acuerdo top-1 medibles con 80 ventanas de WikiText-2, 40 de chat y 40 held-out, util como referencia para equipos que comparan esquemas de cuantizacion.
- Prototipos de asistentes conversacionales: el pipeline es text-generation con etiqueta conversational y la cuantizacion conserva 98,86 % de acuerdo top-1 con BF16, lo que permite iterar en prototipos sin infraestructura de precision completa.
- Integracion de vision con cuantizacion mixta: las capas de vision se cuantizan a 6 bpw, lo que permite experimentar con tareas multimodales sobre el checkpoint reducido; las tareas concretas no estan documentadas.
- Investigacion de cuantizacion en 7 bits: el par de ficheros safetensors de 9,554 GB y las metricas KL publicadas permiten reproducir comparativas entre 6, 7 y 8 bpw sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica unicamente metricas de fidelidad de la cuantizacion frente a BF16, medidas con ExLlamaV3 1.7.5 sobre NVIDIA H200:

| Metrica | Valor |
|---|---:|
| Tamano del checkpoint | 9,554196 GB |
| KL WikiText-2 (80 ventanas) | 0,000327800 |
| KL chat (40 ventanas) | 0,000448638 |
| KL held-out (40 ventanas) | 0,000439963 |
| KL medio | 0,000405467 |
| Acuerdo top-1 medio | 98,8631 % |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 9,6 GB para los pesos en 7,0 bpw, mas el espacio para cache KV y activaciones (no documentado en la informacion proporcionada).
- GPU recomendadas: NVIDIA H200 es la GPU empleada por el autor para la evaluacion; por tamano del checkpoint, tambien encaja en A100 y H100 de 40/80 GB.
- Compatibilidad con GPU de consumo: el tamano de pesos (9,6 GB) permitiria cargar en GPUs de consumo con 24 GB o mas (por ejemplo, RTX 4090), aunque no se documenta soporte verificado en esta informacion.
- Opciones de despliegue: TabbyAPI con ExLlamaV3 es la via documentada por el autor; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponibles. No se publican mediciones de velocidad en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Base-EXL3-7.0bpw | 4.776.971.648 (metadatos Hub) | No disponible | EXL3 7,0 bpw | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.5-9B-Base (modelo base) | No disponible | No disponible | BF16 sin cuantizar | Apache-2.0 (heredada) | Referenciado en la model card (revision `68c46c4b34`) |

No hay en la informacion proporcionada datos de otros modelos comparables de la misma categoria, ni resultados de benchmarks de tareas que permitan comparar rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; al ser una cuantizacion del modelo base Qwen3.5-9B-Base, heredaria los sesgos de este, pero no estan descritos.
- Riesgo de alucinacion: no se documenta; al tratarse de un checkpoint cuantizado a 7,0 bpw con KL medio de 0,000405 frente a BF16, la fidelidad es alta pero no identica al modelo en precision completa.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en los metadatos.
- Restricciones de licencia: Apache-2.0, con aviso de copyright de Jiyong Youn (hletrd) y Xylolabs Inc. (2026); se debe conservar el fichero LICENSE y el NOTICE.
- Caveat de produccion: el formato EXL3 solo es consumible por exllamav3 (TabbyAPI), por lo que no es portable a otros motores de inferencia sin reconvertir el modelo.
- Capas de vision a 6 bpw: la cuantizacion mixta implica que esas capas tienen una precision inferior a las 7,0 bpw del resto, con el consiguiente impacto potencial en tareas multimodales.
- Madurez del artefacto: el repositorio presenta 0 descargas y 0 likes en los metadatos, y el tipo de tarea de vision no esta detallado, por lo que conviene validar el comportamiento en el caso de uso concreto antes de llevarlo a produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-EXL3-7.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base/tree/68c46c4b3498877f3ef123c856ecfde50c39f404
- TabbyAPI (repositorio): https://github.com/theroyallab/tabbyAPI
- Repositorio de assets de Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Detalles de benchmarks (referenciado en la model card): BENCHMARKS.md
- Datos de precision por tamano (referenciado en la model card): accuracy-by-size.csv
