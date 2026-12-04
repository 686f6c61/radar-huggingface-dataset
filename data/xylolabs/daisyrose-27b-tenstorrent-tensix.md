# Xylolabs/DaisyRose-27B-Tenstorrent-Tensix

## Resumen

DaisyRose-27B-Tenstorrent-Tensix es una version cuantizada del modelo RadixArk/DaisyRose-27B, publicada por Xylolabs y optimizada especificamente para el hardware Tensix de Tenstorrent. No se trata de un modelo entrenado desde cero, sino de una distribucion de pesos cuantizados en formato block-floating-point (BFP) que encajan de forma exacta en la rejilla numerica nativa de TT-NN (`ttnn.bfloat4_b` y `ttnn.bfloat8_b`), de modo que el runtime de Tenstorrent los empaqueta sin perdida adicional por cuantizacion. El resultado es un artefacto de 22,4 GB empaquetados (frente a los 53,8 GB del repositorio completo) pensado para inferencia eficiente en aceleradores Tenstorrent.

El modelo base, DaisyRose-27B, es un transformer de 27.000 millones de parametros orientado a generacion de texto, del que no se detallan en esta ficha la composicion del dataset ni el proceso de alineacion. La relevancia de esta publicacion radica en que demuestra una ruta practica para desplegar modelos de ~27B en silicio de Tenstorrent con cuantizacion de 4 bits en las capas MLP y de 8 bits en atencion, manteniendo una fidelidad medida frente a BF16 (KL media de 0,0309 y 92,92% de coincidencia top-1).

La licencia es Apache 2.0, lo que facilita el uso comercial, y el pipeline declarado es text-generation. La informacion disponible sobre idiomas, contexto y arquitectura interna del modelo base es limitada en la model card, por lo que varios campos de especificaciones se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle interno del modelo base no disponible) |
| Parametros totales | 27.000 millones (aproximado, segun nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (`ttnn.bfloat4_b`) en MLP/expertos, BFP8 (`ttnn.bfloat8_b`) en atencion, BF16 en normas y embeddings |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con matrices cuantizadas en rejilla block-floating-point (bfloat4_b / bfloat8_b) |

## Arquitectura y entrenamiento

El modelo base es un transformer de aproximadamente 27.000 millones de parametros. La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, por lo que estos datos deben considerarse no disponibles.

La innovacion tecnica de esta publicacion reside en el proceso de cuantizacion post-entrenamiento. Se aplica GPTQ con estimador OBS basado en Hessiano y descenso por coordenadas (coordinate descent) para calibrar los pesos, de forma que las matrices lineales cuantizadas caen exactamente sobre la rejilla de `ttnn.bfloat4_b` o `ttnn.bfloat8_b`. Esto evita la doble cuantizacion: TT-NN no necesita recuantizar al cargar, y por tanto no se anade perdida mas alla de la introducida por el propio GPTQ. La estrategia es mixta: 4 bits para las capas MLP (donde el impacto en calidad es menor) y 8 bits para la atencion (mas sensible), manteniendo normas y embeddings en BF16. Las herramientas de calibracion y ejecucion son tensix-bfp-gptq y tensix-runner, ambos repositorios de Xylolabs.

## Capacidades

- Generacion de texto autoregresiva, segun el pipeline declarado (text-generation).
- Razonamiento y conocimiento general heredados del modelo base DaisyRose-27B (no se detallan capacidades especificas en la model card).
- Capacidades de codigo y matematicas: no documentadas explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion nativa en aceleradores Tenstorrent Tensix mediante TT-NN, con pesos preempaquetados para evitar recuantizacion.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso principal. Cargar la carpeta `bfp4/` directamente en TT-NN permite ejecutar un modelo de 27B en hardware Tensix con pesos ya adaptados a la rejilla bfloat4_b/bfloat8_b, reduciendo el coste de memoria y evitando perdida de cuantizacion adicional en el runtime.
- Servicio de generacion de texto en produccion sobre silicio Tenstorrent: el formato empaquetado de 22,4 GB facilita el aprovisionamiento de instancias de inferencia con menor huella de memoria que BF16 (53,8 GB), adecuado para entornos con memoria limitada en el acelerador.
- Evaluacion de calidad de cuantizacion: investigadores pueden usar la metrica KL frente a BF16 (0,0309) y top-1 (92,92%) como referencia para comparar estrategias de cuantizacion BFP en otros modelos.
- Integracion en pipelines de transformers: la model card indica que las carpetas pueden cargarse tambien con `transformers`, lo que permite usar el modelo en flujos de prototipado estandar antes de migrar a TT-NN.
- Fine-tuning o adaptacion posterior: al publicarse como safetensors con licencia Apache 2.0, es viable partir de estos pesos para experimentos de adaptacion, aunque la cuantizacion de 4 bits limita la calidad de un reentrenamiento directo.
- Investigacion en eficiencia de hardware: sirve como banco de pruebas para medir rendimiento y fidelidad de GPTQ con descenso por coordenadas en aceleradores no-GPU.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano empaquetado (`bfp4/`) | 22,415 GB |
| KL media frente a BF16 | 0,030907 |
| Coincidencia top-1 frente a BF16 | 92,92% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son las metricas de fidelidad de cuantizacion frente al modelo en BF16.

## Requisitos de hardware

- VRAM/memoria del acelerador: aproximadamente 22,4 GB para los pesos empaquetados en `bfp4/`; el repositorio completo ocupa 53,8 GB.
- Hardware objetivo: aceleradores Tenstorrent con nucleos Tensix (por ejemplo, familia Grayskull o Wormhole, segun soporte de TT-NN para bfloat4_b/bfloat8_b), ya que los pesos estan preempaquetados para esa rejilla.
- GPU convencionales: no es el destino principal; la carga con `transformers` es posible pero no aprovecha el empaquetado BFP nativo.
- Consumer GPU: no disponible; no se documenta un ajuste a GPUs de consumo como RTX 4090.
- Opciones de despliegue: TT-NN mediante tensix-runner; `transformers` para carga generica; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DaisyRose-27B-Tenstorrent-Tensix | ~27B | no disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face |
| RadixArk/DaisyRose-27B (base) | ~27B | no disponible | BF16 | no disponible | Hugging Face |
| Otros modelos de ~27B (p. ej. Gemma 2 27B, Qwen2.5 32B) | 27-32B | 8K-128K | BF16/INT4/GGUF | licencias variadas | Hugging Face |

La comparativa con modelos de tamano similar es aproximada: la model card no aporta datos de contexto ni de rendimiento del modelo base, por lo que no es posible establecer una comparacion cuantitativa rigurosa. La diferencia clave frente a alternativas es el empaquetado especifico para Tenstorrent, que no ofrecen los modelos genericos.

## Limitaciones y advertencias

- Perdida de calidad por cuantizacion: aunque la KL media es baja (0,0309), el 7,08% de discrepancias top-1 frente a BF16 puede ser relevante en tareas sensibles.
- Sesgos: no documentados en la model card; se heredan los del modelo base, desconocidos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; inherente a modelos de generacion de texto.
- Idiomas: no se declaran idiomas soportados, lo que impide garantizar cobertura multilingue.
- Contexto: no se especifica la longitud de contexto, lo que limita la planificacion de despliegues con ventanas largas.
- Dependencia de hardware: el formato BFP esta pensado para TT-NN; fuera de Tenstorrent se pierde la ventaja de empaquetado y puede requerir conversion.
- Madurez: el modelo se publico el 2026-12-03 con 0 descargas y 0 likes; no hay evidencia de uso en produccion ni validacion externa.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base RadixArk/DaisyRose-27B, cuya licencia no se detalla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/DaisyRose-27B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Assets de Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
