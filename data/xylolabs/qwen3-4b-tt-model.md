# Xylolabs/Qwen3-4B-tt-model

## Resumen

Qwen3-4B-tt-model es un paquete de despliegue ("bundle") publicado por Xylolabs para ejecutar el modelo Qwen/Qwen3-4B en hardware Tenstorrent Blackhole, no un modelo entrenado desde cero. Contiene los pesos del checkpoint bfp8-packed procedentes de Xylolabs/Qwen3-4B-Tenstorrent-Tensix junto con la configuración y los metadatos necesarios para que `tt-model-manager` los sirva sobre un chip Blackhole (p150/p300c).

El modelo base, Qwen3-4B, es un transformer denso de 4.000 millones de parámetros aproximados (el dato exacto no se detalla en la información disponible) con soporte de modo pensamiento opcional y plantilla de chat compatible con OpenAI. Esta variante concreta está cuantizada a bfp8 (formato de punto flotante en bloque de 8 bits propio de la arquitectura Tensix) para encajar en el presupuesto de memoria y ancho de banda de un único chip.

Su interés ahora es la inferencia local de bajo consumo: en las mediciones publicadas por el autor, un chip p300c de un TT-QuietBox 2 limitado a 180 W alcanza 84,8 tokens/s en decodificación con 128 tokens y 5.141 tokens/s en prefill de 512 tokens, consumiendo 71 W de media (0,80 J por token). El bundle se actualizó el 30 de diciembre de 2026 con correcciones en el manejo de tool calls y streaming.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3); cuantizado a bfp8 para Tensix/Blackhole |
| Parámetros totales | No disponible en la información proporcionada (modelo base Qwen3-4B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (se han medido decodificaciones tras 4.096 tokens) |
| Tipos de cuantización | bfp8 (bfp8-packed) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (código del bundle y pesos) |
| Formato de pesos | Checkpoint bfp8-packed específico de Tenstorrent, gestionado por `tt-model` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3-4B, un transformer denso de decodificación autorregresiva de la familia Qwen3, con plantilla de chat que admite un modo de razonamiento opcional activado mediante `enable_thinking` en las kwargs de la plantilla o, en la práctica, mediante las etiquetas think en la plantilla de chat. En este bundle el pensamiento está desactivado por defecto y solo se activa si la petición incluye `"chat_template_kwargs": {"enable_thinking": true}`.

Sobre el modelo base no se ha realizado un reentrenamiento: Xylolabs publica una compilación de kernels y pesos convertidos a bfp8-packed. La ejecución se apoya en `tensix-runner` y `tensix-kernels` (versión 0.4.0 en la medición) sobre TT-NN 0.83.0 y SFPI 7.96.0, con caché de kernels en disco reutilizada entre arranques. El servidor expone `/v1/chat/completions`, procesa una generación cada vez y soporta tool calling conservando los tipos de los argumentos, además de streaming con listas y ocultación de cadenas de parada según el changelog del 30 de diciembre de 2026.

## Capacidades

- Generación de texto conversacional multi-turno mediante `/v1/chat/completions`, con mensajes de sistema y usuario.
- Modo de razonamiento opcional (pensamiento activable por petición; desactivado por defecto).
- Tool calling / function calling, con preservación de tipos en los argumentos tras la actualización del 30 de diciembre de 2026.
- Streaming de respuestas (soporte de listas y ocultación de stop strings).
- Capacidad matemática y de razonamiento básico verificable: el propio quickstart propone la prueba `What is 17 * 24?`.
- Capacidades multilingües: no disponibles en la información proporcionada (dependen del modelo base Qwen3-4B).
- No se documentan capacidades de visión, audio ni agentes multi-paso nativas más allá del tool calling.

## Casos de uso

- Asistente conversacional local en el borde: el bundle permite servir un chatbot con API compatible con OpenAI sobre un único chip Blackhole, útil cuando se quiere inferencia privada sin depender de la nube.
- Automatización de herramientas (tool calling): el soporte de argumentos tipados permite conectar el modelo a funciones locales (búsqueda, cálculo, acceso a ficheros) en flujos de un solo paso por petición.
- Evaluaciones y prototipos de hardware Tenstorrent: el paquete está pensado para que investigadores reproduzcan las cifras de throughput (5.141 tok/s de prefill, 84,8 tok/s de decode) y consumo (71 W, 0,80 J/token) en un TT-QuietBox 2.
- Procesado de textos con contexto medio: con 4.096 tokens ya procesados mantiene 71,8 tok/s, lo que sirve para resúmenes o clasificación de documentos largos en entornos de bajo presupuesto energético.
- Generación de código y consultas técnicas con razonamiento activado puntualmente mediante `enable_thinking`, cuando la tarea exige pasos intermedios.
- Inferencia integrada en pipelines CI/CD o scripts de línea de comandos mediante `tt-model check --no-tools`, útil para comprobaciones de humo y pruebas de regresión del propio servidor.
- Servicio de una sola generación concurrente en laboratorio: el servidor procesa una generación cada vez, adecuado para benchmarking reproducible y experimentos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo publica mediciones de velocidad e consumo:

| Prueba | tok/s (mediana; rango) |
|---|---|
| Prefill, 512 tokens | 5.141 (5.062 a 5.144) |
| Decode, 128 tokens desde el inicio | 84,8 (84,6 a 84,8) |
| Decode, 128 tokens tras 4.096 tokens | 71,8 (71,7 a 71,8) |

Condiciones: un chip Blackhole p300c de un TT-QuietBox 2 con límite de 180 W, `tensix-runner` y `tensix-kernels` v0.4.0, `ttnn 0.83.0`, un usuario, decodificación trazada (traced decode), boost de CPU desactivado, mediana de tres ejecuciones sobre tres textos en prosa. Consumo medio de 71 W durante una decodificación de 512 tokens, equivalente a 0,80 J por token.

## Requisitos de hardware

- Hardware obligatorio: chip Tenstorrent Blackhole (p150 o p300c) sobre Linux x86-64; el `install.sh` instala TT-NN 0.83.0 y SFPI 7.96.0.
- No hay soporte documentado para GPU NVIDIA, AMD, Apple Silicon ni inferencia en CPU.
- VRAM estimada: no disponible; el modelo ocupa memoria del chip Blackhole en formato bfp8-packed y el límite práctico es la capacidad del propio dispositivo.
- Despliegue: exclusivamente mediante `tt-model-manager` (`tt-model pull` y `tt-model serve --port 20000`), que usa `tensix-runner` y `tensix-kernels`.
- Concurrencia: una generación a la vez; no se documenta procesamiento por lotes.
- Throughput y latencia: 84,8 tok/s en decodificación corta y 71,8 tok/s tras 4.096 tokens de contexto; prefill a 5.141 tok/s.
- Consumo: 71 W de media por decodificación en la configuración medida con límite de 180 W.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-tt-model (este) | Base Qwen3-4B; número exacto no disponible | No disponible | Apache-2.0 | Blackhole (Tensix) | HF + tt-model |
| Qwen/Qwen3-4B (original) | 4B (familia Qwen3) | No disponible en esta ficha | Apache-2.0 | GPU/CPU estándar | Hugging Face |
| Xylolabs/Qwen3-4B-Tenstorrent-Tensix | Base Qwen3-4B | No disponible | Apache-2.0 (checkpoint bfp8) | Blackhole | Hugging Face |

La diferencia principal frente al Qwen3-4B original no es la calidad del modelo, sino el formato de pesos y el stack de ejecución: el bundle de Xylolabs sustituye la inferencia estándar en GPU por kernels compilados para Tensix en bfp8.

## Limitaciones y advertencias

- Es un artefacto de despliegue, no un modelo nuevo: cualquier limitación del Qwen3-4B base (sesgos, alucinaciones, cobertura idiomática) se hereda íntegramente.
- La cuantización bfp8 introduce una pérdida de precisión no cuantificada en la información disponible; no hay evaluaciones publicadas de calidad tras la cuantización.
- Solo funciona en hardware Tenstorrent Blackhole; no se puede cargar en vLLM, llama.cpp, Ollama ni TGI con los formatos habituales.
- El servidor procesa una generación cada vez, lo que descarta cargas con múltiples usuarios concurrentes.
- La longitud máxima de contexto no está documentada; las mediciones solo cubren hasta algo más de 4.096 tokens.
- El paquete está recién publicado (20 de diciembre de 2026, 0 descargas y 0 likes en el momento de la consulta) y recibió una actualización el 30 de diciembre, por lo que la API y el comportamiento pueden cambiar.
- El modelo no está afiliado ni respaldado por Tenstorrent Inc.; Blackhole, Tensix y Wormhole son marcas de Tenstorrent.
- Licencia Apache-2.0 tanto para el código del bundle como para los pesos: permite uso comercial, pero conviene revisar los términos del modelo base Qwen3-4B.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-tt-model
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-tt-model/
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Checkpoint cuantizado: https://huggingface.co/Xylolabs/Qwen3-4B-Tenstorrent-Tensix/tree/021c5b8b357854f29c16801de88cc08b7dcb3f25/bfp8-packed
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
