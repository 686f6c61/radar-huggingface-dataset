# Xylolabs/Sico-GUI-4B-MLX-4bit

## Resumen

Sico-GUI-4B-MLX-4bit es una cuantización en 4 bits para el framework MLX del modelo multimodal Sico-GUI-4B, desarrollado por Microsoft Sico. Se trata de un agente GUI para Android que observa la pantalla del dispositivo mediante capturas de imagen y ejecuta acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de usuario de extremo a extremo. El modelo está afinado a partir de Qwen3.5-4B mediante siete rondas de co-evolución datos-modelo, una metodología en la que las trayectorias de interacción del modelo alimentan la generación de nuevos datos de entrenamiento que refinan la siguiente iteración.

La versión publicada por Xylolabs aplica cuantización de 4 bits con OBS (Optimal Brain Surgeon) sobre los pesos del modelo base, manteniendo el codificador visual en BF16. El resultado ocupa 3,25 GB y está pensado para ejecutarse en Apple Silicon mediante `mlx-lm` y `mlx-vlm`, lo que permite desplegar un agente GUI multimodal de 4B parámetros en hardware de consumo con memoria unificada. Es relevante porque reduce la barrera de entrada para experimentar con agentes de automatización móvil en local, sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto → texto), basado en Qwen3.5-4B |
| Parametros totales | 4B (según model card del modelo base) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 4-bit (OBS); el codificador visual permanece en BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), cuantizado a 4 bits |

## Arquitectura y entrenamiento

Sico-GUI-4B es un modelo de lenguaje multimodal decoder-only que recibe como entrada una tarea de usuario en texto, la captura de pantalla actual y resúmenes de pasos previos, y produce un bloque de razonamiento seguido de una llamada a herramienta con una acción JSON etiquetada en XML. Está afinado desde Qwen3.5-4B y entrenado entre octubre y noviembre de 2026 sobre 8 GPU NVIDIA H20 durante 3,4 días repartidos en siete rondas.

La innovación principal es el bucle de co-evolución datos-modelo: en cada ronda, un modelo más fuerte explora trayectorias adicionales que enriquecen el State Machine Graph (SMG) de cada aplicación, generando nuevas tareas y datos de entrenamiento para la ronda siguiente. La versión MLX-4bit de Xylolabs aplica cuantización OBS sobre los pesos del LM y conserva el codificador visual en BF16, con el objetivo de preservar la fidelidad de la percepción visual mientras se reduce el tamaño del modelo de lenguaje.

## Capacidades

- Percepción visual de capturas de pantalla de Android como entrada multimodal.
- Generación de acciones GUI estructuradas: tap, type, scroll, navigate y answer, emitidas como llamadas a herramienta en JSON con etiquetado XML.
- Razonamiento multi-paso con bloque de razonamiento explícito y resumen de paso antes de cada acción.
- Soporte de tool calling / function calling mediante el formato de acción estructurada del modelo.
- Comportamiento de agente autónomo para completar tareas de extremo a extremo en interfaces móviles.
- Contexto largo de 262.144 tokens, adecuado para historiales extensos de interacción.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Automatización de tareas repetitivas en Android: el modelo observa la pantalla y ejecuta secuencias de tap, scroll y type para completar flujos como rellenar formularios o navegar por menús, integrándose en un bucle de agente que pasa la captura actualizada en cada paso.
- Testing de aplicaciones móviles: puede actuar como usuario sintético que recorre flujos de la app y verifica que las pantallas esperadas aparecen, aprovechando su capacidad de razonamiento multi-paso para detectar desviaciones.
- Asistentes de accesibilidad: interpreta la interfaz visual y traduce instrucciones en lenguaje natural a acciones concretas sobre la pantalla, útil para usuarios con dificultades motoras.
- Prototipado local en Apple Silicon: al estar cuantizado a 4 bits en MLX con 3,25 GB, permite experimentar con agentes GUI en un Mac sin GPU dedicada, usando `mlx-lm` y `mlx-vlm`.
- Investigación en co-evolución datos-modelo: sirve como punto de partida reproducible para estudiar cómo las trayectorias de interacción generan nuevos datos de entrenamiento en el dominio GUI.
- Automatización de compras o reservas en apps móviles: el modelo puede encadenar búsqueda, selección y confirmación dentro de una app, manteniendo el contexto de pasos previos gracias a la ventana de 262.144 tokens.
- Evaluación comparativa de cuantizaciones: la model card publica métricas KL frente a BF16, lo que permite usar esta versión como referencia para medir el impacto de la cuantización en tareas de agente.

## Benchmarks y rendimiento

La model card de la versión cuantizada publica métricas de fidelidad frente al modelo BF16, medidas en NVIDIA H200 con `mlx-lm` sobre WikiText-2, chat y texto reservado:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 4-bit | 3,25 GB | 0,040179 | 90,58 % | 0,050589 | 0,036278 | 91,25 % |
| Xylolabs MLX 3-bit | 2,93 GB | 0,114312 | 84,54 % | 0,137352 | 0,104636 | 85,06 % |
| Xylolabs MLX 6-bit | 4,08 GB | 0,004768 | 96,45 % | 0,005332 | 0,004465 | 96,33 % |
| Xylolabs MLX 8-bit | 5,14 GB | 0,001266 | 98,14 % | 0,001242 | 0,001087 | 98,24 % |

La model card del modelo base menciona evaluaciones de tasa de éxito en AndroidWorld (116 tareas), pero los valores numéricos no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 3,25 GB de pesos en 4 bits, más overhead de activaciones y del codificador visual en BF16; el repo ocupa 3,3 GB.
- Hardware objetivo: Apple Silicon con memoria unificada, ya que el formato es MLX y requiere el stack de Apple (no se indica compatibilidad con CUDA).
- GPU recomendadas: no disponible para MLX; el modelo base se entrenó en NVIDIA H20 y las métricas de cuantización se midieron en H200 con `mlx-lm`.
- Cabe en hardware de consumo Apple: sí, en Mac con al menos 8 GB de memoria unificada, aunque se recomienda 16 GB para margen con el codificador visual y el contexto.
- Opciones de despliegue: `mlx-lm` (generación de texto) y `mlx-vlm` (entrada imagen-texto), según la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-4B-MLX-4bit | 4B | 262.144 | MLX 4-bit | MIT | Cuantización OBS, codificador visual BF16 |
| microsoft/Sico-GUI-4B | 4B | 262.144 | safetensors (BF16) | MIT | Modelo base original |
| microsoft/Sico-GUI-2B | 2B | No disponible | No disponible | MIT | Variante menor de la familia |
| microsoft/Sico-GUI-9B | 9B | No disponible | No disponible | MIT | Variante mayor de la familia |

No se dispone de datos de benchmarks comparativos con otros agentes GUI de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en GUI de Android; su rendimiento fuera de ese dominio no está documentado.
- La cuantización a 4 bits introduce degradación medible: top-1 de 90,58 % en WikiText-2 frente a 98,14 % en 8-bit, lo que puede afectar a tareas que requieren precisión en la generación de acciones.
- El codificador visual permanece en BF16, por lo que el ahorro de memoria se concentra en el LM y el consumo total supera el de los pesos cuantizados.
- Requiere el stack MLX de Apple; no es directamente desplegable en CUDA sin reconversión.
- Riesgo de alucinación en la interpretación de pantallas ambiguas o en la generación de acciones JSON mal formadas; se recomienda validación del esquema de acción en producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-4B y de Microsoft Sico.
- El recuento de descargas (184) y la ausencia de likes indican un modelo poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Colección Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Guía Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-4b-mlx-4bit/
- mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Variante 3-bit: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-8bit
- AndroidWorld: https://github.com/google-research/android_world
- Publicación Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
