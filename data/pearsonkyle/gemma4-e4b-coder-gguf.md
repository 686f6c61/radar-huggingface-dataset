# pearsonkyle/gemma4-e4b-coder-gguf

## Resumen

`pearsonkyle/gemma4-e4b-coder-gguf` es una coleccion de cuantizaciones GGUF del modelo `pearsonkyle/gemma4-e4b-coder` (version v8), un fine-tune de Gemma 4 E4B de Google orientado a agentes que invocan herramientas a traves del Model Context Protocol (MCP). El autor, pearsonkyle, publica los pesos en formato GGUF con plantilla de chat integrada en cada fichero, pensados para ejecutarse en llama.cpp y las aplicaciones construidas sobre el.

El modelo base tiene 7.518.069.290 parametros (aproximadamente 7.500 millones) y el repositorio ocupa 30,9 GB, con ficheros individuales que van de 3,55 a 5,79 GiB. La cuantizacion de referencia, `gemma4-e4b-coder-IQ4_XS.gguf` (4,72 GiB), es la unica que paso las pruebas de aplicacion del autor; segun la model card, rinde a la par que la precision completa en chat y en pruebas de pagina, pero pierde en uso de herramientas MCP con el modo de pensamiento desactivado.

Su relevancia radica en la combinacion de tamano reducido (apto para GPU de consumo), soporte de tool calling y MCP, decodificacion especulativa con un drafter incluido y licencia Gemma, lo que lo hace interesante para prototipos de agentes locales y pipelines de codigo asistido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E4B), fine-tune para agentes y uso de herramientas |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (valor usado en el ejemplo de llama-server con `-c 131072`) |
| Tipos de cuantizacion | IQ4_XS, Q5_K_M, Q6_K, ficheros de 3 bits (sin probar en v8); 5 ficheros entre 3,55 y 5,79 GiB |
| Idiomas soportados | en (ingles) |
| Licencia | gemma |
| Formato de pesos | GGUF (llama.cpp), con plantilla de chat integrada |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Gemma 4 E4B, una arquitectura transformer de aproximadamente 7.500 millones de parametros. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion no esta disponible.

Las innovaciones tecnicas documentadas en la ficha del autor son el soporte de MCP para invocacion de herramientas, la decodificacion especulativa con un drafter incluido (`drafter/drafter-Q8_0.gguf`, etiqueta `mtp`) y la inclusion de la plantilla de chat en todos los ficheros GGUF. La version v8 se presenta como una mejora sobre versiones previas con menos llamadas repetidas a herramientas. El autor advierte que llama.cpp ignora `generation_config.json`, por lo que los parametros de muestreo recomendados (temperatura 0,6, top_k 64, top_p 0,95, sin penalizacion de repeticion) deben pasarse por linea de comandos.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y generacion de codigo, con etiquetas think para el modo de pensamiento.
- Tool calling y function calling, con soporte explicito de MCP.
- Uso en modo agente con razonamiento multi-paso y reduccion de llamadas repetidas a herramientas respecto a versiones anteriores.
- Decodificacion especulativa mediante drafter incluido.
- Capacidades multilingues limitadas al ingles segun los metadatos del modelo.
- No se documentan capacidades de vision ni de audio en la informacion disponible.

## Casos de uso

- Agentes locales con MCP: el modelo puede conectarse a servidores MCP para consultar herramientas externas (por ejemplo, calculo o busqueda) en flujos de agente de un solo paso o multi-paso, aprovechando su contexto de 131.072 tokens.
- Asistencia de codigo en el editor: integrado en aplicaciones basadas en llama.cpp, puede completar y explicar codigo en ingles, con la ventaja de ejecutarse en una GPU de consumo gracias a los ficheros de 4-6 GiB.
- Automatizacion de tareas con function calling: en pipelines donde el modelo debe decidir que funcion invocar y con que argumentos, el soporte de MCP y tool calling evita adaptadores personalizados.
- Prototipado de agentes en local: para desarrolladores que quieren probar arquitecturas de agente sin depender de APIs externas, la cuantizacion IQ4_XS permite iterar en un portatil con GPU.
- Evaluacion de decodificacion especulativa: el drafter incluido permite medir ganancias de latencia en llama.cpp en entornos controlados.
- Generacion de codigo en produccion con restricciones de coste: para cargas moderadas donde no se justifica un modelo mayor, siempre que se use Q5_K_M o superior (o el build W4A16 en vLLM) en escenarios con muchas llamadas a herramientas.
- Chat de dominio especifico en ingles: el modelo rinde a la par que la precision completa en pruebas de chat de pagina segun el autor, adecuado para asistentes tematicos.

## Benchmarks y rendimiento

La model card solo publica resultados parciales para la cuantizacion IQ4_XS frente a la precision completa, en pruebas de aplicacion del autor:

| Prueba | IQ4_XS | Precision completa |
|---|---|---|
| Deck Doctor MCP, llamada unica (pensamiento desactivado) | 0,759 | 0,939 |
| Exoplanet Science Lab MCP benchmark (pensamiento desactivado) | 0,526 | 0,700 |
| Chat de pagina y Club WoW | a la par | a la par |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los benchmarks de codigo y de bucle no se midieron en ninguna cuantizacion GGUF de la v8.

## Requisitos de hardware

- VRAM estimada: entre 4 y 6 GiB para los ficheros GGUF (3,55-5,79 GiB) mas overhead de contexto; la precision completa ocupa 14,9 GiB.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para IQ4_XS; RTX 4090, A100 o H100 para contexto largo (131.072 tokens) o ficheros Q6_K.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores con IQ4_XS; con Q5_K_M o Q6_K se recomienda 12 GB o mas.
- Opciones de despliegue: llama.cpp y aplicaciones basadas en el (por ejemplo llama-server con `-ngl 99 --jinja`); para vLLM el autor remite al build `gemma4-e4b-coder-gptq-w4a16`.
- Latencia y throughput: no disponibles; el drafter incluido esta pensado para reducir latencia mediante decodificacion especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma4-e4b-coder-gguf (este) | ~7.500 M | 131.072 | gemma | GGUF | Fine-tune para MCP y agentes, solo ingles |
| gemma4-e4b-coder (base) | ~7.500 M | no disponible | gemma | safetensors | Precision completa, 14,9 GiB |
| gemma4-e4b-coder-gptq-w4a16 | ~7.500 M | no disponible | gemma | GPTQ W4A16 | Recomendado por el autor para vLLM |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion IQ4_XS pierde de forma notable en uso de herramientas MCP con el pensamiento desactivado (0,759 frente a 0,939 en Deck Doctor; 0,526 frente a 0,700 en Exoplanet Science Lab); para cargas con muchas herramientas el autor recomienda W4A16 o ficheros mayores.
- Los ficheros de 3 bits no se probaron en las aplicaciones para la v8.
- Los benchmarks de codigo y de bucle no se midieron en ninguna cuantizacion GGUF de la v8.
- Solo se soporta ingles segun los metadatos; el rendimiento en otros idiomas no esta documentado.
- Licencia Gemma: existen restricciones de uso comercial que deben revisarse antes de desplegar en produccion.
- Riesgo de alucinacion en tool calling: con el pensamiento desactivado, el modelo puede responder de memoria en lugar de invocar la herramienta.
- llama.cpp ignora `generation_config.json`, por lo que hay que fijar manualmente los parametros de muestreo recomendados.
- El modelo tiene 982 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria limitada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/pearsonkyle/gemma4-e4b-coder-gguf
- Modelo base: https://huggingface.co/pearsonkyle/gemma4-e4b-coder
- Build GPTQ W4A16 para vLLM: https://huggingface.co/pearsonkyle/gemma4-e4b-coder-gptq-w4a16
