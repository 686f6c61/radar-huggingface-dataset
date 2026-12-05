# Xylolabs/Sico-GUI-4B-MLX-4bit

## Resumen

Sico-GUI-4B-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo multimodal Sico-GUI-4B, desarrollado por Microsoft Research dentro del proyecto Sico. El modelo original es un agente de interfaz gráfica (GUI) para Android que observa la pantalla del dispositivo mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de forma autónoma. Está construido sobre Qwen3.5-4B y se ha afinado a lo largo de siete rondas de un proceso de coevolución datos-modelo.

La relevancia de esta ficha concreta reside en que Xylolabs ha publicado los pesos cuantizados a 4 bits para ejecución en Apple Silicon mediante MLX, manteniendo el codificador visual en BF16 y aplicando una refabricación OBS con Gauss-Seidel en dos pasadas. Esto permite ejecutar un agente GUI de 4B parámetros en hardware de consumo con una degradación de calidad medida y documentada (KL de 0,040179 en WikiText-2 y 91,25 % de coincidencia top-1 en el conjunto held-out).

El modelo base cuenta con 262.144 tokens de contexto, lo que resulta útil para mantener el historial completo de pasos de una tarea de automatización. La licencia es MIT tanto en el original como en esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto → texto) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 4 bits (MLX); el autor publica además variantes de 3, 6 y 8 bits |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |
| Modelo base | microsoft/Sico-GUI-4B (a su vez afinado desde Qwen/Qwen3.5-4B) |
| Tamano del repositorio | 3,3 GB |
| Codificador visual | BF16 |
| Metodo de cuantizacion | 2-pass full-H OBS + Gauss-Seidel refit |
| Fecha de publicacion | 5 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo original es un transformer decoder-only multimodal que procesa una tarea de usuario en texto, la captura de pantalla actual y resúmenes de pasos previos, y genera un bloque de razonamiento seguido de una llamada a herramienta con una acción JSON etiquetada en XML. El codificador visual se mantiene en BF16 en esta conversión MLX, mientras que el resto de pesos se cuantizan a 4 bits con una refabricación OBS de dos pasadas y Gauss-Seidel.

El entrenamiento del modelo base se realizó entre octubre y noviembre de 2026 sobre 8 GPU NVIDIA H20 durante 3,4 días en total, repartidos en siete rondas de coevolución datos-modelo. En cada ronda, un modelo más fuerte explora el entorno y genera trayectorias que enriquecen el grafo de máquina de estados (SMG) de cada aplicación, produciendo nuevas tareas y datos de corrección y cobertura para la siguiente iteración. No se especifica en la información disponible el volumen total de tokens ni la composición exacta del dataset, ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Percepción visual de capturas de pantalla de Android y razonamiento sobre el estado de la interfaz.
- Emisión de acciones estructuradas: tap, type, scroll, navigate y answer, en formato JSON etiquetado en XML.
- Generación de un bloque de razonamiento y un resumen de paso antes de cada acción, lo que facilita la trazabilidad.
- Ejecución de tareas de extremo a extremo en aplicaciones Android reales.
- Gestión de contexto largo (262.144 tokens) para mantener el historial de pasos de una tarea.
- Capacidad de respuesta directa al usuario (acción answer) además de la manipulación de la interfaz.
- Soporte de tool calling mediante el bloque de llamada a herramienta con acción JSON.
- No se documentan capacidades de audio ni de generación de imágenes.

## Casos de uso

- Automatización de pruebas de aceptación en Android: el modelo puede recorrer flujos de usuario reales sobre emuladores o dispositivos, emitiendo taps y entradas de texto, y registrar el razonamiento de cada paso para depurar regresiones.
- Asistencia a usuarios con movilidad reducida: integrado en una app de accesibilidad, traduce instrucciones en lenguaje natural en secuencias de acciones sobre la interfaz del teléfono.
- Rellenado de formularios y gestión de datos: dado un objetivo como "introduce los datos del cliente en la app de CRM", el modelo navega, localiza campos y escribe los valores.
- Automatización de tareas repetitivas de back office móvil: aprobación de solicitudes, consulta de pedidos o envío de mensajes en aplicaciones corporativas.
- Generación de datos sintéticos de interacción: las trayectorias producidas pueden reutilizarse para entrenar o evaluar otros agentes GUI, aprovechando el formato estructurado de salida.
- Despliegue local en Apple Silicon: al estar en MLX 4 bits, permite ejecutar el agente en un Mac para prototipado, investigación o entornos con requisitos de privacidad que impiden enviar capturas a la nube.
- Evaluación comparativa de agentes: sirve como referencia reproducible en AndroidWorld con la ventaja de correr en hardware de consumo.

## Benchmarks y rendimiento

El autor de la cuantización publica métricas de fidelidad frente a la referencia BF16 en GPU completa (control de auto-KL de 0,000000), no resultados de tareas:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| 3 bits | 2,93 GB | 0,114312 | 84,54 % | 0,137352 | 0,104636 | 85,06 % |
| 4 bits | 3,25 GB | 0,040179 | 90,58 % | 0,050589 | 0,036278 | 91,25 % |
| 6 bits | 4,08 GB | 0,004768 | 96,45 % | 0,005332 | 0,004465 | 96,33 % |
| 8 bits | 5,14 GB | 0,001266 | 98,14 % | 0,001242 | 0,001087 | 98,24 % |

Del modelo base, la model card reporta la tasa de éxito en AndroidWorld (116 tareas, media de tres ejecuciones):

| Modelo | Qwen3.5 (base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

No se han publicado resultados de AndroidWorld específicos para la variante MLX de 4 bits en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 3,3 GB, por lo que la inferencia en 4 bits requiere aproximadamente 3,5-4 GB de memoria unificada o VRAM, más el espacio para el codificador visual en BF16 y la caché KV.
- Al estar en formato MLX, está pensado para Apple Silicon (M1, M2, M3, M4 y superiores). Cabe en Mac con 8 GB de memoria unificada, aunque 16 GB o más es recomendable para contexto largo.
- Para la variante original en BF16 se necesitan GPU con memoria suficiente para un modelo de 4B, como A100, H100 o H20; la model card cita 8 × NVIDIA H20 para el entrenamiento.
- Despliegue: MLX para Apple Silicon; vLLM 0.24.0 con Transformers 5.12.1 para la versión original en GPU. No se documenta soporte de llama.cpp, Ollama ni TGI para esta conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AndroidWorld (TSR) | Licencia | Formato |
|---|---:|---:|---:|---|---|
| Sico-GUI-4B-MLX-4bit | 4,5B | 262.144 | no disponible (base: 54,3) | MIT | safetensors MLX |
| Sico-GUI-4B (original) | 4B | 262.144 | 54,3 | MIT | safetensors |
| Sico-GUI-9B | 9B | 262.144 | 61,5 | MIT | safetensors |
| Sico-GUI-2B | 2B | 262.144 | 41,1 | MIT | safetensors |

Dentro de la misma familia, el 4B ofrece un equilibrio entre tasa de éxito y requisitos de memoria; el 9B mejora 7,2 puntos porcentuales a costa de más del doble de parámetros. No se dispone de datos de otros agentes GUI comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce una degradación medible: 0,040179 de KL en WikiText-2 y 91,25 % de coincidencia top-1, lo que puede traducirse en errores adicionales en tareas GUI sensibles.
- El modelo está especializado en Android; no se ha validado en iOS, escritorio ni web.
- No se documentan los idiomas soportados, por lo que el rendimiento multilingüe es incierto.
- Riesgo de alucinación en la identificación de elementos de la interfaz y en la selección de acciones; conviene validar las acciones antes de ejecutarlas en producción.
- El contexto de 262.144 tokens es amplio, pero el coste de memoria de la caché KV crece con el historial de pasos.
- Aunque la licencia es MIT, el uso comercial debe verificar las condiciones del modelo base Qwen3.5-4B y de los datos de entrenamiento originales.
- La fecha de publicación (diciembre de 2026) y el hecho de que el repositorio tenga 0 descargas implican que la variante MLX no ha sido validada de forma independiente por la comunidad.
- Requiere una versión de runtime MLX que soporte la arquitectura de Sico-GUI-4B; versiones anteriores pueden fallar al cargar los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Colección Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio GitHub del proyecto Sico: https://github.com/microsoft/Sico
- Harness de evolución: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicación de Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
- Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- vLLM: https://github.com/vllm-project/vllm
