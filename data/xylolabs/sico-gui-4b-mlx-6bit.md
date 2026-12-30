# Xylolabs/Sico-GUI-4B-MLX-6bit

## Resumen
Sico-GUI-4B-MLX-6bit es una cuantizacion en 6 bits en formato MLX del modelo multimodal microsoft/Sico-GUI-4B, publicada por Xylolabs. El modelo original es un agente GUI para Android desarrollado por Microsoft Research dentro del proyecto Sico, que observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) en formato JSON con etiquetas XML. El modelo base esta fine-tuneado a partir de Qwen/Qwen3.5-4B sobre siete rondas de co-evolucion datos-modelo.

La relevancia de esta version concreta es practica: permite ejecutar el agente de 4B y su codificador visual en Apple Silicon con un peso de 4,1 GB, manteniendo una fidelidad respecto al modelo BF16 superior al 96% en top-1 en las metricas publicadas. La cuantizacion 6 bits esta pensada para desarrolladores que quieren probar o desplegar el agente GUI en portatiles Mac sin GPU dedicada, a cambio de una perdida pequena de precision frente al 8 bits.

La ficha describe tanto la cuantizacion como el modelo base, ya que la mayoria de las especificaciones funcionales (contexto, arquitectura, licencia) proceden de la model card del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador multimodal (imagen + texto -> texto), fine-tune de Qwen/Qwen3.5-4B |
| Parametros totales | 4B (segun model card del modelo base; recuento de parametros sin verificar en la cuantizacion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | MLX 6 bits (pesos cuantizados con OBS; el codificador visual permanece en BF16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), fichero unico `model-00001-of-00001.safetensors` |

## Arquitectura y entrenamiento
El modelo base es un transformer decodificador multimodal imagen+texto->texto de 4B parametros, derivado de Qwen/Qwen3.5-4B. Recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de los pasos previos, y como salida genera un bloque de razonamiento y un resumen de paso seguidos de un bloque de llamada a herramienta con una accion JSON etiquetada en XML. Microsoft lo entreno entre octubre y noviembre de 2026 en 8 GPUs NVIDIA H20 durante 3,4 dias totales repartidos en siete rondas de un bucle de co-evolucion datos-modelo, en el que las interacciones del propio agente generan la siguiente iteracion de datos.

La cuantizacion de esta ficha, realizada por Xylolabs, aplica cuantizacion OBS (con criterio tipo SVD/optimizacion por observador, segun el nombre del repositorio de herramienta) a los pesos del transformer decodificador y mantiene el codificador visual en BF16. Se midio la fidelidad des-cuantizando los pesos MLX al modelo PyTorch original y comparando contra BF16 en H200 sobre WikiText-2, chat en texto plano y datos held-out: la variante 6 bits obtiene KL de 0,004768, top-1 del 96,45% en WikiText-2, KL de 0,005332 en chat y KL de 0,004465, top-1 del 96,33% en held-out. Como referencia, la variante 3 bits cae a KL 0,114312 y top-1 84,54%, mientras que la 8 bits alcanza KL 0,001266 y top-1 98,14%.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de una captura de pantalla y la instruccion del usuario.
- Especificacion de acciones GUI estructuradas: tap, type, scroll, navigate y answer, emitidas como JSON etiquetado con XML.
- Razonamiento en varios pasos con ventana de contexto de 262.144 tokens, suficiente para encadenar historiales largos de interaccion.
- Uso como agente controlador de Android de extremo a extremo, incluyendo resumen de pasos previos como entrada.
- Soporte de tool calling orientado a herramientas de control de dispositivo (formato de bloque XML + JSON).
- Capacidad de grounding visual sobre la captura de pantalla actual.
- No se ha publicado informacion sobre capacidades multilingues, audio o generacion de codigo generalista en la informacion disponible.

## Casos de uso

- Automatizacion de pruebas end-to-end en Android: el agente recibe la captura de pantalla de un dispositivo e instrucciones en texto, y emite taps y scrolls que un arnes convierte en eventos de entrada, reduciendo el mantenimiento de scripts de UI.
- Asistentes personales en movil: ejecutar tareas como rellenar formularios, cambiar ajustes o responderte avisos, gestionando el historial de pasos en la ventana de 262.144 tokens sin truncar.
- Extraccion de informacion de aplicaciones: leer una pantalla y responder con `answer`, util para tareas de Q&A sobre contenido visible.
- Navegacion y automatizacion de compras o reservas: el modelo decide secuencias de `navigate`, `tap` y `type` para completar flujos iterativos y puede resumir el estado tras cada paso.
- Investigacion en agentes GUI: evaluar politicas de control sobre Android con un checkpoint ligero de 4B y seguir la evolucion de la familia 0.8B/2B/4B/9B publicada por Microsoft.
- Desarrollo en portatiles Apple Silicon: prototipar el agente localmente con `mlx-lm` o `mlx-vlm` en un Mac con 8-16 GB de memoria unificada, sin GPU NVIDIA, gracias a la cuantizacion 6 bits que deja el peso en 4,1 GB.
- Integracion en harnesses propios: al emitir un bloque de tool-call XML/JSON consistente, el modelo encaja directamente en el harness oficial de `microsoft/Sico` o en orquestadores personalizados.

## Benchmarks y rendimiento
Los unicos benchmarks publicados en la informacion disponible son de fidelidad de la cuantizacion respecto al modelo BF16, medidos en H200 tras des-cuantizar los pesos MLX a PyTorch:

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat texto plano KL | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 6bit | 4,08 GB | 0,004768 | 96,45% | 0,005332 | 0,004465 | 96,33% |
| Xylolabs MLX 3-bit | 2,93 GB | 0,114312 | 84,54% | 0,137352 | 0,104636 | 85,06% |
| Xylolabs MLX 4-bit | 3,25 GB | 0,040179 | 90,58% | 0,050589 | 0,036278 | 91,25% |
| Xylolabs MLX 8-bit | 5,14 GB | 0,001266 | 98,14% | 0,001242 | 0,001087 | 98,24% |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, tasas de exito de tareas GUI, etc.) en la informacion disponible. La model card remite a `BENCHMARKS.md` para comparativas completas.

## Requisitos de hardware

- Tamanos de peso: 4,1 GB en 6 bits; 5,14 GB en 8 bits; 3,25 GB en 4 bits; 2,93 GB en 3 bits. La VRAM/memoria unificada real en inferencia sera superior por la cache KV del contexto, que con 262.144 tokens puede ser sustancial.
- Entorno de ejecucion: el formato es MLX, por lo que la ejecucion nativa se hace en Apple Silicon (series M). No hay pesos GGUF publicados para llama.cpp en esta cuantizacion, aunque la familia base expone otras variantes MLX.
- Recomendacion practica para Apple Silicon: Mac con 8-16 GB de memoria unificada para tareas con contexto moderado; Mac de 32 GB o superior si se usa el contexto largo.
- Codificador visual en BF16: anade unos cientos de MB adicionales al presupuesto de memoria respecto al transformer.
- Opciones de despliegue: `mlx-lm` (texto) y `mlx-vlm` (multimodal) segun la model card; vLLM, TGI y Ollama no estan soportados con pesos MLX.
- No hay latencias ni throughputs publicados en la informacion disponible.
- Para reproducir la evaluacion de fidelidad se usaron GPUs NVIDIA H200, pero no son necesarias para inferencia con MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-4B-MLX-6bit | 4B | 262.144 | MLX 6 bits | MIT | Apple Silicon (MLX) | Hugging Face, 340 descargas |
| Xylolabs/Sico-GUI-4B-MLX-8bit | 4B | 262.144 | MLX 8 bits | MIT | Apple Silicon (MLX) | Hugging Face |
| Xylolabs/Sico-GUI-4B-MLX-4bit | 4B | 262.144 | MLX 4 bits | MIT | Apple Silicon (MLX) | Hugging Face |
| microsoft/Sico-GUI-4B | 4B | 262.144 | BF16 original | MIT | GPU NVIDIA y otros frameworks | Hugging Face |
| microsoft/Sico-GUI-2B / 0.8B / 9B | 0.8B - 9B | no disponible en ficha | BF16 original | MIT | GPU NVIDIA y otros | Hugging Face |

La comparativa con modelos GUI externos de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta disenado para Android; no esta documentado soporte para iOS, escritorio o web.
- La model card no documenta sesgos demograficos, de idioma ni de contenido, por lo que no se puede evaluar su alcance.
- Riesgo de alucinacion: como todo LLM de 4B, puede emitir acciones sobre elementos no presentes en la captura o inventar datos de la pantalla, especialmente con capturas de baja resolucion o interfaces no vistas en entrenamiento.
- Idiomas soportados: no disponible, asi que la calidad fuera de ingles no esta verificada.
- La cuantizacion 6 bits introduce perdida de precision medible (KL 0,004768 en WikiText-2, top-1 96,45%); en tareas sensibles al formato JSON/XML estricto conviene validar las salidas en produccion.
- La licencia es MIT, permisiva para uso comercial, pero recae sobre el modelo original; Xylolabs ha redistribuido los pesos cuantizados tambien bajo MIT.
- Existe historial de cambios relevante: el 2026-12-22 se corrigieron los nombres de tensores de vision en `model-00001-of-00001.safetensors`; descargas anteriores a esa fecha estan afectadas y deben repetirse.
- El recuento de parametros esta sin verificar en el repositorio y no debe usarse para inferir tamano de pesos o VRAM.
- No hay benchmarks de tasas de exito de tareas GUI publicados en la informacion disponible, por lo que el uso en produccion requiere validacion propia.
- En distribucion o investigacion conviene fijar la revision `4761338ce00b` del modelo base para reproducibilidad, como ya hace la cuantizacion.

## Enlaces

- Modelo cuantizado: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-6bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Variantes cuantizadas de Xylolabs: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-3bit , https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-4bit , https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-8bit
- Familia Sico-GUI: https://huggingface.co/microsoft/Sico-GUI-0.8B , https://huggingface.co/microsoft/Sico-GUI-2B , https://huggingface.co/microsoft/Sico-GUI-9B
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-4b-mlx-6bit/
- `mlx-vlm`: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Modelo base de Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
