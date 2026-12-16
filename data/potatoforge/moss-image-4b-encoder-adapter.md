# PotatoForge/moss-image-4b-encoder-adapter

## Resumen

MOSS-Image Smaller Encoder es un conjunto de adaptadores de proyección de características publicados por PotatoForge para el modelo de generación de imágenes MOSS-Image (base `OpenMOSS-Team/MOSS-Image-Base`). Su objetivo es sustituir el codificador de texto original Qwen3.5-9B por versiones más pequeñas de la misma familia (Qwen3.5-4B, 2B y 0.8B), reduciendo el consumo de memoria durante la codificación de prompts sin necesidad de reentrenar el modelo de difusión.

No se trata de un modelo de texto-a-imagen autónomo ni de un LoRA: son matrices de proyección afín estandarizada de apenas 4,2 a 10,5 millones de parámetros que se ajustan mediante regresión ridge ponderada por tokens sobre 1.600 prompts limpios. Cada adaptador solo funciona con su codificador correspondiente y requiere MOSS-Image y el codificador Qwen3.5 adecuado descargados por separado.

La relevancia actual es práctica: en flujos de generación de imágenes con ComfyUI, el codificador de 9B puede dominar el uso de VRAM; estos adaptadores permiten bajar a un codificador de 4B (recomendado) o incluso 0,8B con una pérdida medible de fidelidad de características, a cambio de un ahorro sustancial de memoria. Es un proyecto experimental, con 13 likes y 0 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de proyección afín estandarizada (regresión ridge ponderada por tokens) sobre características de Qwen3.5 |
| Parametros totales | ~10,5 M (adaptador 4B), ~8,4 M (adaptador 2B), ~4,2 M (adaptador 0.8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del codificador Qwen3.5 correspondiente) |
| Tipos de cuantizacion | no disponible (pesos almacenados en FP16 con estadísticas de normalización en FP32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`moss_qwen35_4b_to_9b_1600_train.safetensors`, `moss_qwen35_2b_to_9b_1600_train.safetensors`, `moss_qwen35_08b_to_9b_1600_train.safetensors`) |

## Arquitectura y entrenamiento

El adaptador no modifica ni el codificador pequeño ni el modelo de difusión: ambos permanecen congelados. El proceso consiste en codificar los mismos prompts con la plantilla de MOSS-Image usando el codificador pequeño y el Qwen3.5-9B original, recoger los estados ocultos finales normalizados alineados por token y ajustar una proyección afín estandarizada mediante regresión ridge ponderada por tokens que aproxima las características del 9B a partir de las del codificador menor. La dimensión de proyección pasa de 2.560 a 4.096 en el caso 4B, de 2.048 a 4.096 en el 2B y de 1.024 a 4.096 en el 0.8B.

El conjunto de datos de ajuste contiene 2.400 prompts divididos en 1.600 de entrenamiento (800 SFW y 800 para adultos/NSFW), 400 de validación y 400 de test reservado; solo los 1.600 de entrenamiento se usaron para ajustar la proyección, la validación seleccionó la fuerza de regularización ridge y el test midió la reconstrucción de características. Antes de recoger características se eliminaron etiquetas incrustadas de invocación de LoRA y hypernetwork. El corpus mixto incluye prompts de `jtatman/stable-diffusion-prompts-stats-full-uncensored`; las categorías SFW/adulto se basan en etiquetas de origen y cribado textual, no en anotaciones semánticas verificadas de forma independiente. En ComfyUI la proyección se calcula en CPU en FP32 con redondeo de salida a FP16.

## Capacidades

- Proyección de características de texto de un codificador Qwen3.5 pequeño (4B, 2B u 0.8B) al espacio de condicionamiento del codificador Qwen3.5-9B de MOSS-Image.
- Compatible con el nodo de ComfyUI del repositorio `bakapotatolord/moss-image-smaller-encoder`, que verifica que el adaptador coincide con el tamaño del codificador y rechaza combinaciones incorrectas.
- No genera imágenes por sí mismo: requiere MOSS-Image y el codificador Qwen3.5 correspondiente.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni modo thinking: es un adaptador de proyección, no un modelo de lenguaje.
- No se documentan capacidades multilingües específicas más allá de las del codificador subyacente.

## Casos de uso

- Generación de imágenes en ComfyUI con VRAM limitada: sustituir el codificador Qwen3.5-9B por el de 4B con su adaptador reduce el pico de memoria durante la codificación de prompts manteniendo una fidelidad de características de 0,9126 de similitud coseno en el test.
- Estaciones de trabajo con GPU de gama media: el adaptador 4B (~21 MB) permite ejecutar flujos de MOSS-Image en equipos donde el codificador 9B no cabe junto al modelo de difusión.
- Experimentación con codificadores ultraligeros: los adaptadores 2B (~17 MB) y 0.8B (~8 MB) permiten probar configuraciones de muy bajo consumo, aunque su calidad de imagen no está evaluada.
- Investigación sobre destilación de características de codificadores de texto: el método de regresión ridge ponderada por tokens y las métricas de reconstrucción (error L2 relativo y similitud coseno) sirven como referencia reproducible para estudiar la sustitución de codificadores en modelos de difusión.
- Integración en pipelines de generación por lotes: al reducir el coste de codificación de prompts, es adecuado para procesar grandes volúmenes de prompts en entornos con memoria restringida.
- Evaluación comparativa de fidelidad de proyección: los conjuntos de validación y test reservados permiten medir el impacto de cambiar el tamaño del codificador antes de adoptarlo en producción.

## Benchmarks y rendimiento

Reconstrucción de características en el test reservado (métricas de fidelidad de proyección, no de calidad de imagen):

| Codificador | Prompts de test | Error L2 relativo (tokens de contenido) ↓ | Similitud coseno (tokens de contenido) ↑ |
|---|---:|---:|---:|
| Qwen3.5-4B | 400 | 0,4042 | 0,9126 |
| Qwen3.5-2B | 408 | 0,4590 | 0,8855 |
| Qwen3.5-0.8B | 408 | 0,5038 | 0,8611 |

Para el adaptador 4B, sobre los mismos 400 prompts de test, el ajuste anterior con 800 prompts limpios obtuvo 0,4132 de error L2 relativo y 0,9086 de similitud coseno; ampliar a 1.600 prompts de ajuste redujo el error L2 relativo un 2,17 %, con mejoras en los grupos SFW y de origen adulto. Los adaptadores 2B y 0.8B se midieron sobre 408 prompts de test reservado de la misma ejecución de ajuste, por lo que la comparación con el 4B es solo aproximada. Estas métricas miden la proximidad de las características proyectadas a las del 9B original y no son puntuaciones de calidad de imagen.

## Requisitos de hardware

- VRAM del adaptador: despreciable (~21 MB en disco para el 4B, ~17 MB para el 2B, ~8 MB para el 0.8B); la VRAM real la determina el codificador Qwen3.5 elegido y MOSS-Image.
- GPU recomendadas: no disponibles de forma específica; el ahorro de memoria es mayor cuanto más pequeño es el codificador (4B frente a 9B, o 2B/0.8B para entornos muy limitados).
- Encaje en GPU de consumo: depende de MOSS-Image y del codificador; no se documenta en la información disponible.
- Despliegue: nodo de ComfyUI del repositorio `bakapotatolord/moss-image-smaller-encoder`; la proyección se ejecuta en CPU en FP32 con salida redondeada a FP16. No se documentan opciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos directamente comparables en la información proporcionada; la comparación natural es entre los tres adaptadores del propio proyecto:

| Adaptador | Codificador | Tamaño | Proyección | Error L2 relativo ↓ | Similitud coseno ↑ | Estado |
|---|---|---:|---|---:|---:|---|
| 4B → 9B | Qwen3.5-4B | ~21 MB | 2.560 → 4.096 | 0,4042 | 0,9126 | Recomendado |
| 2B → 9B | Qwen3.5-2B | ~17 MB | 2.048 → 4.096 | 0,4590 | 0,8855 | Experimental |
| 0.8B → 9B | Qwen3.5-0.8B | ~8 MB | 1.024 → 4.096 | 0,5038 | 0,8611 | Experimental |

## Limitaciones y advertencias

- No es un modelo de texto-a-imagen ni un LoRA: sin MOSS-Image y el codificador Qwen3.5 correspondiente no funciona.
- Cada adaptador solo es válido para su tamaño de codificador; el nodo de ComfyUI rechaza combinaciones incorrectas.
- No se garantiza calidad equivalente a la del codificador 9B original.
- Los adaptadores 2B y 0.8B son experimentales y no tienen comparaciones de imagen publicadas; solo el 4B incluye una rejilla de seis pares de imágenes.
- Las métricas de reconstrucción de características no son puntuaciones de calidad de imagen; diferencias numéricas pequeñas no garantizan imágenes visiblemente mejores o peores en todos los prompts.
- El corpus de ajuste incluye prompts para adultos/NSFW y las categorías SFW/adulto no están verificadas semánticamente de forma independiente.
- El test reservado se ha examinado en experimentos anteriores, lo que puede introducir sesgo de selección.
- La licencia no está disponible, por lo que el uso comercial debe verificarse antes de adoptarlo.
- Sesgos conocidos y riesgo de alucinación: no aplican directamente al adaptador, pero hereda los del codificador y del modelo de difusión subyacentes, no documentados aquí.

## Enlaces

- Hugging Face: https://huggingface.co/PotatoForge/moss-image-4b-encoder-adapter
- Repositorio GitHub (nodo ComfyUI y código fuente): https://github.com/bakapotatolord/moss-image-smaller-encoder
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Dataset de prompts citado: https://huggingface.co/datasets/jtatman/stable-diffusion-prompts-stats-full-uncensored
