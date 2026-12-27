# Surpem/Supertron3-0.8B

## Resumen

Supertron3-0.8B es un modelo de lenguaje y visión (VLM) compacto desarrollado por Suprem Org, obtenido mediante fine-tuning de Qwen/Qwen3.5-0.8B. Está diseñado específicamente para dos tareas: agentes de uso de computador (GUI agents) y llamada de herramientas (tool calling) en entornos web, escritorio y CLI. El modelo interpreta interfaces visuales, razona sobre el contenido y emite acciones ejecutables al estilo pyautogui o llamadas a funciones en JSON válido.

Con 852.985.920 parámetros y un repositorio de 1,7 GB, Supertron3-0.8B apunta a despliegue en el borde (edge) con baja latencia. Su arquitectura híbrida combina Gated DeltaNet y atención, con 24 capas, 1024 dimensiones ocultas, un codificador de visión y una ventana de contexto nativa de 262K tokens. La licencia es Apache 2.0 y el único idioma declarado es inglés.

Su relevancia actual radica en que demuestra que un modelo de menos de mil millones de parámetros puede superar a modelos de mayor tamaño en benchmarks de tool calling (BFCL) y ser el único de la comparativa capaz de operar de forma fiable en un escritorio, una capacidad ausente en el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid Gated DeltaNet + Attention (24 capas, 1024 hidden), codificador de vision |
| Parametros totales | 852.985.920 (0,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262K tokens nativos |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el ejemplo usa bfloat16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, pytorch) |

## Arquitectura y entrenamiento

Supertron3-0.8B parte de Qwen/Qwen3.5-0.8B y emplea una arquitectura híbrida que combina capas Gated DeltaNet con atención, organizada en 24 capas con 1024 dimensiones ocultas. Incorpora un codificador de visión que permite el procesamiento de entradas image-text-to-text, y soporta una ventana de contexto nativa de 262K tokens. El ejemplo de uso incluido en la model card carga el modelo con `AutoModelForImageTextToText` y `trust_remote_code=True` en bfloat16, y muestra una plantilla de chat propia (“You are Supertron3, precise tool caller”).

El fine-tuning se orientó a convertir un modelo base conversacional en un agente capaz de emitir llamadas a herramientas en JSON y acciones de uso de computador. La model card indica explícitamente que el fine-tuning “enseñó al base a actuar, no solo a conversar”, y que la localización de elementos de interfaz y la emisión de acciones ejecutables está ausente en el modelo base. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto e interpretación de entradas visuales (image-text-to-text).
- Llamada de herramientas y funciones en formato JSON válido (tool calling / function calling), incluyendo llamadas múltiples y argumentos anidados.
- Uso de computador al estilo pyautogui (computer use) en entornos web, escritorio y CLI.
- Agentes de GUI con localización de elementos de interfaz y emisión de acciones ejecutables.
- Razonamiento sobre contenido visual y textual complejo.
- Contexto nativo de 262K tokens para conversaciones y documentos largos.
- Capacidad de despliegue en el borde (edge) con baja latencia.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Idiomas: únicamente inglés según los metadatos.

## Casos de uso

- Automatización de agentes de escritorio: el modelo localiza botones y campos de la interfaz a partir de capturas de pantalla y emite acciones al estilo pyautogui, lo que permite automatizar flujos repetitivos en aplicaciones nativas.
- Navegación web guiada: con un 77% de precisión de paso en Mind2Web, se puede integrar en pipelines que rellenan formularios, navegan catálogos o extraen datos de páginas multiplataforma.
- Enrutado de llamadas a herramientas en asistentes: su 82% en BFCL lo hace adecuado para seleccionar y validar funciones JSON en asistentes de empresa con múltiples herramientas disponibles, manteniendo el coste de inferencia bajo.
- Agentes de CLI y DevOps: interpreta salidas de terminal y emite comandos estructurados para tareas de mantenimiento, diagnóstico o automatización de infraestructura en entornos sin interfaz gráfica.
- Asistentes en dispositivos con recursos limitados: con 0,8B parámetros y 1,7 GB de repo, cabe en portátiles o equipos de borde para agentes de productividad offline con contexto de 262K tokens.
- Control de flujos de trabajo en escritorio remoto: combinado con RPA, gestiona secuencias cortas de clics y tecleo en aplicaciones heredadas donde no existen APIs.
- Enrutado multimodal en aplicaciones de accesibilidad: lee la pantalla y sugiere acciones concretas para usuarios que necesitan asistencia operativa.

## Benchmarks y rendimiento

| Modelo | Params | BFCL ↑ | Mind2Web (step acc) ↑ | Computer Use ↑ | FailureSensorIQ single-true ↑ | FailureSensorIQ multi-true ↑ |
|---|---|---|---|---|---|---|
| Supertron3-0.8B (ours) | 0.8B | 82% | 77% | 100% | 7,05% | 0,98% |
| Qwen3.5-0.8B (base) | 0.8B | 56% | 80% | 0% | — | — |
| North Micro Vision Instruct | ~2B | 61% | — | — | — | — |
| Qwen3.5-4B | 4B | 69% | — | — | — | — |

Notas de protocolo: FailureSensorIQ se evaluó en formato texto, zero-shot, decodificación greedy, salida JSON de tool-call; las puntuaciones son coincidencia exacta y las líneas base aleatorias corresponden a 27,5% (single-true) y 10,0% (multi-true). El micro-F1 de opción multi-true es 23,94%. DiagnosticIQ no se evaluó.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 0,8B en bfloat16 ocupa aproximadamente 1,7 GB de pesos, más el codificador de visión y la memoria de activación; la model card no publica cifras de VRAM.
- GPU recomendadas: no disponible. El ejemplo de la model card usa `device_map="auto"` en bfloat16, compatible con cualquier GPU que soporte PyTorch y bfloat16.
- Cabe en GPU de consumo: no se indica explícitamente, pero con 0,8B parámetros es esperable que quepa en tarjetas de consumo actuales; la documentación no aporta confirmación.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText` con `trust_remote_code=True`), vLLM y SGLang. La model card incluye `vllm serve Surpem/Supertron3-0.8B --dtype bfloat16 --max-model-len 8192`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Params | BFCL ↑ | Mind2Web ↑ | Computer Use ↑ | Licencia | Contexto |
|---|---|---|---|---|---|---|
| Supertron3-0.8B | 0.8B | 82% | 77% | 100% | Apache 2.0 | 262K |
| Qwen3.5-0.8B (base) | 0.8B | 56% | 80% | 0% | Apache 2.0 | 262K (según base) |
| North Micro Vision Instruct | ~2B | 61% | no disponible | no disponible | no disponible | no disponible |
| Qwen3.5-4B | 4B | 69% | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Capacidad de 0,8B: el modelo está optimizado para enrutado de herramientas de un solo turno y uso de computador a corto plazo; los flujos de trabajo de horizonte largo quedan fuera de su alcance.
- Techo de grounding: alcanzar la precisión de clase ScreenSpot-Pro requiere codificadores de visión más grandes.
- Riesgo de alucinación en manos de un modelo de 0,8B: no se documentan tasas de alucinación ni evaluaciones de robustez fuera de los benchmarks mostrados.
- Idioma: únicamente inglés; el uso en castellano no está soportado oficialmente.
- FailureSensorIQ muestra resultados muy bajos (7,05% y 0,98% frente a líneas base aleatorias de 27,5% y 10,0%), lo que indica que no debe usarse para razonamiento de detección de fallos ni tareas de opción múltiple sin verificación.
- Restricciones de licencia: Apache 2.0 permite uso comercial con obligaciones de atribución y aviso de cambios; no se documentan términos adicionales.
- Requiere `trust_remote_code=True`, lo que implica revisar el código remoto antes de su despliegue en producción.
- La versión evaluada corresponde al checkpoint `111e099721453f66c55f7ce38717c00f3e698d1a` y a la revisión de dataset `5f9a736201916597345285bb6e712e3b8f4f0cfe`; los resultados pueden variar con otras revisiones.

## Enlaces

- Hugging Face: https://huggingface.co/Surpem/Supertron3-0.8B
- Organización desarrolladora: https://surpem.qzz.io
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Referencia técnica del modelo base: Qwen3.5 Technical Report (2026), citado en la model card sin URL explícita (no disponible).
