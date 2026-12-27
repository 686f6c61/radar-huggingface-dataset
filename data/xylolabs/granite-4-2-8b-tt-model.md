# Xylolabs/granite-4.2-8b-tt-model

## Resumen

`Xylolabs/granite-4.2-8b-tt-model` es un paquete de despliegue (bundle) publicado por Xylolabs que permite ejecutar el modelo `ibm-granite/granite-4.2-8b` de IBM en hardware Tenstorrent Blackhole, en concreto en una tarjeta `P150`, mediante `tensix-runner` (ruta TT-NN estándar) sobre `ttnn==0.83.0`. No se trata de un modelo entrenado desde cero, sino de una distribución que empaqueta manifiesto, scripts de instalación y pesos en formato `bfp8-pack` (cuantización en bloque de 8 bits para el acelerador Tensix) y expone un servidor HTTP compatible con la API de OpenAI.

El problema que resuelve es la portabilidad de un LLM de 8.000 millones de parámetros a aceleradores Blackhole para inferencia local de baja potencia (180 W TDP en QuietBox 2). La versión publicada ocupa unos 10,12 GB en pesos `bfp8-packed`, procede del checkpoint `Xylolabs/granite-4.2-8b-Tenstorrent-Tensix` (revisión `6eb00f978d72`) y se gestiona con `tt-model` de Tenstorrent. Su relevancia actual es acotada pero clara: es una de las primeras integraciones documentadas de la familia Granite 4.x en silicio Blackhole con soporte de tool calling y modo de razonamiento opcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de ibm-granite/granite-4.2-8b); empaquetada para TT-NN/Tensix |
| Parametros totales | 8.000 millones (8b segun el identificador del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.224 tokens en el servidor HTTP (`max_model_len = 4224`); la del modelo base no se detalla en la informacion disponible |
| Tipos de cuantizacion | bfp8-packed (bloque de 8 bits para Tensix); no se listan otros formatos |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (scriptos y manifiesto); pesos heredan la licencia de ibm-granite/granite-4.2-8b (Apache-2.0) |
| Formato de pesos | bfp8-packed (directorio `bfp8-packed/`, 10,12 GB); no safetensors ni GGUF en este bundle |

## Arquitectura y entrenamiento

El modelo subyacente es `ibm-granite/granite-4.2-8b`, un transformer denso de la familia Granite 4.x de IBM. El bundle de Xylolabs no modifica el entrenamiento: adopta los pesos originales y los reempaqueta en `bfp8-packed` para ejecutarse en la pila TT-NN sobre Blackhole. La ruta de inferencia usa `tensix-runner` (ruta stock TT-NN), compilando kernels TT-NN por longitud de prompt en un directorio `.tt-cache` en el primer arranque, lo que implica una penalización inicial de compilación.

No se proporcionan en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF, DPO o ajuste por refuerzo. Tampoco se detallan innovaciones técnicas específicas del modelo base. La innovación del bundle es de despliegue: cuantización bfp8-packed, servidor HTTP OpenAI-compatible con `max_num_seqs = 1`, y soporte de modo de razonamiento activable por encuesta mediante `chat_template_kwargs.enable_thinking`.

## Capacidades

- Generación de texto en inglés (idiomas no detallados en la información disponible).
- Soporte de tool calling / function calling: el bundle incluye comprobación `tt-model check --tools` y, en el changelog de 2026-12-27, la devolución de resultados de herramientas en el formato propio del modelo.
- Modo de razonamiento opcional: desactivado por defecto, se activa con `chat_template_kwargs.enable_thinking = true`; utiliza etiquetas think en la plantilla de chat.
- Razonamiento multi-paso y agentes: apto para flujos de agente sencillos, limitado por `max_num_seqs = 1` y contexto de 4.224 tokens.
- Integración con herramientas del ecosistema `tt-model` (pull, serve, check, stop) y con `tt-model-manager`.
- Compatibilidad con clientes OpenAI (API HTTP).
- No se documenta soporte de visión, audio ni multimodalidad.

## Casos de uso

- Asistente local en hardware Blackhole: ejecutar un LLM de 8B en una tarjeta `P150` con 69,7 W para pruebas de concepto de inferencia en el borde, aprovechando el servidor HTTP compatible con OpenAI.
- Agentes de programación en local: el bundle se presenta con un prompt para agentes de código, por lo que encaja en flujos donde un agente invoca herramientas y el modelo devuelve tool results en su formato nativo.
- Evaluación de cuantización bfp8: comparar la degradación de calidad (KL divergence y answer-check accuracy publicados en el repo hermano) frente al modelo original en fp16/bf16.
- Procesamiento por lotes de prompts de hasta 4.224 tokens: generar resúmenes o respuestas estructuradas con un único usuario por servidor, adecuado para pipelines no concurrentes.
- Prototipado de aplicaciones de razonamiento: activar `enable_thinking` para tareas que requieran cadena de pensamiento frente a respuestas directas.
- Integración en CI/CD de pruebas de inferencia: el script `tt-model check` permite automatizar comprobaciones de arranque, herramientas y respuestas antes de promocionar configuraciones.
- Despliegue en QuietBox 2 con varios chips: escalar perfiles p150, p300 y p300x2 según latencia y consumo de energía según los datos de la tabla de rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican métricas de rendimiento del servidor HTTP en QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 117,7 | 4.348,2 | 28,00 | 69,7 | 2,497 | 1 chip bfp8-packed (d4096: 26,38) |
| p300 | 512 | 128 | 1 | 94,6 | 5.411,9 | 30,92 | 101,4 | 3,309 | 2 chips bfp8-packed (d4096: 28,82) |
| p300x2 | 512 | 128 | 1 | 95,6 | 5.357,1 | 34,31 | 180,9 | 5,307 | 4 chips bfp8-packed (d4096: 31,75) |

## Requisitos de hardware

- Hardware objetivo: Blackhole `P150` (1 chip), `p300c` (2 chips) y `p300x2` (4 chips) en QuietBox 2, con 180 W TDP en el chasis citado.
- Pesos: 10,12 GB en `bfp8-packed/`; se requiere almacenamiento y memoria para la carga y el caché `.tt-cache`.
- Sistema: Linux x86_64, TT-KMD >= 2.11 y SFPI 7.96.0 (provisionado por `install.sh` en el venv del bundle).
- Opciones de despliegue: servidor HTTP OpenAI-compatible mediante `tensix-runner` / `tt-model serve --port 20000` y gestor `tt-model-manager`; no se documentan rutas vLLM, llama.cpp, Ollama ni TGI en este bundle (aunque la etiqueta `vllm` aparece en los tags).
- Latencia y rendimiento estimados: ver tabla de benchmarks (TTFT 94,6–117,7 ms; generación 28,00–34,31 tok/s; consumo 69,7–180,9 W).
- No cabe en GPU de consumo convencional: requiere silicio Tenstorrent Blackhole y la pila TT-NN.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Estado |
|---|---|---|---|---|---|
| Xylolabs/granite-4.2-8b-tt-model | 8.000 M (denso) | 4.224 tokens en servidor HTTP | 1–4 chips Blackhole (P150/p300c/p300x2) | Apache-2.0 | Publicado el 2026-12-20, 0 descargas |
| ibm-granite/granite-4.2-8b | 8.000 M (denso) | No disponible en la informacion | GPU estandar (CUDA/ROCm) | Apache-2.0 | Modelo base oficial |
| Xylolabs/granite-4.2-8b-Tenstorrent-Tensix | 8.000 M (denso) | No disponible | Chip Tensix (Blackhole) | Apache-2.0 | Checkpoint hermano con pesos `bfp8-packed/` |

No se dispone de datos de rendimiento de alternativas en la misma categoría de hardware en la información proporcionada.

## Limitaciones y advertencias

- Servidor HTTP de una sola petición concurrente (`max_num_seqs = 1`): inadecuado para cargas de producción con múltiples usuarios por instancia.
- Contexto truncado a 4.224 tokens (`max_model_len = 4224`), lo que limita el razonamiento sobre documentos largos y agentes que acumulen muchas vueltas.
- Primer arranque con compilación de kernels TT-NN por longitud de prompt en `.tt-cache`: la primera respuesta puede ser muy lenta.
- Riesgo de alucinación estándar de modelos de 8B; no se publican métricas de calidad en este paquete.
- Idiomas soportados no especificados en la información disponible; no asumir multilingüismo amplio sin verificar el modelo base.
- Restricciones de licencia: el bundle y el modelo base son Apache-2.0, lo que permite uso comercial, pero se deben conservar `LICENSE` y `NOTICE`; el proyecto es independiente y no está afiliado ni respaldado por Tenstorrent Inc.
- Uso exclusivo en hardware Blackhole: no portable a GPU CUDA/ROCm ni CPU con este empaquetado.
- Requiere Linux x86_64, TT-KMD >= 2.11 y `ttnn==0.83.0`; otras versiones de la pila no están soportadas según la card.
- Las métricas de rendimiento están medidas en QuietBox 2 (4x `p300c`, 180 W TDP) y pueden no reproducirse en otras configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-tt-model
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Checkpoint de pesos: https://huggingface.co/Xylolabs/granite-4.2-8b-Tenstorrent-Tensix
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Gestor `tt-model`: https://github.com/tenstorrent/tt-model-manager
- Paper, blog o demo adicionales: no disponible en la información proporcionada
