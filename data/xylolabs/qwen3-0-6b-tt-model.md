# Xylolabs/Qwen3-0.6B-tt-model

## Resumen

Xylolabs/Qwen3-0.6B-tt-model es un paquete de despliegue listo para ejecutar el modelo Qwen/Qwen3-0.6B sobre un chip Tenstorrent Blackhole P150, publicado por Xylolabs. No se trata de un modelo nuevo: es un bundle de scripts, servidor y pesos cuantizados en formato bfp4-packed (0,88 GB) que permiten servir el modelo mediante una API HTTP compatible con OpenAI usando los motores tensix-runner y tensix-kernels sobre ttnn 0.83.0.

El problema que resuelve es la puesta en marcha de un LLM de 0,6B de Qwen en aceleradores Tenstorrent de forma reproducible: el paquete integra la gestión con tt-model-manager, la compilación de kernels TT-NN y los pesos cuantizados en un único flujo de comandos pull/serve/check/stop. Es relevante para evaluar inferencia local sobre hardware RISC-V/Tensix, ya que ofrece mediciones de TTFT, generación por segundo y consumo energético en configuraciones de una, dos y cuatro chips.

El modelo base es Qwen3-0.6B, un transformer de 0,6B parámetros con ventana de contexto por defecto de 4.224 tokens en este despliegue, modo thinking desactivado por defecto y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-0.6B) |
| Parametros totales | 0,6B (según el nombre del modelo base Qwen3-0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.224 tokens por defecto en este despliegue; capacidad máxima del modelo base no disponible |
| Tipos de cuantizacion | bfp4-packed (formato de pesos del bundle, 0,88 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | bfp4-packed (cargado desde Xylolabs/Qwen3-0.6B-Tenstorrent-Tensix, revisión 4c5d5db4b87b) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3-0.6B, un transformer de 0,6B parámetros entrenado por el equipo Qwen. Esta publicación no aporta detalles adicionales sobre datos de entrenamiento (número de tokens, composición del dataset ni si se usó RLHF/DPO); esos datos corresponden a la model card del modelo base y aquí aparecen como no disponibles.

La contribución técnica de este bundle está en el plano de la ejecución: pesos cuantizados en bfp4-packed para el chip Blackhole, kernels Tensix compilados con tensix-kernels y una pila de servidor OpenAI-compatible gestionada por tt-model-manager. En la primera ejecución se compilan kernels TT-NN por longitud de prompt en `.tt-cache`. Se menciona también un código de "thin" y despliegue sin MTP (multi-token prediction) en las mediciones publicadas.

## Capacidades

- Generación de texto con plantilla de chat compatible con la de Qwen3.
- Modo thinking controlado por petición mediante `"chat_template_kwargs": {"enable_thinking": true}`; desactivado por defecto.
- Soporte de tool calling, comprobable con `tt-model check --tools`; las etiquetas de herramienta en las respuestas se conservan.
- Razonamiento de múltiples pasos y uso como agente a nivel de prompt y plantilla, heredado del modelo base.
- Soporte multilingüe del modelo base: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Errores explícitos ante peticiones mal formadas (cambio del 2026-12-27).

## Casos de uso

- Inferencia local en acelerador Tenstorrent: servir Qwen3-0.6B sobre una Blackhole P150 con una única API HTTP compatible con OpenAI, útil para integraciones que ya hablan el formato de OpenAI sin cambios de cliente.
- Prototipado de agentes con tool calling: el bundle incluye `tt-model check --tools` para validar de forma directa el soporte de herramientas antes de construir un bucle de agente.
- Chat de un solo usuario con contexto moderado: con `max_num_seqs: 1` y 4.224 tokens de contexto, es adecuado para asistentes personales o demos interactivas de turnos cortos.
- Evaluación energética y de rendimiento en hardware RISC-V/Tensix: las métricas publicadas (TTFT de 37,4 ms, 285,47 tokens/s en P150; 48,6 W con 0,154 J/token) permiten comparar consumo frente a GPU en cargas de decodificación a batch 1.
- Automatización de respuestas cortas en entornos de borde: tareas de clasificación, resumen breve o generación de respuestas a prompts cortos donde la latencia de primera token de 37-41 ms es aceptable.
- Pipeline de pruebas de despliegue en CI sobre hardware Blackhole: los comandos `pull`, `serve`, `check` y `stop` hacen reproducible la puesta en marcha y la validación de una versión concreta del bundle.
- Reproducción de experimentos con cuantización bfp4: investigadores que necesitan comparar cuantización de 4 bits específica de Tensix sobre un modelo denso pequeño con pesos fijos en una revisión concreta.
- Base para experimentos con modo thinking: activar el razonamiento mediante los kwargs de plantilla para tareas que requieran cadenas de razonamiento cortas, a costa de mayor latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Las únicas mediciones son de rendimiento de servicio en hardware Blackhole, con batch 1 y decodificación sin MTP:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | J/token |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p150 (1 chip) | 512 | 128 | 1 | 37,4 | 13.696,2 | 285,47 | 48,6 | 0,154 |
| p300 (2 chips) | 512 | 128 | 1 | 40,6 | 12.600,2 | 297,98 | 82,4 | 0,255 |
| p300x2 (4 chips) | 512 | 128 | 1 | 40,0 | 12.788,9 | 297,73 | 157,2 | 0,479 |

Medido en Blackhole p300c (TT-QuietBox 2, TDP de 180 W, batch 1, ttnn 0.83.0, telemetría hwmon a 4 Hz). Valores para contexto d4096: 194,30 (p150), 228,08 (p300) y 223,53 (p300x2) en la columna de tokens por segundo indicada en la tabla original. No hay comparación con GPU ni datos de calidad de modelo.

## Requisitos de hardware

- Hardware obligatorio: un chip Tenstorrent Blackhole (P150 o p300c, 32 GB GDDR6) y TT-KMD >= 2.11; sistema Linux x86_64. No se ejecuta en GPU convencional con este bundle.
- VRAM: no disponible; el chip Blackhole P150 dispone de 32 GB GDDR6 y los pesos ocupan 0,88 GB en bfp4-packed.
- GPU recomendadas: no aplica; el propósito es el chip Blackhole. Para la misma tarea en GPU no hay medidas publicadas.
- Cabe en hardware de consumo: no aplica a este despliegue (requiere chip Blackhole), aunque el modelo base de 0,6B sí es de tamaño reducido.
- Despliegue: tt-model-manager (`tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`), servidor HTTP compatible con OpenAI sobre ttnn 0.83.0; se menciona vllm en las etiquetas, sin detalle de uso en la card. Con GPU y llama.cpp/Ollama no hay instrucciones en este bundle.
- Latencia y throughput medidos a batch 1: TTFT 37,4-40,6 ms con ISL 512; 285,47-297,98 tok/s de generación; 0,154-0,479 J/token según número de chips.
- Primera ejecución: compila kernels TT-NN por longitud de prompt en `.tt-cache`; la instalación provisiona SFPI 7.96.0 en el venv del bundle si es necesario.

## Comparativa con modelos similares

| Modelo/paquete | Parametros | Contexto | Licencia | Hardware | Rendimiento publicado |
|---|---:|---:|---|---|---|
| Xylolabs/Qwen3-0.6B-tt-model | 0,6B | 4.224 (despliegue) | Apache-2.0 | Blackhole P150/p300 | 285,47 tok/s, 48,6 W, 0,154 J/token (p150) |
| Qwen/Qwen3-0.6B | 0,6B | no disponible aquí | Apache-2.0 | GPU/CPU convencionales | no disponible |
| Xylolabs/Qwen3-0.6B-Tenstorrent-Tensix | 0,6B | no disponible | Apache-2.0 | Blackhole | no disponible (solo pesos bfp4-packed) |
| Xylolabs bundle p300/p300x2 | 0,6B | 4.224 | Apache-2.0 | 2 y 4 chips Blackhole | 297,98 tok/s y 157,2 W (4 chips) |

Alternativas de terceros (otros Qwen3 pequeños cuantizados, modelos de 0,5-1B como los de la familia Qwen2.5) no aparecen en la información proporcionada; no se comparan con datos.

## Limitaciones y advertencias

- Servicio de un solo usuario: `max_num_seqs: 1`; no está pensado para concurrencia ni batching.
- Contexto efectivo por defecto de 4.224 tokens, menor que el máximo teórico del modelo base.
- El bundle pesa 0,88 GB de pesos y depende de una revisión concreta del repositorio de pesos (`4c5d5db4b87b`).
- Requisitos estrictos de plataforma: Linux x86_64, un chip Blackhole y TT-KMD >= 2.11; no hay soporte documentado en GPU o CPU.
- Primera ejecución con compilación de kernels TT-NN por longitud de prompt, lo que añade latencia inicial.
- Sesgos y riesgo de alucinación del modelo base no están documentados en esta card; al tratarse de un modelo de 0,6B, la precisión en tareas complejas es limitada por tamaño.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingüe sin verificar la card de Qwen3-0.6B.
- Licencia Apache-2.0 en scripts, servidor y pesos del bundle; los pesos mantienen la licencia del upstream.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Blackhole y Tensix son marcas de Tenstorrent.
- Errores claros ante peticiones mal formadas solo desde la versión del 2026-12-27; hay que volver a descargar el bundle para obtenerlos.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/Qwen3-0.6B-tt-model
- Pesos bfp4-packed: https://huggingface.co/Xylolabs/Qwen3-0.6B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio de cuantización bfp/GPTQ de Xylolabs (referenciado en los assets de la card): https://github.com/XylolabsInc/tensix-bfp-gptq
