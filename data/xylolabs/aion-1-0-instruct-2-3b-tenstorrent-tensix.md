# Xylolabs/Aion-1.0-Instruct-2.3B-Tenstorrent-Tensix

## Resumen

Aion-1.0-Instruct-2.3B-Tenstorrent-Tensix es una distribucion cuantizada del modelo instructivo microsoft/Aion-1.0-Instruct-2.3B, publicada por Xylolabs y optimizada especificamente para el acelerador Tensix de Tenstorrent a traves del stack TT-Metal y TT-NN. El objetivo no es ofrecer un modelo nuevo, sino entregar pesos que ya se encuentran alineados a la rejilla de block-floating-point nativa del hardware (ttnn.bfloat4_b y ttnn.bfloat8_b), de modo que TT-NN los empaquete sin una segunda perdida por cuantizacion.

El modelo base es un transformer decoder de 2.300 millones de parametros, afinado para instrucciones, con licencia MIT. La contribucion de Xylolabs reside en el proceso de calibracion: combina el estimador OBS basado en la matriz de Hessiana con descenso por coordenadas para asignar bits de forma que se minimice la divergencia respecto al modelo BF16 original.

La ficha es relevante para quienes despliegan inferencia en hardware Tenstorrent (Grayskull, Wormhole, Blackhole) y necesitan un modelo pequeno, de licencia permisiva, con pesos listos para TT-NN. Se ofrecen dos variantes con distintos compromisos de tamano y fidelidad: bfp4 (2,111 GB empaquetados, KL medio 0,0375, top-1 90,37 %) y bfp8 (2,816 GB, KL medio 0,000716, top-1 98,69 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (modelo base instructivo; detalles de atencion no disponibles) |
| Parametros totales | 2.300 millones (2,3B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b, bfloat8_b (block-floating-point), bf16 en normas y embeddings |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16 con matrices lineales en rejilla BFP4/BFP8) |

## Arquitectura y entrenamiento

El modelo base microsoft/Aion-1.0-Instruct-2.3B es un transformer decoder de 2,3B parametros afinado para seguir instrucciones. La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si se aplico RLHF o DPO; estos datos deben consultarse en la model card del modelo base.

La innovacion tecnica de esta distribucion es el pipeline de cuantizacion post-entrenamiento orientado al hardware Tensix. Cada carpeta contiene safetensors en BF16 cuyas matrices lineales han sido ajustadas para caer de forma bit-exacta en la rejilla ttnn.bfloat4_b o ttnn.bfloat8_b. La calibracion emplea el estimador OBS con matriz de Hessiana combinado con descenso por coordenadas, lo que permite reducir el error de reconstruccion frente a una cuantizacion ingenua. En la variante bfp4 las capas MLP y de expertos usan bfloat4_b mientras la atencion permanece en bfloat8_b; en bfp8 todas las capas lineales del decoder usan bfloat8_b, con normas y embeddings en bf16 en ambos casos.

## Capacidades

- Generacion de texto e instrucciones en ingles (idiomas no confirmados en la informacion disponible).
- Razonamiento y respuesta conversacional multi-turno, heredados del modelo base instructivo.
- Generacion de codigo y tareas de matematicas basicas propias de un modelo de 2,3B (sin benchmarks publicados en esta ficha).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline es text-generation.
- Modo thinking explicito: no disponible en la informacion.
- Ejecucion nativa en hardware Tenstorrent Tensix mediante TT-NN, con pesos listos para empaquetado sin cuantizacion adicional.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar la carpeta bfp8 o bfp4 con tensix-runner para ejecutar inferencia en Grayskull, Wormhole o Blackhole sin recompilar ni recuantizar, aprovechando que los pesos ya estan en la rejilla ttnn nativa.
- Asistentes conversacionales ligeros on-premise: un modelo de 2,3B con licencia MIT encaja en entornos con recursos limitados donde se requiere un chatbot instructivo sin dependencia de la nube.
- Clasificacion y extraccion de informacion: usar el modelo para tareas de etiquetado, resumen o extraccion de entidades en pipelines de procesamiento de documentos, con la variante bfp8 por su mayor fidelidad (top-1 98,69 %).
- Prototipado en hardware de bajo consumo: la variante bfp4 (2,111 GB empaquetados) permite iterar rapidamente en placas Tensix con memoria limitada, aceptando una perdida de fidelidad moderada (KL 0,0375).
- Generacion de codigo asistida en entornos de desarrollo integrados: el modelo instructivo puede completar funciones y explicar fragmentos de codigo, integrandose en herramientas locales.
- Investigacion en cuantizacion: servir como referencia reproducible para comparar el impacto de BFP4 frente a BFP8 en un mismo modelo base, con metricas KL y top-1 ya publicadas.
- Evaluacion de pipelines TT-Metal: usar el modelo como banco de pruebas para validar versiones de TT-NN y tensix-bfp-gptq antes de desplegar modelos mayores.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion respecto al modelo BF16, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K). Se reproducen a continuacion los datos disponibles:

| Variante | Formato | Tamano empaquetado (GB) | KL medio vs BF16 | Top-1 |
|---|---|---:|---:|---:|
| bfp4 | MLP/expertos bfloat4_b, atencion bfloat8_b, normas/embeddings bf16 | 2,111 | 0,037496 | 90,37 % |
| bfp8 | Capas lineales del decoder bfloat8_b, normas/embeddings bf16 | 2,816 | 0,000716 | 98,69 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: la variante bfp4 ocupa 2,111 GB empaquetados y la bfp8 2,816 GB; el repo completo pesa 9,2 GB.
- GPU recomendadas: el destino principal es hardware Tenstorrent Tensix (Grayskull, Wormhole, Blackhole) mediante TT-NN. Para GPU convencionales no se documentan requisitos especificos.
- Compatibilidad con GPU de consumo: no confirmada; al ser pesos en formatos ttnn.bfloat4_b/ttnn.bfloat8_b, no son directamente cargables en CUDA sin conversion.
- Opciones de despliegue: TT-NN con tensix-runner y tensix-bfp-gptq; la model card indica que tambien puede cargarse con transformers, aunque el formato BFP esta pensado para TT-NN.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / destino | Notas |
|---|---|---|---|---|---|
| Aion-1.0-Instruct-2.3B-Tenstorrent-Tensix (bfp8) | 2,3B | no disponible | MIT | safetensors BFP8/BFP4 para TT-NN | Top-1 98,69 %, KL 0,000716 |
| Aion-1.0-Instruct-2.3B-Tenstorrent-Tensix (bfp4) | 2,3B | no disponible | MIT | safetensors BFP4/BFP8 para TT-NN | Top-1 90,37 %, KL 0,037496 |
| microsoft/Aion-1.0-Instruct-2.3B (base) | 2,3B | no disponible | MIT | safetensors BF16 | Referencia de fidelidad |
| Otros modelos instructivos ~2-3B (p. ej. Qwen, Llama, Gemma) | 2-3B | variable | variable | safetensors, GGUF | No comparables en hardware Tensix; datos no disponibles en esta ficha |

## Limitaciones y advertencias

- Modelo pequeno (2,3B): capacidad de razonamiento y conocimiento factual limitada frente a modelos de mayor tamano; riesgo elevado de alucinacion en dominios especializados.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue solido.
- Longitud de contexto no disponible; no debe asumirse una ventana larga.
- La variante bfp4 introduce una perdida de fidelidad notable (top-1 90,37 %, KL 0,0375); para produccion con requisitos de calidad se recomienda bfp8.
- Los pesos estan en formatos especificos de Tenstorrent (ttnn.bfloat4_b / ttnn.bfloat8_b); no son directamente utilizables en CUDA, ROCm ni en runtimes convencionales sin conversion.
- Licencia MIT permisiva, incluido uso comercial, pero conviene verificar las condiciones del modelo base y de las dependencias (tensix-bfp-gptq, tensix-runner).
- Sin benchmarks de tareas publicados en esta ficha; las decisiones de produccion deben basarse en evaluaciones propias.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
