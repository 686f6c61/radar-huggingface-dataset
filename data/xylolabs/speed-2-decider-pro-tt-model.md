# Xylolabs/Speed-2-Decider-Pro-tt-model

## Resumen

Speed-2-Decider-Pro-tt-model es un paquete de despliegue, publicado por Xylolabs, que permite ejecutar el modelo de generacion de texto sKT-Ai-Labs/Speed-2-Decider-Pro sobre un chip Tenstorrent Blackhole P150 (un solo chip, acelerador no GPU). El bundle integra el runtime tensix-runner, los kernels tensix-kernels y un servidor HTTP compatible con la API de OpenAI sobre ttnn 0.83.0, de modo que el modelo se sirve como endpoint de text-generation sin necesidad de GPU NVIDIA.

La relevancia del artefacto es de infraestructura mas que de investigacion: los pesos se sirven en formato bfp8-packed (1,21 GB) y se cargan desde el repositorio Xylolabs/Speed-2-Decider-Pro-Tenstorrent-Tensix. El modelo base es un fine-tune de sKT-Ai-Labs/Speed-2-Decider-Pro bajo licencia Apache-2.0, orientado a tareas de decision y razonamiento con soporte de etiquetas de herramienta en las respuestas.

En el momento de redactar esta ficha el repositorio registra 0 descargas y 0 likes, con creacion el 20 de diciembre de 2026 y ultima actualizacion el 27 de diciembre de 2026. No se dispone de datos publicados sobre arquitectura interna, numero de parametros ni longitud de contexto del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base sKT-Ai-Labs/Speed-2-Decider-Pro; sin detalles en la informacion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4224 tokens (`max_model_len` del servidor) |
| Tipos de cuantizacion | bfp8-packed (formato nativo del bundle; 1,21 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y manifiesto del bundle; pesos segun sKT-Ai-Labs/Speed-2-Decider-Pro, tambien Apache-2.0) |
| Formato de pesos | bfp8-packed, cargados desde Xylolabs/Speed-2-Decider-Pro-Tenstorrent-Tensix (revision 53867de079a1) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo (tipo de transformer, atencion, capas, dimensiones) ni el proceso de entrenamiento del modelo base sKT-Ai-Labs/Speed-2-Decider-Pro: no hay datos sobre tokens de entrenamiento, composicion del dataset, tecnicas de alineamiento (RLHF, DPO) ni innovaciones tecnicas del modelo original.

Lo que si documenta la model card es la capa de despliegue: el bundle ejecuta el modelo en un unico chip Tenstorrent Blackhole P150 mediante tensix-runner y tensix-kernels (commits fijados en `install.sh`) sobre ttnn 0.83.0, exponiendo un servidor HTTP compatible con OpenAI. Los pesos se empaquetan en bfp8-packed y la primera ejecucion compila kernels TT-NN por longitud de prompt en el directorio `.tt-cache`. El perfil medido es de un solo chip con un unico usuario concurrente.

## Capacidades

- Generacion de texto autoregresiva mediante endpoint HTTP compatible con OpenAI.
- Soporte explicitado de etiquetas de herramienta en las respuestas (tool tags), segun el changelog del 27 de diciembre de 2026.
- Gestion de errores mejorada para peticiones invalidas.
- Capacidades multilingues: no disponible.
- Razonamiento, codigo, matematicas, vision, audio y modo de pensamiento: no disponible en la informacion proporcionada.
- Concurrencia limitada a una sola secuencia (`max_num_seqs = 1`).

## Casos de uso

- Inferencia de bajo consumo en hardware no GPU: el bundle permite servir el modelo en un Blackhole P150 con un TDP de placa de 180 W (QuietBox 2), util para entornos donde no hay GPUs NVIDIA disponibles.
- Prototipado de agentes con tool calling: el servidor es compatible con OpenAI y conserva las etiquetas de herramienta en las respuestas, lo que facilita conectar clientes de agentes existentes sin adaptadores propios.
- Evaluacion de modelos de decision en entornos aislados: con una longitud maxima de 4224 tokens, encaja en flujos de clasificacion o decision de prompts cortos y respuestas controladas.
- Integracion en pipelines de CI para pruebas de regresion de prompts: el arranque con `tt-model pull`, `serve` y `check` permite automatizar comprobaciones basicas de calidad de respuesta.
- Servicio de un solo usuario en estacion de trabajo local: el perfil medido con 1 usuario, ISL 512 y OSL 128 ofrece 662,56 tokens/s de generacion, adecuado para uso interactivo individual.
- Banco de pruebas de cuantizacion bfp8: sirve para comparar divergencia KL y exactitud de respuestas frente a los pesos de referencia, segun indica la card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica medicion aportada es de rendimiento del servidor:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | J/token | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 61,4 | 8.345,1 | 662,56 | 40,5 | 0,055 | 1 chip, bfp8-packed; variante d4096: 579,51 tok/s en tg |

Medido en QuietBox 2 (4x Blackhole p300c, TDP 180 W, ttnn 0.83.0). La model card remite al repositorio Xylolabs/Speed-2-Decider-Pro-Tenstorrent-Tensix para datos de divergencia KL y exactitud de respuesta, no incluidos aqui.

## Requisitos de hardware

- Acelerador: un chip Tenstorrent Blackhole P150; tambien validado en placa QuietBox 2 con 4x Blackhole p300c (180 W TDP).
- Software: Linux x86_64, TT-KMD >= 2.11, ttnn 0.83.0, tt-model-manager (`tt-model`), SFPI 7.96.0 (el `install.sh` lo instala en el venv del bundle si falta).
- VRAM: no aplica; los pesos ocupan 1,21 GB en formato bfp8-packed en la memoria del chip.
- GPU consumer: no aplica, el artefacto esta vinculado a hardware Tenstorrent, no a CUDA.
- Despliegue: servidor HTTP compatible con OpenAI lanzado con `tt-model serve ... --port 20000`; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este bundle, pese a la etiqueta `vllm`.
- Prestaciones medidas: TTFT de 61,4 ms y 662,56 tokens/s de generacion con 1 usuario, ISL 512 y OSL 128; el primer arranque compila kernels TT-NN por longitud de prompt y anade latencia inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Speed-2-Decider-Pro-tt-model | no disponible | 4224 tokens | Apache-2.0 | Tenstorrent Blackhole P150 | Bundle `tt-model`, 0 descargas al redactar |
| sKT-Ai-Labs/Speed-2-Decider-Pro (modelo base) | no disponible | no disponible | Apache-2.0 | no disponible | Hugging Face |
| Xylolabs/Speed-2-Decider-Pro-Tenstorrent-Tensix (pesos) | no disponible | no disponible | Apache-2.0 (pesos del base) | Tenstorrent Tensix | Hugging Face, revision 53867de079a1 |

No se dispone de datos de rendimiento ni de contexto del modelo base, por lo que no es posible comparar calidad con alternativas de la misma categoria.

## Limitaciones y advertencias

- Servidor de peticion unica: `max_num_seqs = 1`, sin batching; no apto para cargas concurrentes.
- Ventana de contexto reducida: `max_model_len = 4224` tokens, inferior a la de la mayoria de modelos actuales.
- Primera ejecucion lenta por compilacion de kernels TT-NN en `.tt-cache` por longitud de prompt.
- Dependencia estricta de hardware y software propietario de Tenstorrent (Blackhole P150, TT-KMD >= 2.11, ttnn 0.83.0) y de Linux x86_64.
- Repositorio sin usuarios ni descargas registradas: madurez y soporte comunitario no verificables.
- No hay informacion sobre sesgos, riesgo de alucinacion ni idiomas soportados del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero el proyecto es independiente y no esta afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Los pesos y scripts son responsabilidad de sus autores; conviene fijar revisiones concretas en produccion.

## Enlaces

- Repositorio del bundle: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-tt-model
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider-Pro
- Pesos en formato Tensix: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-Tenstorrent-Tensix
- Runtime: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Gestion de modelos Tenstorrent: https://github.com/tenstorrent/tt-model-manager
- Proyecto de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
