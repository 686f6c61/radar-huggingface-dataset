# ryugyosoft/npue

## Resumen

`ryugyosoft/npue` es el paquete de distribución del proyecto **onw** (ónw), un motor de inferencia desarrollado por ryugyosoft que ejecuta modelos de lenguaje grandes sobre la NPU integrada de los procesadores Intel Core Ultra, sin emplear la GPU. Se distribuye como repositorio de Hugging Face con licencia apache-2.0, etiqueta `library_name: openvino` y un tamaño aproximado de 1,0 GB, lo que corresponde al propio motor y a sus componentes, no a un conjunto de pesos de un modelo concreto.

El problema que aborda es la inferencia local de LLM de 8B a 35B en portátiles y equipos compactos con NPU, aprovechando un acelerador de bajo consumo para reducir ruido y consumo frente a una GPU dedicada. El motor incluye una versión modificada de OpenVINO: según la documentación, el plugin y el compilador de NPU se han parcheado para ejecutar cuantizaciones de 2 bits y para evitar almacenar tablas de pesos en el grafo, lo que reduce el uso de memoria de un modelo de 27B a 2 bits de 13,8 GB a 8,7 GB.

El repositorio actúa como punto de entrada: la instalación se realiza con un script remoto (`install.ps1` en Windows, `install.sh` en Ubuntu) y desde la interfaz del motor se descargan y cargan modelos concretos, cada uno publicado en su propio repositorio. La información disponible no describe un modelo de pesos propio, un tamaño de parámetros ni una longitud de contexto del proyecto, por lo que esos campos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia sobre OpenVINO (plugin y compilador NPU modificados); no define una arquitectura de red neuronal propia |
| Parametros totales | no disponible (depende del modelo cargado; el repositorio pesa 1,0 GB) |
| Parametros activos | no disponible (se citan modelos MoE externos con 2,5B a 3B activos, no el motor) |
| Longitud de contexto | no disponible (no se declara en la información proporcionada) |
| Tipos de cuantizacion | INT4, INT8, NF4 y pesos de 2 bits (ternarios) según el modelo cargado |
| Idiomas soportados | japones y ingles (etiquetas `ja` y `en`) |
| Licencia | apache-2.0 |
| Formato de pesos | Formatos de OpenVINO (IR); los modelos se publican en repositorios separados |
| Sistema operativo | Windows 11 o Ubuntu 22.04 y posterior |
| Hardware requerido | Intel Core Ultra con NPU (Meteor Lake, Arrow Lake, Lunar Lake, Panther Lake) |
| Dependencia adicional | linux-npu-driver 1.38 o posterior en Ubuntu |
| Espacio en disco | Aproximadamente 1 GB del motor mas 2 a 31 GB por modelo |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado, sino un motor de ejecución. Su componente técnico diferenciador es una bifurcación de OpenVINO en la que se han modificado el plugin de NPU y el compilador para soportar aritmética de 2 bits de forma correcta y para sacar las tablas de pesos del grafo de ejecución. La documentación reporta como efecto medible que un modelo de 27B con pesos ternarios pasa de 13,8 GB a 8,7 GB de memoria de NPU.

El motor incorpora además mecanismos de decodificación especulativa o anticipación de tokens, designados por modelo como MTP, EAGLE-3, DFlash 2 y DSpark en los listados publicados. Los modelos soportados abarcan densos y MoE, así como arquitecturas híbridas: se menciona explícitamente Cascade-3 30B-A3B, con Mamba-2 combinado con mecanismos de atención. No se dispone de datos sobre conjuntos de entrenamiento, número de tokens, composición del dataset ni proceso de alineación, porque el proyecto no entrena modelos.

## Capacidades

- Ejecución de LLM de entre 8B y 35B sobre la NPU integrada de Intel Core Ultra, incluidos modelos de mezcla de expertos y pesos de 2 bits.
- Soporte de modelos con entrada multimodal de texto, imagen y vídeo en las variantes indicadas (Qwen4-35B-A3B, Qwen3.6-35B-A3B, Ternary Bonsai 2.5 27B y Ternary Bonsai 2 4B/9B).
- Modo de razonamiento en los modelos LLM-jp de la serie 4.x, etiquetados como `thinking` en los nombres de repositorio.
- Llamada a herramientas en MiniCPM5 15B-A2.5B, según la descripción de modelos compatibles.
- Decodificación anticipada por modelo (MTP, EAGLE-3, DFlash 2, DSpark) para acelerar la generación.
- Interfaz de escritorio con servidor local y cliente de chat accesible desde el navegador.
- Instalación mediante script de una línea en Windows (PowerShell) y Ubuntu (curl).
- Gestión integrada de descarga y carga de modelos desde la propia aplicación.
- Soporte de varios cuantizaciones por modelo: INT4, INT8, NF4 y 2 bits.

## Casos de uso

- Asistentes locales en portátil: cargar LLM-jp 4.2 8B o MiniCPM5 15B-A2.5B en la NPU permite mantener un asistente conversacional funcionando con 6,5 a 11 GB de memoria, sin ocupar la GPU y con el ventilador a bajas revoluciones.
- Procesamiento de documentos con imágenes: Qwen4-35B-A3B con entrada de texto, imagen y vídeo (unas 23 a 26 GB de memoria, 14 a 17 tok/s en Panther Lake) sirve para resumen de capturas, extracción de datos de formularios escaneados o análisis de fotogramas.
- Desarrollo de código offline en equipo sin GPU dedicada: Inkling 2 Mini NF4 genera entre 16 y 26 tok/s con 15 GB de memoria y permite integrarse en flujos locales de edición asistida.
- Razonamiento en japonés e inglés: las variantes LLM-jp 4.1 y 4.2 están orientadas a contenido japonés y añaden modo de pensamiento, útiles para asistencia a la redacción técnica o resumen de documentación corporativa.
- Prototipado de agentes con tool calling: MiniCPM5 15B-A2.5B combina soporte de llamada a herramientas con un tamaño reducido (unos 9 a 11 GB) y velocidades de 23 a 57 tok/s, lo que permite iteraciones rápidas de flujos multipaso en local.
- Servicio HTTP local para aplicaciones internas: el motor abre un servidor y un cliente de chat en el navegador, de modo que una herramienta interna puede consumir el modelo alojado en un portátil sin depender de la nube.
- Evaluación de modelos de 2 bits: Ternary Bonsai 2.5 27B (unos 11 GB, 5 tok/s) o Ternary Bonsai 2 4B (3,5 GB, 26 a 30 tok/s) permiten experimentar con cuantización ternaria en hardware de bajo consumo.
- Demostraciones y análisis de arquitecturas híbridas: Cascade-3 30B-A3B, con Mamba-2 y atención, a unos 25 tok/s y 18 GB, sirve para comparar en local el comportamiento de modelos de estado recurrente frente a transformers puros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los únicos datos de rendimiento publicados son mediciones de velocidad de salida y de lectura de prompt, reportadas por el autor en Panther Lake (Core Ultra X7 358H, 64 GB) y, en un caso, en Arrow Lake:

| Modelo | Version | Generacion (tok/s) | Prompt (tok/s) | Memoria |
|---|---|---|---|---|
| Qwen4-35B-A3B | NF4 / INT4 | 14-17 (Panther Lake) / 5,4 (Arrow Lake) | ~880 (2K) | ~23-26 GB |
| Qwen3.6-35B-A3B | NF4 / INT4 | 25 / 7,5 | no disponible | ~18-20 GB |
| Qwen3.6-REAP-18B-A3B | INT4 | 6,8 | no disponible | ~12 GB |
| Inkling 2 Mini | NF4 / INT4 | 16-26 / 8-13 | ~170 (4K) | ~15 GB |
| Cascade-3 30B-A3B | NF4 / INT4 | 25 / 8,5 | 730-740 (2K) | ~18 GB |
| MiniCPM5 15B-A2.5B | NF4 / INT4 | 23-57 / 11-31 | ~1.360 (1K) | ~9-11 GB |
| Muse Glimmer 1.5 30B | NF4 | 7-28 | ~440 (1K) | ~18 GB |
| gpt-oss-20b | INT4 | 9 | no disponible | ~12-21 GB |
| LLM-jp 4.2 8B | NF4 / INT4 | 17-28 / 5,6-9,7 | ~320 (2.5K) | ~6,5-9 GB |
| LLM-jp 4.1 32B-A3B | INT4 | 5,8 | no disponible | ~17-32 GB |
| Ternary Bonsai 2.5 27B | 2 bits | 5 | ~75 (0,8K) | ~11 GB |
| Ternary Bonsai 2 9B | 2 bits | 14,5 | no disponible | ~3,5 GB |
| Ternary Bonsai 2 4B | 2 bits | 26-30 | no disponible | no disponible |

## Requisitos de hardware

- NPU de Intel Core Ultra obligatoria: series 1, 2 y 3 (Meteor Lake, Arrow Lake, Lunar Lake, Panther Lake). No hay soporte documentado para GPU o CPU como sustituto.
- Memoria del sistema: el ejemplo de referencia emplea un Core Ultra X7 358H con 64 GB de RAM y consume de 3,5 GB (Ternary Bonsai 2 4B) hasta 26 GB (Qwen4-35B-A3B).
- Sistema operativo: Windows 11 o Ubuntu 22.04 y posterior; en Linux se requiere linux-npu-driver 1.38 o superior.
- Espacio en disco: aproximadamente 1 GB de motor y entre 2 y 31 GB adicionales por modelo descargado.
- El proyecto no informa de requisitos de VRAM ni de GPU dedicada, al estar orientado exclusivamente a NPU.
- Despliegue: instalador propio con interfaz de escritorio, servidor local y cliente web; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Tiempos: la primera carga de cada modelo requiere preparación para NPU, con una duración que el autor estima entre varios minutos y 30 minutos.
- Rendimiento de referencia: entre 5 y 57 tok/s de generación según modelo y plataforma, y de 75 a 1.360 tok/s de lectura de prompt.

## Comparativa con modelos similares

No disponible. El proyecto es un motor de inferencia para NPU y no un modelo con parámetros propios, de modo que la comparación con modelos de la misma categoría no se ha publicado en la información facilitada.

## Limitaciones y advertencias

- El repositorio no contiene pesos de un modelo; evaluar `ryugyosoft/npue` como modelo sería incorrecto, ya que se trata del motor y de sus scripts de instalación.
- Dependencia estricta de hardware Intel con NPU: no es utilizable en equipos AMD, Apple Silicon ni Intel sin NPU.
- Los datos de rendimiento proceden de mediciones del autor en un equipo concreto; no son reproducibles en otras configuraciones ni están respaldados por pruebas independientes.
- No hay resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K), por lo que no es posible estimar la pérdida de precisión de las cuantizaciones NF4, INT4 o de 2 bits.
- La instalación se ejecuta mediante scripts remotos (`irm ... | iex` en PowerShell y `curl ... | bash` en Ubuntu), práctica que exige revisar el contenido antes de ejecutarla en máquinas corporativas.
- Las variantes de 2 bits requieren un OpenVINO modificado; otras herramientas basadas en OpenVINO no podrán cargar esos pesos correctamente.
- La model card está mayoritariamente en japonés; la documentación en inglés se limita a `README_en.md` y a los enlaces asociados.
- El repositorio declara idiomas japonés e inglés, aunque los modelos cargados tienen sus propias coberturas lingüísticas no detalladas.
- La licencia apache-2.0 cubre el código del motor; la reutilización comercial de cada modelo descargado depende de la licencia del repositorio de pesos correspondiente, que no se detalla aquí.
- Riesgo habitual de alucinación en modelos cuantizados y de 2 bits, especialmente en tareas sensibles a precisión numérica; no se aportan mediciones de este efecto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ryugyosoft/npue
- Documentación en inglés: README_en.md (referenciado en la model card)
- Manual de uso: MANUAL.md
- Configuración detallada: DETAILS.md
- Problemas conocidos: KNOWN_ISSUES.md
- Historial de cambios: CHANGELOG.md
- Explicación técnica: TECHNICAL.md
- Controlador NPU de Intel para Linux: https://github.com/intel/linux-npu-driver
- Script de instalación en Windows: https://huggingface.co/ryugyosoft/onw/resolve/main/install.ps1
- Script de instalación en Ubuntu: https://huggingface.co/ryugyosoft/onw/resolve/main/install.sh
- Modelos compatibles publicados por el autor, entre otros: https://huggingface.co/ryugyosoft/Qwen4-35B-A3B-nf4-onw, https://huggingface.co/ryugyosoft/Ternary-Bonsai-2.5-27B-onw, https://huggingface.co/ryugyosoft/Inkling-2-Mini-nf4-onw, https://huggingface.co/ryugyosoft/Nemotron-Labs-Cascade-3-30B-A3B-nf4-onw, https://huggingface.co/ryugyosoft/MiniCPM5-15B-A2.5B-nf4-onw, https://huggingface.co/ryugyosoft/Muse-Glimmer-1.5-30B-nf4-onw, https://huggingface.co/ryugyosoft/llm-jp-4.2-8b-thinking-nf4-onw
