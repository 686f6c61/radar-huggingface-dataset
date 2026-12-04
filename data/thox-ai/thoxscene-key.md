# Thox-ai/ThoxScene-Key

## Resumen

ThoxScene-Key es un modelo de generación de texto especializado en la producción de escenas 3D interactivas mediante código Three.js. Lo desarrolla THOX.ai a partir de un ajuste fino (LoRA fusionado) sobre `ccore/Qwen3.5-4B-3D-Coder`, que a su vez deriva de `Qwen/Qwen3.5-4B`. El modelo recibe la descripción de una escena en lenguaje natural y devuelve un único archivo HTML autocontenido que renderiza una escena Three.js interactiva. Está pensado para hosts de la familia ThoxKey y ThoxBeam, donde el equipo conectado asume el cómputo.

La particularidad de esta ficha, ThoxScene-Key, es que publica los mismos pesos que ThoxScene-4B pero en compilaciones de mayor precisión (Q8_0 y Q5_K_M) además de los safetensors FP16, orientadas a entornos de escritorio donde la memoria del dispositivo no es la restricción principal. Con 4.205.751.296 parámetros y licencia Apache-2.0, se posiciona como una herramienta de nicho para prototipado 3D rápido, no como un modelo de propósito general.

Es relevante ahora porque demuestra un patrón de especialización vertical sobre modelos pequeños (4B) con resultados medibles: en la evaluación de render retenida, el ajuste pasa de un 20,8 % de escenas renderizables válidas en el modelo base a un 70,8 % con los pesos ajustados. No obstante, el propio autor reconoce que no alcanzó los umbrales de promoción predefinidos y lo publica como baseline documentado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (qwen3_5), transformer decoder-only |
| Parámetros totales | 4.205.751.296 (~4B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens empaquetados por defecto; ampliable por encima vía `num_ctx` para escenas largas |
| Tipos de cuantización | GGUF Q5_K_M (3.074.986.784 B) y Q8_0 (4.482.403.104 B); safetensors FP16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5, un transformer decoder-only de aproximadamente 4B parámetros. THOX.ai no entrenó los modelos base: partió de `ccore/Qwen3.5-4B-3D-Coder` (a su vez un ajuste de `Qwen/Qwen3.5-4B`) y aplicó un ajuste fino con LoRA de rango 64 y alfa 128 sobre todas las capas lineales, con la torre de visión congelada, fusionando después los adaptadores en los pesos finales. El corpus de entrenamiento, denominado ThoxScene, consta de 1.348 filas validadas por render.

El contrato de servicio es parte del entrenamiento: el modelo está entrenado para operar con el razonamiento desactivado (etiquetas think deshabilitadas en la plantilla de chat). Con el modo de razonamiento activo, el preámbulo del modelo base desplaza la salida directa de escena que el ajuste aprendió a producir. Se recomienda un system prompt fijo con Three.js r160 anclado, temperatura 0,7, top-p 0,95, top-k 20 y penalización de repetición 1,0, permitiendo hasta 16K tokens de salida para escenas complejas. El autor documenta dos intentos de entrenamiento; el publicado (`v2-lora-r64`) supera al segundo (`v2-full-ft1`) en todas las métricas.

## Capacidades

- Generación de escenas 3D interactivas en un único archivo HTML autocontenido con Three.js.
- Generación de código JavaScript y HTML estructurado, con validación sintáctica alta (91,7 %).
- Soporte de descripciones en lenguaje natural para escenas de tipo diorama, interiores, mecanismos, escenas voxel y visualizaciones de datos.
- Capacidad de iteración y corrección de escenas en conversaciones multi-turno.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad evaluada; el modelo está entrenado explícitamente para operar sin razonamiento previo.
- Capacidades multilingües: limitadas al inglés.
- Capacidad de visión: existe un proyector mmproj opcional en el repositorio de Hugging Face, pero no es una capacidad evaluada ni está empaquetado en la distribución de Ollama.

## Casos de uso

- Prototipado rápido de escenas 3D: un diseñador describe un interior o un diorama en lenguaje natural y obtiene un HTML renderizable de inmediato, útil para explorar variantes antes de modelar en herramientas tradicionales.
- Escaparates de producto y dispositivo: generar maquetas 3D interactivas de un producto para presentaciones o páginas de demostración, aprovechando que el modelo está entrenado con escenas de tipo showcase.
- Visualización de datos en 3D: producir representaciones tridimensionales (MeshStack, gráficos volumétricos) a partir de una descripción, adecuado por su familiaridad con escenas de visualización del corpus.
- Material educativo: crear dioramas interactivos para explicar conceptos científicos o históricos, donde el bajo coste de generación permite producir muchas variantes.
- Iteración de diseño en escritorio: al publicarse en Q8_0 y Q5_K_M, permite trabajar en hosts ThoxKey o ThoxBeam con mayor fidelidad de salida que las compilaciones de dispositivos con memoria limitada.
- Integración en flujos de previsualización: generar escenas de ejemplo para pruebas de UI o demos de motores 3D, ejecutando siempre el HTML resultante en un WebView aislado.
- Generación de escenas voxel o mecanismos simples: el corpus incluye estas categorías, por lo que el modelo es adecuado para prototipos de este tipo dentro de los límites de "mundo pequeño" que el autor reconoce.

## Benchmarks y rendimiento

Evaluación retenida sobre 24 prompts con arnés de render, con pesos idénticos a ThoxScene-4B:

| Métrica | Base upstream | `v2-lora-r64` (publicado) | `v2-full-ft1` (segundo intento) |
|---|---|---|---|
| Render válido | 20,8 % | 70,8 % (17/24) | 33,3 % |
| Sintaxis válida | no disponible | 91,7 % | 79,2 % |
| Truncamiento | no disponible | 4,2 % | 12,5 % |
| Clase THOX | no disponible | 5/6 | 2/6 |
| Adherencia | no disponible | 9/16 | 5/16 |

Los umbrales de promoción predefinidos (≥80 % render válido, ≥95 % sintaxis, ≤10 % truncamiento, 6/6 clase THOX, ≥12/16 adherencia) no se alcanzaron en ninguno de los dos intentos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3 GB para Q5_K_M y 4,5 GB para Q8_0 en inferencia; los safetensors FP16 requieren en torno a 8,4 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM para las compilaciones GGUF; para FP16, GPU de 12 GB o superior (RTX 3060 12 GB, RTX 4070, RTX 4090).
- Cabe en GPU consumer: sí, en la mayoría de tarjetas modernas con las compilaciones cuantizadas.
- Opciones de despliegue: llama.cpp (build reciente con soporte Qwen3.5), LM Studio (desactivar MTP para esta familia), Ollama (`ollama run Thox-ai/thoxscene-key` o `:q8_0`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxScene-Key | ~4B | 8.192 (ampliable) | Generación de escenas Three.js | Apache-2.0 | Público (HF, Ollama) |
| ThoxScene-4B | ~4B | 8.192 (ampliable) | Mismos pesos, compilaciones para dispositivo | Apache-2.0 | Público |
| Qwen3.5-4B-3D-Coder | ~4B | no disponible | Base de código 3D | no disponible | Público |
| Qwen3.5-4B | ~4B | no disponible | Propósito general | no disponible | Público |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El HTML y JavaScript generados son código no confiable: deben ejecutarse solo en WebView aislado o iframe sin acceso a APIs privilegiadas, archivos locales ni credenciales.
- El modelo no alcanzó los umbrales de promoción internos; se publica como baseline documentado, con una calidad de render válido del 70,8 % que implica fallos en aproximadamente una de cada cuatro generaciones.
- Puede requerir rondas de corrección en escenas complejas y truncar la salida si se alcanza el límite de tokens de servicio.
- Ámbito limitado a escenas de "mundo pequeño" (dioramas, interiores, mecanismos, visualizaciones); no apto para mundos a escala de juego ni precisión de tipo CAD.
- Solo soporta inglés.
- El modo de razonamiento debe permanecer desactivado; activarlo degrada la salida de escena.
- La capacidad de visión no está evaluada y el proyector no se incluye en la distribución de Ollama.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre la corrección del código generado en contextos de ejecución privilegiados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxScene-Key
- ThoxScene-4B: https://huggingface.co/Thox-ai/ThoxScene-4B
- Catálogo de modelos THOX.ai: https://huggingface.co/Thox-ai
- Whitepapers y datasets: https://huggingface.co/datasets/Thox-ai/thox-whitepapers
- Modelo base intermedio: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B
