# Xylolabs/Llama-3.2-3B-Instruct-tt-model

## Resumen

Llama-3.2-3B-Instruct-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo meta-llama/Llama-3.2-3B-Instruct sobre hardware Tenstorrent Blackhole (una unica chip P150) mediante el stack tensix-runner y tensix-kernels sobre ttnn 0.83.0, exponiendo un servidor HTTP compatible con la API de OpenAI. No es un modelo entrenado desde cero: es un bundle de inferencia que carga pesos ya cuantizados en formato bfp8-packed (3,79 GB) desde el repositorio hermano Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix.

El modelo base, Llama 3.2 3B Instruct, es un transformer decoder-only de 3.000 millones de parametros con contexto de 128.000 tokens en su version original; en este despliegue la longitud maxima efectiva se limita a 4.224 tokens. La relevancia de este bundle es que ofrece una via de ejecucion de un LLM de 3B en aceleradores Tenstorrent con cuantizacion bfp8 y un servidor OpenAI-compatible, lo que facilita integrarlo en aplicaciones existentes sin reescribir clientes.

El proyecto se declara como iniciativa comunitaria independiente, sin afiliacion ni patrocinio de Tenstorrent Inc. Los scripts y el manifiesto del bundle se publican bajo Apache-2.0, mientras que los pesos heredan la licencia llama3.2 del modelo base de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct) |
| Parametros totales | 3.000 millones (3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.224 tokens en este despliegue (modelo base: 128.000) |
| Tipos de cuantizacion | bfp8-packed (block floating point 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (pesos); Apache-2.0 (scripts y manifiesto del bundle) |
| Formato de pesos | bfp8-packed (3,79 GB), cargados desde Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only con atencion causal, 3.000 millones de parametros y ventana de contexto nativa de 128.000 tokens, afinado por Meta con instrucciones (SFT y RLHF/DPO). El bundle de Xylolabs no modifica la arquitectura: reempaqueta los pesos en formato bfp8-packed y los ejecuta mediante tensix-runner y tensix-kernels sobre la libreria ttnn 0.83.0, compilando kernels TT-NN por longitud de prompt en un directorio `.tt-cache` durante el primer arranque.

La innovacion tecnica del proyecto es la cuantizacion block floating point de 8 bits (bfp8) orientada a las unidades Tensix de Blackhole, junto con el empaquetado como bundle gestionable por tt-model-manager (comandos `pull`, `serve`, `check`, `stop`) que arranca un servidor HTTP OpenAI-compatible. No se han publicado en la informacion disponible datos sobre tokens de entrenamiento, composicion del dataset ni detalles del proceso de cuantizacion mas alla del formato bfp8-packed.

## Capacidades

- Generacion de texto conversacional e instrucciones, heredadas de Llama 3.2 3B Instruct.
- Razonamiento basico y matematicas de nivel medio, limitado por el tamano de 3B.
- Generacion de codigo y asistencia de programacion.
- Soporte de tool calling / function calling (el bundle incluye una comprobacion `tt-model check --tools`).
- Capacidades multilingues del modelo base Llama 3.2 (no se detallan idiomas en la informacion disponible).
- Servidor HTTP compatible con la API de OpenAI para integracion directa con clientes existentes.
- Ejecucion en aceleradores Tenstorrent Blackhole P150 (1 chip), p300 (2 chips) y p300x2 (4 chips).

## Casos de uso

- Asistente conversacional local en hardware Tenstorrent: el bundle expone un endpoint OpenAI-compatible con `max_model_len = 4224`, adecuado para chatbots de soporte con turnos cortos y medios desplegados en un QuietBox 2 sin depender de GPUs.
- Generacion de codigo asistida en entornos on-premise: el soporte de tool calling y la API OpenAI permiten integrarlo en editores o pipelines internos donde no se puede enviar codigo a la nube.
- Prototipado de agentes con function calling: `tt-model check --tools` valida el flujo de llamadas a herramientas, util para experimentar con agentes de un solo paso en un entorno controlado.
- Inferencia de baja latencia en edge con un solo chip P150: con ISL 512 y OSL 128 se obtienen 87,6 ms de TTFT y 103 tokens/s de generacion, suficiente para aplicaciones interactivas de un usuario.
- Evaluacion de cuantizacion bfp8 frente a fp16/bf16: el bundle permite comparar divergencia KL y precision de respuestas frente al modelo original en un mismo hardware.
- Servicio de resumen y extraccion de informacion en documentos de hasta ~4.000 tokens, aprovechando la ventana efectiva del despliegue.
- Banco de pruebas para desarrolladores que quieran portar modelos Llama a Tenstorrent usando tt-model-manager como referencia de empaquetado.

## Benchmarks y rendimiento

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 87,6 | 5.845,9 | 103,03 | 76,2 | 0,665 | 1 chip bfp8-packed (d4096: 91,61) |
| p300 | 512 | 128 | 1 | 61,0 | 8.398,7 | 159,79 | 135,0 | 0,797 | 2 chips bfp8-packed (d4096: 136,20) |
| p300x2 | 512 | 128 | 1 | 50,4 | 10.168,0 | 165,14 | 221,5 | 1,232 | 4 chips bfp8-packed (d4096: 142,95) |

Mediciones realizadas en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible; el autor remite al repositorio Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix para divergencia KL y precision de answer-check.

## Requisitos de hardware

- Inferencia en Tenstorrent Blackhole P150 (1 chip), p300 (2 chips) o p300x2 (4 chips); no se soporta ejecucion en GPU en este bundle.
- Pesos bfp8-packed de 3,79 GB, mas cache de kernels TT-NN en `.tt-cache`.
- Consumo medido: 76,2 W en p150, 135,0 W en p300 y 221,5 W en p300x2 (QuietBox 2, 180 W TDP por chip).
- Requisitos de software: Linux x86_64, TT-KMD >= 2.11, tt-model-manager, ttnn 0.83.0 y SFPI 7.96.0 (provisto por `install.sh`).
- Despliegue mediante tt-model-manager (`tt-model pull`, `tt-model serve --port 20000`) con servidor HTTP OpenAI-compatible.
- No cabe en GPU consumer (RTX 4090, etc.) porque el bundle esta compilado exclusivamente para el stack Tenstorrent; para GPU habria que usar el modelo base con vLLM, llama.cpp u Ollama.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-tt-model | 3B | 4.224 (despliegue) | llama3.2 | Tenstorrent Blackhole | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128.000 | llama3.2 | GPU/CPU | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3B | 32.768 | Apache-2.0 | GPU/CPU | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128.000 | MIT | GPU/CPU | Hugging Face |

La comparativa se centra en el modelo base y alternativas de tamano similar; el bundle de Xylolabs se diferencia por el formato bfp8-packed y el soporte nativo de Blackhole, no por calidad de modelo. No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Servidor HTTP de una sola peticion simultanea (`max_num_seqs = 1`), no apto para cargas concurrentes sin escalado horizontal.
- Ventana de contexto efectiva limitada a 4.224 tokens, muy por debajo de los 128.000 del modelo base.
- Primer arranque lento: compila kernels TT-NN por longitud de prompt en `.tt-cache`.
- Dependencia de versiones concretas (ttnn 0.83.0, TT-KMD >= 2.11, SFPI 7.96.0) y de hardware Tenstorrent Blackhole; no funciona en GPU ni en Wormhole.
- La cuantizacion bfp8 puede introducir degradacion de calidad frente al modelo en fp16/bf16; no se publican metricas de calidad en la ficha.
- Riesgo de alulcinacion inherente a un modelo de 3B, especialmente en tareas de razonamiento largo o contextos extensos.
- Licencia llama3.2 con restricciones de uso comercial y de redistribucion; revisar los terminos de Meta antes de produccion.
- Proyecto comunitario sin afiliacion con Tenstorrent Inc.; soporte y mantenimiento dependen de Xylolabs.
- Sin datos publicados sobre sesgos, idiomas soportados ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-tt-model
- Pesos cuantizados: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
