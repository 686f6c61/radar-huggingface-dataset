# Renesas/Qwen2.5-7B-Instruct-GGUF

## Resumen

Renesas/Qwen2.5-7B-Instruct-GGUF es una distribucion cuantizada del modelo Qwen/Qwen2.5-7B-Instruct, publicada por Renesas para su ejecucion sobre la NPU NPX6 del SoC R-Car X5H de la misma compania. El repositorio no contiene un modelo nuevo: es un paquete de pesos en formato GGUF (una variante W8A8 con cuantizacion Q8_0 con escala por fila y el fichero FP16 de referencia enlazado a un tercero) acompanado de instrucciones reproducibles y metricas medidas sobre hardware real.

El modelo subyacente es un transformer decoder-only de 7.615.616.512 parametros en su version completa, afinado para instrucciones por Qwen. Su relevancia reside en el escenario de despliegue: ejecuta inferencia de un modelo de 7B en una NPU integrada en automotive/computo de borde, con backend propio sobre llama.cpp (NPX_Toolkit) y una API compatible con OpenAI a traves de llama-server.

El aporte principal del repositorio son los datos de rendimiento medidos en un R-Car X5H: 4,70 tokens/s en decodificacion en FP16 y 7,00 tokens/s en W8A8 con una instancia NPX6 de 12 nucleos a 1066 MHz, con una divergencia KL de 5,4e-05 (FP16) y 0,014 (W8A8) frente a CPU en F32 y un 99,7 % y 94,9 % de coincidencia en el token principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen/Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en los comandos de ejemplo de la model card; la longitud maxima del modelo base no se indica en la informacion disponible |
| Tipos de cuantizacion | FP16 (enlazado externo) y W8A8 con Q8_0 con escala por fila (`--q8-0-row-scale --tensor-type ffn_down=f16`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`safetensors` no disponible en este repositorio) |

## Arquitectura y entrenamiento

El modelo es un derivado directo de Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only de 7,6 mil millones de parametros afinado para instrucciones. Este repositorio no aplica reentrenamiento ni ajuste: el fichero W8A8 se genera mecanicamente a partir del GGUF FP16 de bartowski con `llama-quantize --q8-0-row-scale --tensor-type ffn_down=f16`, es decir, cuantizando los pesos a enteros de 8 bits con una escala por fila y manteniendo la proyeccion `ffn_down` en FP16. Los dos ficheros publicados incluyen su SHA-256 para verificacion de integridad.

La innovacion tecnica relevante no esta en el modelo sino en la pila de ejecucion: NPX_Toolkit es una bifurcacion de llama.cpp con un backend para la NPU NPX6 del R-Car X5H, que expone las mismas herramientas habituales (llama-cli, llama-server con API compatible con OpenAI y llama-bench). La model card documenta el proceso de medicion con `llama-bench` (pp512 para prefill y tg64 para decode) y la evaluacion de fidelidad numerica con `llama-perplexity --kl-divergence` frente a CPU en F32 sobre 6 fragmentos de 256 tokens. No se detalla la composicion del dataset de entrenamiento ni si hubo RLHF o DPO, mas alla de lo que declare el modelo base de Qwen.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones, heredadas del modelo base Qwen2.5-7B-Instruct.
- Razonamiento y generacion de codigo: capacidades propias de la familia Qwen2.5-Instruct; el repositorio solo etiqueta la tarea como `text-generation` y `conversational`.
- Despliegue servido con `llama-server` exponiendo una API compatible con OpenAI, lo que habilita integraciones tipo chat completions.
- Ejecucion en NPU integrada mediante la instancia NPX6 (12 nucleos, 1066 MHz) del SoC R-Car X5H, con offload de atencion (`-at f16`) y flash attention activada (`-fa on`) en los comandos de ejemplo.
- Soporte de tool calling, agentes, modo thinking, vision, audio o capacidades multilingues: no disponible en la informacion proporcionada (no se documentan en este repositorio; dependen del modelo base).

## Casos de uso

- Asistente conversacional en cabina o pasajeros de vehiculo: el modelo corre sobre la NPU del propio R-Car X5H sin depender de conectividad externa, usando `llama-server` con API compatible con OpenAI y ventana configurada a 4096 tokens en los ejemplos de la model card.
- Procesamiento local de texto en sistemas empotrados con requisitos de autonomia: la variante W8A8 reduce el coste y eleva la decodificacion de 4,70 a 7,00 tokens/s, adecuada para respuestas cortas generadas en tiempo de interaccion.
- Evaluacion comparativa de precisiones de despliegue: el repositorio permite reproducir exactamente la comparacion FP16 frente a W8A8 (tabla de la model card, KL divergence 5,4e-05 frente a 0,014 y 99,7 % frente a 94,9 % de coincidencia de token principal) sobre el mismo hardware y el mismo commit.
- Resumen y clasificacion de documentos moderados: con un prefill de 267 tok/s en FP16 (276 tok/s en W8A8) para prompts de 512 tokens, el coste dominante en tareas de entrada larga y salida corta es bajo frente a la decodificacion.
- Prototipado de aplicaciones de IA en plataformas Renesas sin GPU dedicada: NPX_Toolkit incluye llama-cli, llama-bench y el servidor, lo que permite integrar un modelo de 7B en el mismo SDK y flujo que otros modelos homologados por el fabricante.
- Escenarios con cache de contexto previa: la model card documenta rendimiento con 2048 tokens ya en cache (FP16: prefill 219 tok/s, decode 4,15 tok/s; W8A8: 230 y 5,84 tok/s), util para dialogos multi-turno donde el prompt crece y solo se decodifica la respuesta.

## Benchmarks y rendimiento

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks de calidad de modelo en la informacion disponible. Los datos publicados son de rendimiento y fidelidad numerica en el R-Car X5H:

| Configuracion | Prefill 512 (tok/s) | Decode (tok/s) | Cache 2048: prefill / decode (tok/s) | KL vs CPU F32 | Coincidencia token principal |
|---|---:|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5, FP16 | 267 | 4,70 | 219 / 4,15 | 5,4e-05 | 99,7 % |
| NPX_Toolkit 1.0-rc5, W8A8 | 276 | 7,00 | 230 / 5,84 | 0,014 | 94,9 % |

Mediciones con una instancia NPX6 NPU (12 nucleos, 1066 MHz), batch 1, `llama-bench` pp512 y tg64, y `llama-perplexity --kl-divergence` sobre 6 x 256 tokens frente a CPU en F32. No se proporcionan datos comparativos con otros modelos en este repositorio.

## Requisitos de hardware

- Hardware objetivo: SoC Renesas R-Car X5H con una instancia NPU NPX6 (12 nucleos, 1066 MHz). Los comandos de ejemplo reservan 18.432 MB de memoria (`NPX_MEMORY_MB=18432`) con `-c 4096`, `-at f16`, `-fa on` y `-t 4`.
- VRAM o memoria: el repositorio declara un tamano de 9,9 GB para el conjunto de los ficheros. El fichero FP16 se descarga desde un commit concreto de bartowski/Qwen2.5-7B-Instruct-GGUF; el W8A8 establece la cuantizacion a 8 bits de pesos con `ffn_down` en FP16.
- GPU: no se documenta ejecucion en GPU en este repositorio. La pila NPX_Toolkit es un backend de llama.cpp para la NPU NPX6; la ejecucion en GPU consumer (RTX 4090, etc.) no esta indicada como soportada en la informacion disponible.
- Consumo y latencia: decodificacion de 4,70 tok/s (FP16) y 7,00 tok/s (W8A8) con batch 1; prefill de 267 y 276 tok/s para prompt de 512 tokens.
- Opciones de despliegue: SDK NPX_Toolkit `npx-llm-b001-1.0-rc5.tgz`, disponible en el portal seguro de Renesas (requiere login myRenesas), con `start-llama-cli.sh`, `start-llama-server.sh` (API compatible con OpenAI segun la model card) y `start-llama-bench.sh`. Requiere xOS v4.32 y el driver de NPU cargado.
- Verificacion de integridad: SHA-256 publicado para ambos ficheros y para el propio paquete del SDK.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Renesas/Qwen2.5-7B-Instruct-GGUF (W8A8) | 7,615 M | 4096 en los ejemplos | 7,00 tok/s decode, 276 tok/s prefill (NPX6, batch 1) | Apache 2.0 | Repositorio HF publico; SDK en portal seguro Renesas |
| Renesas/Qwen2.5-7B-Instruct-GGUF (FP16) | 7,615 M | 4096 en los ejemplos | 4,70 tok/s decode, 267 tok/s prefill (NPX6, batch 1) | Apache 2.0 | Repositorio HF publico; SDK en portal seguro Renesas |
| Qwen/Qwen2.5-7B-Instruct (base) | 7,615 M | no disponible en esta ficha | no disponible | Apache 2.0 | Repositorio HF publico |
| bartowski/Qwen2.5-7B-Instruct-GGUF (FP16) | 7,615 M | no disponible en esta ficha | no disponible | Apache 2.0 (heredada) | Repositorio HF publico |

Los cuatro elementos comparten los mismos pesos en distintos formatos o destinos de ejecucion; la diferencia practica es el precuantizado W8A8 optimizado para NPX6 y los datos de rendimiento asociados. No se dispone de comparativas frente a otros modelos de 7B en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo nuevo: es una cuantizacion de Qwen/Qwen2.5-7B-Instruct, por lo que hereda sus sesgos, su riesgo de alucinacion y sus limitaciones de idioma y contexto.
- El repositorio no documenta la lista de idiomas soportados ni la longitud maxima de contexto del modelo base; la ventana usada en los ejemplos es de 4096 tokens.
- La cuantizacion W8A8 degrada la fidelidad numerica: la divergencia KL frente a F32 pasa de 5,4e-05 a 0,014 y la coincidencia de token principal baja del 99,7 % al 94,9 %. Para tareas sensibles a la precision conviene validar con el fichero FP16.
- El SDK NPX_Toolkit se distribuye en un portal seguro de Renesas con autenticacion myRenesas; no es un artefacto de descarga abierta como el GGUF.
- El driver de la NPU debe cargarse en la placa y el SDK se probo sobre xOS v4.32; versiones distintas de software o de firmware no estan cubiertas por las mediciones.
- El rendimiento es bajo en terminos absolutos (4,70 a 7,00 tokens/s en decode): es adecuado para interacciones cortas o tareas integradas, no para generacion extensiva en tiempo real.
- La licencia Apache 2.0 permite uso comercial, pero cualquier redistribucion debe acompanarse de la licencia y de la atribucion correspondiente al modelo base de Qwen.
- La ficha refleja 16 descargas y 0 likes en el momento de la consulta, y el repositorio se creo el 24 de diciembre de 2026: se trata de un artefacto muy reciente y con poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Renesas/Qwen2.5-7B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- NPX_Toolkit (Space): https://huggingface.co/spaces/Renesas/NPX_Toolkit
- Guia de inicio de NPX_Toolkit: https://renesas-npx-toolkit.static.hf.space/getting-started.html
- R-Car X5H AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- GGUF FP16 de referencia (bartowski): https://huggingface.co/bartowski/Qwen2.5-7B-Instruct-GGUF/blob/8911e8a47f92bac19d6f5c64a2e2095bd2f7d031/Qwen2.5-7B-Instruct-f16.gguf
- Portal seguro de Renesas (SDK): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
