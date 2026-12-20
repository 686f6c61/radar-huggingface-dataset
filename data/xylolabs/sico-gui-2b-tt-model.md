# Xylolabs/Sico-GUI-2B-tt-model

## Resumen

Sico-GUI-2B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo microsoft/Sico-GUI-2B sobre aceleradores Tenstorrent Blackhole (perfil P150, un chip). No es un modelo entrenado desde cero: se trata de un bundle que incluye manifiesto, scripts de instalación y pesos cuantizados en formato bfp8 (4,45 GB) alojados en el repositorio Xylolabs/Sico-GUI-2B-Tenstorrent-Tensix, servidos mediante tensix-runner y tensix-kernels sobre ttnn 0.83.0 con un servidor HTTP compatible con la API de OpenAI.

El modelo base, microsoft/Sico-GUI-2B, es un modelo de 2.000 millones de parámetros orientado a la interacción con interfaces gráficas (GUI) y a la generación de texto, con arquitectura de la familia Qwen3 según las etiquetas del repositorio. La relevancia de esta ficha radica en que demuestra la portabilidad de un modelo de 2B a hardware no-GPU (Blackhole P150/P300) con cuantización bfp8 nativa de Tensix, ofreciendo métricas de rendimiento medidas en QuietBox 2.

El bundle está pensado para desarrolladores que quieran servir el modelo en Linux x86_64 con TT-KMD >= 2.11 y tt-model-manager, con un servidor de una sola petición simultánea y contexto máximo de 4224 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3 (según etiquetas del repositorio; detalles de capas y atención no disponibles) |
| Parámetros totales | 2B (según nombre del modelo base) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4224 tokens (max_model_len del servidor) |
| Tipos de cuantización | bfp8 (formato Tensix); pesos en bfp8 de 4,45 GB |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos del modelo base); scripts y manifiesto del bundle Apache-2.0 |
| Formato de pesos | bfp8 (carpeta bfp8/ del repo Xylolabs/Sico-GUI-2B-Tenstorrent-Tensix, commit d9ab9eb8f00e) |

## Arquitectura y entrenamiento

El modelo base microsoft/Sico-GUI-2B emplea una arquitectura transformer de la familia Qwen3, con 2.000 millones de parámetros. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO en la información proporcionada.

El bundle de Xylolabs no modifica la arquitectura: cuantiza los pesos a bfp8 (block floating point de 8 bits, formato nativo de los núcleos Tensix) y los empaqueta para ejecutarse con tensix-runner y tensix-kernels sobre ttnn 0.83.0. La primera ejecución compila kernels TT-NN por longitud de prompt en el directorio `.tt-cache`, lo que introduce una latencia inicial. El servidor expone un endpoint compatible con OpenAI y soporta verificación de tool calling mediante `tt-model check --tools`.

## Capacidades

- Generación de texto en un servidor HTTP compatible con OpenAI.
- Soporte de tool calling / function calling (verificable con `tt-model check --tools`).
- Orientación a tareas de interfaz gráfica (GUI) heredada del modelo base Sico-GUI-2B.
- Razonamiento multi-paso y uso como agente: no confirmado explícitamente en la documentación del bundle.
- Capacidades multilingües: no disponibles.
- Capacidades de visión y audio: el modelo base podría soportarlas, pero este bundle solo sirve texto; las entradas de imagen y audio no se enrutan por el endpoint HTTP.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Automatización de tareas GUI en entornos controlados: el modelo base está especializado en interacción con interfaces gráficas; el bundle permite desplegarlo en hardware Tenstorrent de bajo consumo (63 W en P150) para agentes que interpretan pantallas y generan acciones.
- Servicio de generación de texto en edge computing: con 63 W de consumo en un chip Blackhole P150 y 102,71 tokens/s de generación, es adecuado para despliegues en entornos con restricciones térmicas o de espacio donde no se quiere una GPU.
- Asistentes con tool calling: el servidor compatible con OpenAI y la verificación de herramientas permiten integrarlo en pipelines que invocan funciones externas (APIs, bases de datos) mediante el protocolo estándar.
- Prototipado de aplicaciones de agentes GUI: los 4224 tokens de contexto permiten mantener el historial de una tarea de interacción con interfaz junto con las instrucciones del sistema.
- Evaluación de hardware Tenstorrent: el bundle sirve como referencia reproducible para medir TTFT, throughput y consumo en Blackhole P150, P300 y P300x2 antes de comprometer infraestructura.
- Despliegue en entornos de investigación con requisitos de licencia permisiva: al ser MIT sobre los pesos y Apache-2.0 sobre los scripts, se puede integrar en productos comerciales sin restricciones de copyleft.
- Servicio de un solo usuario en estaciones de trabajo: con `max_num_seqs = 1`, encaja en escenarios de asistente personal o herramientas internas de baja concurrencia.

## Benchmarks y rendimiento

Métricas de rendimiento publicadas en la model card, medidas en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0), con ISL 512, OSL 128 y 1 usuario:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 78,9 | 6.493,2 | 102,71 | 63,0 | 0,571 | 1 chip bfp8 (d4096: 101,59) |
| p300 | 512 | 128 | 1 | 78,1 | 6.554,4 | 136,80 | 111,3 | 0,716 | 2 chips bfp8 (d4096: 133,25) |
| p300x2 | 512 | 128 | 1 | 62,0 | 8.253,0 | 205,54 | 200,6 | 0,922 | 4 chips bfp8 (d4096: 197,03) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card remite al repositorio Xylolabs/Sico-GUI-2B-Tenstorrent-Tensix para divergencia KL y precisión de answer-check.

## Requisitos de hardware

- VRAM / memoria: pesos en bfp8 de 4,45 GB; el bundle requiere Linux x86_64, Blackhole P150, TT-KMD >= 2.11 y tt-model-manager.
- GPU recomendadas: no aplica; el modelo está empaquetado para aceleradores Tenstorrent Blackhole (P150, P300, P300x2). No se indica soporte para GPU NVIDIA, AMD ni Apple.
- Cabe en GPU de consumo: no disponible; el bundle está orientado exclusivamente a Blackhole.
- Opciones de despliegue: tt-model-manager (`tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`), servidor HTTP compatible con OpenAI en el puerto 20000; tensix-runner y tensix-kernels sobre ttnn 0.83.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este bundle (aunque la etiqueta `vllm` aparece en el repositorio).
- Latencia y throughput: TTFT de 62,0 a 78,9 ms; generación de 102,71 a 205,54 tokens/s según número de chips; consumo de 63,0 a 200,6 W; eficiencia de 0,571 a 0,922 J/token.
- Primera ejecución: compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que añade latencia inicial.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad del modelo base ni de comparativas publicadas en la información proporcionada. La comparación se limita a características estructurales:

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-2B-tt-model (este) | 2B | 4224 tokens | MIT (pesos) / Apache-2.0 (scripts) | Tenstorrent Blackhole P150/P300 | Hugging Face, bundle tt-model |
| microsoft/Sico-GUI-2B | 2B | no disponible | MIT | GPU (no especificado) | Hugging Face |
| Xylolabs/Sico-GUI-2B-Tenstorrent-Tensix | 2B | no disponible | MIT (pesos) | Tenstorrent Blackhole | Hugging Face (pesos bfp8) |

No se han identificado en la información disponible alternativas comparables de otros fabricantes para el mismo caso de uso (GUI + Tenstorrent).

## Limitaciones y advertencias

- Servidor de una sola petición simultánea (`max_num_seqs = 1`), lo que limita el despliegue a escenarios de un único usuario o baja concurrencia.
- Contexto máximo de 4224 tokens, insuficiente para tareas que requieran ventanas largas.
- Solo sirve texto en este bundle: las entradas de imagen y audio no se enrutan por el endpoint HTTP, aunque el modelo base pueda soportarlas.
- La primera ejecución compila kernels TT-NN por longitud de prompt en `.tt-cache`, añadiendo latencia y uso de disco.
- Requiere hardware específico (Blackhole P150, TT-KMD >= 2.11, Linux x86_64) y no es portable a GPU convencionales.
- No se dispone de datos sobre sesgos, tasa de alucinación ni comportamiento multilingüe del modelo base.
- Las métricas de rendimiento publicadas corresponden a un entorno concreto (QuietBox 2, ttnn 0.83.0) y pueden variar en otros despliegues.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- La licencia MIT de los pesos permite uso comercial, pero conviene verificar las condiciones del modelo base microsoft/Sico-GUI-2B antes de producción.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/Sico-GUI-2B-tt-model
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Pesos bfp8: https://huggingface.co/Xylolabs/Sico-GUI-2B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tensix-bfp-gptq (repositorio de assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
