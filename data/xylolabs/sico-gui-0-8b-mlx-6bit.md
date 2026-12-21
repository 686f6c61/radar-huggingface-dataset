# Xylolabs/Sico-GUI-0.8B-MLX-6bit

## Resumen

Sico-GUI-0.8B-MLX-6bit es una cuantización en 6 bits, en formato MLX, del modelo multimodal microsoft/Sico-GUI-0.8B, un agente de interfaz gráfica (GUI) para Android desarrollado por Microsoft Research dentro del proyecto Sico. El modelo base observa la pantalla del dispositivo mediante capturas de imagen y ejecuta acciones estructuradas (toque, escritura, desplazamiento, navegación, respuesta) para completar tareas de extremo a extremo. Está afinado a partir de Qwen3.5-0.8B mediante siete rondas de "co-evolución datos-modelo", un bucle cerrado en el que las trayectorias de interacción del modelo se convierten en datos de entrenamiento para la siguiente iteración.

Esta variante concreta la publica Xylolabs y está pensada para su uso con `mlx-lm` y `mlx-vlm` en hardware Apple Silicon. La cuantización se realizó con el método OBS, manteniendo el codificador visual en BF16, y el repositorio ocupa 0,8 GB. Es relevante porque permite ejecutar un agente GUI multimodal de 0,8B de parámetros en equipos de consumo con memoria unificada, con una degradación de precisión medida y documentada frente al modelo en BF16.

La ficha describe tanto el modelo base (arquitectura, entrenamiento, capacidades) como los detalles específicos de esta cuantización MLX (tamaño, métricas de fidelidad, requisitos de ejecución).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto → texto), basado en Qwen3.5-0.8B |
| Parametros totales | 0,8B (modelo base); tamaño de pesos de esta cuantización: 0,81 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (modelo base) |
| Tipos de cuantizacion | 6 bits (OBS); disponibles también 3, 4 y 8 bits en la misma familia MLX |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, librería `mlx`); codificador visual en BF16 |

## Arquitectura y entrenamiento

El modelo base es un LM multimodal decoder-only que recibe como entrada una tarea de usuario en texto, la captura de pantalla actual y resúmenes de los pasos previos, y produce un bloque de razonamiento y resumen del paso seguido de un bloque de llamada a herramienta con una acción JSON etiquetada en XML. Deriva de Qwen3.5-0.8B y se afinó durante siete rondas de co-evolución datos-modelo entre septiembre y noviembre de 2026, con un coste de cómputo de 8 × NVIDIA H20 durante 1,5 días en total. En cada ronda, un modelo más fuerte explora trayectorias que enriquecen el State Machine Graph (SMG) de cada aplicación y generan nuevas tareas y datos de corrección y cobertura para la ronda siguiente.

Esta cuantización MLX 6-bit se obtuvo con el método OBS (quantization-aware con corrección de error) y mantiene el codificador visual en BF16. Según la model card, la evaluación de fidelidad se midió en NVIDIA H200 con `mlx-lm` frente al modelo en BF16 sobre WikiText-2, chat y texto reservado: KL de 0,007760 en WikiText-2 con un 94,52 % de acuerdo top-1, KL de 0,009385 en chat y KL de 0,009140 en held-out con un 94,66 % de top-1. Para comparar, la variante 8-bit obtiene KL de 0,001632 y 97,57 % de top-1, mientras que la 4-bit baja a 0,063494 y 86,38 %, y la 3-bit a 0,179535 y 78,05 %.

## Capacidades

- Agente GUI para Android: interpreta capturas de pantalla y emite acciones estructuradas (tap, type, scroll, navigate, answer) en JSON etiquetado en XML.
- Razonamiento por pasos: genera un bloque de razonamiento y un resumen del paso antes de cada acción, lo que facilita el seguimiento multi-paso.
- Comprensión imagen-texto: pipeline `image-text-to-text`, con codificador visual incluido en el modelo.
- Llamada a herramientas estructurada: la salida de acción sigue un esquema JSON dentro de etiquetas XML, apta para parseo determinista.
- Contexto largo: ventana de 262.144 tokens en el modelo base, útil para historiales de interacción extensos y resúmenes acumulados de pasos previos.
- Multilingüe: no disponible (no se documentan idiomas soportados).
- Modo de pensamiento explícito: sí, mediante bloque de razonamiento previo a la acción.

## Casos de uso

- Automatización de pruebas de aplicaciones Android: el modelo puede ejecutar tareas de extremo a extremo sobre AndroidWorld (116 tareas) emitiendo acciones estructuradas, lo que permite usarlo como agente de regresión en pipelines de QA móvil.
- Asistentes de accesibilidad en dispositivo: al caber en memoria unificada de un Mac con Apple Silicon, puede desplegarse localmente para guiar a usuarios con dificultades motoras mediante acciones sugeridas sobre la pantalla.
- Agentes de automatización de tareas repetitivas en móvil: rellenar formularios, navegar menús o responder mensajes siguiendo un plan multi-paso gracias a su bloque de razonamiento y a su contexto de 262.144 tokens.
- Investigación en co-evolución datos-modelo: el modelo sirve como punto de partida para reproducir el bucle SMG del proyecto Sico, generando trayectorias que alimenten nuevas rondas de entrenamiento.
- Prototipado rápido en Apple Silicon: con `mlx-lm` y `mlx-vlm`, un desarrollador puede validar políticas de agente GUI en un portátil sin GPU dedicada, usando la cuantización 6-bit como compromiso entre tamaño (0,81 GB) y fidelidad (94,52 % top-1 en WikiText-2).
- Evaluación comparativa de cuantizaciones: la familia MLX 3/4/6/8-bit permite estudiar el impacto de la cuantización en tareas de agente GUI, con métricas KL y top-1 ya publicadas.
- Generación de datos sintéticos de interacción: el modelo puede producir trayectorias etiquetadas (razonamiento + acción JSON) para aumentar datasets de entrenamiento de otros agentes GUI.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de cuantización frente a BF16 (no benchmarks de tareas como AndroidWorld en esta variante). Se reproducen a continuación:

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 6-bit | 0,81 GB | 0,007760 | 94,52 % | 0,009385 | 0,009140 | 94,66 % |
| Xylolabs MLX 3-bit | 0,66 GB | 0,179535 | 78,05 % | 0,247400 | 0,187169 | 78,07 % |
| Xylolabs MLX 4-bit | 0,70 GB | 0,063494 | 86,38 % | 0,086914 | 0,066821 | 86,71 % |
| Xylolabs MLX 8-bit | 1,00 GB | 0,001632 | 97,57 % | 0,001728 | 0,001879 | 97,46 % |

La evaluación del modelo base en AndroidWorld (116 tareas) se menciona en la model card, pero el texto disponible está truncado y no incluye las cifras. No se han publicado resultados de benchmarks de tareas en la información disponible para esta cuantización.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 0,8 GB y los pesos 6-bit pesan 0,81 GB; con overhead de ejecución (KV cache para contexto largo, codificador visual en BF16) se recomienda al menos 2-4 GB de memoria unificada.
- GPU recomendadas: hardware Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra) con `mlx-lm` o `mlx-vlm`. La evaluación de fidelidad se realizó en NVIDIA H200, pero el formato MLX está orientado a Apple Silicon.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; no está pensado para GPUs NVIDIA/AMD de consumo en este formato.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate --model Xylolabs/Sico-GUI-0.8B-MLX-6bit --prompt "Hello"`) y `mlx-vlm` (fork de Neywa-Labs para modelos visión-lenguaje).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-0.8B-MLX-6bit | 0,8B | 262.144 | MIT | MLX safetensors 6-bit | Cuantización OBS, codificador visual BF16 |
| microsoft/Sico-GUI-0.8B | 0,8B | 262.144 | MIT | safetensors (BF16) | Modelo base original |
| Xylolabs/Sico-GUI-0.8B-MLX-4bit | 0,8B | 262.144 | MIT | MLX safetensors 4-bit | 0,70 GB, 86,38 % top-1 |
| Xylolabs/Sico-GUI-0.8B-MLX-8bit | 0,8B | 262.144 | MIT | MLX safetensors 8-bit | 1,00 GB, 97,57 % top-1 |
| microsoft/Sico-GUI-2B / 4B / 9B | 2B / 4B / 9B | no disponible | MIT | safetensors | Misma familia, mayor tamaño |

No se dispone de comparativas con otros agentes GUI de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar entrenado sobre trayectorias de Android, puede heredar sesgos de las aplicaciones y tareas del dataset.
- Riesgo de alucinación: como agente GUI que emite acciones JSON, puede generar acciones inválidas o referencias a elementos inexistentes en la pantalla; conviene validar el esquema antes de ejecutar.
- Limitaciones de contexto o idioma: el contexto es amplio (262.144 tokens), pero no se documentan idiomas soportados; el entrenamiento se centra en Android y en inglés presumiblemente.
- Restricciones de licencia: MIT, permite uso comercial con atribución; conservar el aviso de copyright.
- Caveats para producción: esta es una cuantización de terceros (Xylolabs) del modelo de Microsoft; la fidelidad frente a BF16 es del 94,52 % top-1 en WikiText-2, con KL de 0,007760, por lo que puede haber degradación en tareas sensibles. El formato MLX solo se ejecuta en Apple Silicon; para otros entornos usar el modelo base en safetensors o convertir a GGUF.
- La model card del modelo base está truncada en la información disponible; faltan cifras de AndroidWorld y detalles del dataset.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-6bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Familia Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Sico-GUI-4B: https://huggingface.co/microsoft/Sico-GUI-4B
- Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-0.8b-mlx-6bit/
- mlx-vlm (Neywa-Labs): https://github.com/Neywa-Labs/mlx-vlm
- AndroidWorld: https://github.com/google-research/android_world
- Variantes MLX: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-3bit · https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-4bit · https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-8bit
- Publicación Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
