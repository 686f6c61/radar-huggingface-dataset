# Sealresearch/ocellus

## Resumen

Ocellus es un modelo de 0,86 mil millones de parametros desarrollado por Seal Research, especializado en computer use y GUI grounding: localiza elementos en una pantalla y opera raton y teclado. Se trata de un fine-tuning de Hcompany/Holo-3.1-0.8B, un modelo base de tipo image-text-to-text, adaptado para tareas de interaccion con interfaces graficas y agentes de navegador.

Su relevancia reside en que se distribuye como un binario autonomo (379 MB de pesos cuantizados, sin necesidad de Python, PyTorch ni CUDA toolkit) que se ejecuta sobre GPU NVIDIA, con una latencia de aproximadamente 3 ms por consulta sobre una RTX 5070 una vez leida la pantalla. Ademas expone un servidor MCP con tres herramientas (`look`, `find` y `do`) para integrarse en agentes basados en Claude, GPT u otros modelos.

La arquitectura del modelo base es de tipo image-text-to-text con atencion lineal (flash-linear-attention en la implementacion PyTorch), y el contexto de pantalla se procesa hasta 1920 x 1080 a resolucion completa. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Image-text-to-text sobre base Hcompany/Holo-3.1-0.8B (atencion lineal, segun la implementacion PyTorch) |
| Parametros totales | 0,86 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos cuantizados en `model.bin` (379 MB); pesos completos en safetensors en `pytorch/` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.bin` (binario propio cuantizado), safetensors (en `pytorch/`), `words.pt` (tabla de palabras) |

## Arquitectura y entrenamiento

Ocellus parte de Hcompany/Holo-3.1-0.8B como modelo base y se obtiene mediante fine-tuning sobre datos de GUI grounding y computer use: Aria-UI/Aria-UI_Data, ServiceNow/GroundCUA y OS-Copilot/OS-Atlas-data. El modelo no genera coordenadas de forma directa: apunta a una celda de 16 x 16 pixeles, estima el tamano del elemento objetivo o indica que el elemento no esta en pantalla.

El pipeline de inferencia lee la pantalla una sola vez (hasta 1920 x 1080), omite zonas de color uniforme y mantiene en la GPU las activaciones de cada capa, de modo que cada consulta posterior parte de esa memoria y cuesta milisegundos. Cuando la confianza es inferior al 25 %, el sistema vuelve a mirar una region ampliada ya leida previamente y no hace clic. En Windows, ademas, consulta los nombres de accesibilidad del sistema para controles (incluidos botones solo con icono) y combina ambas respuestas eligiendo la mas segura; esta opcion se desactiva con `OCELLUS_NAMES=0`. La conversion de una frase en pasos se realiza con un etiquetador pequeno de 1,2 millones de parametros, no con un modelo de lenguaje. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni si se aplico RLHF o DPO.

## Capacidades

- GUI grounding: localiza elementos en pantalla a partir de una descripcion en lenguaje natural y devuelve su posicion, su tamano estimado o la indicacion de que no esta presente.
- Computer use: ejecuta acciones de raton y teclado (clic, escritura, pulsaciones, desplazamiento, arrastre, apertura de programas y paginas web) mediante listas de pasos.
- Calibracion de confianza: cada respuesta incluye un grado de certeza y una probabilidad de que el elemento no exista; por debajo del 25 % no ejecuta clic.
- Relectura adaptativa: amplia y revisa regiones de la pantalla cuando la confianza es baja.
- Integracion con el sistema de accesibilidad de Windows para leer nombres de controles.
- Servidor MCP sobre stdio con las herramientas `look` (captura de pantalla o de una region a maxima nitidez), `find` (localizacion, con consultas multiples simultaneas) y `do` (ejecucion de pasos con espera entre ellos y parada al primer fallo).
- Modo de linea de comandos con peticiones JSON por linea (`look`, `do`, `find`, `plan`, `stop`).
- Modo `--dry` para recorrer los pasos sin tocar el sistema, y parada inmediata al pulsar Escape o mover el raton manualmente.
- No dispone de capacidades de generacion de texto libre, razonamiento general ni planificacion autonoma: la planificacion se delega en un agente externo.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Automatizacion de tareas de navegador: un agente externo planifica y Ocellus localiza y ejecuta los clics sobre la interfaz, por ejemplo para buscar un producto y anadirlo al carrito en una tienda web, aprovechando la latencia de milisegundos por consulta tras la lectura inicial de pantalla.
- Agentes de escritorio con MCP: integracion en Claude Code u otros clientes MCP mediante `ocellus mcp`, de modo que el modelo de lenguaje decide el plan y Ocellus aporta las herramientas `look`, `find` y `do` sobre la interfaz real.
- Pruebas de interfaz asistidas: el modo `--dry` permite recorrer una secuencia de pasos sin ejecutar acciones, util para validar que los elementos esperados se localizan antes de lanzar la automatizacion.
- Asistencia a la accesibilidad: la consulta de nombres de controles de Windows y la localizacion por descripcion permiten construir utilidades que identifican botones solo con icono o campos de formulario a partir de una frase.
- Ejecucion local en estaciones de trabajo con GPU NVIDIA: al distribuirse como un ejecutable y un unico archivo de modelo de 379 MB, puede desplegarse en equipos Windows 11 o Linux con RTX serie 30 o superior sin instalar Python ni CUDA toolkit.
- Automatizacion de aplicaciones de escritorio: apertura de programas, menus y cuadros de dialogo mediante listas de pasos con espera de la pantalla entre acciones y parada al primer paso fallido.
- Control por voz o por eventos externos: el protocolo JSON por linea admite peticiones `look` bajo demanda, por ejemplo al detectar que alguien empieza a hablar, para tener la pantalla ya leida.

## Benchmarks y rendimiento

Evaluacion realizada por el propio autor sobre 2.579 tareas construidas a partir de capturas y etiquetas de ScreenSpot-v2 (sin telefonos), WebClick y WaveUI, recortadas a tamanos de pantalla habituales entre 1024 x 768 y 1512 x 982. Una tarea se considera correcta si el clic cae dentro de la caja etiquetada; no hacer clic cuenta como fallo.

| Modelo | Total (2.579) | ScreenSpot-v2 | WebClick | WaveUI | Clics erroneos |
|---|---:|---:|---:|---:|---:|
| Ocellus | 83,0 % | 85,2 % | 82,6 % | 80,1 % | 12,9 % |
| Dexter-1 0.8B (pesos en un motor propio que mira mas de cerca antes de hacer clic) | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada incluye una fila comparativa con Dexter-1 0.8B que aparece truncada, por lo que no se dispone de sus cifras. No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los pesos cuantizados ocupan 379 MB en disco y el modelo mantiene en la GPU las activaciones de la pantalla leida, por lo que el consumo real depende de la resolucion de captura (hasta 1920 x 1080).
- GPU recomendadas: NVIDIA RTX serie 30 o superior con drivers estandar. Probado en Windows 11 con RTX 5070 y en Linux con RTX 5080.
- Cabe en GPU de consumo: si, en tarjetas de la serie RTX 30 en adelante.
- Opciones de despliegue: ejecutable `ocellus.exe` (Windows) o binario compilado con `cargo build --release` en `engine/` (Linux, X11; probado en Xvfb con Chromium), servidor MCP sobre stdio, modo linea de comandos con JSON por linea, y uso en PyTorch desde `pytorch/` con safetensors (no carga mediante `AutoModel`).
- Latencia y throughput: aproximadamente 3 ms por consulta tras la lectura inicial de pantalla en una RTX 5070. El modelo se carga en la primera llamada y se descarga de la GPU tras diez minutos sin peticiones. El comando `ocellus bench` mide la velocidad en la tarjeta del usuario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ocellus | 0,86 B | No disponible (pantalla hasta 1920 x 1080) | 83,0 % en 2.579 tareas de grounding (evaluacion propia) | Apache 2.0 | Hugging Face, GitHub, binario Windows y Linux |
| Dexter-1 0.8B | 0,8 B | No disponible | No disponible (fila truncada en la informacion) | No disponible | No disponible |
| Hcompany/Holo-3.1-0.8B (modelo base) | 0,8 B | No disponible | No disponible | No disponible | Hugging Face |

No se dispone en la informacion proporcionada de datos suficientes para comparar con otras alternativas de grounding de interfaz.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no se documenta comportamiento en otros idiomas.
- No es un modelo de proposito general: no genera texto libre ni planifica; la conversion de frases en pasos usa un etiquetador de 1,2 millones de parametros y cualquier tarea que requiera plan se delega en un agente externo.
- El ejecutable de Windows no esta firmado, por lo que el sistema puede mostrar advertencias; el autor publica el checksum en `SHA256SUMS` y el codigo fuente en `engine/`.
- La evaluacion ha sido realizada por el propio autor en su propio entorno, y el propio autor advierte de que las notas indican donde las cifras favorecen a Ocellus.
- Los resultados de grounding dependen de la resolucion de pantalla; la evaluacion se limita a tamanos entre 1024 x 768 y 1512 x 982 y excluye telefonos.
- La relectura de regiones ampliadas y la consulta de nombres de accesibilidad en Windows introducen comportamiento especifico de plataforma que puede afectar a la reproducibilidad de los resultados.
- En Linux el soporte se limita a X11 (probado en Xvfb con Chromium); no se documenta Wayland.
- La implementacion en PyTorch es lenta sin flash-linear-attention y esta pensada para lectura y modificacion del modelo, no para produccion.
- No se han publicado datos sobre sesgos, tasas de alucinacion en grounding ni comportamiento fuera de las interfaces evaluadas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets de entrenamiento pueden tener condiciones adicionales no detalladas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Sealresearch/ocellus
- GitHub: https://github.com/sealresearch/ocellus
- Releases (binario Linux): https://github.com/sealresearch/ocellus/releases/latest
- Web del autor: https://seal.computer
- Modelo base: Hcompany/Holo-3.1-0.8B
- Dataset ScreenSpot-v2: https://huggingface.co/datasets/lmms-lab/ScreenSpot-v2
- Dataset WebClick: https://huggingface.co/datasets/Hcompany/WebClick
- Dataset WaveUI: https://huggingface.co/datasets/agentsea/wave-ui-25k
- Dataset Aria-UI_Data: Aria-UI/Aria-UI_Data
- Dataset GroundCUA: ServiceNow/GroundCUA
- Dataset OS-Atlas-data: OS-Copilot/OS-Atlas-data
