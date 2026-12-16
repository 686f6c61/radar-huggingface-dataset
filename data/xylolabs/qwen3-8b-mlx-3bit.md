# Xylolabs/Qwen3-8B-MLX-3bit

## Resumen

Qwen3-8B-MLX-3bit es una version cuantizada a 3 bits en formato MLX affine del modelo Qwen3-8B de Alibaba Qwen, publicada por Xylolabs con el objetivo de reducir el consumo de memoria en equipos Apple Silicon con RAM limitada. El repositorio ocupa 4,4 GB (4,32 bits por peso) frente a los aproximadamente 16 GB que requiere el modelo original en BF16, lo que permite ejecutar un modelo de 8.200 millones de parametros en Macs de gama media.

La cuantizacion no es uniforme: emplea una precision mixta con un mapa de bits por capas, donde las proyecciones MLP se comprimen a 3 bits, las capas de atencion y las capas sensibles tempranas y tardias se mantienen en 4 o 3 bits, y los embeddings y la LM head conservan 6 bits. El proceso de cuantizacion usa OBS/GPTQ en lugar de redondeo simple, lo que reduce la divergencia KL respecto al modelo original.

El modelo hereda las capacidades de Qwen3-8B: modo thinking conmutable, soporte de agentes y tool calling, y cobertura multilingue de mas de 100 idiomas. Su relevancia practica radica en que permite inferencia local de un modelo de razonamiento de 8B en hardware consumer de Apple, con una perdida de calidad medible y documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA con 32 cabezas de consulta y 8 de clave/valor |
| Parametros totales | 8,2 B (6,95 B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 tokens con extension YaRN |
| Tipos de cuantizacion | 3-bit MLX affine con precision mixta (MLP a 3 bits, atencion y capas extremas a 4/3 bits, embeddings y LM head a 6 bits, RMSNorm en BF16), tamano de grupo 64 |
| Idiomas soportados | Mas de 100 idiomas y dialectos segun la model card de Qwen3; no se detallan por parte del autor de la cuantizacion |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, archivo model.safetensors) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen3-8B, un transformer causal denso con 36 capas, atencion con query grouping (GQA) de 32 cabezas de consulta y 8 de clave/valor, y 8.200 millones de parametros totales (6.950 millones sin contar embeddings). El modelo original se entrena en dos fases, preentrenamiento y postentrenamiento, e incorpora un modo thinking conmutable dentro del mismo modelo: el usuario puede activar razonamiento extendido para matematicas, codigo y logica, o desactivarlo para dialogo general con menor coste de generacion. La model card de Qwen3 indica mejoras en alineacion con preferencias humanas y en capacidades de agente, aunque no se especifica el numero exacto de tokens de entrenamiento ni si se empleo RLHF o DPO.

La contribucion tecnica de esta variante es la cuantizacion. Xylolabs aplica OBS/GPTQ (optimizacion basada en la matriz Hessiana de la salida) sobre el checkpoint BF16 de Qwen3-8B, fijado al commit b968826d9c46, con un esquema de precision mixta por grupos de capas y tamano de grupo 64. El resultado son 4,419 GB de pesos a 4,32 bits por peso. La model card publica metricas de fidelidad frente al modelo BF16: divergencia KL de 0,115225 y acuerdo top-1 del 86,42 % en WikiText-2, y KL de 0,096281 con acuerdo top-1 del 87,94 % en un conjunto held-out. Para comparar, las versiones de 4, 6 y 8 bits del mismo autor alcanzan KL de 0,051408, 0,002370 y 0,000602 respectivamente.

## Capacidades

- Generacion de texto conversacional y de proposito general en modo no-thinking.
- Razonamiento extendido en modo thinking, con etiquetas think para separar la traza de razonamiento de la respuesta final.
- Generacion de codigo, matematicas y razonamiento logico de sentido comun, segun las mejoras declaradas por Qwen3 sobre QwQ y Qwen2.5-Instruct.
- Soporte de tool calling y function calling en ambos modos (thinking y no-thinking).
- Capacidades de agente para tareas de varios pasos con integracion de herramientas externas.
- Seguimiento de instrucciones multilingue y traduccion en mas de 100 idiomas y dialectos.
- Escritura creativa, role-playing y dialogos multi-turno con alineacion mejorada.
- Contexto largo de hasta 32.768 tokens nativos, ampliable a 131.072 con YaRN.

## Casos de uso

- Asistente de programacion local en Mac: el modelo puede generar y revisar codigo en un portatil Apple Silicon sin conexion, aprovechando el modo thinking para tareas de depuracion compleja y el modo no-thinking para autocompletado rapido.
- Agente de automatizacion con herramientas: gracias al soporte de tool calling en ambos modos, puede integrarse en flujos que consulten APIs, ejecuten busquedas o manipulen archivos locales, con la ventaja de no enviar datos a la nube.
- Analisis de documentos largos: la ventana nativa de 32.768 tokens permite resumir informes, contratos o articulos extensos en una sola pasada, y con YaRN se puede escalar a 131.072 tokens para libros o expedientes completos.
- Atencion al cliente en local: dialogos multi-turno con contexto persistente y cobertura de mas de 100 idiomas, adecuado para despliegues en entornos con requisitos de privacidad o sin conectividad.
- Traduccion y localizacion: el entrenamiento multilingue de Qwen3 permite traducir y adaptar contenido entre idiomas europeos y asiaticos, con la posibilidad de ajustar el registro mediante instrucciones.
- Prototipado de investigacion en IA: el modelo sirve como banco de pruebas para experimentos de prompting, evaluacion de agentes o comparativas de cuantizacion en hardware de consumo, sin necesidad de GPU dedicada.
- Generacion de contenido creativo y role-playing: la alineacion de Qwen3 en escritura creativa y dialogos permite usarlo en herramientas de escritura asistida o personajes conversacionales que corren integramente en el dispositivo.

## Benchmarks y rendimiento

La model card del autor publica metricas de fidelidad de la cuantizacion frente al checkpoint BF16 de Qwen3-8B (step=1024), no resultados de benchmarks de tareas como MMLU o HumanEval:

| Cuantizacion | Tamano (GB) | KL WikiText-2 | Top-1 WikiText-2 (%) | KL held-out | Top-1 held-out (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,703 | 0,000602 | 98,82 | 0,000502 | 99,06 | 5/7 |
| Xylolabs MLX 6-bit | 6,655 | 0,002370 | 97,91 | 0,001966 | 98,27 | 6/7 |
| Xylolabs MLX 4-bit | 4,717 | 0,051408 | 89,49 | 0,041108 | 91,87 | 6/7 |
| Xylolabs MLX 3-bit | 4,419 | 0,115225 | 86,42 | 0,096281 | 87,94 | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada para inferencia: el repositorio de pesos ocupa 4,4 GB; con cache KV y overhead de ejecucion, se recomienda al menos 6-8 GB de memoria unificada para contexto moderado, y mas si se usa el contexto completo de 32.768 tokens.
- GPU recomendadas: exclusivamente Apple Silicon (series M1, M2, M3 y M4), ya que el formato es MLX. No es ejecutable en GPUs NVIDIA o AMD con este formato.
- Cabe en GPU consumer: si, en Mac con memoria unificada de 8 GB o superior; el objetivo declarado del autor es precisamente equipos Apple Silicon con memoria limitada.
- Opciones de despliegue: mlx-lm (libreria oficial del formato), con el comando `mlx_lm.generate --model Xylolabs/Qwen3-8B-MLX-3bit`. No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Formato / plataforma |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-MLX-3bit | 8,2 B | 32.768 (131.072 con YaRN) | 4,419 GB | Apache 2.0 | MLX, Apple Silicon |
| Xylolabs/Qwen3-8B-MLX-4bit | 8,2 B | 32.768 (131.072 con YaRN) | 4,717 GB | Apache 2.0 | MLX, Apple Silicon |
| Qwen/Qwen3-8B (BF16) | 8,2 B | 32.768 (131.072 con YaRN) | aprox. 16 GB | Apache 2.0 | safetensors, transformers |
| Xylolabs/Qwen3-8B-MLX-6bit | 8,2 B | 32.768 (131.072 con YaRN) | 6,655 GB | Apache 2.0 | MLX, Apple Silicon |

La variante de 3 bits sacrifica fidelidad (KL de 0,115 frente a 0,051 en 4 bits) a cambio de apenas 0,3 GB menos que la version de 4 bits, por lo que su eleccion solo se justifica en equipos con memoria muy ajustada. Frente al modelo BF16 original, la reduccion de huella es de aproximadamente el 72 %, con un acuerdo top-1 del 86-88 % en los conjuntos evaluados.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada la calidad de forma notable: la divergencia KL es 190 veces mayor que en la version de 8 bits y el acuerdo top-1 cae por debajo del 88 %, lo que puede afectar a tareas sensibles como matematicas o codigo.
- El modelo solo funciona en Apple Silicon con MLX; no es portable a GPUs NVIDIA, AMD ni a despliegues en servidor convencionales.
- Riesgo de alucinacion inherente a los modelos de 8B, potencialmente amplificado por la cuantizacion agresiva en capas MLP.
- La model card del autor no detalla sesgos conocidos ni evaluaciones de seguridad; se heredan los del modelo base Qwen3-8B.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-8B y las politicas de uso de Qwen.
- El contexto de 131.072 tokens requiere activar YaRN manualmente y no esta validado en esta variante cuantizada.
- El recuento de parametros del repositorio no esta verificado por Hugging Face; los datos de arquitectura proceden de la model card de Qwen3-8B.
- El repositorio tiene un numero muy bajo de descargas (346) y ninguna valoracion, por lo que la validacion comunitaria es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-4bit
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Repositorio de la herramienta de cuantizacion (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
