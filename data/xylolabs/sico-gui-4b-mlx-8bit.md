# Xylolabs/Sico-GUI-4B-MLX-8bit

## Resumen

Sico-GUI-4B-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo microsoft/Sico-GUI-4B, publicada por Xylolabs para su uso con las librerías `mlx-lm` y `mlx-vlm` en hardware Apple Silicon. El modelo base es un agente multimodal de interfaz gráfica (GUI) desarrollado por Microsoft Research dentro del proyecto Sico, disenado especificamente para operar aplicaciones Android observando capturas de pantalla y emitiendo acciones estructuradas (tap, type, scroll, navigate, answer).

El modelo base deriva de Qwen3.5-4B y se ha afinado a lo largo de siete rondas de un proceso de co-evolucion datos-modelo, en el que las trayectorias de interaccion del agente alimentan la siguiente iteracion tanto del dataset como de los pesos. Con 4.000 millones de parametros y una ventana de contexto de 262.144 tokens, esta pensado para tareas de automatizacion movil de multiples pasos donde el historial de pantallas y acciones previas es relevante.

Esta version concreta resuelve el problema de ejecutar el modelo en equipos Mac con memoria unificada: reduce el peso a 5,14 GB manteniendo el codificador visual en BF16, con una divergencia KL media frente a BF16 de 0,001266 en WikiText-2 y un 98,14% de acuerdo top-1, lo que la hace practicamente indistinguible del modelo original en tareas de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto a texto), base Qwen3.5-4B |
| Parametros totales | 4B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 8 bits (esta version); el autor publica tambien variantes MLX de 3, 4 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), codificador visual en BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only multimodal que recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de los pasos previos, y produce un bloque de razonamiento y resumen de paso seguido de un bloque de llamada a herramienta con una accion JSON etiquetada en XML. Esta construido sobre Qwen3.5-4B y ha sido afinado por Microsoft Sico durante siete rondas de co-evolucion datos-modelo: en cada ronda un modelo mas capable explora nuevas trayectorias, que enriquecen el grafo de maquina de estados (SMG) de cada aplicacion y generan tareas de cobertura y correccion para la siguiente iteracion. El entrenamiento se realizo entre octubre y noviembre de 2026 con 8 GPU NVIDIA H20 durante 3,4 dias en total.

La cuantizacion de esta ficha la realiza Xylolabs con cuantizacion OBS (optimal brain surgeon) sobre los pesos del modelo base, manteniendo el codificador visual en BF16. Segun las mediciones del autor, la variante de 8 bits ocupa 5,14 GB y presenta una divergencia KL de 0,001266 en WikiText-2 (98,14% top-1), 0,001242 en chat (98,24% top-1) y 0,001087 en texto reservado, lo que la situa muy cerca del modelo BF16 de referencia.

## Capacidades

- Percepcion visual de capturas de pantalla de Android y comprension del estado de la interfaz.
- Generacion de acciones estructuradas de GUI: tap, type, scroll, navigate y answer, emitidas como JSON etiquetado en XML.
- Razonamiento de multiples pasos con bloque de razonamiento explicito y resumen de cada paso.
- Soporte de tool calling mediante el bloque de llamada a herramienta que contiene la accion JSON.
- Ejecucion de tareas de extremo a extremo en aplicaciones Android de forma autonoma.
- Capacidad de respuesta directa al usuario (accion answer) cuando la tarea no requiere interaccion con la UI.
- Contexto largo de 262.144 tokens para mantener el historial de pantallas y acciones en tareas prolongadas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Automatizacion de pruebas de aceptacion en Android: el modelo puede recorrer flujos de la aplicacion emitiendo taps y scrolls, y verificar el estado final mediante la accion answer, sustituyendo scripts de UI fragiles por un agente que interpreta la pantalla.
- Asistente de accesibilidad movil: dado que observa la pantalla y actua en nombre del usuario, puede ejecutar tareas dictadas en lenguaje natural (por ejemplo, "envia un mensaje a Ana") para usuarios con dificultades motoras.
- RPA movil en dispositivos reales o emuladores: integrado en un orquestador que captura screenshots y aplica las acciones JSON, permite automatizar procesos de negocio en apps sin API publica.
- Extraccion de datos de aplicaciones: el agente puede navegar por menus y pantallas para localizar informacion concreta y devolverla como respuesta, util en tareas de monitorizacion.
- Generacion de trayectorias sinteticas para entrenamiento: las interacciones del modelo pueden registrarse y emplearse como datos para afinar agentes GUI propios, siguiendo el esquema de co-evolucion del proyecto Sico.
- Prototipado en local sobre Mac: gracias a la cuantizacion MLX de 8 bits (5,14 GB), un desarrollador puede probar y depurar politicas de agente GUI en un portatil Apple Silicon sin depender de GPU en la nube.
- Investigacion en agentes multimodales: la combinacion de contexto de 262.144 tokens y salida estructurada facilita experimentos sobre planificacion a largo plazo en entornos moviles.

## Benchmarks y rendimiento

Tasa de exito (%) en AndroidWorld (116 tareas), segun la model card del modelo base:

| Modelo | Qwen3.5 (base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |

No se han publicado en la informacion disponible resultados de AndroidWorld para la variante de 4B ni para esta cuantizacion de 8 bits. La model card solo incluye la fila de 0,8B de la tabla de evaluacion.

Metricas de fidelidad de la cuantizacion 8 bits frente a BF16 (medidas por Xylolabs con `mlx-lm` en NVIDIA H200):

| Metrica | 8 bits | 6 bits | 4 bits | 3 bits |
|---|---:|---:|---:|---:|
| Tamano | 5,14 GB | 4,08 GB | 3,25 GB | 2,93 GB |
| WikiText-2 KL | 0,001266 | 0,004768 | 0,040179 | 0,114312 |
| WikiText-2 top-1 | 98,14% | 96,45% | 90,58% | 84,54% |
| Chat KL | 0,001242 | 0,005332 | 0,050589 | 0,137352 |
| Texto reservado KL | 0,001087 | 0,004465 | 0,036278 | 0,104636 |
| Texto reservado top-1 | 98,24% | 96,33% | 91,25% | 85,06% |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 5,14 GB solo para los pesos en 8 bits; anade margen para el codificador visual en BF16 y la cache KV, que con 262.144 tokens de contexto puede ser considerable.
- Hardware objetivo: Apple Silicon con memoria unificada (M1/M2/M3/M4 y variantes Pro, Max y Ultra). La model card no especifica requisitos minimos de RAM; como referencia practica, se recomienda al menos 16 GB para contexto moderado.
- GPU NVIDIA: la cuantizacion esta pensada para MLX, no para CUDA; las mediciones de fidelidad se hicieron en H200 pero la inferencia objetivo es en Apple Silicon.
- Despliegue: `mlx-lm` para texto y `mlx-vlm` para la parte multimodal, con el comando `mlx_lm.generate --model Xylolabs/Sico-GUI-4B-MLX-8bit --prompt "Hello"`. No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Sico-GUI-4B-MLX-8bit | 4B | 262.144 | MLX safetensors 8 bits | MIT | Esta ficha; 5,14 GB, fidelidad 98,14% top-1 en WikiText-2 |
| microsoft/Sico-GUI-4B | 4B | 262.144 | safetensors BF16 | MIT | Modelo base original; referencia de calidad, mayor peso |
| Xylolabs/Sico-GUI-4B-MLX-6bit | 4B | 262.144 | MLX safetensors 6 bits | MIT | 4,08 GB, 96,45% top-1 en WikiText-2 |
| Xylolabs/Sico-GUI-4B-MLX-4bit | 4B | 262.144 | MLX safetensors 4 bits | MIT | 3,25 GB, 90,58% top-1 en WikiText-2 |

No se dispone de datos de benchmarks de agentes GUI para alternativas de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en GUI de Android; su rendimiento fuera de ese dominio (texto generico, codigo, matematicas) no esta documentado y probablemente sea limitado.
- La cuantizacion de 8 bits introduce una divergencia pequena pero no nula frente a BF16 (KL de 0,001266 en WikiText-2); en tareas de agente con acciones criticas conviene validar el comportamiento antes de desplegar.
- Riesgo de alucinacion en la interpretacion de pantallas: el agente puede emitir acciones sobre elementos que no existen o malinterpretar el estado de la UI.
- El contexto de 262.144 tokens implica un coste de cache KV elevado; en Mac con memoria limitada puede forzar a truncar el historial.
- Idiomas soportados no documentados; no se garantiza un comportamiento correcto en castellano ni en otros idiomas distintos del ingles.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento originales de Microsoft.
- El modelo no incluye el entorno de ejecucion: es necesario un orquestador externo que capture screenshots, aplique las acciones JSON y gestione el bucle del agente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Variante MLX 6 bits: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-6bit
- Variante MLX 4 bits: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-4bit
- Variante MLX 3 bits: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-3bit
- Familia Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio GitHub del proyecto Sico: https://github.com/microsoft/Sico
- Codigo del harness del agente: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion de Microsoft Research sobre evolucion agentica: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Benchmark AndroidWorld: https://github.com/google-research/android_world
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
