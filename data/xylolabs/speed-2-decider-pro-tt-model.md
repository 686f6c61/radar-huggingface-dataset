# Xylolabs/Speed-2-Decider-Pro-tt-model

## Resumen

Speed-2-Decider-Pro-tt-model es un paquete de despliegue, publicado por Xylolabs, que permite ejecutar el modelo sKT-Ai-Labs/Speed-2-Decider-Pro sobre hardware Tenstorrent Blackhole P150 mediante un servidor HTTP compatible con la API de OpenAI. No se trata de un modelo entrenado desde cero ni de un fine-tune original: es un artefacto de inferencia acompañado de manifiesto, scripts de instalación (install.sh con commits de tensix-runner y tensix-kernels fijados) y pesos preconvertidos a bfp8-packed (1,21 GB, revisión 53867de079a1).

El modelo base es sKT-Ai-Labs/Speed-2-Decider-Pro, del que no se dispone de ficha técnica detallada en la información proporcionada. El paquete está pensado para entornos con aceleradores Tenstorrent Blackhole (P150 o tarjetas p300c dentro de QuietBox 2), usando tt-model-manager para descarga, arranque y comprobación del endpoint, sobre ttnn==0.83.0.

Su relevancia radica en que ofrece una ruta de ejecución reproducible y de baja potencia (40,5 W medidos en el perfil P150 de un solo chip) para un modelo de generación de texto, con licencia Apache-2.0 en scripts y pesos. Las cifras publicadas muestran un TTFT de 61,4 ms y una tasa de generación de 662,56 tokens/s para ISL 512 y OSL 128 con un usuario.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: sKT-Ai-Labs/Speed-2-Decider-Pro) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 4.224 tokens (max_model_len configurado en el servidor) |
| Tipos de cuantización | bfp8-packed |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y pesos; el modelo base es también Apache-2.0) |
| Formato de pesos | bfp8-packed (carpeta bfp8-packed/, 1,21 GB, revisión 53867de079a1) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo base sKT-Ai-Labs/Speed-2-Decider-Pro, ni sobre su número de parámetros, composición de datos de entrenamiento o procesos de ajuste (RLHF/DPO). Lo que sí está documentado es el proceso de despliegue: los pesos se convierten a bfp8-packed (formato Tensix de 8 bits) y se ejecutan sobre ttnn==0.83.0 con las librerías tensix-runner y tensix-kernels de Xylolabs, cuyos commits quedan fijados en install.sh para garantizar reproducibilidad.

El servidor expone una API HTTP compatible con OpenAI y compila kernels TT-NN por longitud de prompt en la primera ejecución, almacenándolos en la caché .tt-cache. No hay datos sobre técnicas de atención especiales, decodificación especulativa o entrenamiento distribuido en el material disponible.

## Capacidades

- Generación de texto en inglés (pipeline_tag: text-generation; verificación de arranque con "Say hello in one sentence.").
- Exposición como servidor HTTP compatible con OpenAI (chat/completions estándar vía tt-model serve en el puerto indicado).
- Inferencia con prompts de hasta 4.224 tokens (max_model_len).
- Ejecución sobre acelerador Tenstorrent Blackhole P150 con una sola petición concurrente (max_num_seqs = 1).
- No hay constancia de soporte de tool calling, function calling, agentes, capacidades multimodales, audio ni modo de razonamiento extendido en la información proporcionada.
- Idiomas adicionales al inglés: no disponible.

## Casos de uso

- Asistente de chat local en hardware Tenstorrent: el servidor compatible con OpenAI permite integrar el modelo en aplicaciones existentes que ya consumen la API de OpenAI cambiando únicamente la URL base y la clave, sin modificar el cliente.
- Despliegue en entornos con límite térmico o de potencia: con 40,5 W medidos en el perfil P150, el paquete es adecuado para cajas de borde (edge) como QuietBox 2 donde el consumo es un requisito duro.
- Evaluación de modelos de generación de texto en silicio Tensix: investigadores que quieran medir TTFT, throughput y precisión de respuestas en Blackhole sin partir de cero pueden usar el manifiesto y las APIs de tt-model.
- Generación de texto por lotes corta y controlada: con OSL de hasta 128 tokens y un solo usuario concurrente, encaja en tareas de producción como resúmenes breves o completado de textos cortos donde no se necesita alta concurrencia.
- Demostraciones técnicas e integración continua: la comprobación automatizada (tt-model check) y la gestión de ciclo de vida (pull/serve/stop) permiten incluir el modelo en pipelines de verificación de compatibilidad de versiones de TT-KMD, ttnn y kernels.
- Prototipado de aplicaciones sobre Blackhole con CUDA-free: equipos que despliegan en hardware no-NVIDIA pueden usar este bundle como referencia reproducible, con dependencias fijadas por commit.

## Benchmarks y rendimiento

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 61,4 | 8.345,1 | 662,56 | 40,5 | 0,055 | 1 chip, bfp8-packed (d4096: 579,51) |

Medidas realizadas en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn==0.83.0). No hay datos publicados de MMLU, HumanEval, GSM8K ni otros benchmarks de calidad en la información disponible; el repositorio de pesos (Xylolabs/Speed-2-Decider-Pro-Tenstorrent-Tensix) indica que contiene métricas de divergencia KL y precisión de answer-check, pero sus valores no se incluyen aquí.

## Requisitos de hardware

- Acelerador obligatorio: Tenstorrent Blackhole P150 (un chip) o tarjetas p300c en QuietBox 2; no se documenta soporte para GPU convencionales.
- Memoria: pesos en bfp8-packed de 1,21 GB; el espacio adicional lo ocupa la caché .tt-cache de kernels compilados.
- Software: Linux x86_64, TT-KMD >= 2.11, ttnn==0.83.0, SFPI 7.96.0 (instalado por install.sh si es necesario) y tt-model-manager.
- Despliegue: tt-model pull/serve/check/stop; servidor HTTP compatible con OpenAI. No se documenta soporte de vLLM convencional, llama.cpp, Ollama ni TGI (la etiqueta vllm en el modelo no viene acompañada de instrucciones para GPU).
- Concurrencia y latencia: single-request (max_num_seqs = 1). Con ISL 512 y OSL 128 el TTFT es de 61,4 ms y la velocidad de generación de 662,56 tok/s; el throughput de prefill es de 8.345,1 tok/s.
- Consumo medido: 40,5 W en el perfil P150 (0,055 J/tok).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (ni paquetes para Blackhole ni pesos del propio modelo base comparados con alternativas).

## Limitaciones y advertencias

- Servidor de una sola petición simultánea (max_num_seqs = 1): no soporta cargas con múltiples usuarios concurrentes sin añadir una capa de colas.
- Longitud máxima de 4.224 tokens (max_model_len): limita conversaciones, documentos y razonamiento de cadena larga.
- La primera ejecución compila kernels TT-NN por longitud de prompt en .tt-cache; la primera petición tendrá mayor latencia y ocupará disco.
- No se han documentado idiomas soportados ni sesgos conocidos del modelo base.
- Riesgo de alucinación: no hay información sobre evaluación de fidelidad del modelo base; se recomienda validar en tareas sensibles.
- El paquete depende de versiones concretas (ttnn==0.83.0, TT-KMD >= 2.11, SFPI 7.96.0 y commits fijados de tensix-runner/tensix-kernels): cualquier actualización puede romper la compatibilidad.
- Licencia Apache-2.0 en scripts y en el modelo base; no obstante, verificar el NOTICE y las condiciones del modelo base antes de redistribución.
- Este proyecto es independiente de Tenstorrent Inc.; Blackhole, Tensix y Wormhole son marcas registradas de Tenstorrent Inc.
- El número de descargas y likes es 0 en el momento de la consulta y el modelo se creó el 2026-12-20: se trata de un paquete muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-tt-model
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider-Pro
- Pesos convertidos: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-Tenstorrent-Tensix
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tenstorrent/tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (recursos de marca): https://github.com/XylolabsInc/tensix-bfp-gptq
