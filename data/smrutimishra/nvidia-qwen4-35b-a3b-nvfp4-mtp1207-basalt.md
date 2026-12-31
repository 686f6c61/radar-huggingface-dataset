# smrutimishra/NVIDIA-Qwen4-35B-A3B-NVFP4-mtp1207-Basalt

## Resumen
Repositorio de cuantizacion y conversion del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) de 35.000 millones de parametros totales y 3.000 millones activos, desarrollado originalmente por el equipo Qwen de Alibaba Cloud. La ficha corresponde a una conversion al formato Basalt (`.basalt`) realizada por el usuario smrutimishra a partir del checkpoint NVFP4 publicado por NVIDIA (`nvidia/Qwen4-35B-A3B-NVFP4`), con pesos de decodificacion especulativa Multi-Token Prediction (MTP) de la revision 1207 integrados en el propio paquete.

El valor de esta variante es doble: por un lado conserva la cuantizacion NVFP4 de NVIDIA en las capas enrutadas del MoE, con capas densas y embeddings PLE en `Q8_0`; por otro, incorpora el cabezal MTP actualizado del 7 de diciembre de 2026, que mejora las tasas de aceptacion del drafter y la velocidad de generacion a mayor profundidad de borrador. El resultado es un unico fichero de 45,7 GB que se carga en el motor de inferencia local Basalt sin necesidad de un modelo drafter externo.

Es relevante ahora porque los modelos MoE de ~35B con ~3B activos permiten inferencia de alta calidad con coste computacional de un modelo pequeno, y la combinacion de cuantizacion de 4 bits (NVFP4), cuantizacion de 8 bits en capas densas y decodificacion especulativa integrada apunta a maximizar throughput en GPU de consumo y de centro de datos sin sacrificar la ventana de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), con cabezal Multi-Token Prediction (MTP) de 2B integrado |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 en pesos enrutados, `Q8_0` en capas densas, `q8_0` en embeddings por capa (PLE) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`), fichero unico de ~45,7 GB |
| Libreria / motor | Basalt (`basalt`) |
| Pipeline | text-generation |
| Modelo base | `nvidia/Qwen4-35B-A3B-NVFP4` (snapshot `00b1f612ea8c24739c2fc38d010d92ce54349e22`), derivado de `Qwen/Qwen4-35B-A3B` |
| Decodificacion especulativa | MTP 1207 integrado en el paquete |

## Arquitectura y entrenamiento
La arquitectura subyacente es un transformer MoE de Qwen con 35B parametros totales y 3B activos por token, mas un cabezal MTP de 2B parametros que actua como drafter para decodificacion especulativa. La rama MoE enruta cada token a un subconjunto de expertos, de modo que el coste de inferencia por token se aproxima al de un modelo de 3B mientras la capacidad representacional corresponde a 35B. El cabezal MTP predice varios tokens futuros simultaneamente, lo que permite al motor verificar propuestas en paralelo y reducir el numero de pasos autorregresivos.

La conversion a Basalt se realizo con `tools/convert/convert.py` y los flags `--dense-q8-0 --ple-q q8_0 --workers 10`. Los pesos enrutados en NVFP4 se preservan tal cual del checkpoint de NVIDIA; las capas densas se cuantizan a `Q8_0` y los embeddings por capa (PLE) a `q8_0`. La revision 1207 del cabezal MTP sustituye a la version inicial del 4 de diciembre de 2026 y segun la model card mejora la tasa de aceptacion del drafter y la velocidad de generacion a profundidades de borrador mayores. No se dispone de datos sobre el corpus de entrenamiento, el numero de tokens vistos, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades
- Generacion de texto autoregresiva en modo `text-generation`.
- Razonamiento y modo de pensamiento configurable (la model card menciona ajustes de *reasoning/thinking* en los parametros de muestreo).
- Decodificacion especulativa integrada mediante MTP 1207, activable con `--drafter mtp` o en la configuracion JSON del servidor Basalt.
- Ajuste de parametros de muestreo: `temperature`, `top_p`, `top_k`.
- Control de longitud de contexto y cuantizacion de la cache KV desde la configuracion del servidor.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, function calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso
- Inferencia local en estacion de trabajo con GPU de consumo: al ser un MoE de 3B activos con pesos NVFP4 y `Q8_0` en densas, el modelo cabe en GPUs de 48-80 GB y puede ejecutarse en el motor Basalt con MTP activado para acelerar la generacion.
- Servicio de generacion de texto de baja latencia: la combinacion de 3B activos y decodificacion especulativa MTP reduce el coste por token, adecuada para endpoints de chat o completado en produccion con SLA ajustados.
- Razonamiento asistido en modo thinking: el modelo permite activar ajustes de razonamiento desde los parametros de muestreo, util para tareas de analisis, sintesis y planificacion multi-paso.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 heredada de Qwen4-35B-A3B facilita el uso comercial y la redistribucion en productos derivados.
- Evaluacion y benchmarking de motores de inferencia: el paquete sirve como referencia para medir el impacto de NVFP4, `Q8_0` y MTP 1207 frente a checkpoints sin cuantizar o sin drafter integrado.
- Integracion en pipelines de generacion de codigo o documentacion tecnica: el modelo puede servir como backend de texto en herramientas de desarrollo, siempre que se valide su calidad en la tarea concreta, dado que no hay benchmarks publicados en la informacion disponible.
- Prototipado de agentes con contexto largo: la model card menciona ajuste de longitud de contexto y cuantizacion de KV cache, lo que permite experimentar con ventanas amplias segun la VRAM disponible.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el fichero `.basalt` ocupa ~45,7 GB, por lo que se necesita al menos ~48 GB de VRAM para cargar los pesos completos, mas el espacio de la cache KV y del drafter MTP (2B parametros).
- GPU recomendadas: NVIDIA A100 80 GB, H100 80 GB, H200, L40S 48 GB (al limite), RTX 6000 Ada 48 GB (al limite).
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) con los pesos completos; requeriria cuantizacion adicional o descarga parcial de capas, no documentada en la model card.
- Motores de despliegue: Basalt (unico motor soportado explicitamente por el formato `.basalt`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo indica que el MTP 1207 mejora la tasa de aceptacion y la velocidad de generacion frente a la revision del 4 de diciembre, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| smrutimishra/NVIDIA-Qwen4-35B-A3B-NVFP4-mtp1207-Basalt | 35B totales / 3B activos | no disponible | NVFP4 + Q8_0 + q8_0 | Apache 2.0 | Basalt |
| nvidia/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible | NVFP4 | Apache 2.0 | no disponible |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | pesos originales | Apache 2.0 | no disponible |

Los tres comparten arquitectura y licencia; la diferencia principal es el formato y la inclusion del drafter MTP 1207 integrado en el paquete Basalt, que evita gestionar un fichero de drafter externo. No se dispone de datos de rendimiento comparado entre ellos en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo base Qwen, cabe esperar los sesgos habituales de corpus web, pero no hay documentacion especifica en esta ficha.
- Riesgo de alucinacion: no cuantificado; no hay benchmarks ni evaluaciones de fidelidad publicadas en la informacion disponible.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en la model card ni en los metadatos.
- Restricciones de licencia: Apache 2.0 permite uso comercial y redistribucion con atribucion; se debe conservar el aviso de licencia y acreditar a Qwen Team (Alibaba Cloud) y NVIDIA Corporation.
- Dependencia de motor: el formato `.basalt` solo es utilizable con el motor Basalt; no hay conversion documentada a GGUF, safetensors ni otros formatos.
- Requisito de VRAM elevado: ~45,7 GB de pesos mas cache KV y drafter MTP, lo que excluye GPUs de consumo de 24 GB sin tecnicas adicionales no documentadas.
- Fecha de publicacion en el futuro (diciembre de 2026) y snapshot del modelo base: verificar la integridad del checkpoint y la disponibilidad del motor Basalt antes de usarlo en produccion.
- Repositorio de terceros: la conversion la realiza el usuario smrutimishra, no el equipo Qwen ni NVIDIA; conviene validar la calidad de la conversion frente al checkpoint original.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/smrutimishra/NVIDIA-Qwen4-35B-A3B-NVFP4-mtp1207-Basalt
- Modelo base directo: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://apache.org
