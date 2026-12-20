# Xylolabs/Llama-3.1-8B-Instruct-tt-model

## Resumen

Llama-3.1-8B-Instruct-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo meta-llama/Llama-3.1-8B-Instruct sobre hardware Tenstorrent Blackhole, concretamente en una chip P150 (32 GB de GDDR6). No se trata de un modelo entrenado desde cero ni de un fine-tune con datos nuevos: es un artefacto de inferencia que empaqueta scripts, servidor compatible con la API de OpenAI y pesos cuantizados en formato bfp8-packed (9,54 GB) procedentes del repositorio Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix.

El objetivo es ofrecer una vía reproducible para servir un LLM de 8.000 millones de parámetros sobre aceleradores Tenstorrent en lugar de GPU convencionales, usando el stack tensix-runner y tensix-kernels sobre ttnn 0.83.0. El modelo base es un transformer denso de 8B parámetros con 128.000 tokens de contexto nativo en su versión original, aunque este paquete limita el servicio a un contexto por defecto de 4.224 tokens y a un único usuario concurrente (max_num_seqs: 1).

Su relevancia radica en que documenta rendimiento medido en hardware Blackhole (TT-QuietBox 2, 180 W TDP): 49,35 tokens/s de generación con una chip P150, 77,30 tokens/s con dos chips y 106,02 tokens/s con cuatro chips, con un consumo de 88,7 W, 150,6 W y 244,4 W respectivamente. Es un proyecto comunitario independiente, no afiliado a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1, modelo base meta-llama/Llama-3.1-8B-Instruct) |
| Parametros totales | 8.000 millones (8B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; 4.224 tokens por defecto en este paquete de servicio |
| Tipos de cuantizacion | bfp8-packed (formato Tenstorrent, 9,54 GB de pesos) |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base Llama 3.1 soporta 8 idiomas oficiales: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | llama3.1 (pesos); scripts y servidor Apache-2.0 |
| Formato de pesos | bfp8-packed (carpeta bfp8-packed/ en el repositorio de pesos) |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.1 8B Instruct de Meta, un transformer decoder-only denso con 8.000 millones de parámetros, atención con RoPE, GQA y ventana de contexto nativa de 128.000 tokens. Fue entrenado por Meta con más de 15 billones de tokens y ajustado con instrucciones y preferencias (RLHF/DPO) para uso conversacional y de herramientas.

Este repositorio concreto no reentrena el modelo: lo adapta para ejecución en Tenstorrent Blackhole mediante cuantización bfp8-packed y kernels Tensix personalizados (tensix-runner y tensix-kernels sobre ttnn 0.83.0). El paquete expone un servidor HTTP compatible con OpenAI y requiere Linux x86_64, una chip Blackhole P150, TT-KMD >= 2.11 y tt-model-manager. La primera ejecución compila kernels TT-NN por longitud de prompt en la caché .tt-cache, lo que introduce latencia inicial. No se documentan innovaciones de decodificación especulativa ni MTP en las mediciones (se indica "plain decode without MTP").

## Capacidades

- Generación de texto conversacional e instructiva en el estilo de Llama 3.1 Instruct.
- Razonamiento multi-paso y seguimiento de instrucciones complejas.
- Generación y edición de código, con soporte de tool calling / function calling (el quickstart incluye `tt-model check --tools`).
- Capacidades multilingües heredadas del modelo base (8 idiomas oficiales de Llama 3.1).
- Servicio mediante API compatible con OpenAI a través de tensix-runner.
- Ejecución en hardware Tenstorrent Blackhole (P150, P300, P300x2) con cuantización bfp8-packed.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Servicio de chat en local sobre hardware Tenstorrent: desplegar un asistente conversacional con API compatible con OpenAI en una chip Blackhole P150, útil en entornos donde no se quiere depender de GPU NVIDIA.
- Evaluación de hardware Tenstorrent en I+D: medir throughput (49,35 tokens/s en P150, 106,02 tokens/s en P300x2) y consumo (88,7-244,4 W) para comparar con alternativas GPU en cargas de inferencia de 8B.
- Asistente de código en estaciones de trabajo con acelerador Blackhole: aprovechar el soporte de tool calling y la generación de código de Llama 3.1 Instruct para autocompletado y refactorización en un contexto de 4.224 tokens.
- Prototipado de agentes con function calling: usar el servidor compatible con OpenAI para conectar herramientas externas en flujos de varios pasos, limitado a un usuario concurrente.
- Investigación en cuantización bfp8: estudiar el impacto de bfp8-packed frente a fp16/bf16 en calidad y latencia sobre arquitectura Tensix.
- Despliegue de bajo consumo en borde: escenarios con restricción energética (88,7 W en P150) donde un modelo 8B Instruct cubre tareas de resumen, clasificación y extracción de información.
- Educación y demostraciones: reproducir un stack completo LLM + servidor en hardware no-GPU con pasos reproducibles (`tt-model pull`, `tt-model serve`).

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card (Blackhole p300c, TT-QuietBox 2, 180 W TDP, batch 1, decodificación plana sin MTP, ttnn 0.83.0):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 162,4 | 3.152,7 | 49,35 | 88,7 | 1,568 | 1 chip bfp8-packed (d4096: 49,31) |
| p300 | 512 | 128 | 1 | 133,1 | 3.847,9 | 77,30 | 150,6 | 1,710 | 2 chips bfp8-packed (d4096: 66,96) |
| p300x2 | 512 | 128 | 1 | 71,2 | 7.192,9 | 106,02 | 244,4 | 2,180 | 4 chips bfp8-packed (d4096: 95,75) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento de pesos: 9,54 GB en bfp8-packed.
- Acelerador requerido: una chip Tenstorrent Blackhole con 32 GB de GDDR6 (P150); escalable a P300 (2 chips) y P300x2 (4 chips).
- Sistema: Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0 (instalado por install.sh si es necesario), ttnn 0.83.0.
- No cabe en GPU de consumo convencional: el paquete está diseñado exclusivamente para hardware Tenstorrent Blackhole, no para CUDA/ROCm.
- Despliegue: tt-model-manager (`tt-model pull`, `tt-model serve --port 20000`, `tt-model check`, `tt-model stop`), con servidor HTTP compatible con OpenAI.
- Latencia y throughput medidos: TTFT de 162,4 ms (p150), 133,1 ms (p300) y 71,2 ms (p300x2) con ISL 512 y OSL 128; generación de 49,35 a 106,02 tokens/s según número de chips; consumo de 88,7 a 244,4 W.
- Primera ejecución: compila kernels TT-NN por longitud de prompt en .tt-cache, lo que añade tiempo de arranque.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Rendimiento publicado |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-tt-model (este) | 8B | 4.224 tokens por defecto (128k en base) | llama3.1 | Tenstorrent Blackhole P150/P300 | 49,35-106,02 tok/s según chips |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128.000 tokens | llama3.1 | GPU NVIDIA/AMD, CPU | ampliamente documentado en benchmarks publicos |
| Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix | 8B | no disponible | llama3.1 | Tenstorrent Blackhole | pesos bfp8-packed (9,54 GB) usados por este paquete |
| Mistral-7B-Instruct-v0.3 | 7,2B | 32.000 tokens | Apache-2.0 | GPU, CPU | benchmarks publicos disponibles |

Nota: la comparativa con Mistral 7B se incluye como referencia de tamaño y licencia permisiva; no se dispone de mediciones directas de este paquete frente a Mistral en el mismo hardware.

## Limitaciones y advertencias

- Servicio de un solo usuario concurrente (max_num_seqs: 1) y contexto por defecto de 4.224 tokens, muy por debajo de los 128.000 tokens del modelo base.
- Requiere hardware específico Tenstorrent Blackhole (32 GB GDDR6), Linux x86_64 y TT-KMD >= 2.11; no es portable a GPU convencionales sin reconvertir pesos.
- La primera ejecución compila kernels TT-NN por longitud de prompt en .tt-cache, lo que incrementa la latencia de arranque.
- Cuantización bfp8-packed: puede degradar ligeramente la calidad frente a fp16/bf16; no se han publicado evaluaciones de calidad en la información disponible.
- Riesgo de alucinación inherente al modelo base Llama 3.1 8B Instruct, especialmente en tareas factuales y contextos largos.
- Licencia llama3.1 para los pesos: impone restricciones de uso comercial (política de uso aceptable de Llama 3.1) que deben revisarse antes de producción.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Idiomas soportados no documentados en este paquete; se heredan del modelo base (8 idiomas oficiales de Llama 3.1).
- Sin datos de benchmarks de calidad (MMLU, HumanEval, GSM8K) publicados para este artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-tt-model
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Pesos bfp8-packed: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
