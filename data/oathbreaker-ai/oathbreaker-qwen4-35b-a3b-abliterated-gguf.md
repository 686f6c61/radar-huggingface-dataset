# Oathbreaker-AI/oathbreaker-qwen4-35b-a3b-abliterated-GGUF

## Resumen

`oathbreaker-qwen4-35b-a3b-abliterated-GGUF` es una cuantizacion en 4 bits (Q4_K_M, 35,5 GB) del modelo `oathbreaker-qwen4-35b-a3b-abliterated`, una version del Qwen4-35B-A3B de Qwen a la que se han eliminado los rechazos mediante abliteration. Lo publica Oathbreaker-AI y esta pensado para su uso en llama.cpp, Ollama y LM Studio en equipos con 64 GB de memoria unificada o GPU de 48 GB o mas.

Se trata de un modelo de arquitectura MoE (Mixture of Experts) de 35B parametros nominales y 3B activos, segun indica el nombre, con un total de 55.518.065.792 parametros en los pesos completos segun los metadatos del Hub. La relevancia actual reside en que ofrece una alternativa sin filtros de rechazo manteniendo la licencia Apache 2.0 del modelo base, con una divergencia KL de solo 0,34 sobre prompts inocuos, lo que sugiere que la abliteration degrada poco el comportamiento general.

Esta ficha cubre exclusivamente la cuantizacion GGUF Q4_K_M publicada por Oathbreaker-AI. No incluye el encoder de imagen, por lo que la entrada es solo de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer (segun tags del Hub) |
| Parametros totales | 55.518.065.792 (metadatos del Hub); 35B nominales segun el nombre |
| Parametros activos | 3B (segun el nombre del modelo) |
| Longitud de contexto | No disponible en la model card; el ejemplo de uso lanza llama-server con `-c 32768` |
| Tipos de cuantizacion | Q4_K_M (este repo); Q2_K a Q8_0 e IQ1_S a Q6_K en cuants de la comunidad (mradermacher) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repo | 35,5 GB |
| Modelo base | Oathbreaker-AI/oathbreaker-qwen4-35b-a3b-abliterated |
| Pipeline | text-generation |
| Descargas | 75.156 |
| Likes | 1 |
| Creado / actualizado | 2026-12-06 / 2026-12-17 |

## Arquitectura y entrenamiento

El modelo deriva de Qwen4-35B-A3B, un modelo MoE de Qwen con 35B parametros nominales y 3B activos. Sobre ese modelo base, Oathbreaker-AI aplico abliteration con su herramienta Oathburn en Oathbreaker Cloud para eliminar los rechazos: segun la model card, la tasa de rechazos pasa de 91/100 en el modelo base a 1/100 en esta version, con una divergencia KL de 0,34 sobre prompts inocuos. Estas metricas se midieron sobre el modelo BF16 completo antes de la conversion a GGUF.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. Tampoco se detallan innovaciones tecnicas adicionales (decodificacion especulativa, attention lineal, etc.). La cuantizacion Q4_K_M se genero con una build de llama.cpp b13019 o posterior, que es la que anade soporte para Qwen 4.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y codigo: la model card menciona su uso con agentes de programacion como OpenCode o Hermes a traves de un servidor compatible con OpenAI.
- Tool calling: el ejemplo de despliegue usa `--jinja` y expone un endpoint `/v1` compatible con OpenAI, lo que habilita function calling en agentes.
- Agentes y razonamiento multi-paso: el modelo alojado de Oathbreaker (checkpoint distinto) se describe como orientado a agentes de codigo con tool calling probado en sesiones largas; no hay confirmacion especifica para esta cuantizacion.
- Multilingue: no disponible.
- Vision: no en esta cuantizacion; la model card indica que el encoder de imagen no esta incluido y remite a los archivos `mmproj` de los cuants de la comunidad para entrada de imagen en llama.cpp.
- Sin filtros de rechazo: sigue instrucciones que el modelo base rechaza.

## Casos de uso

- Agentes de programacion en local: servir el modelo con `llama-server --jinja -c 32768` y conectarlo a clientes como OpenCode o Hermes mediante el endpoint compatible con OpenAI en `http://localhost:8080/v1`, aprovechando el soporte de tool calling y la ventana de 32K configurada en el ejemplo.
- Asistencia conversacional sin filtros: para aplicaciones donde se necesita que el modelo responda a peticiones que el base rechaza, con una tasa de rechazo medida de 1/100 frente a 91/100 del base.
- Evaluacion de seguridad y red-teaming: analizar como se comporta un modelo abliterated frente a prompts adversarios, comparando la divergencia KL de 0,34 con el comportamiento del base.
- Prototipado en estacion de trabajo con Mac de 64 GB o GPU de 48 GB: ejecutar el Q4_K_M directamente con llama.cpp en hardware de gama alta de consumo o profesional sin depender de la nube.
- Pipelines de generacion de texto en produccion con requisitos de licencia permisiva: al ser Apache 2.0, puede integrarse en productos comerciales sin restricciones adicionales mas alla de las del modelo base.
- Despliegue con cuantizaciones mas pequenas: usar los cuants IQ1_S (19,8 GB) o Q2_K (25,2 GB) de mradermacher para entornos con menos memoria, aceptando la perdida de calidad que no ha sido medida por el autor.
- Entrada multimodal en llama.cpp: combinar esta cuantizacion con los archivos `mmproj` de la comunidad para anadir capacidad de imagen, aunque el autor no los ha probado.

## Benchmarks y rendimiento

La model card solo publica dos metricas comparativas frente al modelo base, medidas sobre el BF16 completo antes de la cuantizacion:

| Metrica | Qwen4-35B-A3B | Este modelo |
|---|---|---|
| Rechazos (de 100 prompts reservados) | 91 | 1 |
| Divergencia KL en prompts inocuos | 0 (por definicion) | 0,34 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 35,5 GB para el archivo Q4_K_M; la model card indica que funciona en un Mac con 64 GB de memoria unificada o mas, o en un PC con GPU de 48 GB o mas.
- GPU recomendadas: GPU con 48 GB o mas (la model card no nombra modelos concretos; por capacidad encajan A6000, A100 80GB, H100, RTX 6000 Ada o similares).
- GPU de consumo: no cabe en GPUs de 24 GB con el Q4_K_M; para ello habria que recurrir a cuants mas pequenos de la comunidad (IQ1_S de 19,8 GB, Q2_K de 25,2 GB).
- Opciones de despliegue: llama.cpp b13019 o posterior (build usada para crear el archivo), llama-server con `--jinja`, Ollama y LM Studio cuando su llama.cpp integrado soporte Qwen 4. Tambien existe la API alojada de Oathbreaker, que sirve un checkpoint abliterated distinto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oathbreaker-qwen4-35b-a3b-abliterated-GGUF (Q4_K_M) | 55.518.065.792 totales (35B nominales, 3B activos) | No disponible (ejemplo con 32K) | 1/100 | Apache 2.0 | GGUF en Hugging Face, 75.156 descargas |
| Qwen4-35B-A3B (base) | 35B nominales, 3B activos | No disponible | 91/100 | Apache 2.0 | Hugging Face |
| oathbreaker-qwen4-35b-a3b-abliterated (BF16) | 35B nominales, 3B activos | No disponible | 1/100 | Apache 2.0 | Hugging Face |
| Cuants de mradermacher (static e imatrix) | Mismo modelo base | No disponible | No medido en cuants | Apache 2.0 | Hugging Face (Q2_K a Q8_0; IQ1_S a Q6_K) |

No se dispone de datos de benchmarks ni de contexto para comparar con modelos de otras familias.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado evaluaciones; al tratarse de un modelo abliterated, la eliminacion de rechazos puede aumentar la generacion de contenido no verificado o inapropiado.
- Limitaciones de contexto o idioma: el contexto maximo no esta documentado en la model card; los idiomas soportados no estan disponibles.
- Restricciones de licencia: Apache 2.0, igual que el modelo base; el uso comercial esta permitido con las obligaciones habituales de la licencia.
- Caveats para produccion: la cuantizacion Q4_K_M introduce perdida de calidad no medida por el autor (las metricas de rechazos y KL son del BF16); el encoder de imagen no esta incluido; los cuants de la comunidad no han sido probados por Oathbreaker-AI; se requiere llama.cpp b13019 o posterior para Qwen 4; el modelo sigue instrucciones que el base rechaza, por lo que la responsabilidad de uso recae en el operador.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/Oathbreaker-AI/oathbreaker-qwen4-35b-a3b-abliterated-GGUF
- Modelo base abliterated (BF16): https://huggingface.co/Oathbreaker-AI/oathbreaker-qwen4-35b-a3b-abliterated
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta Oathburn: https://github.com/Oathbreaker-AI/oathburn
- Oathbreaker Cloud: https://oathbreaker.ai/cloud?utm_source=huggingface&utm_medium=model_card&utm_campaign=qwen4_weights
- Cuants estaticos de mradermacher: https://huggingface.co/mradermacher/oathbreaker-qwen4-35b-a3b-abliterated-GGUF
- Cuants imatrix de mradermacher: https://huggingface.co/mradermacher/oathbreaker-qwen4-35b-a3b-abliterated-i1-GGUF
- API alojada de Oathbreaker: https://oathbreaker.ai/models/qwen4-35b-a3b-abliterated?utm_source=huggingface&utm_medium=model_card&utm_campaign=qwen4_weights
- Comparativa de APIs sin censura: https://oathbreaker.ai/compare/uncensored-llm-api-providers?utm_source=huggingface&utm_medium=model_card&utm_campaign=qwen4_weights&utm_content=compare_hub
