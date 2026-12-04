# Sliwka/Qwen3.8-27B-YelloFeather-FP8

## Resumen

Qwen3.8-27B-YelloFeather-FP8 es una cuantización estática en bloque FP8 del modelo Sliwka/Qwen3.8-27B-YelloFeather, que a su vez parte de Qwen/Qwen3.8-27B (Apache 2.0) con un super-adaptador de tipo harness fusionado en BF16. Lo publica el usuario Sliwka y su objetivo es reducir el espacio de pesos de aproximadamente 52 GB a unos 29 GB, de modo que el modelo pueda servirse en configuraciones de doble GPU de 32 GB manteniendo contexto largo. El pipeline declarado es image-text-to-text, lo que indica que conserva la torre de visión del modelo original.

La relevancia de esta ficha es práctica: no se trata de un modelo nuevo, sino de un artefacto de despliegue. La model card detalla el recetario de cuantización (FP8 e4m3, bloques de pesos de [128, 128], activaciones dinámicas), la cobertura exacta (407 tensores FP8, torre visual en BF16) y una validación cruzada con un carril de cuantización previo con error de cruce ≤ 0,76 % y paridad de error de pesos de 1,00. Además incluye un sidecar de calibración de caché KV en FP8 y notas sobre decodificación especulativa con un drafter DFlash2 K7.

El modelo tiene 27.781.427.952 parámetros según los safetensors del repo, un tamaño de repositorio de 30,9 GB y licencia Apache 2.0. No se dispone de datos sobre idiomas soportados ni de resultados de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen3.8-27B; cuantización FP8 estática en bloque |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la calibración KV usa max-len 16384, no implica contexto máximo) |
| Tipos de cuantizacion | FP8 estática e4m3, bloques de pesos [128, 128], activaciones dinámicas; torre visual en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); sidecar de escalas KV en safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de la familia Qwen3.8 con 27.781 millones de parámetros, orientado a image-text-to-text. Sobre el checkpoint base Qwen/Qwen3.8-27B se fusionó en BF16 un super-adaptador (harness-hub/Qwen3.8-27B-super-adapter) compuesto por LoRAs especializados en pi, Hermes Agent y OpenCode, entrenados con GRPO/TRL. Esa fusión se realizó en FP32 y se redondeó una sola vez antes de cuantizar, evitando el apilamiento de doble cuantización.

La cuantización es estática en bloque FP8 e4m3 con bloques de pesos de [128, 128] y activaciones dinámicas, cubriendo 407 tensores; las escalas se almacenan como `weight_scale_inv` en BF16 y todas las capas lineales de `visual.blocks.*` se excluyen de la conversión, manteniendo la torre visual en BF16. El autor declara validación contra un carril previo con error de cruce ≤ 0,76 % y paridad de error de pesos de 1,00. El repo incluye además un sidecar de calibración de caché KV en FP8 generado con radiance_kv_calibration sobre este checkpoint exacto (TP2, atención R4D, max-len 16384, batch 4, semilla 17, corpus de 8 prompts), con escalas escalares por capa q/k/v/prob vinculadas por sha256 a los 18 shards de pesos. Para decodificación especulativa se recomienda el drafter DFlash2 K7 magiccodingman/Qwen3.8-27B-heretic-ara-DFlash2-fp8, usado sin modificaciones.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento de tipo agente y multi-step reasoning, reforzado por los LoRAs de harness (pi, Hermes Agent, OpenCode).
- Generación y edición de código en flujos de agentes de programación.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre visual en BF16.
- Integración con harnesses de agentes mediante el super-adaptador fusionado.
- Soporte de decodificación especulativa con drafter externo DFlash2 K7.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Servicio de agentes de programación: el modelo incorpora LoRAs especializados en OpenCode y Hermes Agent, por lo que puede desplegarse como backend de un agente que edita repositorios, ejecuta comandos y encadena pasos multi-turno.
- Despliegue en doble GPU de 32 GB: con ~29 GB de pesos FP8, encaja en configuraciones de dos aceleradores de 32 GB, lo que permite servir el modelo con contexto largo sin recurrir a offloading a CPU.
- Asistentes conversacionales con imagen: al conservar la torre visual en BF16 y el pipeline image-text-to-text, puede gestionar conversaciones que incluyan capturas, diagramas o documentos escaneados.
- Inferencia con caché KV en FP8: el sidecar de calibración permite activar escalas q/k/v/prob por capa en vllm-radiance, reduciendo el coste de memoria de la caché KV en sesiones de contexto largo.
- Aceleración con decodificación especulativa: emparejado con el drafter DFlash2 K7, adecuado para escenarios de baja latencia en generación de código o texto largo.
- Evaluación de cuantización en producción: útil como artefacto de referencia para comparar la calidad FP8 frente al padre BF16 con el manifiesto de cuantización incluido.
- Pipelines de CI/CD para revisión de código: puede integrarse como paso de análisis y generación de parches en flujos automatizados, siempre que se validen sus salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de validación de la cuantización: error de cruce ≤ 0,76 % y paridad de error de pesos de 1,00 frente al carril de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: ~29 GB solo de pesos en FP8; el padre BF16 ocupa ~52 GB.
- Configuración objetivo declarada: doble GPU de 32 GB (por ejemplo, 2× A100 40 GB, 2× L40S o 2× RTX 5090 de 32 GB) para servir con contexto largo.
- No cabe en una GPU de consumo de 24 GB (RTX 4090, 3090) con los pesos FP8 completos; requeriría cuantizaciones adicionales no publicadas en este repo.
- Opciones de despliegue: transformers; vllm-radiance para consumir el sidecar de escalas KV FP8; decodificación especulativa con el drafter DFlash2 K7.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sliwka/Qwen3.8-27B-YelloFeather-FP8 | 27,78 B | no disponible | FP8 e4m3 bloque | Apache 2.0 | Hugging Face |
| Sliwka/Qwen3.8-27B-YelloFeather (padre BF16) | 27,78 B | no disponible | BF16 (~52 GB) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27,78 B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| magiccodingman/Qwen3.8-27B-heretic-ara-DFlash2-fp8 (drafter) | no disponible | no disponible | FP8 | no disponible | Hugging Face |

Los datos de rendimiento comparado no están disponibles; la comparación se limita a tamaño, formato y licencia.

## Limitaciones y advertencias

- Modelo derivado y no oficial: no lo publica el equipo de Qwen, sino un tercero (Sliwka), por lo que la validación de calidad recae en quien lo despliega.
- La cuantización FP8 introduce pérdida numérica; el autor reporta error de cruce ≤ 0,76 %, pero no hay evaluación de benchmarks que cuantifique la degradación en tareas reales.
- Riesgo de alucinación inherente al modelo base y acentuado en tareas de agente y código; requiere verificación de salidas en producción.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe homogéneo.
- Longitud de contexto máxima no documentada; la calibración KV a 16384 tokens no debe interpretarse como el límite del modelo.
- El sidecar de escalas KV está vinculado por sha256 a este checkpoint exacto y solo lo consume vllm-radiance; no es portable a otras distribuciones sin recalibrar.
- El drafter de decodificación especulativa es un artefacto externo con su propia licencia y procedencia, no incluido en este repo.
- Licencia Apache 2.0 heredada del base y del adaptador: permite uso comercial, pero conviene revisar las condiciones de los LoRAs de harness y del drafter por separado.
- Con solo 23 descargas y 0 likes, el modelo carece de validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/Sliwka/Qwen3.8-27B-YelloFeather-FP8
- Modelo padre BF16: https://huggingface.co/Sliwka/Qwen3.8-27B-YelloFeather
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Super-adaptador harness: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Drafter DFlash2 K7 (FP8): https://huggingface.co/magiccodingman/Qwen3.8-27B-heretic-ara-DFlash2-fp8
- Drafter DFlash2 K7 (original): https://huggingface.co/alphakek/Qwen3.8-27B-heretic-ara-DFlash2
- Repositorio radiance_kv_calibration: https://github.com/magiccodingman/vllm-radiance
