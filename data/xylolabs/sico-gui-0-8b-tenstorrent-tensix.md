# Xylolabs/Sico-GUI-0.8B-Tenstorrent-Tensix

## Resumen

Sico-GUI-0.8B-Tenstorrent-Tensix es una cuantización en bloque de punto flotante (block floating point) de los pesos del modelo multimodal Sico-GUI-0.8B de Microsoft, preparada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole). El modelo base es un agente GUI multimodal para Android de 0,8B parámetros, ajustado a partir de Qwen3.5-0.8B, que observa la pantalla del dispositivo mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo.

El repositorio proporciona dos variantes de pesos cuantizados: `bfp4/` y `bfp8/`, que cubren tanto el codificador de visión como el modelo de lenguaje, mientras que los embeddings, normalizaciones, convoluciones y la cabeza de salida permanecen en BF16. La cuantización está diseñada específicamente para el flujo de ejecución de Tenstorrent mediante las herramientas `tensix-runner` y `tensix-kernels` de Xylolabs.

Su relevancia radica en que demuestra la viabilidad de ejecutar un agente GUI multimodal de 0,8B con ventana de contexto de 262.144 tokens sobre un único chip Blackhole p300c a 180 W, con métricas de rendimiento y paridad de salida frente a la referencia en CPU publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto → texto), basado en Qwen3.5-0.8B |
| Parametros totales | 0,8B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BFP4 y BFP8 (block floating point) para matrices del LM y del codificador de visión; embeddings, norms, convoluciones y cabeza de salida en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (carpetas `bfp4/` y `bfp8/`) |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-0.8B es un modelo de lenguaje multimodal decoder-only que recibe como entrada una tarea de usuario en texto, la captura de pantalla actual y resúmenes de pasos previos, y produce un bloque de razonamiento seguido de una llamada a herramienta con una acción JSON etiquetada en XML. Está ajustado a partir de Qwen3.5-0.8B mediante siete rondas de co-evolución datos-modelo (Data–Model Co-Evolution), un bucle cerrado en el que las trayectorias de interacción del modelo alimentan un State Machine Graph (SMG) por aplicación que genera nuevas tareas y datos de entrenamiento para la siguiente ronda. El entrenamiento se realizó entre septiembre y noviembre de 2026 sobre 8 × NVIDIA H20 durante 1,5 días en total.

La cuantización de Xylolabs aplica BFP4 y BFP8 a 150 matrices del modelo de lenguaje y 50 del codificador de visión. Según la model card, la variante BFP4 alcanza un PCC mínimo de salida de 0,991182 en el LM y 0,990767 en el codificador de visión (rel-L2 medio de 0,11516 y 0,11586 respectivamente), mientras que BFP8 alcanza un PCC mínimo de 0,999961 en ambos subsistemas (rel-L2 medio de 0,00765 y 0,00767). La paridad de decodificación greedy frente a la referencia en CPU es de 32/32 en ambas variantes, con un PCC mínimo por capa de 0,999976 (BFP4) y 0,999978 (BFP8).

## Capacidades

- Generación de texto multimodal: recibe imagen (captura de pantalla) y texto (tarea del usuario) y produce texto estructurado.
- Control de interfaz gráfica en Android: emite acciones estructuradas como tap, type, scroll, navigate y answer.
- Razonamiento multi-paso: genera un bloque de razonamiento y un resumen de paso antes de la acción, con etiquetas think.
- Llamada a herramientas (tool calling): la salida incluye un bloque de llamada a herramienta con acción JSON etiquetada en XML.
- Comportamiento de agente: planificación y ejecución de tareas de extremo a extremo sobre la interfaz del dispositivo.
- Ventana de contexto larga de 262.144 tokens, adecuada para historiales extensos de pasos y resúmenes.
- Capacidades multilingües: no disponible.

## Casos de uso

- Automatización de pruebas de aplicaciones Android: el modelo puede recibir capturas de pantalla sucesivas y emitir las acciones necesarias para recorrer flujos de la aplicación, integrándose en pipelines de QA para generar pruebas de extremo a extremo sin scripts manuales.
- Asistentes de accesibilidad en dispositivo: dado su tamaño de 0,8B y su cuantización BFP4/BFP8, puede desplegarse en hardware de borde para interpretar la pantalla y ejecutar acciones en nombre de usuarios con dificultades motoras.
- Agentes GUI para tareas repetitivas: automatización de tareas como rellenar formularios, navegar menús de configuración o responder mensajes, aprovechando la ventana de 262.144 tokens para mantener el contexto de pasos anteriores.
- Evaluación de modelos de agentes GUI: el repositorio permite reproducir las métricas de paridad greedy (32/32) y de rendimiento (pp512, tg128) sobre Blackhole, sirviendo como banco de pruebas para investigar cuantización BFP en aceleradores Tenstorrent.
- Investigación en co-evolución datos-modelo: el modelo base forma parte de la familia Sico-GUI (0.8B, 2B, 4B, 9B) y puede usarse como punto de partida para experimentos de generación de trayectorias y actualización de grafos de estado por aplicación.
- Despliegue en entornos con restricciones energéticas: con 46,8 W de consumo sostenido en BFP4 y 0,185 J/token en el chip Blackhole p300c, es adecuado para escenarios donde el presupuesto de potencia es crítico.
- Prototipado de agentes sobre hardware no-GPU: mediante `tensix-runner` y `tensix-kernels`, permite validar flujos de agente GUI en aceleradores Tensix sin depender de GPUs NVIDIA.

## Benchmarks y rendimiento

Rendimiento publicado por el autor sobre un único chip Tenstorrent Blackhole `p300c` a 180 W TDP, con decodificación trazada del camino de texto y `--kernels` (`tensix-runner` `ce67aea`, `max_seq=4224`, decodificación simple, un usuario):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 sostenido (tok/s) | Potencia (W) | Energía (J/tok) | Paridad vs ref. CPU |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `bfp4/` | 1 | 5.778,84 | 222,36 | 217,20 | 253,15 | 46,8 | 0,185 | 32/32 greedy (PCC mín. por capa 0,999976) |
| `bfp8/` | 1 | 8.889,22 | 187,41 | 179,42 | 203,35 | 52,9 | 0,260 | 32/32 greedy (PCC mín. por capa 0,999978) |

Métricas de fidelidad de cuantización:

| Carpeta | Subsistema | Matrices | PCC mínimo de salida | Rel-L2 medio |
|---|---|---:|---:|---:|
| BFP4 | language_model | 150 | 0,991182 | 0,11516 |
| BFP4 | vision_encoder | 50 | 0,990767 | 0,11586 |
| BFP8 | language_model | 150 | 0,999961 | 0,00765 |
| BFP8 | vision_encoder | 50 | 0,999961 | 0,00767 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) para el modelo base ni para la versión cuantizada.

## Requisitos de hardware

- VRAM estimada: no disponible para GPU convencional; el repositorio está orientado a Tenstorrent Tensix y ocupa 3,4 GB en disco.
- GPU recomendadas: no aplica en el flujo publicado; el autor valida sobre un único chip Tenstorrent Blackhole `p300c` a 180 W TDP.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: `tensix-runner` y `tensix-kernels` de Xylolabs (repositorios en GitHub). Ejemplo de ejecución: `tensix-runner run bfp4 --kernels --image screen.png --prompt "Click the settings button."`.
- Latencia y throughput: en Blackhole p300c, BFP8 ofrece mayor prefill (8.889,22 tok/s frente a 5.778,84 tok/s en BFP4) mientras que BFP4 ofrece mayor generación (222,36 tok/s en tg128 d0 frente a 187,41 tok/s) y menor consumo energético (46,8 W y 0,185 J/tok frente a 52,9 W y 0,260 J/tok).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| Sico-GUI-0.8B-Tenstorrent-Tensix (BFP4/BFP8) | 0,8B | 262.144 | MIT | Hugging Face (Xylolabs) | Cuantización BFP para Tenstorrent Tensix; paridad 32/32 greedy |
| Sico-GUI-0.8B (base) | 0,8B | 262.144 | MIT | Hugging Face (microsoft) | Modelo original en BF16; referencia de paridad |
| Sico-GUI-2B | 2B | no disponible | no disponible | Hugging Face (microsoft) | Misma familia, mayor tamaño |
| Sico-GUI-4B | 4B | no disponible | no disponible | Hugging Face (microsoft) | Misma familia, mayor tamaño |
| Sico-GUI-9B | 9B | no disponible | no disponible | Hugging Face (microsoft) | Misma familia, mayor tamaño |

No se dispone en la información proporcionada de comparativas de rendimiento frente a modelos de otros autores de la misma categoría (agentes GUI multimodales).

## Limitaciones y advertencias

- Dominio restringido: el modelo está diseñado específicamente para control de interfaz gráfica en Android; su uso fuera de ese dominio no está validado.
- Riesgo de alucinación de acciones: al emitir acciones estructuradas sobre una interfaz, una acción incorrecta puede tener efectos reales en el dispositivo; se recomienda supervisión y validación en producción.
- Idiomas soportados: no disponibles en la información; no se puede garantizar cobertura multilingüe.
- La cuantización BFP4 introduce una pérdida de fidelidad medible (PCC mínimo de salida ~0,991, rel-L2 medio ~0,115) frente a BF16; aunque la paridad greedy es 32/32 en la prueba publicada, el comportamiento en tareas más largas o fuera de distribución no está documentado.
- Las métricas de rendimiento se han medido en un escenario concreto (un único chip Blackhole p300c, `max_seq=4224`, decodificación simple, un usuario) y no son extrapolables a otros entornos.
- Licencia MIT: permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole son propiedad de Tenstorrent Inc.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente.
- El modelo base se distribuye bajo licencia MIT según la model card; conviene verificar las condiciones de la familia Qwen3.5-0.8B de la que deriva.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Modelo base original (Qwen): https://huggingface.co/Qwen/Qwen3.5-0.8B
- Colección Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Sico-GUI-4B: https://huggingface.co/microsoft/Sico-GUI-4B
- Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Artículo (paper): https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicación Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
