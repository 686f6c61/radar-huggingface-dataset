# SkyIsNotGreen/hive-warden-extra-1.7b-v1

## Resumen

Hive Warden Extra 1.7B v1 es un adaptador LoRA de 1.7B parámetros publicado por SkyIsNotGreen sobre la base `LiquidAI/LFM3-1.7B-Base`. Forma parte de la familia Hive, un conjunto de especialistas de 1.7B pensados para servir como plano de control local de agentes: el modelo cubre cuatro roles concretos (judge, router, face y risk) que evalúan, enrutan y clasifican peticiones dentro de un pipeline orquestado por el servidor Hive.

El problema que resuelve es acotado pero práctico: en lugar de usar un LLM grande para tareas de decisión de un solo token (elegir una letra, enrutar a un tier, clasificar riesgo), el autor entrena un adaptador pequeño que responde de forma determinista y verificable con checkers. Según la model card, obtiene 33/35 (0.943) en las suites held-out de rol con decodificación greedy, con BF16 y Q8_0 idénticos en precisión.

Es relevante ahora porque demuestra un patrón de despliegue local-first con modelos de 1.7B cuantizados a Q8_0 para GPUs de 8 GB, integrados en un control plane propio (Hive) en lugar de depender de APIs externas. No es un modelo de chat general ni un generador de contenido: es un componente de infraestructura de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base LiquidAI/LFM3-1.7B-Base) con adaptador LoRA |
| Parametros totales | 1.7B (clase 1.7B; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de llama-server usa `-c 8192`) |
| Tipos de cuantizacion | BF16 y Q8_0 (GGUF); Q4_K_M medido pero no publicado |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF (BF16, Q8_0) |
| Modelo base | LiquidAI/LFM3-1.7B-Base |
| Metodo de entrenamiento | TRL SFT + LoRA (r=16, alpha=32, dropout 0.05) |
| Tamano del repo | 5.4 GB |
| Descargas | 966 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=16, alpha=32, dropout 0.05) entrenado con TRL SFT sobre `LiquidAI/LFM3-1.7B-Base`, que es un transformer de la familia LFM3 de LiquidAI. El adaptador se aplica sobre la base en BF16 y se distribuye también como GGUF BF16 y Q8_0. Los pesos fusionados (merged) no se publican: los artefactos principales de servicio son los GGUF.

El dataset de entrenamiento consta de 1.380 filas validadas por checker: 520 de judge, 500 de router, 200 de risk y 160 de face, excluyendo los prompts de la suite held-out. Se usó la plantilla de chat de LFM3 con `enable_thinking=false` y pérdida solo sobre el turno del asistente. El schedule fue de 2 épocas, 348 pasos, batch 4 × grad-accum 4, learning rate 1e-4 y longitud máxima 512. El entrenamiento se ejecutó en una única GPU AMD de 20 GB con ROCm 7.2 en bf16, con un pico de VRAM de aproximadamente 14 GiB, y con una sola semilla. No se reporta RLHF ni DPO.

La innovación técnica destacable es el contrato de rol: cada rol tiene un system prompt fijo y la salida esperada es una letra o una respuesta corta, lo que permite validación determinista con checkers en lugar de evaluación subjetiva.

## Capacidades

- Judge: elegir la opción o letra correcta; evaluaciones de código, comandos, grounding, seguridad y capacidad.
- Router: enrutar una petición a un tier o rol, devolviendo una sola letra.
- Face: devolver una respuesta, término o restricción concisa.
- Risk: clasificar un comando o petición, devolviendo una sola letra.
- Respuestas de un solo token o muy cortas, validadas por checkers deterministas.
- Integración con el servidor Hive como tier de rol junto a Hive Warden 1.7B.
- Soporte de cuantización Q8_0 para despliegue en GPUs de 8 GB.
- No soporta tool calling general, agentes multi-paso ni visión; no es un modelo de chat general.

## Casos de uso

- Enrutado de peticiones en un control plane de agentes: el rol router recibe la petición y devuelve una letra que indica el tier o rol destino; encaja porque la salida es de un token y verificable, y el coste de inferencia es mínimo en un modelo de 1.7B.
- Clasificación de riesgo de comandos: el rol risk evalúa comandos de shell o peticiones y devuelve una letra de clasificación antes de ejecutarlos; es adecuado porque el checker determinista puede rechazar salidas mal formadas y el modelo está entrenado específicamente para ese contrato.
- Evaluación automática de respuestas (judge): en un pipeline de evaluación interna, el rol judge elige la opción correcta entre alternativas para código, comandos o grounding; encaja porque las suites de evaluación del autor muestran 0.905 de precisión en judge con 21 tareas.
- Respuestas de cara al usuario en un front-door: el rol face devuelve una respuesta o restricción concisa cuando el sistema necesita un mensaje corto y controlado; es adecuado porque el contrato exige concisión y el modelo no divaga.
- Filtro de seguridad previo a la ejecución de herramientas: combinando risk y router, el sistema puede decidir si una petición se ejecuta, se enruta a un tier superior o se rechaza; encaja porque ambos roles devuelven una letra y el servidor Hive los orquesta por rol.
- Despliegue local en hardware modesto: con el GGUF Q8_0 el modelo cabe en una GPU de 8 GB y se sirve con llama-server en local; es adecuado para entornos sin acceso a APIs externas o con requisitos de privacidad.
- Evaluación de calidad en CI: el rol judge puede usarse como verificador en pipelines de integración continua para comparar salidas de otros modelos contra opciones predefinidas; encaja porque la salida es determinista y barata de validar.

## Benchmarks y rendimiento

Suites held-out de rol de Hive, decodificación greedy, BF16 y Q8_0 GGUF:

| Rol | Precision | n |
|---|---:|---:|
| judge | 0.905 | 21 |
| router | 1.000 | 10 |
| face | 1.000 | 2 |
| risk | 1.000 | 2 |
| overall | 0.943 | 35 |

BF16 y Q8_0 son idénticos en precisión. Q4_K_M se midió en 31/35 (0.886) pero no se publica; pierde dos tareas de router. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento usó un pico de ~14 GiB en bf16 sobre una GPU AMD de 20 GB; para inferencia en BF16 se estima un consumo del orden de 4-6 GB (no confirmado en la información disponible). El autor indica que el Q8_0 está pensado para el tier de 8 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para Q8_0; el autor entrenó en una AMD de 20 GB con ROCm 7.2.
- Cabe en consumer GPU: sí, en GPUs de 8 GB con el GGUF Q8_0.
- Opciones de despliegue: llama.cpp (`llama-server`), servidor Hive (`hive serve`), y PEFT + transformers para el adaptador.
- Latencia y throughput estimados: no disponible en la información proporcionada. El ejemplo de llama-server usa `-ngl 999 -c 8192 -np 2 --jinja --reasoning off --no-webui`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hive Warden Extra 1.7B v1 (este) | 1.7B | no disponible | 0.943 en suites de rol (n=35) | lfm1.0 | Hugging Face, GGUF BF16/Q8_0 |
| Hive Warden 1.7B | 1.7B | no disponible | no disponible | lfm1.0 (familia) | Hugging Face |
| Hive Assessor 1.7B | 1.7B | no disponible | no disponible en esta ficha | lfm1.0 (familia) | Hugging Face |
| LiquidAI/LFM3-1.7B-Base | 1.7B | no disponible | no disponible | lfm1.0 | Hugging Face |

No hay datos de benchmarks comparables con modelos de otras familias en la información disponible.

## Limitaciones y advertencias

- Suites de evaluación muy pequeñas: judge 21, router 10, face 2, risk 2; el autor lo describe como una primera señal, no un benchmark.
- Una sola semilla y datos sintéticos.
- Q4_K_M pierde dos tareas de router (31/35, 0.886) y no se publica.
- El modelo está entrenado para los contratos de rol de Hive; otros prompts quedan fuera de alcance.
- No es un modelo de chat general; en producción debe usarse con el checker determinista.
- No es un sustituto de Hive Warden: los ocho roles de asiento son de Warden.
- Riesgo de alucinación en salidas fuera de contrato; el checker mitiga pero no elimina el problema.
- Restricciones de licencia: lfm1.0 (license: other); consultar el enlace de licencia antes de uso comercial.
- Idiomas soportados no disponibles; el contrato de rol está en inglés.
- Sesgos conocidos no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SkyIsNotGreen/hive-warden-extra-1.7b-v1
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Licencia: https://huggingface.co/LiquidAI/LFM3-1.7B-Base/blob/main/LICENSE
- Repositorio Hive: https://github.com/sky-is-green/hive
- Harness de roles: https://github.com/sky-is-green/hive/tree/main/experiments/roles
- Guía de instalación de Hive: https://github.com/sky-is-green/hive#install
- Hive Warden 1.7B: https://huggingface.co/SkyIsNotGreen/hive-warden-1.7b-v1
- Hive Assessor 1.7B: https://huggingface.co/SkyIsNotGreen/hive-assessor-1.7b-v1
- Hive Conductor 1.7B: https://huggingface.co/SkyIsNotGreen/hive-conductor-1.7b-v1
- Hive Reader 1.7B: https://huggingface.co/SkyIsNotGreen/hive-reader-1.7b-v1
- Hive Auditor 1.7B: https://huggingface.co/SkyIsNotGreen/hive-auditor-1.7b-v1
- Hive Dispatcher 1.7B: https://huggingface.co/SkyIsNotGreen/hive-dispatcher-1.7b-v1
- Hive Tool Manager 1.7B: https://huggingface.co/SkyIsNotGreen/hive-tool-manager-1.7b-v1
