# nikhilbhima/Shield-9B-GGUF

## Resumen

Shield-9B-GGUF es la versión cuantizada en formato GGUF del modelo Shield-9B, un ajuste fino de Qwen3.5-9B desarrollado por nikhilbhima y orientado a una tarea muy concreta: verificar si un pago pendiente en USDT o USDC sobre Ethereum es víctima de un ataque de *address poisoning* (envenenamiento de direcciones) y explicar el veredicto en una sola frase. El modelo recibe como mensaje de usuario una "tarjeta" estructurada con los hechos del pago y devuelve un juicio acompañado de una justificación textual breve.

El problema que aborda es relevante en el ecosistema DeFi: los atacantes generan direcciones visualmente similares a las de contrapartes legítimas para que el usuario copie la dirección equivocada del historial de transacciones. Shield automatiza la comprobación de esos tres hechos clave y ofrece una salida legible tanto por humanos como por pipelines.

Técnicamente es un transformer denso de 8.953.803.264 parámetros (aproximadamente 9B), sin mezcla de expertos, distribuido en un repositorio de 5,6 GB en su cuantización Q4_K_M. La model card es explícita sobre un punto importante: la detección real reside en el código que construye la tarjeta, y el modelo se limita a leerla y verbalizar el resultado. Es texto únicamente; la parte de visión de Qwen3.5 no está incluida.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (única publicada en este repo) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

Shield-9B parte de Qwen3.5-9B (Copyright 2026 Alibaba Cloud, Apache 2.0) y se ajusta para una tarea de clasificación con justificación: dado un mensaje que contiene una tarjeta con los hechos de un pago (presumiblemente la dirección esperada, la dirección destino y el historial relevante), el modelo emite un veredicto y una frase explicativa. La plantilla de chat incorpora el system prompt y mantiene el modo de razonamiento desactivado; los ficheros `template`, `system` y `params` replican esa configuración para Ollama.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card sí revela un dato clave sobre el diseño: una regla simple sobre los tres hechos de la tarjeta también alcanza 368 de 368 en el examen, lo que indica que la lógica de detección está en el código que genera la tarjeta y el modelo actúa como capa de verbalización y formato. La cuantización Q4_K_M se genera mediante llama.cpp y se valida contra la build MLX del modelo base.

## Capacidades

- Verificación de pagos USDT/USDC en Ethereum frente a address poisoning.
- Emisión de un veredicto acompañado de una explicación de una sola frase.
- Consumo de tarjetas estructuradas como mensaje de usuario (formato definido por el repo principal).
- Generación de texto conversacional en inglés.
- Inferencia determinista recomendada con temperatura 0.
- Compatibilidad con llama.cpp, Ollama y LM Studio.
- No incluye capacidades de visión (la parte visual de Qwen3.5 queda fuera).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Verificación previa a una transferencia establecoin: un monedero o dApp construye la tarjeta del pago con `scripts/check_payment.py --card-only` y consulta a Shield antes de firmar, obteniendo un veredicto y una frase para mostrar al usuario.
- Aviso antiphishing en interfaces de custodia: integrar el modelo en el flujo de confirmación de envío para señalar direcciones sospechosas con una explicación legible, reduciendo la dependencia de que el usuario compare cadenas hexadecimales.
- Auditoría retrospectiva de transacciones: procesar lotes de pagos históricos y generar explicaciones textuales de por qué una dirección se considera envenenada, útiles para informes de incidentes.
- Soporte a equipos de compliance: adjuntar una justificación en lenguaje natural a las alertas automáticas, de modo que analistas revisen rápidamente el motivo del bloqueo.
- Telemetría y monitorización: desplegar el GGUF con llama-server en una máquina con 24 GB de memoria unificada (la model card cita ~15 segundos por comprobación en un MacBook M5) para un servicio interno de baja concurrencia.
- Formación y concienciación: generar ejemplos explicados de tarjetas legítimas y envenenadas para entrenar a usuarios o alimentar simuladores de ataque.
- Pruebas de regresión de pipelines de seguridad: usar las 419 respuestas de referencia del examen v2 para validar que una nueva versión del código de tarjetas sigue produciendo veredictos correctos.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Examen v2, conjunto limpio | 368 de 368 |
| Pagos genuinos (falsos positivos) | 0 de 210 |
| Tarjetas trampa | 40 de 40 |
| Coincidencia literal con la build MLX | 417 de 419 respuestas |
| Regla simple sobre los tres hechos de la tarjeta | 368 de 368 |

En las 2 respuestas no coincidentes, la frase nombra una dirección peor pero el veredicto se mantiene. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repo pesa 5,6 GB en Q4_K_M; se necesita algo más de esa cifra para el contexto y el runtime de llama.cpp.
- Cabe en GPU de consumo con 8 GB o más de VRAM, aunque la model card solo documenta una ejecución en MacBook M5 con 24 GB de memoria unificada.
- GPU recomendadas: no documentadas; por tamaño, una RTX 4090 o A100 sobran para esta cuantización, pero no hay datos oficiales.
- Despliegue: llama.cpp (`llama-server -hf nikhilbhima/Shield-9B-GGUF:Q4_K_M --jinja`), Ollama (`ollama run hf.co/nikhilbhima/Shield-9B-GGUF`) y LM Studio (buscar `Shield-9B-GGUF`).
- Latencia: aproximadamente 15 segundos por comprobación en un MacBook M5 de 24 GB; no se publica throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shield-9B-GGUF | ~9B | no disponible | Detección de address poisoning en USDT/USDC | Apache 2.0 | GGUF en HF |
| Qwen3.5-9B (base) | ~9B | no disponible | Propósito general | Apache 2.0 | HF |
| Shield-9B (MLX) | ~9B | no disponible | Misma tarea, runtime MLX | Apache 2.0 | HF |

No se dispone de información sobre otros modelos especializados comparables en esta tarea concreta.

## Limitaciones y advertencias

- La detección efectiva está en el código que construye la tarjeta; el modelo solo verbaliza el resultado. No debe tratarse como un clasificador independiente.
- Solo cubre pagos USDT y USDC en Ethereum; otras redes o activos quedan fuera del alcance documentado.
- Solo inglés: las explicaciones generadas están en ese idioma.
- No incluye visión ni otras capacidades de Qwen3.5.
- Riesgo de alucinación en la frase explicativa: en 2 de 419 casos citó una dirección distinta, aunque el veredicto se mantuvo.
- Requiere temperatura 0 y la plantilla de chat con el system prompt para reproducir los resultados del examen.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3.5-9B.
- Sin datos publicados sobre sesgos, contexto máximo o comportamiento fuera de dominio.

## Enlaces

- Modelo GGUF: https://huggingface.co/nikhilbhima/Shield-9B-GGUF
- Modelo base ajustado: https://huggingface.co/nikhilbhima/Shield-9B
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-9B
