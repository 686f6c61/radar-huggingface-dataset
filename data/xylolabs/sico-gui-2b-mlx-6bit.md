# Xylolabs/Sico-GUI-2B-MLX-6bit

## Resumen

Sico-GUI-2B-MLX-6bit es una cuantización en 6 bits para MLX del modelo multimodal microsoft/Sico-GUI-2B, publicada por Xylolabs el 5 de diciembre de 2026. El modelo original es un agente GUI para Android desarrollado por Microsoft Sico que observa la pantalla mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Está afinado sobre Qwen3.5-2B a lo largo de siete rondas de coevolución datos-modelo.

La relevancia de esta variante concreta es práctica: permite ejecutar un agente visual de 2B parámetros en Apple Silicon mediante mlx-lm y mlx-vlm, con un peso de 2,19 GB y una degradación mínima frente al modelo en BF16 (KL de 0,005921 en WikiText-2 y 95,31% de acuerdo top-1, medido en NVIDIA H200 tras descomprimir los pesos). El codificador de visión se mantiene en BF16.

La ficha se centra en la cuantización MLX 6-bit, pero incluye los datos disponibles del modelo base Microsoft, que es donde reside la mayor parte de la información técnica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto → texto) |
| Parámetros totales | 2B (según model card del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | 6-bit MLX (variantes 3-bit, 4-bit y 8-bit también publicadas por Xylolabs) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX, 2,2 GB de repo) |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-2B es un LM multimodal decoder-only derivado de Qwen/Qwen3.5-2B. Recibe como entrada una tarea de usuario en texto, la captura de pantalla actual y resúmenes de los pasos previos; produce un bloque de razonamiento y resumen de paso seguido de un bloque de llamada a herramienta con una acción JSON etiquetada en XML. Se entrenó entre octubre y diciembre de 2026 con 8 × NVIDIA H20 durante 3,2 días repartidos en siete rondas de coevolución datos-modelo, según la model card original.

La cuantización de Xylolabs aplica cuantización de 6 bits con método OBS al LM, manteniendo el codificador de visión en BF16. Los pesos se obtuvieron a partir del checkpoint `35e4b1941e5b` de microsoft/Sico-GUI-2B y se validaron descomprimiendo a PyTorch BF16 en una NVIDIA H200. La model card registra una corrección el 22 de diciembre de 2026 por nombres de tensores de visión mal asignados en `model-00001-of-00001.safetensors`, por lo que descargas anteriores deben repetirse.

## Capacidades

- Control de interfaces Android mediante capturas de pantalla: tap, type, scroll, navigate y answer.
- Generación de razonamiento por paso y resumen de estado, seguido de una única llamada a herramienta con acción JSON etiquetada en XML.
- Planificación multi-paso con memoria de pasos anteriores resumida en el prompt.
- Comprensión de imagen y texto combinados (pipeline image-text-to-text).
- Ventana de contexto de 262.144 tokens, útil para tareas largas o historiales extensos de pasos.
- Ejecución en Apple Silicon mediante mlx-lm y mlx-vlm.
- No se documentan capacidades multilingües ni de audio en la información disponible.

## Casos de uso

- Automatización de pruebas de aplicaciones Android: el agente actúa sobre la UI recibiendo capturas y emitiendo acciones tap/type/scroll, integrándose en un runner que compara el estado final con el esperado.
- Asistentes personales en dispositivos: ejecución local en Mac con mlx-lm para tareas repetitivas (abrir ajustes, cambiar opciones, rellenar formularios) sin enviar capturas a la nube.
- Rellenado y validación de formularios: con la ventana de 262.144 tokens puede acumular resúmenes de muchos pasos y mantener coherencia en flujos largos.
- Investigación en agentes visuales: su tamaño de 2B y licencia MIT facilitan experimentos reproducibles sobre coevolución datos-modelo y evaluación de SMG.
- Prototipado rápido en entornos con recursos limitados: 2,19 GB permiten cargar el modelo en portátiles Apple Silicon para iterar sobre prompts y políticas de acción.
- Análisis de flujos de navegación: combinado con logs de pasos, el modelo puede resumir el estado alcanzado y responder a preguntas del operador sobre la tarea intermedia.
- Generación de datos sintéticos para entrenamiento de agentes GUI: usar el modelo como explorador sobre emuladores y registrar trayectorias para rondas posteriores.

## Benchmarks y rendimiento

Resultados de fidelidad de la cuantización frente a BF16 (medido en NVIDIA H200, tras descomprimir los pesos MLX a PyTorch):

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Chat texto plano KL | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 6bit | 2,19 GB | 0,005921 | 95,31% | 0,006376 | 0,006089 | 95,29% |
| Xylolabs MLX 3-bit | 1,75 GB | 0,135475 | 81,45% | 0,194375 | 0,135396 | 81,19% |
| Xylolabs MLX 4-bit | 1,88 GB | 0,044413 | 88,77% | 0,064657 | 0,045332 | 89,16% |
| Xylolabs MLX 8-bit | 2,66 GB | 0,001369 | 97,77% | 0,001343 | 0,001313 | 97,94% |

"No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K o similares) en la información disponible." Los datos anteriores son únicamente métricas de fidelidad de la cuantización.

## Requisitos de hardware

- VRAM/RAM estimada: los pesos MLX 6-bit ocupan 2,19 GB; sumando el codificador de visión en BF16 y el overhead de ejecución, prever aproximadamente 4-6 GB de memoria unificada en Apple Silicon para contexto razonable.
- GPU recomendadas: Apple Silicon (M1 o superior) por el uso de MLX; en CUDA solo si se descomprime a PyTorch, con modelos como H200 usados para la validación del autor.
- Cabe en portátil con Apple Silicon de 16 GB de RAM sin problema; con 8 GB funciona para contextos moderados.
- Opciones de despliegue: mlx-lm y mlx-vlm (recomendados por el autor); no se documentan despliegues en vLLM, llama.cpp ni Ollama para esta variante MLX.
- Latencia y throughput estimados: no disponibles. La model card no publica cifras de generación ni tokens/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Sico-GUI-2B-MLX-6bit (esta ficha) | 2B | 262.144 | Agente GUI Android multimodal | MIT | MLX, safetensors |
| Sico-GUI-2B (base) | 2B | 262.144 | Agente GUI Android multimodal | MIT | Hugging Face |
| Sico-GUI-0.8B | 0,8B | no disponible | Agente GUI Android multimodal | MIT | Hugging Face |
| Sico-GUI-4B | 4B | no disponible | Agente GUI Android multimodal | MIT | Hugging Face |
| Sico-GUI-9B | 9B | no disponible | Agente GUI Android multimodal | MIT | Hugging Face |

## Limitaciones y advertencias

- Es una cuantización, no un modelo nuevo: hereda sesgos, alucinaciones y limitaciones de Sico-GUI-2B.
- La cuantización 6-bit introduce una degradación pequeña pero medible (KL ≈ 0,006 en WikiText-2, ≈ 95,3% de acuerdo top-1); para tareas sensibles al detalle, usar 8-bit.
- La model card del cuantizador advierte de una corrección de tensores de visión el 22 de diciembre de 2026: descargas anteriores deben repetirse.
- No se documentan idiomas soportados explícitamente; la disponibilidad multilingüe no está verificada.
- El modelo está orientado exclusivamente a Android; no hay evidencia de soporte para otras plataformas GUI.
- La licencia MIT permite uso comercial, pero conviene revisar las obligaciones de la licencia del modelo base y del dataset.
- Diseñado para MLX/Apple Silicon; el soporte fuera de ese stack requiere descompresión a PyTorch.
- Un agente que emite acciones sobre dispositivos debe ejecutarse en entornos aislados (emuladores, sandbox) para evitar efectos no deseados.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-6bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Model Zoo y guía de ejecución: https://modelzoo.xylolabs.com/m/sico-gui-2b-mlx-6bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Benchmarks detallados: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-6bit/blob/main/BENCHMARKS.md
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness de code: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Colección Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Variante 3-bit: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-8bit
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
