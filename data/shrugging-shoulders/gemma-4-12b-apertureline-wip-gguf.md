# shrugging-shoulders/gemma-4-12B-ApertureLine-WIP-GGUF

## Resumen

ApertureLine-12B es una colección de checkpoints en formato GGUF derivada del modelo `google/gemma-4-12B-it`, publicada por el usuario shrugging-shoulders. Se trata de un experimento de ajuste (fine-tuning) orientado a obtener un razonamiento más "denso en decisiones" sobre la base de Gemma 4 de 12B, según la propia model card del autor. El repositorio se encuentra en estado de trabajo en progreso (WIP) y contiene múltiples ejecuciones (runs) con distintos niveles de estabilidad y capacidades.

El modelo se distribuye con cuantizaciones Q8_0 y Q4_K_M, junto con un archivo `mmproj` en F32 para habilitar capacidades de visión-lenguaje (VL) en la ejecución 260 en adelante. La licencia declarada es Apache 2.0 y el repositorio ocupa 74,0 GB. El cuantizado principal apunta a modelos de 12B parámetros, pero el recuento de parámetros no está verificado según la información disponible.

Es relevante ahora por su reciente actualización (diciembre de 2026) y porque ejemplifica un flujo de trabajo experimental de cuantización y ajuste sobre un modelo instructivo de Google, con mejoras iterativas en tool calling, estabilidad y razonamiento. No obstante, al ser un WIP, no debe considerarse un modelo de producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en `google/gemma-4-12B-it` (transformer, según modelo base; detalles no disponibles) |
| Parametros totales | 12B (según nombre y base_model; recuento no verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q4_K_M (GGUF) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponibles en el repo) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-4-12B-it`, aunque la información disponible no detalla si se trata de un transformer estándar, MoE o híbrido. El autor indica que el ajuste busca un "razonamiento más denso en decisiones" y que se han iterado múltiples ejecuciones (runs 80, 134, 260 y 300) con mejoras progresivas en estabilidad, tool calling y comprensión de tareas. No se especifican datos de entrenamiento, número de tokens, composición del dataset ni si se emplearon técnicas de RLHF o DPO.

En la ejecución 260 se añadieron capacidades VL mediante el archivo `Gemma4-12B-mmproj-F32.gguf`. La ejecución 300 corrige la terminación de tool calling en vLLM y mejora la claridad del razonamiento. No se dispone de información sobre innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational`).
- Razonamiento denso en decisiones (objetivo declarado del ajuste).
- Tool calling / function calling, corregido en la ejecución 134 y con terminación en vLLM corregida en la ejecución 300.
- Capacidades de visión-lenguaje (VL) en la ejecución 260 en adelante, con el `mmproj` proporcionado.
- Comprensión de tareas mejorada en la ejecución 300.
- Idiomas específicos no disponibles.
- No se indica soporte explícito de agentes multi-paso ni modo de pensamiento (etiquetas think no mencionadas).

## Casos de uso

- Asistente conversacional de propósito general: puede gestionar diálogos multi-turno mediante el formato GGUF y una interfaz compatible con llama.cpp u Ollama, aunque el estado WIP requiere pruebas previas.
- Integración en pipelines de tool calling: la ejecución 134 y 300 corrigen problemas de llamadas a herramientas, permitiendo su uso en flujos con funciones externas (APIs, consultas a bases de datos) mediante vLLM o servidores compatibles con OpenAI.
- Prototipado de razonamiento con imágenes: la ejecución 260 y posteriores, junto con el `mmproj`, permiten experimentar con entradas visuales en tareas de descripción o análisis de imágenes.
- Evaluación experimental de cuantizaciones: el repo ofrece versiones Q8_0 y Q4_K_M para comparar precisión y latencia en distintos entornos de hardware.
- Investigación sobre ajuste fino y estabilidad: los checkpoints de las distintas ejecuciones permiten analizar el efecto de la iteración sobre bucles, tool calling y seguridad.
- Despliegue en entornos con restricciones de VRAM: la cuantización Q4_K_M reduce los requisitos de memoria frente a Q8_0, facilitando pruebas en GPUs de consumo.
- Base para fine-tuning posterior: el formato GGUF y la licencia Apache 2.0 facilitan su uso como punto de partida en experimentos de ajuste, aunque se recomienda validar la calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para Q8_0 en un modelo de 12B: aproximadamente 12-14 GB de VRAM (estimación orientativa, no confirmada por el autor).
- VRAM estimada para Q4_K_M: aproximadamente 7-9 GB de VRAM (estimación orientativa).
- GPU recomendadas: no especificadas. Por tamaño, cabría en GPUs de consumo como RTX 4090 (24 GB) en Q8_0 y en GPUs de 8-12 GB en Q4_K_M; en entornos de servidor, A100/H100 no son necesarias pero son compatibles.
- Opciones de despliegue: llama.cpp, Ollama, y vLLM (el autor menciona correcciones específicas para tool calling en vLLM). Otros como TGI no están confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ApertureLine-12B (WIP) | 12B (no verificado) | No disponible | Sin benchmarks | Apache 2.0 | GGUF en HF |
| google/gemma-4-12B-it | 12B (según base) | No disponible | No disponible | No disponible | HF |
| Modelos GGUF de 12B comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente para una comparativa detallada con alternativas concretas.

## Limitaciones y advertencias

- Estado WIP: el autor advierte explícitamente que es una colección de checkpoints para pruebas ("Wet paint ahead!"), no apta para producción sin validación.
- La ejecución 80 presenta problemas de bucle y tool calling roto.
- La ejecución 134 corrige tool calling pero no se garantiza estabilidad total.
- La ejecución 260 añade VL y reduce preocupaciones de seguridad, pero no se detalla el alcance.
- La ejecución 300 mejora la claridad y el tool calling en vLLM, pero sigue siendo experimental.
- Riesgo de alucinación no evaluado; no hay benchmarks ni métricas de seguridad.
- Idiomas soportados no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base `google/gemma-4-12B-it` puede tener condiciones adicionales no reflejadas en la información disponible; se recomienda revisar la licencia del modelo base.
- El tamaño del repo (74,0 GB) y la falta de verificación de parámetros impiden confirmar requisitos exactos de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/shrugging-shoulders/gemma-4-12B-ApertureLine-WIP-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Checkpoint run 80: https://huggingface.co/shrugging-shoulders/gemma-4-12B-ApertureLine-WIP-GGUF/blob/main/Checkpoint-182-Bf16-12B-Q8_0.gguf
- Checkpoint run 134: https://huggingface.co/shrugging-shoulders/gemma-4-12B-ApertureLine-WIP-GGUF/blob/main/Checkpoint-256-Bf16-12B-Q8_0.gguf
- Checkpoint run 260: https://huggingface.co/shrugging-shoulders/gemma-4-12B-ApertureLine-WIP-GGUF/blob/main/Checkpoint-242-Bf16-12B-Q8_0.gguf
- mmproj F32: https://huggingface.co/shrugging-shoulders/gemma-4-12B-ApertureLine-WIP-GGUF/blob/main/Gemma4-12B-mmproj-F32.gguf
- Checkpoint run 300 (Q8_0): https://huggingface.co/shrugging-shoulders/gemma-4-12B-ApertureLine-WIP-GGUF/blob/main/run300-Checkpoint-242-Bf16-12B-Q8_0.gguf
- Checkpoint run 300 (Q4_K_M): https://huggingface.co/shrugging-shoulders/gemma-4-12B-ApertureLine-WIP-GGUF/blob/main/run300-Checkpoint-242-Bf16-12B-Q4_K_M.gguf
