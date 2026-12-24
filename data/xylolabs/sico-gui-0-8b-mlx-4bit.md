# Xylolabs/Sico-GUI-0.8B-MLX-4bit

## Resumen

Sico-GUI-0.8B-MLX-4bit es la version cuantizada a 4 bits sobre MLX de las etiquetas Sico-GUI-0.8B, un modelo multimodal de tipo image-text-to-text especializado en automatizacion de interfaces graficas Android. Lo publica Xylolabs a partir del modelo base original de Microsoft Sico, y anade la capa de cuantizacion MLX para MLX y mlx-vlm.

El modelo original observa una captura de pantalla del telefono y emite acciones estructuradas (tap, type, scroll, navigate, answer) dentro de un bloque de tool calling con un JSON etiquetado en XML, precedido de un bloque de razonamiento. Minimiza el coste de ejecucion en entornos Apple al dejar el encoder de vision en BF16 y cuantizar los pesos al resto del modelo.

Es relevante ahora porque Microsoft libero toda la familia Sico-GUI (0.8B, 2B, 4B y 9B) bajo licencia MIT el 4 de diciembre de 2026, entrenada mediante coevolucion datos-modelo en siete rondas sobre NVIDIA H20, y esta variante la acerca a Mac y Apple Silicon con un tamano de repo de 0.7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only multimodal (imagen + texto → texto) |
| Parametros totales | 0.8B (modelo declarado por Microsoft; el recuento del repo no esta verificado) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | 262,144 tokens |
| Tipos de cuantizacion | 4-bit (variante publicada); existen versiones 3-bit, 6-bit y 8-bit de Xylolabs |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (MLX; encoder de vision en BF16) |

## Arquitectura y entrenamiento

Modelo decoder-only multimodal fine-tuneado a partir de Qwen3.5-0.8B. Recibe como entrada una tarea en texto, la captura actual de pantalla y resumenes de pasos previos, y produce primero un bloque de razonamiento y resumen de paso, seguido de un unico bloque de tool call con la accion JSON etiquetada en XML. El entrenamiento se enmarca en el proyecto Sico de coevolucion datos-modelo: siete rondas entre septiembre y noviembre de 2026, cada una combina ejecuciones del agente para extraer trayectorias con la actualizacion del State Machine Graph por aplicacion, generando tareas de correccion y cobertura para la siguiente ronda. El coste declarado son 8 NVIDIA H20 durante 1,5 dias totales en las siete rondas.

Esta variante concreta no ha sido entrenada: es una cuantizacion por OBS (One-Shot Quantization) de los pesos originales, realizada por Xylolabs y liberada para la libreria `mlx`. El encoder de vision permanece en BF16. Xylolabs reporta que las mediciones de precision se obtuvieron en una NVIDIA H200 des-cuantizando los pesos MLX al modelo PyTorch, por lo que son evaluaciones del propio proceso de cuantizacion y no evaluaciones end-to-end del agente en Android.

## Capacidades

- Comprension de imagenes: interpretacion de capturas de pantalla de Android como entrada, junto a texto.
- Generacion de acciones estructuradas: emite bloques de tool calling con acciones JSON (tap, type, scroll, navigate, answer).
- Razonamiento explicito en un bloque previo a la accion y resumen de paso para continuidad de contexto.
- Ejecucion de tareas GUI multi-paso sobre Android, con estado acumulado a traves de resumenes de pasos previos.
- Ventana de contexto de 262.144 tokens, suficiente para mantener trazas largas de navegacion.
- Capacidad conversacional con historial textual (la model card describe pruebas de "plain-text chat").
- No hay evidencia en la informacion disponible de soporte de audio ni de capacidades multilingues declaradas.

## Casos de uso

- Automatizacion de tareas repetitivas en Android: el modelo actua sobre la interfaz viendo solo capturas de pantalla y emitiendo acciones JSON, lo que permite automatizar flujos con cambios de UI sin mantener selectores de UI Automator estables.
- Pruebas de aceptacion de aplicaciones moviles: se integra como agente que ejecuta la lista de pasos de un test funcional (por ejemplo, crear una cuenta, cambiar una ajuste de idioma, completar un formulario) y se comprueba el resultado observando la pantalla.
- Asistente de accesibilidad o de operacion remota de telefono: tareas como "abre el ajuste de wifi y conéctame a la red X" se resuelven con un bucle de captura y accion usando los 262.144 tokens de contexto para no perder el estado.
- Benchmark de agentes GUI: sirve como baseline ejecutable local para comparar resolucion de tareas en AndroidWorld frente a familias mas grandes de Sico-GUI o modelos propietarios.
- Prototipos en Apple Silicon: es la variante mas ligera (0.7 GB) de la familia, adecuada para iterar en un portatil con GPU integrada antes de pasar a un despliegue con modelos mayores.
- Extraccion de informacion desde pantallas: en vez de un scraper, el bloque answer permite devolver datos leidos de la interfaz capturada y verificar resultados sobre la marcha.
- Investigacion en evolucion datos-modelo: reutilizable como punto de partida para reproducir el bucle de coevolucion del proyecto Sico en dominios nuevos.

## Benchmarks y rendimiento

No se han publicado resultados de tareas de agentes GUI (por ejemplo AndroidWorld) en la informacion disponible. Si se ofrecen datos de fidelidad de cuantizacion medidos por Xylolabs en una NVIDIA H200, des-cuantizando los pesos MLX al modelo PyTorch, frente al modelo original en BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 | KL chat en texto plano | Top-1 | KL held-out |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 4-bit | 0.70 GB | 0.063494 | 86.38% | 0.086914 | 86.71% | 0.066821 |
| Xylolabs 3-bit | 0.66 GB | 0.179535 | 78.05% | 0.247400 | 78.07% | 0.187169 |
| Xylolabs 6-bit | 0.81 GB | 0.007760 | 94.52% | 0.009385 | 94.66% | 0.009140 |
| Xylolabs 8-bit | 1.00 GB | 0.001632 | 97.57% | 0.001728 | 97.46% | 0.001879 |

La columna Ans7 aparece en la tabla del autor sin valores (marcados con guion) en la informacion disponible.

## Requisitos de hardware

- Tamano de repo de 0.70 GB en la variante 4-bit, lo que implica un unico archivo de pesos muy pequeno para inferencia.
- Encoder de vision en BF16: consume algo mas que su equivalente cuantizado, pero no se detalla la cifra en la informacion disponible.
- Nota explicita de la model card: el recuento de parametros sin verificar no debe usarse para inferir tamano de pesos ni VRAM.
- Entorno de librerias: `mlx`, `mlx-lm` y `mlx-vlm`, pensados para Apple Silicon (procesadores Series M). La ejecucion de ejemplo de la model card es `mlx_lm.generate --model Xylolabs/Sico-GUI-0.8B-MLX-4bit --prompt "Hello"`.
- Cabe en un Mac de gama media y en iPhones recientes con suficiente memoria unificada, aunque no hay hardware de referencia concreto en la informacion disponible.
- No es compatible con los motores basados en CUDA/GGUF habituales (vLLM, TGI, llama.cpp, Ollama) sin reconversion previa; para esas rutas existe el modelo original o alternativas GGUF no disponibles en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-0.8B-MLX-4bit (este) | 0.8B (4-bit, encoder BF16) | 262,144 tokens | MLX safetensors, 0.70 GB | MIT | HF, 263 descargas |
| microsoft/Sico-GUI-0.8B | 0.8B | 262,144 tokens | Safetensors/PyTorch | MIT | HF, familia oficial |
| Xylolabs/Sico-GUI-0.8B-MLX-6bit | 0.8B | 262,144 tokens | MLX safetensors, 0.81 GB | MIT | HF |
| Xylolabs/Sico-GUI-0.8B-MLX-8bit | 0.8B | 262,144 tokens | MLX safetensors, 1.00 GB | MIT | HF |
| microsoft/Sico-GUI-2B / 4B / 9B | 2B / 4B / 9B | no disponible | Safetensors/PyTorch | MIT | HF |

Frente a la variante 6-bit, esta 4-bit sacrifica fidelidad (KL 0.063 frente a 0.0078 en WikiText-2) a cambio de 0.11 GB menos. Frente al modelo base en PyTorch, la principal diferencia es el runtime (MLX solo en Apple Silicon) y no el modelo en si.

## Limitaciones y advertencias

- El modelo esta especializado en Android GUI; su rendimiento fuera de tareas de automatizacion basada en capturas de pantalla no esta documentado.
- No se declaran idiomas soportados: no hay garantia de comportamiento correcto fuera del ingles o de los idiomas de los datos de entrenamiento.
- La generacion de tarjetas y acciones implica riesgo de alucinacion de elementos de interfaz; las acciones JSON deben validarse en produccion antes de ejecutarse sobre un dispositivo real.
- La cuantizacion 4-bit reduce la fidelidad respecto al modelo original (KL ~0.063 en WikiText-2, top-1 86,38%), lo que puede degradar la tasa de exito de tareas en tareas largas; si se necesita mas precision existen variantes 6-bit y 8-bit de Xylolabs.
- La model card de Xylolabs advierte que el recuento de parametros sin verificar no debe usarse para calibrar memoria.
- No se ha publicado tasa de exito de tareas AndroidWorld en la informacion disponible; la precision end-to-end del agente queda sin validar aqui.
- Licencia MIT en esta variante; para otros artefactos de la familia Sico-GUI conviene verificar la licencia en su ficha original.
- Despliegue limitado a Apple Silicon (MLX); no hay pesos GGUF ni integracion con motores CUDA listos para usar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Variantes de cuantizacion: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-3bit - https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-6bit - https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-8bit
- Guia de ejecucion del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/sico-gui-0.8b-mlx-4bit/
- Repo mlx-vlm de Neywa-Labs: https://github.com/Neywa-Labs/mlx-vlm
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Coleccion Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Codigo del harness: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Repo Sico: https://github.com/microsoft/Sico
- Publicacion de Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
