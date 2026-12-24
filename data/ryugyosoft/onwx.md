# ryugyosoft/onwx

## Resumen

onwx es una aplicación y motor de inferencia de código abierto, desarrollado por ryugyosoft, que ejecuta modelos de lenguaje de gran tamano exclusivamente sobre la NPU XDNA2 de los procesadores AMD Ryzen AI. No es un modelo de pesos en sí, sino un runtime con pesos y programas NPU precompilados por modelo, de modo que el usuario no tiene que compilar nada en su PC. Incluye un servidor con API compatible con OpenAI, una interfaz de chat en navegador y una aplicación de bandeja del sistema para descargar y cambiar modelos.

Su relevancia actual está en la aceleración de la fase de prellenado (lectura del prompt) y en la generación con decodificación especulativa (MTP). Según las mediciones publicadas por el autor frente a FastFlowLM 1.0.15 en un Ryzen AI Max+ 395, onwx alcanza entre 1.021 y 1.264 tokens/s de prellenado en Qwen3.5 9B (2,3 a 2,7 veces más rápido que FLM) y entre 9,3 y 15,2 tokens/s de generación con MTP activo. El repositorio de Hugging Face ocupa 0,0 GB y contiene la aplicación y los instaladores, no los pesos de los modelos.

El proyecto está etiquetado con los idiomas ja y en y licencia Apache 2.0. Su hermana para NPU de Intel Core Ultra es onw, con modelos y programas NPU incompatibles entre sí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica como modelo único: motor de inferencia para NPU XDNA2 (AMD Ryzen AI) que ejecuta modelos de terceros (Qwen3.5 9B, Qwen4 35B-A3B, Qwen3.5 4B, Ternary Bonsai, llm-jp, Qwen3.6, Inkling) con capas DeltaNet, atención y LM head en NPU |
| Parametros totales | No disponible (depende del modelo cargado; se citan modelos de 9B y de 35B-A3B) |
| Parametros activos | No disponible de forma general; Qwen4 35B-A3B activa aproximadamente 3B por token según el autor |
| Longitud de contexto | Hasta 32K tokens en las pruebas publicadas (1K a 32K) |
| Tipos de cuantizacion | No disponible (el nombre "Qwen4 35B-A3B" en las gráficas sugiere un modelo con cuantización, pero no se detalla el esquema) |
| Idiomas soportados | Japones e ingles (según las etiquetas del repositorio; los modelos cargados pueden tener otros idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible; programas NPU precompilados por modelo, descargados por la aplicación |

## Arquitectura y entrenamiento

onwx no entrena modelos propios: es un motor de inferencia que traslada a la NPU XDNA2 toda la computación de un token, desde el producto matricial hasta las capas DeltaNet, la atención y el LM head. La CPU solo realiza la búsqueda en vocabulario y la selección del siguiente token. Los programas NPU se generan y compilan por modelo y se distribuyen ya compilados, lo que elimina la espera de compilación en la máquina del usuario.

El motor implementa decodificación especulativa mediante MTP (multi-token prediction), activada por defecto tanto en el chat como en la API y desactivable con la variable de entorno  El autor explica que el MTP prepara una predilección de los últimos 128 tokens del prompt, lo que penaliza ligeramente el prellenado en prompts cortos: con MTP desactivado, la lectura de 1K tokens de Qwen3.5 9B mejora algo más del 10 %, y en 4K o más entre el 1 % y el 4 %. En la versión 2.1.1 se corrigió una regresión de la 2.1.0 que hacía un 30 % más lento el prellenado con 1K tokens cuando el MTP estaba desactivado. No hay datos sobre entrenamiento (número de tokens, composición del dataset, RLHF/DPO) porque el artefacto publicado no es un modelo entrenado.

## Capacidades

- Generación de texto y razonamiento a través de los LLM que ejecuta (Qwen3.5, Qwen4, llm-jp y otros listados), siempre que exista el programa NPU correspondiente.
- Ejecución íntegra de la matriz y la atención en la NPU XDNA2; la CPU se limita al lookup de tokens y a la selección del siguiente token.
- Decodificación especulativa MTP activada por defecto, tanto en la interfaz de chat como en la API.
- Servidor de API compatible con OpenAI para integrarlo en clientes y pipelines existentes.
- Interfaz de chat en navegador y aplicación de bandeja del sistema con descarga, cambio de modelo y ajustes.
- Actualización en un clic desde la bandeja o la ventana de la aplicación cuando hay nueva versión.
- Multilingüe según el modelo cargado; el repositorio declara japones e ingles.
- Funciona en Windows 11 y en Ubuntu (26.04, calificado como experimental).
- Soporte de agentes, tool calling, visión o modo de razonamiento: no disponible en la información proporcionada.

## Casos de uso

- Asistente local con privacidad total: el modelo corre sobre la NPU de un portátil con Ryzen AI 300 o Ryzen AI Max, sin enviar prompts a la nube y sin consumir tiempo de GPU dedicada. Es adecuado porque toda la inferencia por token ocurre en la NPU, aunque el cálculo sigue siendo local sin requisitos de servidor.
- Procesamiento de documentos largos: con una ventana de hasta 32K tokens y un prellenado de más de 1.000 tokens/s en Qwen3.5 9B en Windows, se pueden resumir contratos, informes o artículos sin esperar decenas de segundos al primer token (el autor mide 30 s frente a 71 s de FLM para 32K).
- Integración con herramientas existentes mediante la API compatible con OpenAI: aplicaciones, frameworks de agentes o clientes de chat que hablan el protocolo de OpenAI pueden apuntar al servidor local de onwx sin cambios de código.
- Chat interactivo en escritorio: la interfaz web y la aplicación de bandeja permiten cambiar de modelo y descargarlos sin compilaciones, adecuado para desarrolladores que quieren probar varios LLM en la misma máquina.
- Evaluación y prototipado de modelos sobre NPU: el autor publica cifras para Qwen3.5 9B, Qwen4 35B-A3B, Qwen3.5 4B, Ternary Bonsai, llm-jp, Qwen3.6 e Inkling, lo que permite comparar el rendimiento de distintos modelos en un hardware concreto.
- Automatización de cargas sensibles a la latencia de prellenado: el prellenado es la ventaja principal del motor, por lo que resulta más apropiado para casos con prompts largos y pocas respuestas (clasificación, extracción de datos, resumen) que para generación muy larga.
- Portátiles sin GPU dedicada: al usar la NPU de la APU, libera la GPU integrada y evita competir con otras aplicaciones gráficas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Sí hay mediciones de velocidad del autor frente a FastFlowLM 1.0.15 en un Ryzen AI Max+ 395, en PCs separados para Windows y Ubuntu 26.04, con prompts de 1K a 32K tokens y 32 tokens generados a temperatura 0.

| Metrica | Modelo | onwx 2.1.1 | FLM 1.0.15 | Comentario |
|---|---|---|---|---|
| Prellenado, 1K–32K (tok/s), Windows | Qwen3.5 9B | 1.048 / 1.181 / 1.264 / 1.225 / 1.138 / 1.021 | 429 / 462 / 474 / 474 / 467 / 438 | 2,3 a 2,7 veces más rápido |
| Prellenado, 1K–32K (tok/s), Ubuntu | Qwen3.5 9B | 1.036 / 1.167 / 1.290 / 1.242 / 1.149 / 1.029 | 398 / 431 / 452 / 456 / 453 / 425 | 2,4 a 2,9 veces más rápido |
| Prellenado, 1K–32K (tok/s), Windows | Qwen4 35B-A3B | 567 / 731 / 719 / 698 / 696 / 712 | 497 / 581 / 533 / 508 / 496 / 479 | 1,1 a 1,5 veces más rápido |
| Prellenado, 1K–32K (tok/s), Ubuntu | Qwen4 35B-A3B | 608 / 782 / 795 / 796 / 804 / 783 | 634 / 749 / 699 / 687 / 683 / 664 | 4 % más lento en 1K, más rápido desde 2K |
| Generación con MTP, 1K–32K (tok/s), Windows | Qwen3.5 9B | 14,1 / 15,2 / 13,2 / 12,3 / 10,7 / 9,3 | 9,2 / 9,0 / 8,9 / 8,5 / 7,8 / 6,7 | Sin MTP: 11,8 / 11,7 / 11,5 / 11,1 / 10,4 / 9,2 |
| Generación con MTP, 1K–32K (tok/s), Ubuntu | Qwen3.5 9B | 14,2 / 15,2 / 13,9 / 12,3 / 11,4 / 9,0 | 9,2 / 9,1 / 8,9 / 8,5 / 7,8 / 6,8 | Sin MTP: 11,8 / 11,7 / 11,5 / 11,1 / 10,4 / 9,2 |
| Generación con MTP, 1K–32K (tok/s), Windows | Qwen4 35B-A3B | 16,2 / 16,1 / 15,0 / 13,8 / 16,6 / 16,1 | 15,0 / 14,9 / 14,6 / 14,4 / 14,3 / 14,1 | Sin MTP: 15,2 / 15,1 / 14,2 / 13,9 / 13,8 / 13,2 |
| Generación con MTP, 1K–32K (tok/s), Ubuntu | Qwen4 35B-A3B | 16,0 / 17,3 / 16,7 / 14,1 / 14,5 / 13,6 | 15,1 / 15,0 / 14,5 / 14,3 / 14,3 / 13,7 | Sin MTP: 15,1 / 15,2 / 14,3 / 14,5 / 13,9 / 13,8 |

Notas del autor: FLM 1.0.15 no dispone de modelo de predilección DFlash para estos dos modelos y genera token a token; onwx en Qwen3.5 9B supera a FLM entre un 29 % y un 37 % incluso sin MTP en Windows. El 9B genera más lento que el Qwen4 35B-A3B porque lee todos los pesos en cada token, mientras el MoE lee unos 3B activos. Para el resto de modelos no hay tablas detalladas en la información disponible, solo la remisión al listado de modelos y al changelog.

## Requisitos de hardware

- Procesador obligatorio: APU AMD con NPU XDNA2, es decir, Ryzen AI 300 (Strix Point, como el Ryzen AI 9 HX 370) o Ryzen AI Max (Strix Halo, como el Ryzen AI Max+ 395). No funciona en GPU ni en NPU de Intel.
- Sistema operativo: Windows 11 con controlador NPU de AMD (verificado con 32.0.203 o posterior) o Ubuntu 26.04 (experimental, con paquetes python3-xrt y libxrt-npu2 del PPA de Lemonade).
- En Linux se requiere el límite de memoria bloqueable por encima de 8 MB (`* - memlock unlimited` en `/etc/security/limits.d/99-npu-memlock.conf`), y en el arranque del sistema debe verse la NPU en el Administrador de tareas.
- Memoria: 16 GB o más; el autor indica unos 8,8 GB usados con Ternary Bonsai 2 27B.
- Espacio en disco: la aplicación ocupa aproximadamente 0 GB (el dato queda truncado en la información: "約 0") y cada modelo se descarga aparte.
- VRAM dedicada: no disponible; no se usa GPU, todo va a la NPU y a la memoria del sistema.
- GPU recomendadas: ninguna; el objetivo es explícitamente la NPU.
- Despliegue: la propia aplicación onwx (Windows mediante `install.ps1` e Ubuntu mediante `install.sh`), con servidor API compatible con OpenAI, chat en navegador y bandeja del sistema. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: prellenado de más de 1.000 tokens/s en Qwen3.5 9B y generación en torno a 9–17 tokens/s según modelo y longitud, con MTP activo.

## Comparativa con modelos similares

| Aspecto | onwx (motor) | FastFlowLM 1.0.15 | onw (hermana para Intel) |
|---|---|---|---|
| Objetivo | NPU XDNA2 de AMD Ryzen AI | NPU XDNA2 de AMD Ryzen AI | NPU de Intel Core Ultra |
| Modelos compatibles | Qwen3.5 9B y 4B, Qwen4 35B-A3B, Qwen3.6, Ternary Bonsai, llm-jp, Inkling | Qwen3.5 9B y Qwen4 35B-A3B, entre otros | Modelos propios, no intercambiables con onwx |
| Prellenado Qwen3.5 9B (1K–32K, Windows) | 1.021 a 1.264 tok/s | 429 a 474 tok/s | No comparable |
| Generación Qwen3.5 9B (Windows) | 9,3 a 15,2 tok/s con MTP | 6,7 a 9,2 tok/s | No comparable |
| Licencia | Apache 2.0 | Por consultar en el proyecto (información no disponible) | Requiere consultar el repositorio onw |
| Distribución | Paquete de Hugging Face con instaladores | Repositorio GitHub | Paquete de Hugging Face |

## Limitaciones y advertencias

- Hardware muy restringido: solo funciona en APU AMD con NPU XDNA2; no sirve en GPU NVIDIA ni en NPU Intel, y los modelos de onw no son compatibles.
- Soporte de Linux experimental (reportado en Ubuntu 26.04) y con dependencia de XRT y ajustes de memlock manuales.
- Ausencia total de datos de calidad del modelo (benchmarks, sesgos, datos de entrenamiento): las cifras publicadas solo miden velocidad, no precisión ni razonamiento.
- El rendimiento y las capacidades dependen del modelo seleccionado; no se detallan cuantizaciones disponibles ni requisitos de memoria por modelo más allá de la mención de 8,8 GB para Ternary Bonsai 2 27B.
- Contexto máximo publicado de 32K tokens; por encima no hay información.
- La generación con MTP se degrada con temperaturas mayores que 0 por una tasa de acierto menor, y el prellenado se penaliza ligeramente con MTP activado en prompts cortos.
- El 9B es más lento generando que el MoE 35B-A3B por leer todos sus pesos en cada token; conviene elegir el modelo según la tarea.
- Riesgo de alucinación, sesgos y restricciones de uso comercial: no disponibles en la información proporcionada, salvo la licencia Apache 2.0 del motor.
- El tamaño de descarga de la aplicación consta truncado en la información ("約 0"), por lo que no se puede confirmar el espacio real necesario.
- La instalación se hace mediante scripts ejecutados desde la web (`iex` en PowerShell o `curl | bash`), algo susceptible a desconfianza; el autor ofrece los scripts para revisarlos antes.
- La única evaluación de rendimiento procede del propio autor y de una única plataforma (Ryzen AI Max+ 395), sin terceros independientes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ryugyosoft/onwx
- README en ingles: https://huggingface.co/ryugyosoft/onwx/blob/main/README_en.md
- Historial de cambios: https://huggingface.co/ryugyosoft/onwx/blob/main/CHANGELOG.md
- Instalador de Windows: https://huggingface.co/ryugyosoft/onwx/blob/main/install.ps1
- Instalador de Ubuntu: https://huggingface.co/ryugyosoft/onwx/blob/main/install.sh
- Proyecto hermano para NPU Intel: https://huggingface.co/ryugyosoft/onw
- FastFlowLM (comparativa): https://github.com/FastFlowLM/FastFlowLM
- PPA de Lemonade con XRT: https://launchpad.net/~lemonade-team/+archive/ubuntu/stable
- Controladores xdna de AMD: https://github.com/amd/xdna-driver
