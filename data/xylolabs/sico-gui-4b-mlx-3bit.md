# Xylolabs/Sico-GUI-4B-MLX-3bit

## Resumen

Sico-GUI-4B-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo multimodal Sico-GUI-4B de Microsoft Research, un agente de interfaz grafica (GUI) disenado especificamente para controlar dispositivos Android a partir de capturas de pantalla. El modelo original se construye sobre Qwen3.5-4B y se entrena mediante un bucle de co-evolucion datos-modelo a lo largo de siete rondas, en el que las trayectorias de interaccion del agente alimentan la generacion de nuevos datos de entrenamiento. Esta version cuantizada la publica Xylolabs, un tercero independiente, para su uso con el framework MLX de Apple en hardware Apple Silicon.

La relevancia de esta ficha concreta radica en que permite ejecutar un agente GUI multimodal de 4B parametros en equipos con memoria unificada limitada, gracias a un peso de solo 2,93 GB. El precio a pagar es una degradacion medible de la fidelidad respecto al modelo BF16 de referencia: la divergencia KL en WikiText-2 sube a 0,114 y la coincidencia top-1 baja al 84,54 %, frente al 98,14 % de la variante de 8 bits.

El modelo conserva la ventana de contexto de 262.144 tokens del original y la licencia MIT, lo que facilita su integracion en prototipos y productos comerciales. No obstante, la cuantizacion a 3 bits es agresiva y debe evaluarse con cuidado en tareas de accion precisa sobre GUI, donde un token mal generado puede traducirse en un toque en la coordenada equivocada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto → texto), basado en Qwen3.5-4B |
| Parametros totales | 4.539.265.536 (4,54 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 3 bits (esta version); el autor ofrece tambien 4, 6 y 8 bits en MLX |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), repo de 2,9 GB |
| Codificador de vision | BF16 (sin cuantizar) |
| Metodo de cuantizacion | OBS con refit Gauss-Seidel de dos pasadas sobre H completa |
| Modelo base | microsoft/Sico-GUI-4B (commit 4761338ce00b) |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only multimodal que procesa como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de los pasos previos, y emite como salida un bloque de razonamiento y resumen del paso seguido de un bloque de llamada a herramienta con una accion JSON etiquetada en XML (tap, type, scroll, navigate, answer). El codificador de vision se mantiene en BF16 en esta cuantizacion, mientras que las capas del lenguaje se comprimen a 3 bits mediante una tecnica de cuantizacion post-entrenamiento basada en OBS (Optimal Brain Surgeon) con refit Gauss-Seidel de dos pasadas, que minimiza el error de reconstruccion capa a capa en lugar de aplicar redondeo simple.

El entrenamiento original de Microsoft se realizo entre octubre y noviembre de 2026 sobre 8 GPU NVIDIA H20 durante 3,4 dias en total, distribuidos en siete rondas de co-evolucion datos-modelo. En cada ronda, un modelo mas fuerte explora el entorno, produce trayectorias que enriquecen el State Machine Graph (SMG) de cada aplicacion y generan tareas de correccion y cobertura, que a su vez alimentan la siguiente iteracion de ajuste fino. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Percepcion visual de capturas de pantalla de Android y comprension del estado de la interfaz.
- Generacion de acciones estructuradas sobre GUI: tocar, escribir, desplazar, navegar y responder.
- Razonamiento multi-paso con bloque de pensamiento explicito (etiquetas think) antes de cada accion.
- Llamada a herramientas mediante bloques JSON etiquetados en XML, apta para orquestacion agente-entorno.
- Mantenimiento de contexto largo a lo largo de tareas extensas gracias a los 262.144 tokens de ventana.
- Capacidades de texto y razonamiento heredadas de Qwen3.5-4B, incluyendo comprension lectora y generacion en lenguaje natural.
- Soporte multilingue: no confirmado en la informacion disponible para esta cuantizacion.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el agente puede recorrer flujos de la app emitiendo acciones reales sobre la interfaz y verificar el estado final, sustituyendo scripts de UI fragiles por un agente que interpreta la pantalla.
- Asistencia a usuarios con movilidad reducida: integrado en un servicio local en un Mac, el modelo observa capturas y propone o ejecuta acciones de forma guiada, con la ventaja de que los datos no salen del dispositivo.
- Prototipado rapido en Apple Silicon: con 2,93 GB de pesos, un desarrollador puede desplegar el agente en un MacBook para validar ideas de automatizacion GUI sin acceso a GPU dedicada.
- Investigacion en agentes GUI: la ventana de 262.144 tokens permite mantener historiales largos de interaccion, util para estudiar planificacion a largo plazo y recuperacion de errores.
- Generacion de datos sinteticos de interaccion: el agente puede ejecutar tareas en un emulador Android para producir trayectorias etiquetadas que alimenten pipelines de entrenamiento propios.
- Automatizacion de tareas repetitivas en movil dentro de un entorno controlado: rellenado de formularios, navegacion entre pantallas y extraccion de informacion visible, siempre con supervision humana por la degradacion de la cuantizacion a 3 bits.

## Benchmarks y rendimiento

Metricas de fidelidad frente a la referencia BF16 en GPU completa (control de auto-KL 0,000000), publicadas por el autor de la cuantizacion:

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 3bit | 2,93 GB | 0,114312 | 84,54 % | 0,137352 | 0,104636 | 85,06 % |
| Xylolabs MLX 4-bit | 3,25 GB | 0,040179 | 90,58 % | 0,050589 | 0,036278 | 91,25 % |
| Xylolabs MLX 6-bit | 4,08 GB | 0,004768 | 96,45 % | 0,005332 | 0,004465 | 96,33 % |
| Xylolabs MLX 8-bit | 5,14 GB | 0,001266 | 98,14 % | 0,001242 | 0,001087 | 98,24 % |

No se han publicado en la informacion disponible resultados de benchmarks de tarea (AndroidWorld u otros) para esta cuantizacion concreta; el modelo original reporta tasa de exito en AndroidWorld sobre 116 tareas como media de tres ejecuciones, pero la cifra no se incluye en los datos proporcionados.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 3 GB solo para pesos; con overhead de runtime MLX y cache KV para contexto largo, prever 4-6 GB en escenarios de contexto moderado y bastante mas si se explotan los 262.144 tokens.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante el framework MLX. No es compatible con CUDA de forma nativa.
- Cabe en GPU de consumo Apple con 8 GB o mas de memoria unificada; en configuraciones de 16 GB o superior se dispone de margen para contexto extendido.
- Despliegue: runtime MLX (`mlx-lm` / `mlx-vlm` segun soporte de la version que reconozca microsoft/Sico-GUI-4B). No aplica vLLM, llama.cpp ni TGI para este formato concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Sico-GUI-4B-MLX-3bit | 4,54 B | 262.144 | MLX safetensors 3 bits | MIT | Cuantizacion agresiva, 2,93 GB, top-1 84,54 % |
| Xylolabs/Sico-GUI-4B-MLX-4bit | 4,54 B | 262.144 | MLX safetensors 4 bits | MIT | Mejor equilibrio fidelidad/tamano, 3,25 GB, top-1 90,58 % |
| microsoft/Sico-GUI-4B | 4 B | 262.144 | safetensors BF16 | MIT | Modelo original de referencia, mayor fidelidad, mayor huella |
| Sico-GUI-9B (Microsoft) | 9 B | 262.144 | safetensors | MIT | Version superior de la misma familia, mas capacidad a costa de memoria |

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada notablemente la fidelidad: la coincidencia top-1 cae al 84,54 % frente al 98,14 % de 8 bits, lo que en tareas de GUI puede provocar acciones erroneas (coordenadas imprecisas, campos mal rellenados).
- El modelo esta especializado en Android; su uso en otras plataformas o dominios no esta validado.
- Riesgo de alucinacion en la interpretacion de capturas de pantalla y en la generacion de coordenadas o textos de accion.
- No se documentan los idiomas soportados para esta cuantizacion; conviene validar el comportamiento en castellano antes de desplegar.
- Aunque la licencia es MIT, el uso comercial debe verificar tambien las condiciones del modelo base Qwen3.5-4B y del modelo original de Microsoft.
- Ejecutar un agente que controla un dispositivo real conlleva riesgos de acciones no deseadas; se recomienda supervision humana y entornos aislados (emuladores) en produccion.
- El contexto de 262.144 tokens es teorico; en la practica la memoria necesaria para la cache KV puede exceder la disponible en equipos de consumo.
- Modelo con muy pocas descargas (66) y sin likes en el momento de la consulta: ecosistema de validacion limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-3bit
- Modelo base original: https://huggingface.co/microsoft/Sico-GUI-4B
- Variante 4 bits: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-8bit
- Familia Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio GitHub de Sico: https://github.com/microsoft/Sico
- Codigo del harness de evaluacion: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion de Microsoft Research sobre evolucion agentica: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld (benchmark): https://github.com/google-research/android_world
- Qwen3.5-4B (modelo base de la arquitectura): https://huggingface.co/Qwen/Qwen3.5-4B
