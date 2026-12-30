# Xylolabs/Sico-GUI-4B-MLX-4bit

## Resumen

Sico-GUI-4B-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo multimodal microsoft/Sico-GUI-4B, publicada por Xylolabs para su uso con las librerías mlx-lm y mlx-vlm en hardware de Apple. El modelo original es un agente de interfaz gráfica para Android de 4.000 millones de parámetros, desarrollado por Microsoft Sico, que observa la pantalla del dispositivo mediante capturas y emite acciones estructuradas (tap, escribir, desplazar, navegar, responder) para completar tareas de extremo a extremo.

La cuantización reduce el peso del repositorio a 3,3 GB (3,25 GB en el archivo de pesos) manteniendo el codificador visual en BF16, y según las mediciones del autor conserva una concordancia top-1 del 90,58 % en WikiText-2 frente al modelo BF16 original. El modelo base deriva de Qwen3.5-4B y se entrenó en siete rondas de coevolución datos-modelo, una metodología en la que las interacciones del agente alimentan la siguiente iteración de entrenamiento.

Es relevante ahora porque permite desplegar un agente GUI multimodal de 4B en equipos con Apple Silicon sin conexión ni infraestructura de GPU, con una licencia MIT permisiva y un contexto de 262.144 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto → texto), base Qwen3.5-4B |
| Parametros totales | 4B (sin verificar; tamano nominal del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 4-bit MLX (disponibles tambien 3-bit, 6-bit y 8-bit del mismo autor); codificador visual en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), repo de 3,3 GB |

## Arquitectura y entrenamiento

Sico-GUI-4B es un modelo de lenguaje multimodal de tipo decoder-only que combina un codificador visual con un LM de 4B parámetros afinado a partir de Qwen3.5-4B. Recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resúmenes de los pasos anteriores; produce un bloque de razonamiento y un resumen de paso seguido de una llamada a herramienta con una acción JSON etiquetada en XML. El entrenamiento se realizó entre octubre y noviembre de 2026 en 8 GPU NVIDIA H20 durante 3,4 días repartidos en siete rondas de coevolución datos-modelo, un bucle cerrado en el que las interacciones del agente generan los datos de la ronda siguiente.

Esta variante concreta es una cuantización de 4 bits realizada por Xylolabs mediante OBS (quantization-aware, según la model card, con el codificador visual mantenido en BF16), publicada el 5 de diciembre de 2026 y corregida el 22 de diciembre de 2026 para arreglar los nombres de los tensores de visión. El modelo original se liberó el 4 de diciembre de 2026.

## Capacidades

- Control de interfaz gráfica Android: emite acciones estructuradas (tap, type, scroll, navigate, answer) a partir de capturas de pantalla.
- Razonamiento multimodal: genera un bloque de razonamiento y un resumen de paso antes de cada acción.
- Llamada a herramientas (tool calling): las acciones se emiten como llamadas a herramienta con JSON etiquetado en XML.
- Ejecución de tareas de extremo a extremo en varios pasos con memoria resumida de pasos previos.
- Comprensión de imagen y texto (pipeline image-text-to-text).
- Ventana de contexto de 262.144 tokens para historiales largos de interacción.
- Idiomas: no disponibles en la información proporcionada.

## Casos de uso

- Automatización de pruebas de aplicaciones Android: el modelo puede ejecutar guiones de prueba sobre capturas reales emitiendo acciones tap/type/scroll, útil para validación de regresión en CI.
- Asistentes de accesibilidad en dispositivo: interpreta la pantalla y ejecuta tareas por el usuario sin salir del dispositivo, gracias a la cuantización MLX que cabe en un Mac o iPhone compatible con MLX.
- Agentes GUI en entornos sin GPU: al ejecutarse sobre Apple Silicon con mlx-vlm, permite prototipar agentes de interfaz sin infraestructura NVIDIA.
- Investigación en coevolución datos-modelo: permite reproducir y extender el bucle de Microsoft Sico con una versión ligera y de licencia MIT.
- Educación y demostraciones locales: ejemplo didáctico de cuantización MLX 4-bit con codificador visual en BF16 y métricas de fidelidad publicadas.
- Automatización de tareas repetitivas en móvil (rellenar formularios, navegar menús) con contexto largo para mantener el estado de la tarea.

## Benchmarks y rendimiento

Mediciones publicadas por Xylolabs frente al modelo BF16 de referencia (descuantizando los pesos MLX a PyTorch), en NVIDIA H200:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat texto plano KL | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 4-bit | 3,25 GB | 0,040179 | 90,58 % | 0,050589 | 0,036278 | 91,25 % |
| Xylolabs MLX 3-bit | 2,93 GB | 0,114312 | 84,54 % | 0,137352 | 0,104636 | 85,06 % |
| Xylolabs MLX 6-bit | 4,08 GB | 0,004768 | 96,45 % | 0,005332 | 0,004465 | 96,33 % |
| Xylolabs MLX 8-bit | 5,14 GB | 0,001266 | 98,14 % | 0,001242 | 0,001087 | 98,24 % |

No se han publicado resultados de benchmarks de tareas GUI (tipo MMLU, HumanEval o GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada en inferencia: aproximadamente 3,25 GB de pesos en 4 bits más activaciones; el codificador visual en BF16 añade overhead, aunque no se detalla en la información disponible.
- Diseñado para Apple Silicon mediante MLX (mlx-lm y mlx-vlm); no se indica compatibilidad con CUDA en esta variante.
- Caber en hardware de consumo: sí, en Macs con memoria unificada de 8 GB o superior, según el tamaño de pesos.
- Opciones de despliegue: mlx-lm (instalación vía `pip install -U mlx-lm`) y mlx-vlm; no se mencionan vLLM, llama.cpp ni Ollama para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/licencia | Notas |
|---|---:|---:|---|---|
| Sico-GUI-4B-MLX-4bit | 4B | 262.144 | MLX 4-bit / MIT | Esta variante; 3,25 GB de pesos |
| Sico-GUI-4B (original) | 4B | 262.144 | Safetensors BF16 / MIT | Base multimodal para Android |
| Xylolabs Sico-GUI-4B MLX 6-bit | 4B | 262.144 | MLX 6-bit / MIT | 4,08 GB; 96,45 % top-1 en WikiText-2 |
| Xylolabs Sico-GUI-4B MLX 3-bit | 4B | 262.144 | MLX 3-bit / MIT | 2,93 GB; 84,54 % top-1 en WikiText-2 |

Otros modelos comparables de agentes GUI (por ejemplo de la familia Sico-GUI 0.8B, 2B y 9B) existen en el Model Zoo de Microsoft, pero no se dispone de sus métricas en la información proporcionada.

## Limitaciones y advertencias

- La cuantización 4-bit introduce degradación medible: KL de 0,040179 en WikiText-2 y concordancia top-1 del 90,58 %; para aplicaciones sensibles puede requerirse 6-bit u 8-bit.
- El recuento de parámetros no está verificado por Hugging Face; no debe inferirse VRAM a partir del tamaño del repositorio sin medir.
- Solo se documenta el dominio GUI Android; no hay información sobre otros dominios ni idiomas.
- Riesgo de alucinación en la emisión de acciones JSON/XML; no se documentan tasas de error por tarea.
- El modelo base Xylolabs tuvo una corrección el 2026-12-22 por nombres de tensores de visión; descargas anteriores a esa fecha pueden fallar.
- Licencia MIT: uso comercial permitido, con atribución al autor original (Microsoft) y al cuantizador (Xylolabs).
- No hay datos de sesgos publicados en la información disponible.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Cuantizaciones alternativas: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-3bit , https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-6bit , https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-8bit
- Guía Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-4b-mlx-4bit/
- Implementación mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio de cuantización (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Colección Microsoft Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Modelo Qwen3.5-4B base: https://huggingface.co/Qwen/Qwen3.5-4B
