# Xylolabs/Sico-GUI-0.8B-MLX-4bit

## Resumen

Sico-GUI-0.8B-MLX-4bit es una cuantizacion en 4 bits para MLX del modelo multimodal microsoft/Sico-GUI-0.8B, un agente de interfaz grafica (GUI) especializado en Android desarrollado por Microsoft Research dentro del proyecto Sico. El modelo original observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de forma autonoma. Esta version, publicada por Xylolabs, reduce el peso a 0,70 GB manteniendo el codificador visual en BF16, lo que permite ejecutarlo en hardware Apple Silicon.

La relevancia del modelo radica en su enfoque de "co-evolucion datos-modelo": a lo largo de siete rondas de entrenamiento, las trayectorias generadas por el agente alimentan un grafo de maquinas de estado (SMG) por aplicacion que genera nuevas tareas y datos de correccion, refinando iterativamente el modelo. Con solo 0,8B parametros, el modelo original pasa de un 12,4% a un 29,0% de exito en AndroidWorld, lo que demuestra que un modelo pequeno puede ser un agente GUI funcional cuando el bucle de datos esta bien disenado.

Esta ficha se centra en la version cuantizada MLX-4bit, que conserva el 86,71% de coincidencia top-1 con la referencia BF16 en held-out y esta pensada para inferencia local en Macs con chip Apple. La licencia MIT facilita su uso comercial e integracion en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto → texto), base Qwen3.5-0.8B |
| Parametros totales | 852.985.920 (0,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 4 bits (esta version); el autor publica tambien 3, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), repo de 0,7 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only multimodal que combina un codificador visual (mantenido en BF16 en esta cuantizacion) con el backbone de lenguaje de Qwen3.5-0.8B. La entrada es la tarea del usuario en texto, la captura de pantalla actual y resumenes de pasos previos; la salida es un bloque de razonamiento y resumen de paso seguido de un bloque de llamada a herramienta con una accion JSON etiquetada en XML. El contexto de 262.144 tokens permite mantener historiales largos de interaccion.

El entrenamiento original se realizo entre septiembre y noviembre de 2026 sobre 8 GPU NVIDIA H20 durante 1,5 dias en total, distribuidos en siete rondas de co-evolucion datos-modelo. Cada ronda ejecuta tareas, recoge trayectorias, extrae ejemplos de entrenamiento y ajusta el modelo, mientras actualiza el SMG por aplicacion para generar tareas de correccion y cobertura. La cuantizacion de Xylolabs aplica una refit de 2 pasadas full-H con OBS y Gauss-Seidel sobre el codificador visual en BF16, midiendo la divergencia KL contra la referencia BF16 en GPU completa.

## Capacidades

- Generacion de texto y razonamiento paso a paso con bloque de razonamiento explicito.
- Comprension de imagenes: interpretacion de capturas de pantalla de Android.
- Emision de acciones GUI estructuradas: tap, type, scroll, navigate y answer en JSON etiquetado en XML.
- Tool calling / function calling mediante el bloque de accion estructurado.
- Razonamiento multi-paso y comportamiento agentico con resumenes de pasos previos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento: el modelo genera un bloque de razonamiento antes de la accion (etiquetas think en la model card del modelo base).

## Casos de uso

- Automatizacion de tareas en Android: el agente recibe una instruccion en lenguaje natural y ejecuta taps, escrituras y scrolls sobre la app correspondiente, usando el contexto de 262.144 tokens para mantener el historial de pasos.
- Testing automatizado de aplicaciones moviles: se puede usar para recorrer flujos de UI de extremo a extremo y detectar regresiones de interaccion, aprovechando su capacidad de interpretar capturas y emitir acciones.
- Asistencia a usuarios con movilidad reducida: el modelo actua como capa de control por voz o texto que traduce intenciones a acciones concretas sobre la pantalla.
- Prototipado rapido de agentes GUI en local: al pesar 0,70 GB en 4 bits, permite iterar en un Mac sin GPU dedicada antes de desplegar la version 9B en produccion.
- Investigacion en co-evolucion datos-modelo: sirve como punto de partida para experimentar con el bucle SMG y generar trayectorias propias en dominios especificos.
- Extraccion de datos de pantallas: el modelo puede leer capturas y responder preguntas sobre el contenido visible (accion answer), util para tareas de scraping asistido o verificacion.
- Educacion y demos: su tamano reducido facilita demostraciones en vivo de agentes multimodales en hardware de consumo Apple.

## Benchmarks y rendimiento

Metricas de cuantizacion medidas contra la referencia BF16 en GPU completa (control self-KL 0,000000):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| 3 bits | 0,66 GB | 0,179535 | 78,05% | 0,247400 | 0,187169 | 78,07% |
| 4 bits | 0,70 GB | 0,063494 | 86,38% | 0,086914 | 0,066821 | 86,71% |
| 6 bits | 0,81 GB | 0,007760 | 94,52% | 0,009385 | 0,009140 | 94,66% |
| 8 bits | 1,00 GB | 0,001632 | 97,57% | 0,001728 | 0,001879 | 97,46% |

Tasa de exito en AndroidWorld (116 tareas, media de tres ejecuciones) del modelo base original:

| Modelo | Qwen3.5 (Base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

No se han publicado resultados de benchmarks de la version MLX-4bit sobre AndroidWorld en la informacion disponible; solo las metricas de fidelidad de cuantizacion mostradas arriba.

## Requisitos de hardware

- VRAM estimada: el repo pesa 0,70 GB en 4 bits; la inferencia requiere memoria adicional para el contexto (hasta 262.144 tokens) y el codificador visual en BF16.
- Hardware objetivo: Apple Silicon (MLX). No esta pensado para GPU NVIDIA directamente.
- GPU recomendadas: chips Apple M-series con memoria unificada; un M1 con 8 GB puede alojar los pesos, aunque el contexto largo exige mas memoria.
- Cabe en hardware de consumo: si, en Macs con memoria unificada de 8 GB o superior para contextos moderados.
- Opciones de despliegue: runtime MLX; el modelo base original se evalua con vLLM 0.24.0, pero esta version MLX requiere un runtime compatible con microsoft/Sico-GUI-0.8B.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AndroidWorld (TSR) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Sico-GUI-0.8B (MLX-4bit) | 0,8B | 262.144 | 29,0 (base BF16) | MIT | Hugging Face |
| Sico-GUI-2B | 2B | no disponible | 41,1 | MIT | Hugging Face |
| Sico-GUI-4B | 4B | no disponible | 54,3 | MIT | Hugging Face |
| Sico-GUI-9B | 9B | no disponible | 61,5 | MIT | Hugging Face |

Las alternativas de otros desarrolladores para agentes GUI Android no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce perdida de fidelidad: 86,71% de coincidencia top-1 en held-out frente a BF16, con KL de 0,066821; para tareas criticas conviene valorar 6 u 8 bits.
- El modelo esta especializado en GUI Android; su rendimiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion en la identificacion de elementos de pantalla y en la generacion de acciones JSON mal formadas.
- Idiomas soportados no disponibles: no se puede garantizar comportamiento multilingue.
- El contexto de 262.144 tokens es teorico; en la practica la memoria disponible en Apple Silicon limita la longitud efectiva.
- Aunque la licencia es MIT, conviene revisar los terminos del modelo base Qwen3.5-0.8B y de microsoft/Sico-GUI-0.8B antes de uso comercial.
- Repo con 0 descargas y 0 likes en el momento de la consulta: poca validacion comunitaria.
- No hay benchmarks de la version MLX-4bit sobre AndroidWorld; los 29,0% corresponden al modelo base en BF16.

## Enlaces

- Hugging Face (esta version): https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Sico-GUI-4B: https://huggingface.co/microsoft/Sico-GUI-4B
- Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness de codigo: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
- vLLM: https://github.com/vllm-project/vllm
