# Xylolabs/Qwen3-4B-DX-M1

## Resumen

Qwen3-4B-DX-M1 es un empaquetado en INT8 del modelo Qwen/Qwen3-4B de Alibaba, preparado por Xylolabs para ejecutarse en el acelerador de borde DEEPX DX-M1 mediante el runtime dx-open-runtime. No es un modelo nuevo: es una cuantizacion y conversion de formato (DXNN v9) orientada a inferencia en NPU de bajo consumo, no a GPU de servidor.

El paquete ocupa 10,3 GB en el repositorio de Hugging Face e incluye grafo de decodificacion y grafo de prefill con S=16. Su relevancia radica en que permite desplegar un LLM de 4.000 millones de parametros en hardware de borde (formato M.2) con un footprint de inferencia de 3,76 GiB en decodificacion, lo que lo situa en el rango de dispositivos embebidos con memoria limitada.

La licencia se mantiene en Apache 2.0, heredada del modelo base, lo que facilita su uso comercial siempre que se respeten las condiciones de atribucion del upstream y del empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B); empaquetado como grafo DXNN v9 para NPU DEEPX DX-M1 |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en la configuracion de ejemplo del runtime (`--ctx 512`); la ventana nativa del modelo base no se detalla en la informacion proporcionada |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | no disponible en la model card (heredados del modelo base Qwen3-4B, no listados explicitamente) |
| Licencia | Apache 2.0 |
| Formato de pesos | DXNN v9 (pack + graphs + prefill_s16), consumido por dx-open-runtime; no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B, un transformer denso de 4.000 millones de parametros desarrollado por Alibaba. Xylolabs no ha reentrenado el modelo: ha realizado una cuantizacion a INT8 y una compilacion a grafos DXNN v9 especificos para el NPU DEEPX DX-M1. El paquete incluye un grafo de decodificacion y un grafo de prefill con tamano de secuencia S=16, lo que permite separar las fases de prefill y decodificacion en el runtime.

No se proporcionan en la informacion disponible datos sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO. Tampoco se detallan innovaciones tecnicas del empaquetado mas alla de la propia cuantizacion INT8 y la compilacion a grafos DXNN. El runtime dx-open-runtime es de codigo abierto (Rust, rama feat/dx-llm-supergraphs) y se invoca mediante el binario dx_open_llm con flags como `--prefill`, `--fast` y `--fast-math`.

## Capacidades

- Generacion de texto autoregresiva en modo greedy (la configuracion de benchmark usa 128 tokens de entrada y 128 de salida).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3-4B (no verificados en la model card).
- Soporte de etiquetas think heredado de Qwen3 (la model card no lo menciona explicitamente).
- Inferencia en NPU de borde DEEPX DX-M1 en formato M.2, con footprint reducido.
- Prefill y decodificacion separados en grafos, con soporte de prefill S=16.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion proporcionada.

## Casos de uso

- Inferencia en dispositivos de borde con NPU DEEPX DX-M1: el paquete esta disenado para ejecutarse en el acelerador DX-M1 en formato M.2 con un footprint de 3,76 GiB en decodificacion, lo que permite desplegar un LLM de 4B en hardware embebido con memoria limitada.
- Asistentes locales sin conexion: al ejecutarse en un NPU de bajo consumo, el modelo puede integrarse en dispositivos que operan sin acceso a la nube, con latencia de 125,90 ms por token en la configuracion medida.
- Procesamiento de prompts cortos en tiempo real: con TTFT de 1434,4 ms para 128 tokens de entrada, es adecuado para tareas interactivas de baja latencia en el borde.
- Clasificacion y generacion de respuestas en flujos de atencion al cliente embebidos: el modelo puede gestionar conversaciones de hasta 512 tokens de contexto en la configuracion de ejemplo del runtime.
- Prototipado de pipelines de IA en hardware DEEPX: el runtime dx-open-runtime y el binario dx_open_llm permiten compilar y ejecutar el modelo con flags de prefill y fast-math para experimentacion.
- Evaluacion de cuantizacion INT8 en NPU: el paquete incluye metricas de calidad (WikiText-2 KL de 0,00959 y Chat KL de 0,01233) que permiten comparar la fidelidad del empaquetado frente al modelo base.
- Despliegue en entornos con restricciones de memoria: el footprint de 7,16 GiB con prefill S=16 y 3,76 GiB en decodificacion encaja en dispositivos con 8 GB de memoria.

## Benchmarks y rendimiento

Datos medidos en DEEPX DX-M1 M.2 con `dx_open_llm`, `dxm1-open 3.2.2`, 128 tokens de entrada y 128 de salida en modo greedy, mediana de 10 ejecuciones:

| Metrica | Valor |
|---|---|
| Footprint | 3,76 GiB en decodificacion / 7,16 GiB con prefill S=16 |
| TTFT / Decodificacion | 1434,4 ms / 7,94 tok/s (125,90 ms/tok) |
| WikiText-2 KL | 0,00959 (96,5 %) |
| Chat KL | 0,01233 (95,2 %) |
| Answer check | 29/33 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K para este empaquetado.

## Requisitos de hardware

- VRAM/memoria estimada: 3,76 GiB en decodificacion y 7,16 GiB con prefill S=16 en el NPU DEEPX DX-M1.
- GPU recomendadas: no aplica; el paquete esta compilado para el NPU DEEPX DX-M1 en formato M.2, no para GPU.
- Cabe en GPU consumer: no, el formato DXNN v9 no es compatible con CUDA ni con llama.cpp.
- Opciones de despliegue: dx-open-runtime (binario dx_open_llm, compilado en Rust con `cargo build --release --bin dx_open_llm`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 1434,4 ms y 7,94 tok/s (125,90 ms/tok) en la configuracion medida con 128 tokens de entrada y salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3-4B-DX-M1 | 4B | 512 (config. ejemplo) | DXNN v9 INT8 | Apache 2.0 | NPU DEEPX DX-M1 |
| Qwen/Qwen3-4B (base) | 4B | no disponible en esta ficha | safetensors | Apache 2.0 | GPU/CPU |
| Alternativas INT8 para borde | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otras alternativas de borde no esta disponible en la informacion proporcionada. Frente al modelo base Qwen3-4B, la diferencia principal es el formato de despliegue (DXNN v9 frente a safetensors) y el hardware objetivo (NPU DX-M1 frente a GPU/CPU).

## Limitaciones y advertencias

- El paquete solo es ejecutable en el NPU DEEPX DX-M1 mediante dx-open-runtime; no es portable a GPU, CPU ni a otros runtimes como llama.cpp o vLLM.
- La cuantizacion INT8 introduce perdida de fidelidad respecto al modelo base: WikiText-2 KL de 0,00959 (96,5 %) y Chat KL de 0,01233 (95,2 %) segun la model card.
- El answer check de 29/33 indica que un 12 % de las respuestas evaluadas no supera la comprobacion, lo que sugiere riesgo de errores en tareas de precision.
- La configuracion de ejemplo limita el contexto a 512 tokens; no se documenta la ventana nativa del modelo base en el empaquetado.
- El throughput de 7,94 tok/s es bajo para aplicaciones interactivas exigentes.
- No se documentan sesgos, idiomas soportados ni restricciones adicionales del empaquetado mas alla de la licencia Apache 2.0 heredada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.
- Las etiquetas think heredadas de Qwen3 pueden aparecer en las salidas si no se gestionan en el postprocesado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-DX-M1
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B/tree/1cfa9a7208912126459214e8b04321603b3df60c
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks: BENCHMARKS.md (referenciado en la model card)
- Manifiesto del paquete: MANIFEST (referenciado en la model card)
