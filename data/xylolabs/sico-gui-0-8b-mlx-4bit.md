# Xylolabs/Sico-GUI-0.8B-MLX-4bit

## Resumen

Sico-GUI-0.8B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo multimodal microsoft/Sico-GUI-0.8B, publicada por Xylolabs. El modelo original es un agente de interfaz grafica (GUI agent) para Android desarrollado por Microsoft Research dentro del proyecto Sico, que explora la coevolucion datos-modelo: las interacciones del modelo alimentan la siguiente ronda de datos de entrenamiento y esos datos refinan el modelo en la ronda siguiente, en un bucle cerrado de siete iteraciones.

El modelo base parte de Qwen3.5-0.8B y se especializa en observar la pantalla de un telefono Android mediante capturas y emitir acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Esta version concreta reduce el peso a 0,70 GB manteniendo el codificador visual en BF16, lo que la hace apta para ejecucion local en hardware Apple Silicon mediante mlx-lm y mlx-vlm.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un agente GUI multimodal de tamano reducido (0,8B), una ventana de contexto muy amplia (262.144 tokens) y una licencia MIT permisiva. La cuantizacion de Xylolabs emplea cuantizacion OBS (Optimal Brain Surgeon) y publica metricas de divergencia KL frente al modelo BF16, lo que permite evaluar la perdida de calidad de forma cuantitativa antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto → texto), basado en Qwen3.5-0.8B |
| Parametros totales | 0,8B (segun model card; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 4 bits (esta version); tambien existen 3-bit, 6-bit y 8-bit de Xylolabs |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |
| Tamano del repo | 0,7 GB |
| Codificador visual | BF16 (no cuantizado) |
| Metodo de cuantizacion | OBS (Optimal Brain Surgeon) |
| Modelo base | microsoft/Sico-GUI-0.8B (commit 38c4a817a311) |
| Fecha de publicacion | 4 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only multimodal que procesa como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de los pasos previos, y genera como salida un bloque de razonamiento y resumen del paso seguido de un bloque de llamada a herramienta con una accion JSON etiquetada en XML. Deriva de Qwen3.5-0.8B mediante fine-tuning sobre siete rondas de coevolucion datos-modelo, con un coste total de 1,5 dias en 8 GPU NVIDIA H20. Cada ronda acopla dos procesos: un modelo mas fuerte explora trayectorias que enriquecen el State Machine Graph (SMG) de cada aplicacion y generan nuevas tareas y datos de entrenamiento, mientras el modelo se fine-tunea sobre los datos acumulados.

La innovacion principal es ese bucle cerrado de coevolucion, descrito en el paper del proyecto Sico. La cuantizacion de esta version usa OBS con el codificador visual preservado en BF16, y el autor publica metricas de divergencia KL frente al modelo BF16 sobre WikiText-2, chat y texto reservado, lo que permite cuantificar la degradacion introducida por la cuantizacion a 4 bits.

## Capacidades

- Percepcion visual de capturas de pantalla de Android y comprension del estado de la interfaz.
- Generacion de acciones estructuradas: tap, type, scroll, navigate y answer.
- Razonamiento multi-paso con resumen de pasos previos como contexto.
- Emision de bloques de razonamiento seguidos de una llamada a herramienta con accion JSON etiquetada en XML.
- Ejecucion de tareas de extremo a extremo en aplicaciones Android.
- Ventana de contexto de 262.144 tokens para mantener historial largo de interacciones.
- Capacidad de respuesta a preguntas del usuario dentro del flujo de la tarea (accion answer).
- No se documentan capacidades de audio ni de generacion de codigo general.

## Casos de uso

- Automatizacion de pruebas de UI en Android: el modelo puede recorrer flujos de aplicaciones emitiendo acciones tap y scroll sobre capturas reales, lo que permite generar pruebas end-to-end sin scripts manuales.
- Asistentes de accesibilidad: traducir instrucciones en lenguaje natural a acciones concretas sobre la pantalla para usuarios con dificultades motoras, aprovechando la accion answer para confirmar pasos.
- RPA movil en dispositivos de campo: ejecutar tareas repetitivas (rellenar formularios, navegar menus) en telefonos Android desatendidos, con el historial de 262.144 tokens como memoria de la sesion.
- Generacion de datos sinteticos de interaccion: usar el agente para producir trayectorias que alimenten el State Machine Graph de una aplicacion propia, replicando el bucle de coevolucion del proyecto Sico.
- Prototipado rapido de agentes GUI en local: al pesar 0,70 GB y ejecutarse con mlx-lm y mlx-vlm, permite iterar en un Mac sin GPU dedicada antes de escalar a modelos mayores de la familia (2B, 4B, 9B).
- Evaluacion comparativa de cuantizaciones: las metricas KL publicadas permiten elegir entre 3, 4, 6 y 8 bits segun el equilibrio entre tamano y fidelidad para un pipeline de produccion concreto.
- Investigacion en agentes multimodales: servir como linea base ligera para estudiar el efecto de la cuantizacion en tareas de control de interfaz.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente al modelo BF16, medidas en NVIDIA H200 con mlx-lm. No se publican resultados de tareas (AndroidWorld) para esta version cuantizada en la informacion disponible.

| Quant | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 4-bit | 0,70 GB | 0,063494 | 86,38% | 0,086914 | 0,066821 | 86,71% |
| Xylolabs 3-bit | 0,66 GB | 0,179535 | 78,05% | 0,247400 | 0,187169 | 78,07% |
| Xylolabs 6-bit | 0,81 GB | 0,007760 | 94,52% | 0,009385 | 0,009140 | 94,66% |
| Xylolabs 8-bit | 1,00 GB | 0,001632 | 97,57% | 0,001728 | 0,001879 | 97,46% |

La model card del modelo base menciona evaluacion en AndroidWorld (116 tareas) con tasa de exito comparando Qwen3.5 base frente a Sico-GUI, pero la tabla aparece truncada en la informacion proporcionada, por lo que no se reproducen cifras concretas de esa comparativa.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB de pesos mas overhead de activaciones y contexto; el codificador visual en BF16 anade unos cientos de MB.
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). La medicion de fidelidad se realizo en NVIDIA H200, pero el despliegue objetivo es Apple Silicon.
- Cabe holgadamente en cualquier Mac con Apple Silicon y en GPU consumer con suficiente memoria si se convierte a otro formato.
- Opciones de despliegue: mlx-lm y mlx-vlm (soporte nativo); para otros runtimes seria necesaria una conversion desde safetensors MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---:|---:|---|---|---|
| Sico-GUI-0.8B-MLX-4bit | 0,8B | 262.144 | MIT | Agente GUI Android multimodal | MLX 4-bit |
| Sico-GUI-2B | 2B | no disponible | MIT | Agente GUI Android multimodal | Pesos originales |
| Sico-GUI-4B | 4B | no disponible | MIT | Agente GUI Android multimodal | Pesos originales |
| Sico-GUI-9B | 9B | no disponible | MIT | Agente GUI Android multimodal | Pesos originales |

Las alternativas mas directas son las otras tallas de la misma familia Sico-GUI, que comparten arquitectura, licencia y dominio de aplicacion. No se dispone en la informacion proporcionada de comparativas con agentes GUI de otros fabricantes.

## Limitaciones y advertencias

- Dominio restringido: el modelo esta especializado en control de interfaz Android; su rendimiento fuera de ese dominio no esta documentado.
- Perdida de fidelidad por cuantizacion: a 4 bits la concordancia top-1 baja al 86,38% en WikiText-2 frente al BF16, lo que puede degradar tareas sensibles al detalle.
- Riesgo de alucinacion en la identificacion de elementos de la pantalla y en la generacion de acciones sobre coordenadas o campos inexistentes.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue uniforme.
- El recuento de parametros figura como no verificado en los metadatos de Hugging Face.
- Aunque la licencia es MIT, conviene revisar los terminos del modelo base Qwen3.5-0.8B y del dataset de entrenamiento para uso comercial en produccion.
- Ausencia de resultados de tareas AndroidWorld para esta cuantizacion concreta; validar en el entorno objetivo antes de desplegar.
- El formato MLX limita el despliegue a ecosistema Apple salvo conversion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante 3-bit: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-8bit
- Coleccion Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio GitHub del proyecto Sico: https://github.com/microsoft/Sico
- Codigo del harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion de Microsoft Research sobre evolucion agentica: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld (benchmark): https://github.com/google-research/android_world
