# san-digital/Qwen4-35B-A3B-tokspur-DFlash2

## Resumen

DFlash2 para Qwen4-35B-A3B es un drafter de decodificacion especulativa publicado por san-digital, un ajuste fino derivado de Chris0105/Qwen4-35B-A3B-Loop-DFlash2, disenado para acelerar la inferencia del modelo Qwen4-35B-A3B (arquitectura MoE, licencia Apache 2.0) sobre Apple silicon mediante la herramienta tokspur. No es un modelo autonomo de proposito general: se acopla al modelo objetivo y propone hasta 7 tokens por paso, que el modelo grande verifica en GPU sin alterar la salida greedy.

Su relevancia practica es el salto de rendimiento medido: con tokspur v0.7.0 en un Mac M5 Max de 128 GB y un vocabulario de borrador de 98K, la generacion de Qwen4 fue 8,1 veces mas rapida que con el drafter desactivado, con coincidencia byte a byte en 484 tokens de salida. El repositorio distribuye dos artefactos: un checkpoint BF16 en `safetensors` (790 MB junto con `config.json`) y un GGUF Q8_0 de 431 MB para llama.cpp.

El modelo se publica el 7 de diciembre de 2026 y se actualiza el 29 de diciembre de 2026, con licencia Apache 2.0, 3.821 descargas y etiquetas orientadas a Metal, Apple silicon y decodificacion especulativa. Existe una rama adicional con un drafter para documentos en japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (drafter de decodificacion especulativa sobre Qwen4-35B-A3B; arquitectura interna del drafter no detallada en la model card) |
| Parametros totales | 395.158.784 (metadatos del Hub para los pesos del drafter) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible para el drafter; el modelo objetivo Qwen4-35B-A3B soporta 65.536 tokens en Mac de 32 GB y 1.048.576 tokens en Mac de 128 GB segun el autor |
| Tipos de cuantizacion | BF16 (checkpoint safetensors) y Q8_0 (GGUF) |
| Idiomas soportados | ingles (`en`); existe rama `japanese` con drafter especifico |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF (Q8_0, 431 MB) |

## Arquitectura y entrenamiento

El drafter DFlash2 es un modelo auxiliar de decodificacion especulativa: propone hasta 7 tokens en cada paso y el modelo objetivo Qwen4-35B-A3B los verifica conjuntamente en GPU, de modo que la salida greedy del modelo grande no cambia. Esta verificacion agrupada se implementa en tokspur mediante agrupacion en 16 filas (4x4), con variantes `--live-forks` y slots estandar.

El autor no documenta en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Los unicos datos de entrenamiento referenciados son los datasets `google-research-datasets/mbpp` y `openai/gsm8k`, que aparecen como etiquetas y metadatos del repositorio. La relacion con el modelo base es `finetune` sobre Chris0105/Qwen4-35B-A3B-Loop-DFlash2.

Como innovacion tecnica destacable, el drafter permite reutilizar tramos largos de codigo coincidente desde cache con temperatura cero, con 1 slot, 4 slots estandar y `--live-forks`. Ademas, en M5 con Metal 4 el modelo objetivo y DFlash2 comparten un espacio de trabajo de 50 MiB, y wide NAX prefill mantiene las capas 0 a 7 en FP32 para prompts largos nuevos.

## Capacidades

- Decodificacion especulativa con hasta 7 tokens propuestos por paso sobre Qwen4-35B-A3B.
- Verificacion conjunta en GPU que preserva la salida greedy del modelo objetivo.
- Reutilizacion de prefijos y tramos de codigo coincidentes desde cache a temperatura cero.
- Ramificacion de respuestas con live KV forks: el autor reporta hasta 3 respuestas adicionales desde el mismo punto de la conversacion.
- Agrupacion de verificacion en 16 filas (4x4) para servir chats independientes en paralelo.
- Prefill de prompts largos con reutilizacion de hasta 25.600 tokens (155 ms de arranque en un documento de 26K con pregunta cambiada).
- Soporte en tokspur de identificacion de fallos en tests y propuesta de correcciones manteniendo el codigo al inicio de ambos prompts.
- Revision de contratos y documentos con generacion de comentarios y cambios registrados en un nuevo DOCX a partir de un original de Word.
- Compatibilidad con endpoints y agentes de programacion mediante la integracion de tokspur.
- Capacidades multilingues limitadas a ingles en la rama principal; existe drafter para japones en una rama separada.

## Casos de uso

- Aceleracion de agentes de programacion en Mac: el drafter reduce el tiempo de generacion de una tarea de correccion de tests en un 8,1x medido, manteniendo intacta la salida del modelo objetivo, lo que hace viable usar Qwen4-35B-A3B en un portatil de 128 GB como servidor local de agente.
- Revision de documentos legales: el flujo de tokspur permite revisar un contrato en DOCX y emitir comentarios y cambios registrados en un archivo nuevo, usando el contexto largo del modelo objetivo (hasta 1.048.576 tokens en 128 GB).
- Atencion al cliente multi-turno: con un contexto de 32.768 tokens configurado en servidor y `--live-forks`, se pueden generar hasta 3 respuestas alternativas desde el mismo punto de la conversacion, util para comparar enfoques antes de responder al usuario.
- Preguntas de seguimiento sobre analisis en curso: mientras el modelo explica un test que falla, el cliente puede preguntar que cambio lo arreglaria; los live forks permiten lanzar respuestas adicionales con `prompt` (conversacion compartida) o `latest` (incluyendo la respuesta en curso).
- Servicio multi-cliente local: la agrupacion 16 filas alcanza 67,7 tokens/s en 4 chats independientes de 2K, un 20,2% mas rapido que 4 slots estandar, adecuado para un equipo pequeno que comparte un Mac de 128 GB.
- Procesamiento de lotes de documentos largos: en un documento de 26K tokens con pregunta cambiada, el prefill tarda 155 ms reutilizando 25.600 tokens, y 5 ms en repeticiones exactas del mismo documento, lo que permite iterar preguntas sobre un mismo corpus sin recalcular el prefijo.
- Experimentacion con decodificacion especulativa: investigadores pueden comparar el efecto del vocabulario del drafter (248.320 tokens completo frente a 98K), el presupuesto de contexto y la agrupacion en la velocidad de generacion manteniendo verificacion de coincidencia byte a byte.

## Benchmarks y rendimiento

Los datos publicados por el autor son medidas de sistema (velocidad y coincidencia de salida), no benchmarks de calidad del modelo. Se presentan tal cual, sin comparacion con otros modelos.

| Entorno y configuracion | Metrica | Valor |
|---|---|---|
| M5 Max 128 GB, tokspur v0.7.0, vocabulario de borrador 98K | Aceleracion frente al drafter desactivado | 8,1x |
| Mismo entorno | Coincidencia de salida | 484/484 tokens identicos |
| M5 Max 128 GB, tokspur v1.4.0, 29-12-2026, swap 0 | Prefill en documento de 26K con pregunta cambiada | 155 ms (25.600 tokens reutilizados) |
| Mismo entorno | Prefill en repeticion exacta de 26K | 5 ms |
| Mismo entorno | 4 chats independientes de 2K, agrupacion 16 filas (4x4) | 67,7 tokens/s (20,2% mas que 4 slots estandar) |
| Anubis, tokspur v0.11.0, drafter BF16 y pesos Q4_K, 19-12-2026 | Generacion | 194,26 tokens/s (primero entre 21 entradas Qwen4-35B-A3B) |
| M5 Max 128 GB, tokspur v1.4.0, 29-12-2026 | 16 filas en grupos de 2K compartidos | 91,4 tokens/s |
| Mismo entorno | 16 filas en grupos de 9K compartidos (padre y 3 ramas) | 52,1 tokens/s |
| Misma configuracion, 4 chats independientes de 2K | Mejora frente a v1.3.0 | 6,8% |
| M5 Max 128 GB, candidato v0.13.0 | Prompt nuevo de 65.447 tokens, respuesta correcta de 3 tokens | 72,3 segundos |
| M5 Max 128 GB, tokspur v1.4.0, swap 0 | Consistencia tras reinicios del servidor | 16/16 ejecuciones byte a byte |
| Mismo entorno | Coincidencia entre 4 slots y `--live-forks` | 416/416 peticiones (352 preguntas evaluadas 183/352, 48 prompts de timing, 16 chats de 2K) |

## Requisitos de hardware

- Drafter aislado: 431 MB (GGUF Q8_0) o 790 MB (safetensors BF16 con `config.json`); cabe sobradamente en cualquier GPU consumer o en memoria unificada de Apple silicon.
- El requisito de memoria viene del modelo objetivo Qwen4-35B-A3B: el autor recomienda Apple silicon con 32 GB o mas, y el comando `pull --dflash2` descarga unos 33,7 GB (3 fragmentos Q4_K del objetivo mas el drafter BF16).
- Contexto por memoria en el modelo objetivo: 65.536 tokens en un Mac de 32 GB; 1.048.576 tokens en un Mac de 128 GB, incluyendo la respuesta.
- Configuracion de referencia del autor: M5 Max de 128 GB con limite de worker de 25 GiB, el mismo ajuste que para un Mac de 32 GB.
- Aceleracion: Metal 3.2 en M1 a M4; Metal 4 solo en M5 con macOS 27 o posterior. El resto de Mac requiere macOS 26 o posterior.
- Wide NAX prefill: automatico en Mac con Metal 4 y al menos 64 GB; las capas 0 a 7 permanecen en FP32 en prompts largos nuevos.
- Despliegue: tokspur v1.4.0 sobre Apple silicon mediante `tokspur --model qwen4 serve --drafter dflash2 --shared-prefix-cache`, y version chekpoint en GGUF Q8_0 para llama.cpp. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput medidos: 155 ms de prefill en un documento de 26K con pregunta cambiada, 5 ms en repeticion exacta, 67,7 tokens/s con 4 chats independientes de 2K y 194,26 tokens/s en Anubis con Q4_K.

## Comparativa con modelos similares

No hay en la informacion proporcionada datos de otros drafters de decodificacion especulativa comparables. Se compara debajo el unico diferencial atribuido por el autor: 194,26 tokens/s frente a las otras 20 entradas Qwen4-35B-A3B en el leaderboard Anubis (19-12-2026).

| Aspecto | DFlash2 (san-digital) | Otras entradas Qwen4-35B-A3B en Anubis |
|---|---|---|
| Parametros del drafter | 395.158.784 | no disponible |
| Formato | safetensors BF16 y GGUF Q8_0 | no disponible |
| Licencia | Apache 2.0 | no disponible |
| Velocidad reportada | 194,26 tokens/s (puesto 1) | no disponible en la ficha |
| Languas | ingles (rama japonesa aparte) | no disponible |

## Limitaciones y advertencias

- El drafter no es un modelo autonomo: requiere Qwen4-35B-A3B como modelo objetivo y tokspur como runtime; sin ellos no genera texto por si solo.
- Solo funciona en Apple silicon con macOS 26 o posterior (macOS 27 o posterior para Metal 4 en M5). No se documenta soporte en GPU NVIDIA, AMD o Linux.
- La rama principal esta etiquetada en ingles; no hay soporte multilingue general salvo la rama especifica para japones.
- Live forks estan restringidos a Chat Completions en texto, temperatura cero, thinking desactivado, sin herramientas y sin cadenas de parada personalizadas; para agentes de programacion o revision de documentos hay que volver al servidor estandar.
- El preset de velocidad deja la comprobacion de argumentos de herramientas en manos del agente, lo que traslada riesgo de validacion al cliente.
- No hay datos publicados de sesgos, tasas de alucinacion ni evaluaciones de calidad del drafter; solo se reportan medidas de velocidad y coincidencia de salida.
- Los benchmarks de rendimiento se refieren a un hardware concreto (M5 Max de 128 GB, M5 Max con Foundation/Metal 4, torneo Anubis) y no son extrapolables a otras configuraciones.
- La ventana de contexto depende fuertemente de la memoria disponible (65.536 tokens en 32 GB frente a 1.048.576 en 128 GB) y del uso o no de live forks.
- Aunque la licencia del drafter es Apache 2.0, el uso comercial en produccion depende de la licencia y las condiciones del modelo objetivo Qwen4-35B-A3B y del runtime tokspur, que no se detallan en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/san-digital/Qwen4-35B-A3B-tokspur-DFlash2
- Rama con drafter para japones: https://huggingface.co/san-digital/Qwen4-35B-A3B-tokspur-DFlash2/tree/japanese
- Checksums de archivos: https://huggingface.co/san-digital/Qwen4-35B-A3B-tokspur-DFlash2/blob/main/SHA256SUMS
- Modelo base: Chris0105/Qwen4-35B-A3B-Loop-DFlash2
- Pesos Qwen4-35B-A3B en GGUF (Apache 2.0): https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Resultados de Qwen4 nativo: https://tokspur.com/results/#qwen4-native
- Resultados de live forks: https://tokspur.com/results/#live-forks
- Resultados de contexto largo: https://tokspur.com/results/#qwen4-context
- Guia de inicio de tokspur: https://tokspur.com/get-started/#prepare
- Primera peticion: https://tokspur.com/get-started/#first-request
- Configuracion y cache: https://tokspur.com/docs/configuration/#cache
- Preset de velocidad Qwen4: https://tokspur.com/docs/configuration/#qwen4
- Checkpoints en SSD: https://tokspur.com/docs/configuration/#ssd
- Integraciones con clientes: https://tokspur.com/docs/integrations/#clients
- Revision de documentos: https://tokspur.com/docs/review/#document
- API de live forks: https://tokspur.com/docs/api/#live-forks
- Ejemplo en Python de live forks: https://tokspur.com/guides/live-forks/#example
- Leaderboard Anubis: https://devpadapp.com/leaderboard.html#q=qwen4-35b-a3b
