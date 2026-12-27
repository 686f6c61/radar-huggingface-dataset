# Xylolabs/Sico-GUI-2B-MLX-8bit

## Resumen

Sico-GUI-2B-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo multimodal Sico-GUI-2B de Microsoft, un agente de interfaz grafica disenado especificamente para Android. El modelo observa la pantalla del telefono mediante capturas de imagen y actua en nombre del usuario emitiendo acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Esta version la publica Xylolabs y esta pensada para ejecutarse en Apple Silicon con las librerias `mlx-lm` y `mlx-vlm`.

Sico-GUI-2B deriva de Qwen/Qwen3.5-2B y se ha ajustado mediante siete rondas de un proceso de "Data-Model Co-Evolution" propuesto por Microsoft Sico: las interacciones del modelo alimentan los datos de la siguiente ronda, y los datos actualizados refinan el modelo. Es relevante ahora porque demuestra que modelos de 2B parametros pueden operar como agentes GUI en dispositivos, con el modelo y los datos mejorando en bucle cerrado.

La cuantizacion de Xylolabs reduce el repositorio a 2,66 GB en pesos de 8 bits (el codificador visual permanece en BF16), manteniendo una divergencia KL de 0,001369 frente a BF16 en WikiText-2 y un 97,77 % de acuerdo top-1, lo que la sitúa muy cerca de la precision original con un peso menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto a texto), familia Qwen3.5; cuantizacion OBS para MLX |
| Parametros totales | 2B (segun model card del autor) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 8-bit (esta version); el mismo autor publica versiones MLX de 3, 4 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX; un fichero `model-00001-of-00001.safetensors`, tamano de repo 2,7 GB) |

## Arquitectura y entrenamiento

Sico-GUI-2B es un LM multimodal decoder-only que procesa como entrada una tarea de usuario en texto, la captura de pantalla actual y resumenes de pasos previos, y produce un bloque de razonamiento y resumen de paso seguido de un bloque de llamada a herramienta con una accion JSON etiquetada en XML. El modelo base es Qwen/Qwen3.5-2B y se entrenó entre octubre y diciembre de 2026 sobre 8 x NVIDIA H20 durante 3,2 dias totales en 7 rondas, con fecha de publicacion el 4 de diciembre de 2026.

La innovacion tecnica principal es el bucle de Data-Model Co-Evolution: en cada ronda un modelo mas fuerte explora mas trayectorias que enriquecen el State Machine Graph (SMG) de cada aplicacion, generando mas tareas y datos para la siguiente ronda. Esta version MLX-8bit ha sido cuantizada por Xylolabs con el metodo OBS; el codificador visual se mantiene en BF16. Los pesos se midieron dequantizandolos a PyTorch sobre NVIDIA H200 para obtener las metricas de fidelidad frente a BF16.

## Capacidades

- Agente GUI para Android: interpreta capturas de pantalla e inicia acciones tap, type, scroll, navigate y answer.
- Razonamiento multi-paso: genera un bloque de razonamiento y resumen antes de cada accion.
- Salida estructurada: emite acciones como JSON con etiquetado XML en un bloque de tool-call.
- Procesamiento multimodal imagen + texto: pipeline `image-text-to-text`.
- Funcionamiento como agente: entrada compuesta por tarea, captura actual y resumenes de pasos previos.
- Ventana de contexto amplia de 262.144 tokens para mantener historial extendido de interacciones.
- Soporte de `mlx-lm` y `mlx-vlm` para ejecucion en Mac.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo actua como agente que ejecuta secuencias de pasos a partir de una tarea descrita en texto y capturas de pantalla, adecuado para validar flujos de UI de extremo a extremo.
- Asistente de accesibilidad en movil: dada una tarea en lenguaje natural y una captura, emite acciones concretas (tap, type, scroll) para completar operaciones sin que el usuario toque la pantalla.
- Rellenado de formularios en apps: recibe una captura del formulario actual y una tarea, y emite la accion `type` correspondiente campo a campo con la informacion proporcionada.
- Navegacion de menus jerarquicos: utiliza la ventana de 262.000 tokens para mantener resumenes de pasos previos y decidir la secuencia correcta de taps y scrolls en menus profundos.
- Agente de respuestas en pantalla: cuando la tarea requiere responder una consulta visible, emite la accion `answer` a traves de la tool-call estructurada.
- Investigacion en agentes GUI: el modelo se puede usar como baseline de investigacion para comparar tecnicas de co-evolucion datos-modelo en entornos controlados.
- Despliegue local en Apple Silicon: la variante MLX-8bit permite pruebas de agentes GUI en ordenadores Mac sin GPU NVIDIA, dado su formato nativo para MLX y su peso reducido de 2,66 GB.

## Benchmarks y rendimiento

Resultados de fidelidad de la cuantizacion frente a BF16 (medidos dequantizando los pesos MLX a PyTorch sobre NVIDIA H200; WikiText-2, chat en texto plano sin chat template y texto held-out):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 8-bit (este modelo) | 2,66 GB | 0,001369 | 97,77 % | 0,001343 | 0,001313 | 97,94 % |
| Xylolabs MLX 6-bit | 2,19 GB | 0,005921 | 95,31 % | 0,006376 | 0,006089 | 95,29 % |
| Xylolabs MLX 4-bit | 1,88 GB | 0,044413 | 88,77 % | 0,064657 | 0,045332 | 89,16 % |
| Xylolabs MLX 3-bit | 1,75 GB | 0,135475 | 81,45 % | 0,194375 | 0,135396 | 81,19 % |

No se han publicado resultados de benchmarks específicos de tareas GUI (por ejemplo, tasas de exito en benchmarks de agentes Android) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio pesa 2,66 GB en pesos de 8 bits (un safetensors); la inferencia en MLX usa memoria unificada de Apple Silicon.
- Apple Silicon: necesita un Mac con chip Apple series M con al menos 8 GB de memoria unificada; 16 GB recomendado para margen con el codificador visual en BF16 y la cache de contexto.
- GPU NVIDIA: la cuantizacion es MLX (pensada para Apple Silicon); para GPU NVIDIA se usaria el modelo original microsoft/Sico-GUI-2B en lugar de esta version.
- La medicion de fidelidad se hizo en NVIDIA H200, pero solo para evaluar la cuantizacion, no como plataforma de despliegue de la version MLX.
- Opciones de despliegue: `mlx-lm` para texto (comando de ejemplo en la model card: `mlx_lm.generate --model Xylolabs/Sico-GUI-2B-MLX-8bit --prompt "Hello"`) y `mlx-vlm` para inferencia multimodal.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-2B-MLX-8bit | 2B (2,66 GB en 8 bits) | 262.144 tokens | MLX, safetensors | MIT | Hugging Face (267 descargas) |
| microsoft/Sico-GUI-2B (original) | 2B | 262.144 tokens | safetensors (BF16) | MIT | Hugging Face |
| Xylolabs MLX 4-bit / 6-bit / 3-bit | 2B (1,75-2,19 GB) | 262.144 tokens | MLX, safetensors | MIT | Hugging Face (enlaces en la model card) |
| microsoft/Sico-GUI-0.8B / 4B / 9B | 0,8B / 4B / 9B | no disponible en la informacion | safetensors | MIT | Hugging Face (familia Sico-GUI) |

## Limitaciones y advertencias

- Es una cuantizacion: la divergencia frente a BF16 es pequena (KL 0,001369) pero no nula; el codificador visual se mantiene en BF16.
- Existe un aviso en la model card: el 22 de diciembre de 2026 se corrigieron los nombres de tensores del codificador visual en `model-00001-of-00001.safetensors`; quien descargara una version anterior debe volver a descargarlo.
- El modelo esta orientado exclusivamente a tareas GUI de Android; no esta disenado como un LM de texto general.
- Los idiomas soportados no estan documentados en la informacion disponible.
- No se han publicado tasas de exito en benchmarks de agentes GUI Android, por lo que el rendimiento en produccion no se puede evaluar con datos publicos.
- No se han documentado sesgos ni el riesgo de alucinacion del modelo en la informacion disponible; como todo agente GUI, un error en la accion emitida puede provocar cambios no deseados en el dispositivo.
- Restricciones de licencia: MIT permite uso comercial, pero no se documentan clausulas adicionales especificas de uso responsable.
- La cuantizacion MLX solo es valida en Apple Silicon; en otros entornos hay que usar el modelo original o el formato adecuado.

## Enlaces

- [Hugging Face: Xylolabs/Sico-GUI-2B-MLX-8bit](https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-8bit)
- [Modelo base microsoft/Sico-GUI-2B](https://huggingface.co/microsoft/Sico-GUI-2B)
- [Repo mlx-vlm](https://github.com/Neywa-Labs/mlx-vlm)
- [Model Zoo run guide](https://modelzoo.xylolabs.com/m/sico-gui-2b-mlx-8bit/)
- [Paper Sico-GUI](https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf)
- [Coleccion Sico-GUI en Hugging Face](https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4)
- [GitHub Microsoft/Sico](https://github.com/microsoft/Sico)
- [Harness sico-gui](https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui)
- [Publicacion Microsoft Research: Agentic Evolution](https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/)
- [Modelo base Qwen/Qwen3.5-2B](https://huggingface.co/Qwen/Qwen3.5-2B)
- [Xylolabs MLX 3-bit](https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-3bit)
- [Xylolabs MLX 4-bit](https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-4bit)
- [Xylolabs MLX 6-bit](https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-6bit)
- [Microsoft Sico-GUI-0.8B](https://huggingface.co/microsoft/Sico-GUI-0.8B)
- [Microsoft Sico-GUI-4B](https://huggingface.co/microsoft/Sico-GUI-4B)
- [Microsoft Sico-GUI-9B](https://huggingface.co/microsoft/Sico-GUI-9B)
