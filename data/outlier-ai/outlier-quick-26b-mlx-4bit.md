# Outlier-Ai/Outlier-Quick-26B-MLX-4bit

## Resumen

Outlier Quick 26B (MLX 4-bit) es una conversión a cuantización de 4 bits en formato MLX del modelo Google Gemma 4 26B-A4B Instruct, una arquitectura de mezcla de expertos (MoE) con aproximadamente 4.000 millones de parámetros activos por token. El modelo lo publica Outlier-Ai, que no lo ha reentrenado ni fusionado con otros pesos: se limita a convertir el modelo base a MLX 4-bit para su uso en Apple Silicon. Forma parte del nivel "Quick" de la aplicación Outlier para macOS, que descarga exactamente estos archivos.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 26B parámetros totales en Macs con al menos 16 GB de memoria unificada, con un tamaño de descarga de 15,61 GB, sin conexión a la nube y con soporte de tool calling, razonamiento y modo de pensamiento. El contexto, los datos de entrenamiento y la mayoría de detalles técnicos del modelo base no se detallan en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), modelo base google/gemma-4-26b-a4b-it |
| Parámetros totales | 26B (según el nombre del modelo; no verificado) |
| Parámetros activos | Aproximadamente 4B por token (según la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4-bit (MLX 4-bit), safetensors |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl (15 idiomas) |
| Licencia | Apache 2.0 (la del modelo base) |
| Formato de pesos | MLX safetensors (4-bit) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 26B-A4B Instruct, una arquitectura de mezcla de expertos con unos 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token. La conversión a MLX 4-bit reduce el tamaño de los pesos a 15,61 GB, lo que permite la inferencia en Apple Silicon con Metal y al menos 16 GB de memoria unificada. No se ha realizado ningún ajuste fino ni fusión de pesos: el único cambio respecto al modelo base es la cuantización.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el proceso de alineación (RLHF/DPO) ni innovaciones técnicas específicas del modelo base en la documentación proporcionada. La model card indica únicamente que el modelo base es instruct y que soporta razonamiento y modo de pensamiento (etiquetas think).

## Capacidades

- Generación de texto conversacional e instructiva.
- Razonamiento y modo de pensamiento (etiquetas think).
- Soporte de tool calling y function calling (etiquetas function-calling y tool-use).
- Uso en agentes y razonamiento multi-paso (según las etiquetas del modelo).
- Capacidades multilingües en 15 idiomas: inglés, chino, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, árabe, vietnamita, tailandés, neerlandés y polaco.
- Ejecución local y sin conexión en Apple Silicon (edge-ai, on-device, no-cloud).
- Integración con mlx-lm para carga directa de pesos.

## Casos de uso

- Asistente local en macOS sin conexión: el modelo puede gestionar conversaciones multi-turno en un Mac con 16 GB de memoria unificada, manteniendo la privacidad al no enviar datos a la nube.
- Automatización de tareas con tool calling: al soportar function calling, puede integrarse en flujos que invocan herramientas locales (calendario, archivos, terminal) en la aplicación Outlier o mediante mlx-lm.
- Generación de código asistida en local: el modelo base es instruct y soporta tool use, por lo que puede usarse como asistente de programación en entornos de desarrollo sin conexión.
- Razonamiento multi-paso en agentes: el modo de pensamiento y las capacidades de agente permiten descomponer tareas complejas en pasos intermedios antes de responder.
- Atención multilingüe en 15 idiomas: adecuado para aplicaciones de traducción, resumen o atención al cliente en español, francés, alemán, japonés, árabe, entre otros.
- Prototipado rápido en Apple Silicon: con mlx-lm y el comando `mlx_lm.generate`, los desarrolladores pueden evaluar el modelo en MacBook Pro, Mac Mini o Mac Studio sin infraestructura GPU externa.
- Procesamiento de documentos privados: al ejecutarse offline, es apto para resumir o analizar documentos sensibles que no pueden salir del dispositivo.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo:

| Test | Resultado | Cómo se midió |
|---|---|---|
| MMLU | 81,0 % (162/200) | Muestra de 200 preguntas, build 1.11.804, 2026-08-24 |
| HumanEval | No medido | — |
| SWE-bench Verified | 0 % (0/50; los 50 parches vacíos) | Muestra aleatoria de 50 tareas (semilla 42), ciego, build 1.11.788 |

Notas del autor: con n=200, la cifra de MMLU puede desviarse hasta 7 puntos en cualquier dirección. La aplicación descargable es una build posterior a la medida y estas cifras no se han vuelto a ejecutar en ella.

## Requisitos de hardware

- Memoria unificada mínima: 16 GB en Apple Silicon (según la model card).
- Tamaño de descarga: 15,61 GB.
- GPU recomendadas: chips Apple M1, M2, M3 y M4 (MacBook Air, MacBook Pro, Mac Mini, Mac Studio) con Metal.
- No está pensado para GPU NVIDIA ni para despliegue en servidores x86; el formato es MLX safetensors.
- Opciones de despliegue: aplicación Outlier para macOS, o mlx-lm mediante `python -m mlx_lm.generate --model Outlier-Ai/Outlier-Quick-26B-MLX-4bit`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outlier Quick 26B (MLX 4-bit) | 26B totales, ~4B activos | No disponible | MMLU 81,0 % (n=200) | Apache 2.0 | Hugging Face, app Outlier |
| Outlier Lite 9B (MLX 4-bit) | 9B (según nombre) | No disponible | No disponible | No disponible | Hugging Face |
| Outlier Core 27B (MLX 4-bit) | 27B (según nombre) | No disponible | No disponible | No disponible | Hugging Face (Pro) |
| Outlier Nano 4B (MLX 4-bit) | 4B (según nombre) | No disponible | No disponible | No disponible | Hugging Face (gratis) |

Los modelos comparables de la misma organización no publican benchmarks ni detalles de arquitectura en la información disponible. No se dispone de comparativas con modelos de otros proveedores.

## Limitaciones y advertencias

- El resultado de SWE-bench Verified es 0 % (0/50, todos los parches vacíos), lo que indica que el modelo no es fiable para tareas de resolución de incidencias de software en ese formato de evaluación.
- La cifra de MMLU procede de una muestra pequeña (n=200) con un margen de error de hasta 7 puntos.
- Los benchmarks se midieron en una build anterior de la aplicación Outlier y no se han reejecutado en la versión actual.
- El modelo está cuantizado a 4 bits, lo que puede degradar la precisión respecto al modelo base en tareas sensibles.
- Solo es ejecutable en Apple Silicon con MLX; no hay pesos GGUF ni compatibilidad con vLLM, llama.cpp o TGI en la información disponible.
- Requiere al menos 16 GB de memoria unificada; no cabe en Macs con 8 GB.
- El acceso a la aplicación Outlier está sujeto a suscripción Pro (con descuentos promocionales indicados en la model card); los pesos en Hugging Face son Apache 2.0, pero la app no.
- No se dispone de información sobre sesgos, riesgos de alucinación ni limitaciones de contexto del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Aplicación Outlier: https://outlier.host/
- Benchmarks de la app Outlier: https://outlier.host/data/outlier-tier-benchmarks-2026-08/
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Plus 397B (conversión comunitaria): https://huggingface.co/mlx-community/Qwen3.5-397B-A17B-4bit
- Outlier Vision 3.8 27B (conversión comunitaria): https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
