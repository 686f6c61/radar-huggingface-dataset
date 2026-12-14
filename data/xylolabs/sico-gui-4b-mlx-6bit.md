# Xylolabs/Sico-GUI-4B-MLX-6bit

## Resumen

Sico-GUI-4B-MLX-6bit es una cuantizacion en 6 bits del modelo multimodal Sico-GUI-4B de Microsoft, empaquetada en formato MLX por Xylolabs para su uso con las librerias `mlx-lm` y `mlx-vlm` en hardware Apple Silicon. El modelo original es un agente GUI para Android que observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de forma autonoma. Esta version cuantizada reduce el peso a 4,08 GB manteniendo el codificador visual en BF16.

El modelo base se construye sobre Qwen3.5-4B y se entrena mediante un bucle de coevolucion datos-modelo a lo largo de siete rondas, en el que las trayectorias de interaccion generadas por el agente alimentan un grafo de maquina de estados (SMG) por aplicacion que, a su vez, produce nuevas tareas y datos de entrenamiento. Con 4.000 millones de parametros y una ventana de contexto de 262.144 tokens, esta pensado para ejecutarse localmente en equipos con chip Apple (M1 en adelante) sin depender de GPU dedicadas.

La relevancia de esta ficha radica en que combina dos tendencias: por un lado, los agentes GUI multimodales que automatizan interacciones moviles; por otro, la cuantizacion agresiva con preservacion de precision (OBS) para llevar modelos de 4B a entornos de inferencia locales. La licencia MIT facilita su adopcion tanto en investigacion como en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto a texto), basado en Qwen3.5-4B |
| Parametros totales | 4B (modelo base); tamano del repo cuantizado: 4,1 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 6 bits (MLX, OBS); existen variantes 3, 4 y 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), codificador visual en BF16 |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-4B es un transformer decoder-only multimodal que procesa tres entradas: la tarea del usuario en texto, la captura de pantalla actual y resumenes de pasos previos. La salida se compone de un bloque de razonamiento y resumen del paso, seguido de un bloque de llamada a herramienta con una accion JSON etiquetada en XML. Se inicializa desde Qwen3.5-4B y se afina durante siete rondas de coevolucion datos-modelo (octubre a noviembre de 2026), con un coste total de 3,4 dias en 8 GPU NVIDIA H20. Cada ronda combina la exploracion de un modelo mas fuerte que genera trayectorias, la actualizacion del grafo de maquina de estados (SMG) por aplicacion y la sintesis de tareas de correccion y cobertura para la siguiente iteracion.

La cuantizacion a 6 bits la realiza Xylolabs mediante quantized-aware training con OBS (Optimal Brain Surgeon), manteniendo el codificador visual en BF16 para preservar la calidad de representacion de las capturas. Segun la model card, la divergencia KL frente al modelo BF16 en WikiText-2 es de 0,004768 con un 96,45 % de acuerdo top-1, y en el conjunto de chat de 0,005332 con un 96,33 % de top-1, lo que indica una degradacion muy contenida respecto al original.

## Capacidades

- Comprension de capturas de pantalla de Android y extraccion de elementos interactivos (botones, campos de texto, listas).
- Generacion de acciones estructuradas en JSON etiquetado en XML: tap, type, scroll, navigate y answer.
- Razonamiento multi-paso con bloque de pensamiento y resumen del paso antes de cada accion, lo que facilita la depuracion de trayectorias.
- Ejecucion de tareas de extremo a extremo en aplicaciones moviles sin supervisicion humana continua.
- Soporte de llamada a herramientas (tool calling) mediante el bloque de accion estructurado.
- Capacidad multimodal imagen-texto a texto (pipeline `image-text-to-text`).
- Contexto muy largo (262.144 tokens) para mantener el historial completo de pasos y resumenes.
- No se dispone de informacion sobre soporte multilingue explicito ni sobre capacidades de audio.

## Casos de uso

- Automatizacion de pruebas de aceptacion en Android: el modelo puede recorrer flujos de usuario en una app real, emitir taps y verificaciones, y generar un registro de acciones para integrarlo en pipelines de CI movil.
- Asistentes de accesibilidad: un agente que interpreta la pantalla y ejecuta acciones en nombre de usuarios con dificultades motoras, aprovechando el contexto largo para recordar el estado de la tarea.
- RPA movil para operaciones internas: automatizar tareas repetitivas como rellenar formularios, consultar pedidos o enviar notificaciones en aplicaciones corporativas.
- Generacion de datos de entrenamiento para agentes GUI: usar el modelo como recolector de trayectorias que alimenten el SMG y el bucle de coevolucion, tal como propone el paper de Microsoft.
- Evaluacion de interfaces: detectar elementos inaccesibles o flujos rotos ejecutando tareas guionizadas sobre builds de la app y registrando donde falla el agente.
- Prototipado local en Apple Silicon: investigadores que quieran experimentar con agentes GUI sin GPU dedicada pueden ejecutar la variante 6 bits en un Mac con `mlx-vlm`.
- Soporte remoto asistido: un tecnico puede lanzar al agente sobre la pantalla compartida del usuario para diagnosticar y resolver incidencias paso a paso.

## Benchmarks y rendimiento

La model card del modelo base reporta la tasa de exito en AndroidWorld (116 tareas). Solo se dispone del dato de la variante 0,8B; el resto de la tabla no aparece en la informacion proporcionada.

| Modelo | Qwen3.5 (base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |

Respecto a la cuantizacion, la model card de Xylolabs ofrece metricas de fidelidad frente a BF16 medidas en NVIDIA H200 con `mlx-lm`:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 6 bits (esta) | 4,08 GB | 0,004768 | 96,45 % | 0,005332 | 96,33 % | 0,004465 | 96,33 % |
| 3 bits | 2,93 GB | 0,114312 | 84,54 % | 0,137352 | 85,06 % | 0,104636 | 85,06 % |
| 4 bits | 3,25 GB | 0,040179 | 90,58 % | 0,050589 | 91,25 % | 0,036278 | 91,25 % |
| 8 bits | 5,14 GB | 0,001266 | 98,14 % | 0,001242 | 98,24 % | 0,001087 | 98,24 % |

No se han publicado resultados de benchmark de tarea (AndroidWorld) para la variante 6 bits en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 4,1 GB; en Apple Silicon unificada se recomienda al menos 8 GB de memoria disponible para el modelo mas overhead de inferencia.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el uso de MLX. En NVIDIA se puede ejecutar con `mlx-lm`/`mlx-vlm` solo a efectos de validacion, no es el entorno objetivo.
- Cabe en GPU consumer: si, en cualquier Mac con 8 GB o mas de memoria unificada; tambien en equipos con GPU integrada Apple.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm` (comando `mlx_lm.generate`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---:|---|---|---|
| Sico-GUI-4B-MLX-6bit | 4B | 262.144 | MIT | MLX safetensors | Hugging Face |
| Sico-GUI-4B (original) | 4B | 262.144 | MIT | safetensors BF16 | Hugging Face (Microsoft) |
| Sico-GUI-9B | 9B | 262.144 | MIT | safetensors | Hugging Face (Microsoft) |
| Sico-GUI-0.8B | 0,8B | 262.144 | MIT | safetensors | Hugging Face (Microsoft) |

No se dispone de datos de rendimiento de la variante 6 bits frente a las alternativas de la familia ni frente a otros agentes GUI (por ejemplo, modelos de la competencia) en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion: la fidelidad frente al BF16 es alta (96,3 % top-1) pero no perfecta; en tareas de agente con acciones discretas un pequeño error puede desencadenar trayectorias incorrectas.
- El modelo esta especializado en Android; no se garantiza su funcionamiento en iOS, escritorio u otras plataformas.
- No se dispone de informacion sobre sesgos, idiomas soportados ni robustez frente a capturas de baja calidad u ofuscadas.
- Riesgo de alucinacion en la interpretacion de la pantalla: puede emitir acciones sobre elementos inexistentes o mal identificados.
- El contexto de 262.144 tokens es amplio, pero el coste de atencion crece con el historial; conviene resumir pasos previos en produccion.
- Aunque la licencia es MIT, el modelo base Qwen3.5-4B puede tener condiciones adicionales que conviene revisar antes de un uso comercial a gran escala.
- El modelo esta pensado para ejecutarse con MLX; no hay garantia de paridad numerica con otras librerias.
- No se han publicado evaluaciones de seguridad especificas para esta variante cuantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-6bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Variante 3 bits: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-3bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-4bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-8bit
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Codigo del harness: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Coleccion Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
- Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
