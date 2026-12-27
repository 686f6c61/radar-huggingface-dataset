# Xylolabs/Sico-GUI-9B-MLX-4bit

## Resumen
Sico-GUI-9B-MLX-4bit es la conversión cuantizada a 4 bits en formato MLX del modelo multimodal microsoft/Sico-GUI-9B, publicada por Xylolabs. Se trata de un modelo decoder-only de 9.000 millones de parámetros que recibe como entrada una tarea de usuario en texto, una captura de pantalla y resúmenes de pasos previos, y emite razonamiento más una llamada a herramienta con una acción JSON etiquetada en XML (tap, type, scroll, navigate, answer). Está orientado a actuar como agente de interfaz gráfica en Android.

El modelo original lo desarrolla Microsoft dentro del proyecto Sico, que propone un bucle cerrado de co-evolución datos-modelo: las trayectorias de interacción alimentan un grafo de máquinas de estados por aplicación y generan nuevas tareas para la siguiente ronda de entrenamiento. Sico-GUI-9B se afina a partir de Qwen3.5-9B a lo largo de siete rondas y se publica junto al resto de la familia 0.8B, 2B, 4B y 9B.

Esta versión de Xylolabs es relevante porque permite ejecutar el modelo en Apple Silicon con `mlx-lm` y `mlx-vlm` en 6,57 GB, manteniendo el codificador de visión en BF16 y con una divergencia KL frente al BF16 original de 0,0282 en WikiText-2 y una coincidencia top-1 media del 92,51 %. El contexto declarado del modelo base es de 262.144 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM decoder-only multimodal (imagen + texto a texto), basado en Qwen3.5-9B |
| Parametros totales | 9B (según model card del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 4 bits con OBS; codificador de visión en BF16. Existen variantes del mismo autor en 3, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX), dos ficheros (`model-00001-of-00002.safetensors` y `model-00002-of-00002.safetensors`) |

## Arquitectura y entrenamiento
La arquitectura es un LM decoder-only multimodal derivado de Qwen3.5-9B que acepta imagen y texto y genera texto. El modelo base fue entrenado por Microsoft Sico entre octubre y noviembre de 2026, con 8 GPU NVIDIA H20 durante 4,5 días repartidos en 7 rondas, mediante un proceso de co-evolución datos-modelo: en cada ronda, un modelo más potente explora el entorno, produce trayectorias que enriquecen el grafo de máquinas de estados (SMG) de cada aplicación y generan nuevas tareas y datos de entrenamiento para la ronda siguiente. La salida se estructura en un bloque de razonamiento y resumen de paso seguido de un bloque de llamada a herramienta con una acción JSON etiquetada en XML.

La variante de Xylolabs aplica cuantización de 4 bits con OBS sobre los pesos del LM y conserva el codificador de visión en BF16. Según las métricas publicadas frente al original BF16, esta versión obtiene KL de 0,0282 en WikiText-2, 0,0361 en chat y 0,0276 en held-out, con un 92,51 % de coincidencia top-1 media y 6 de 7 respuestas correctas en un conjunto de siete preguntas breves. La variante de 3 bits fue la única que falló al leer el interruptor de Wi-Fi en una captura de Android.

## Capacidades
- Generación de texto y razonamiento multimodal a partir de capturas de pantalla de Android.
- Emisión de acciones estructuradas como llamadas a herramienta: tap, type, scroll, navigate y answer, con el JSON etiquetado en XML.
- Planificación multi-paso: consume resúmenes de pasos anteriores para continuar tareas de principio a fin.
- Comprensión de interfaz gráfica: localización de controles y lectura de texto en pantalla.
- Ejecución en local en Apple Silicon mediante la librería MLX.
- Capacidad conversacional multi-turno (tag `conversational`).
- Idiomas soportados: no disponible.
- Modo de razonamiento explícito mediante etiquetas think en la salida del modelo base.

## Casos de uso
- Automatización de tareas en Android: el modelo observa capturas sucesivas y emite acciones tap, type, scroll y navigate para completar flujos como ajustar preferencias o rellenar formularios, aprovechando el formato de acción estructurado.
- Asistencia en manos libres para usuarios con movilidad reducida: convierte instrucciones en lenguaje natural en secuencias de acciones sobre la pantalla del teléfono, con el contexto de 262.144 tokens para mantener el historial de pasos.
- Testing de aplicaciones móviles: agentes que recorren flujos de UI de forma automatizada y registran las trayectorias, útiles para generar datos de entrenamiento o detectar regresiones.
- Extracción de información en pantalla: la acción `answer` permite responder preguntas sobre contenido visible, por ejemplo leer ajustes o confirmar el estado de un interruptor.
- Prototipado en local sobre un Mac: con 6,57 GB de pesos en 4 bits, se puede ejecutar con `mlx-vlm` para validar prompts y acciones antes de desplegar en infraestructura mayor.
- Investigación en co-evolución datos-modelo: el modelo sirve como agente explorador que produce trayectorias para construir grafos de estados de aplicación.

## Benchmarks y rendimiento
Métricas de fidelidad frente al BF16 original (divergencia KL, menor es mejor; coincidencia top-1 media y respuestas correctas en 7 preguntas breves):

| Variante | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Top-1 medio | Respuestas |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 5,89 GB | 0,0848 | 0,0991 | 0,0812 | 87,45 % | 6/7 |
| Xylolabs 4bit (esta) | 6,57 GB | 0,0282 | 0,0361 | 0,0276 | 92,51 % | 6/7 |
| Xylolabs MLX 6-bit | 8,19 GB | 0,0043 | 0,0041 | 0,0035 | 97,10 % | 6/7 |
| Xylolabs MLX 8-bit | 10,43 GB | 0,0003 | 0,0003 | 0,0002 | 99,19 % | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- Tamaño del repositorio: 6,6 GB; suma de pesos cuantizados en 4 bits aproximadamente 6,57 GB.
- Veredicto de encaje en GPU: el proceso completo con MLX está pensado para memoria unificada de Apple Silicon. Para cargar los 6,57 GB de pesos más activaciones y caché KV hacen falta, como mínimo, 8 GB de memoria unificada, y conviene disponer de 12-16 GB para contexto largo (hasta 262.144 tokens incrementa mucho la caché KV).
- GPU y plataformas: MLX requiere Apple Silicon (M1, M2, M3, M4 y sus variantes Pro/Max). No está pensado para GPU NVIDIA con vLLM o TGI.
- Capacidad de consumo: sí, encaja en Mac con 16 GB o más de memoria unificada.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate --model Xylolabs/Sico-GUI-9B-MLX-4bit`) y `mlx-vlm` (repositorio Neywa-Labs/mlx-vlm) para el pipeline imagen-texto-a-texto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Cuantizacion | Licencia |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-9B-MLX-4bit | 9B | 262.144 | MLX safetensors | 4 bits (visión BF16) | MIT |
| Xylolabs/Sico-GUI-9B-MLX-6bit | 9B | 262.144 | MLX safetensors | 6 bits | MIT |
| Xylolabs/Sico-GUI-9B-MLX-8bit | 9B | 262.144 | MLX safetensors | 8 bits | MIT |
| microsoft/Sico-GUI-9B | 9B | 262.144 | safetensors (BF16) | sin cuantizar | MIT |

Comparativa de rendimiento entre las variantes de cuantización disponible en la tabla de benchmarks anterior. No se han proporcionado datos de modelos comparables de otras familias en la información disponible.

## Limitaciones y advertencias
- Orientado específicamente a GUI de Android; su rendimiento fuera de ese dominio o en otras plataformas no está documentado.
- Riesgo de alucinación en lectura de texto en pantalla: en la propia evaluación breve, la variante de 3 bits leyó mal un interruptor de Wi-Fi; la de 4 bits acertó, pero el margen de error en OCR de interfaz existe.
- La cuantización de 4 bits introduce divergencia respecto al BF16 original (KL de 0,0282 en WikiText-2), por lo que para tareas sensibles a precisión conviene considerar las variantes de 6 u 8 bits.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- Cambio en el repositorio: el 22 de diciembre de 2026 se corrigieron los nombres de tensores de visión en `model-00002-of-00002.safetensors`; descargas anteriores a esa fecha están desactualizadas.
- El recuento de parámetros del repositorio está sin verificar; no debe inferirse tamaño de pesos ni VRAM a partir de los metadatos de parámetros.
- Licencia MIT, sin restricciones conocidas para uso comercial, pero verificando las condiciones heredadas del modelo base Qwen3.5-9B y de microsoft/Sico-GUI-9B.
- Contexto máximo declarado de 262.144 tokens; el uso real de ese límite supone un coste de memoria considerable en Apple Silicon.

## Enlaces
- Hugging Face (esta variante): https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-4bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-3bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Colección Microsoft Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Repositorio de mlx-vlm usado: https://github.com/Neywa-Labs/mlx-vlm
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-9b-mlx-4bit/
- Paper de Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio del proyecto Sico: https://github.com/microsoft/Sico
- Harness (model-evolver): https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicación de Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Repositorio de cuantización (tensix-bfp-gptq): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/
- Modelo base de la arquitectura Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
