# Xylolabs/Sico-GUI-2B-MLX-6bit

## Resumen

Sico-GUI-2B-MLX-6bit es una cuantización en 6 bits para el framework MLX del modelo microsoft/Sico-GUI-2B, un agente multimodal de interfaz gráfica (GUI) para Android desarrollado por Microsoft Research dentro del proyecto Sico. El modelo base observa la pantalla del teléfono mediante capturas de imagen y ejecuta acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Esta variante, publicada por Xylolabs, convierte los pesos originales a formato MLX cuantizado con OBS (Optimization-Based Scaling) manteniendo el codificador visual en BF16, lo que permite ejecutar el modelo en hardware Apple Silicon mediante mlx-lm y mlx-vlm.

El modelo base deriva de Qwen3.5-2B y se ha afinado a lo largo de siete rondas de "Data–Model Co-Evolution", una metodología en la que las trayectorias de interacción del modelo alimentan la generación de nuevos datos de entrenamiento. Con 2.000 millones de parámetros y una ventana de contexto de 262.144 tokens, Sico-GUI-2B está diseñado para flujos de automatización móvil con razonamiento multi-paso. La cuantización a 6 bits reduce el tamaño del repositorio a 2,2 GB con una degradación mínima medida frente a BF16 (KL de 0,0059 en WikiText-2 y 95,31 % de acuerdo top-1), lo que lo hace viable en equipos con memoria unificada moderada.

Su relevancia actual radica en la combinación de un agente GUI especializado, licencia MIT permisiva y una cuantización de alta fidelidad para inferencia local en Mac, un nicho poco cubierto por los modelos GUI de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto → texto), base Qwen3.5-2B |
| Parametros totales | 2B (según model card del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 6 bits (MLX, OBS); el codificador visual permanece en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 2,2 GB |
| Libreria | mlx (compatible con mlx-lm y mlx-vlm) |
| Modelo base | microsoft/Sico-GUI-2B (commit 35e4b1941e5b) |
| Fecha de creacion | 2026-12-05 |
| Ultima actualizacion | 2026-12-20 |
| Descargas | 167 |

## Arquitectura y entrenamiento

El modelo base es un LM multimodal decoder-only que procesa como entrada una tarea de usuario en texto, la captura de pantalla actual y resúmenes de pasos previos, y produce como salida un bloque de razonamiento, un resumen de paso y un bloque de llamada a herramienta con una acción JSON etiquetada en XML. El entrenamiento del modelo base se realizó sobre 8 × NVIDIA H20 durante 3,2 días repartidos en siete rondas entre octubre y diciembre de 2026, aplicando el bucle de co-evolución datos-modelo del proyecto Sico: en cada ronda un modelo más fuerte explora trayectorias que enriquecen el State Machine Graph (SMG) de cada aplicación, generando nuevas tareas y datos de corrección y cobertura para la siguiente iteración.

Esta variante MLX-6bit no reentrena el modelo: convierte y cuantiza los pesos del checkpoint original mediante OBS (Optimization-Based Scaling), una técnica de cuantización basada en optimización de escalas. El codificador visual se mantiene en BF16 para preservar la calidad de la percepción de la pantalla, mientras que el resto de la red se comprime a 6 bits. La cuantización se evaluó en NVIDIA H200 con mlx-lm comparando frente a BF16 en WikiText-2, datos de chat y texto reservado, obteniendo divergencias KL muy bajas (0,0059–0,0064) y un acuerdo top-1 superior al 95 %.

## Capacidades

- Razonamiento visual sobre capturas de pantalla de Android: interpreta la interfaz y decide la siguiente acción.
- Emisión de acciones GUI estructuradas: tap, type, scroll, navigate y answer en formato JSON con etiquetado XML.
- Razonamiento multi-paso con bloque de pensamiento y resumen de paso antes de cada acción.
- Soporte de tool calling / function calling mediante el bloque de llamada a herramienta con acción JSON.
- Ejecución de agentes de extremo a extremo: completa tareas de usuario encadenando acciones sobre la pantalla.
- Contexto largo de 262.144 tokens para mantener el historial de pasos y resúmenes de tareas extensas.
- Entrada multimodal imagen + texto; el codificador visual se conserva en BF16 en esta cuantización.
- Capacidades multilingües: no disponible (el modelo base no declara idiomas soportados).

## Casos de uso

- Automatización de pruebas de aplicaciones Android: el modelo puede actuar como agente que recorre pantallas y ejecuta flujos de interacción reales sobre emuladores o dispositivos, gracias a su salida estructurada de acciones JSON.
- Asistentes móviles on-device en Mac para desarrollo: con la cuantización MLX-6bit se ejecuta localmente en Apple Silicon para prototipar agentes GUI sin depender de servicios en la nube.
- Automatización de tareas repetitivas en el teléfono: rellenar formularios, navegar por ajustes o responder mensajes encadenando acciones tap/type/scroll a lo largo de varios pasos.
- Investigación en agentes GUI: el modelo sirve como referencia reproducible con licencia MIT para comparar metodologías de co-evolución datos-modelo y agentes de interfaz.
- Evaluación en AndroidWorld: puede desplegarse contra el benchmark AndroidWorld (116 tareas) para medir tasas de éxito de tareas de extremo a extremo.
- Integración en pipelines de automatización de QA: combinado con un emulador Android y un orquestador, el modelo decide acciones y valida estados de pantalla en bucles de verificación continua.
- Prototipado de asistentes de accesibilidad: el modelo interpreta la pantalla y propone acciones para usuarios con dificultades de interacción, aprovechando su contexto de 262.144 tokens para mantener el historial de la sesión.

## Benchmarks y rendimiento

La model card de esta cuantización publica métricas de fidelidad frente a BF16 medidas en NVIDIA H200 con mlx-lm:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 6bit | 2,19 GB | 0,005921 | 95,31 % | 0,006376 | 0,006089 | 95,29 % |
| Xylolabs MLX 3-bit | 1,75 GB | 0,135475 | 81,45 % | 0,194375 | 0,135396 | 81,19 % |
| Xylolabs MLX 4-bit | 1,88 GB | 0,044413 | 88,77 % | 0,064657 | 0,045332 | 89,16 % |
| Xylolabs MLX 8-bit | 2,66 GB | 0,001369 | 97,77 % | 0,001343 | 0,001313 | 97,94 % |

Los resultados de tasa de éxito en AndroidWorld (116 tareas) del modelo base Sico-GUI-2B no están incluidos en la información proporcionada; la model card los referencia pero el texto disponible se corta antes de mostrar la tabla. No se han publicado en la información disponible resultados de benchmarks de tareas GUI para esta cuantización concreta.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 2,2–3 GB para los pesos en 6 bits más el codificador visual en BF16 y el overhead de mlx; el tamaño del repositorio es de 2,2 GB.
- Hardware objetivo: Apple Silicon con MLX (mlx-lm y mlx-vlm); la model card indica que las métricas se midieron en NVIDIA H200, pero el formato MLX está orientado a chips Apple.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada de 8 GB o superior; en GPUs NVIDIA no es el formato nativo (requeriría conversión).
- Opciones de despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/Sico-GUI-2B-MLX-6bit --prompt "Hello"`), mlx-vlm para la parte de visión, y el run guide de Model Zoo de Xylolabs.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-2B-MLX-6bit | 2B | 262.144 | MLX safetensors 6-bit | MIT | Cuantización OBS, codificador visual BF16 |
| microsoft/Sico-GUI-2B | 2B | 262.144 | safetensors (BF16) | MIT | Modelo base original de Microsoft |
| Xylolabs/Sico-GUI-2B-MLX-4bit | 2B | 262.144 | MLX safetensors 4-bit | MIT | Alternativa más pequeña (1,88 GB), top-1 88,77 % |
| Xylolabs/Sico-GUI-2B-MLX-8bit | 2B | 262.144 | MLX safetensors 8-bit | MIT | Alternativa de mayor fidelidad (2,66 GB), top-1 97,77 % |

La familia Sico-GUI de Microsoft incluye además variantes de 0,8B, 4B y 9B, pero no hay datos de benchmarks de esas variantes en la información disponible.

## Limitaciones y advertencias

- El modelo está especializado en GUI de Android; su uso fuera de ese dominio no está validado.
- La cuantización a 6 bits introduce una degradación medible frente a BF16 (KL de 0,0059 en WikiText-2 y acuerdo top-1 del 95,31 %), aceptable pero no idéntica al modelo original.
- El codificador visual se mantiene en BF16, por lo que el ahorro de memoria de la cuantización no se aplica a la parte de visión.
- Riesgo de alucinación en la interpretación de pantallas y en la generación de acciones JSON: conviene validar las acciones antes de ejecutarlas en dispositivos reales.
- Idiomas soportados no declarados; no hay garantía de comportamiento multilingüe.
- Licencia MIT permisiva para uso comercial, pero el modelo base y esta cuantización son trabajos de investigación de Microsoft y Xylolabs sin garantías de producción.
- El formato MLX limita el despliegue a entornos Apple Silicon; para GPUs NVIDIA u otros backends sería necesario usar el modelo base o reconvertir.
- El recuento de parámetros no está verificado por la plataforma; el tamaño de pesos y los requisitos de memoria deben inferirse del tamaño del repositorio (2,2 GB).

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-6bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Colección Sico-GUI de Microsoft: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicación Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/sico-gui-2b-mlx-6bit/
- mlx-vlm (Neywa-Labs): https://github.com/Neywa-Labs/mlx-vlm
- AndroidWorld: https://github.com/google-research/android_world
- Variante 3-bit: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-8bit
- Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Sico-GUI-4B: https://huggingface.co/microsoft/Sico-GUI-4B
- Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
