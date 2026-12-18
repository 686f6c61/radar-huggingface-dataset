# Sealresearch/ocellus

## Resumen

Ocellus es un modelo de visión-lenguaje especializado en "computer use" y "GUI grounding": localiza elementos en la pantalla (botones, campos de texto, enlaces) y devuelve su posición para que un agente pueda hacer clic o escribir. Lo desarrolla Seal Research (seal.computer) y se publica como un fine-tune de Hcompany/Holo-3.1-0.8B, con 0,86 mil millones de parámetros y licencia Apache 2.0. El objetivo es ofrecer "manos" ligeras a agentes de IA (Claude, GPT u otros) mediante un servidor MCP con tres herramientas: `look`, `find` y `do`.

Su relevancia práctica está en el despliegue local: se distribuye como un binario nativo (`ocellus.exe`, 2 MB) más un archivo de pesos cuantizado (`model.bin`, 379 MB), sin necesidad de Python, PyTorch ni CUDA toolkit, y funciona en GPUs NVIDIA RTX 30 o superiores. Según el autor, lee la pantalla una vez (hasta 1920 x 1080) y responde cada consulta en unos 3 ms en una RTX 5070, con capacidad de abstenerse cuando la confianza es baja.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Hcompany/Holo-3.1-0.8B; usa capas con atención linear según la model card) |
| Parámetros totales | 0,86 mil millones (0.86B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | pesos cuantizados en `model.bin` (379 MB); cuantización concreta no disponible; pesos completos en safetensors en `pytorch/` |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.bin` (binario propio cuantizado) y safetensors en `pytorch/` |

## Arquitectura y entrenamiento

Ocellus es un fine-tune de Hcompany/Holo-3.1-0.8B, un modelo de 0,86B parámetros con pipeline `image-text-to-text`. La model card indica que la versión en PyTorch es lenta sin `flash-linear-attention`, lo que sugiere el uso de capas de atención linear en el modelo base; la arquitectura exacta no se detalla. El entrenamiento de ajuste fino utilizó los datasets Aria-UI/Aria-UI_Data, ServiceNow/GroundCUA y OS-Copilot/OS-Atlas-data, orientados a grounding de interfaces gráficas. No se indica el número de tokens de entrenamiento ni si hubo RLHF o DPO.

La innovación principal es el pipeline de inferencia: la pantalla se procesa una sola vez a resolución completa (hasta 1920 x 1080), descartando regiones de color uniforme, y las representaciones por capa se mantienen en la GPU. Cada consulta parte de esa memoria, por lo que cuesta milisegundos. La red no genera coordenadas arbitrarias: apunta a una celda de 16 x 16 píxeles, estima el tamaño del elemento o indica "no está en esta pantalla". Si la confianza baja del 25%, vuelve a mirar una región ampliada previamente leída y no hace clic. En Windows consulta además los nombres de accesibilidad de los controles del sistema y combina ambas respuestas. La conversión de una frase en pasos la realiza un etiquetador de 1,2 millones de parámetros, no un modelo de lenguaje.

## Capacidades

- Localización de elementos en pantalla (GUI grounding) a partir de una descripción en lenguaje natural.
- Detección de ausencia: indica explícitamente que un elemento no está en la pantalla, con probabilidad asociada.
- Estimación de confianza por respuesta y umbral de abstención (no hace clic por debajo del 25%).
- Ejecución de acciones de ratón y teclado: clic, escritura, teclas, desplazamiento, arrastre, apertura de programas y páginas web.
- Servidor MCP sobre stdio con las herramientas `look`, `find` y `do`, compatible con cualquier cliente MCP (Claude Code, etc.).
- Interfaz de línea de comandos con modo `--dry` (planificar sin ejecutar) y modo interactivo por líneas JSON.
- Lectura de la pantalla una vez y reutilización de la memoria visual para consultas sucesivas.
- Integración con los nombres de accesibilidad de controles en Windows (`OCELLUS_NAMES=0` para desactivarla).
- Capacidad de parada por el usuario: mantener Escape o mover el ratón a mano detiene la ejecución.
- No dispone de planificación autónoma: requiere un agente externo para tareas de varios pasos.

## Casos de uso

- Automatización de navegador para agentes: un agente (Claude, GPT, Codex) recibe la pantalla mediante `look` y delega en `find` y `do` la localización y el clic; es adecuado porque el modelo resuelve el grounding en milisegundos y el agente conserva la planificación.
- Rellenado de formularios y flujos repetitivos de escritorio: con `ocellus "open a new tab, go to youtube and search for lofi beats"` se ejecutan secuencias de pasos sobre aplicaciones Windows; encaja por su ejecución local sin dependencias de Python.
- Pruebas de interfaz y QA automatizado: el modo `--dry` permite recorrer los pasos sin tocar nada y verificar que los elementos existen y dónde están, útil en pipelines de validación de builds.
- Asistencia a personas con movilidad reducida: control por voz o por instrucciones en lenguaje natural sobre el escritorio, con la ventaja de que el modelo se abstiene cuando no está seguro en lugar de hacer clic a ciegas.
- Automatización de compras o tareas web de bajo riesgo: por ejemplo, "busca el portátil más barato con 16 GB y añádelo al carrito" mediante un agente MCP; el modelo localiza cada control y el agente decide el plan.
- Agentes de escritorio en entornos sin Python ni CUDA toolkit: el binario nativo y el archivo `model.bin` permiten desplegar en máquinas Windows con RTX 30 o superior sin instalar el stack de PyTorch.
- Investigación sobre grounding de GUI: los pesos safetensors en `pytorch/` permiten leer y modificar la red para experimentos de visión-lenguaje.

## Benchmarks y rendimiento

Evaluación propia del autor sobre 2.579 tareas construidas a partir de capturas y etiquetas de ScreenSpot-v2 (sin teléfonos), WebClick y WaveUI, recortadas a tamaños de pantalla de 1024 x 768 a 1512 x 982. Una tarea se considera correcta si el clic cae en la caja etiquetada; no hacer clic cuenta como fallo.

| Modelo | Total (2.579) | ScreenSpot-v2 | WebClick | WaveUI | Clics erróneos |
|---|---:|---:|---:|---:|---:|
| Ocellus | 83,0% | 85,2% | 82,6% | 80,1% | 12,9% |
| Dexter-1 0.8B (motor propio del autor con zoom previo) | 76,6% | 75,3% | 78,1% | 72,5% | 18,2% |
| Dexter-1 0.8B (servidor oficial) | 64,1% | no disponible | no disponible | no disponible | no disponible |

Advertencia del autor: estos resultados no son comparables con las puntuaciones publicadas de ScreenSpot-v2 o WebClick, porque las imágenes se recortan de forma distinta y se excluyen los teléfonos. Además, la mitad de las tareas se usó para analizar errores durante el diseño del entrenamiento. El autor también señala que las notas de evaluación indican dónde los números favorecen a Ocellus. No hay datos de latencia más allá de los "unos 3 ms por consulta" declarados en una RTX 5070.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el archivo de pesos cuantizado ocupa 379 MB y el modelo tiene 0,86B parámetros, por lo que cabe holgadamente en GPUs consumer.
- GPU recomendadas: NVIDIA RTX 30 series o superior. Probado en Windows 11 con RTX 5070 y en Linux con RTX 5080.
- Cabe en GPU consumer: sí, en cualquier RTX 30/40/50 con driver estándar.
- Despliegue: binario nativo `ocellus.exe` (Windows) o compilación con `cargo build --release` en `engine/` (Linux, X11, probado en Xvfb con Chromium); servidor MCP por stdio (`ocellus mcp`); modo interactivo por líneas JSON; pesos en PyTorch (safetensors) para lectura y modificación, sin soporte de `AutoModel`.
- Latencia y throughput: aproximadamente 3 ms por consulta tras la lectura inicial de la pantalla en una RTX 5070. El modelo se carga en la primera llamada y libera la GPU tras diez minutos sin uso.
- El binario de Windows no está firmado; se ofrece `SHA256SUMS` para verificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (evaluación del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ocellus | 0,86B | no disponible | 83,0% en 2.579 tareas; 12,9% clics erróneos | Apache 2.0 | Hugging Face (binario + pesos + PyTorch) |
| Dexter-1 0.8B (motor propio con zoom) | 0,8B | no disponible | 76,6%; 18,2% clics erróneos | no disponible | no disponible en la información proporcionada |
| Dexter-1 0.8B (servidor oficial) | 0,8B | no disponible | 64,1% | no disponible | no disponible en la información proporcionada |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- No planifica tareas: la conversión de frases en pasos usa un etiquetador de 1,2M parámetros y cualquier tarea compleja requiere un agente externo.
- Los benchmarks son autoinformados por el autor, con recortes de imagen propios y la mitad de las tareas usada para analizar errores durante el diseño; no son comparables con puntuaciones publicadas de ScreenSpot-v2 o WebClick.
- Tasa de clics erróneos del 12,9% en la evaluación propia; el umbral de abstención del 25% reduce pero no elimina el riesgo de acciones incorrectas.
- En Linux no hay binario listo: requiere compilar con Cargo y funciona sobre X11 (probado en Xvfb con Chromium).
- El binario de Windows no está firmado, por lo que el sistema puede mostrar advertencias.
- La versión en PyTorch es lenta sin `flash-linear-attention` y no carga mediante `AutoModel`.
- Al ser un fine-tune de un modelo de 0,86B, la precisión en pantallas muy densas o con elementos visualmente ambiguos puede degradarse; el autor recomienda usar un agente para cualquier tarea que requiera planificación.
- Riesgo de alucinación no cuantificado en la información disponible; el mecanismo de "no está en esta pantalla" y la confianza por respuesta mitigan parcialmente este riesgo.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (Aria-UI_Data, GroundCUA, OS-Atlas-data) y del modelo base Holo-3.1-0.8B antes de un despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Sealresearch/ocellus
- Web del autor: https://seal.computer
- Dataset ScreenSpot-v2: https://huggingface.co/datasets/lmms-lab/ScreenSpot-v2
- Dataset WebClick: https://huggingface.co/datasets/Hcompany/WebClick
- Dataset WaveUI: https://huggingface.co/datasets/agentsea/wave-ui-25k
- Modelo base: https://huggingface.co/Hcompany/Holo-3.1-0.8B
- Datasets de entrenamiento citados: Aria-UI/Aria-UI_Data, ServiceNow/GroundCUA, OS-Copilot/OS-Atlas-data (enlaces directos no disponibles en la información proporcionada)
