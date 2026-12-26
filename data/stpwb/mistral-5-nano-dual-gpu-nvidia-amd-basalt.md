# STPWB/Mistral-5-Nano-Dual-GPU-NVIDIA-AMD-Basalt

## Resumen

Mistral-5-Nano-Dual-GPU-NVIDIA-AMD-Basalt es un paquete de inferencia y configuración publicado por el usuario STPWB que permite ejecutar un modelo de arquitectura MoE de 95.000 millones de parámetros (con 7.000 millones activos) repartiendo la carga entre una GPU NVIDIA RTX 50 y una GPU AMD Radeon en el mismo equipo. El modelo subyacente es NemoChonk-Nano-95B-A7B-Heretic, una variante de Mistral-5-Nano distribuida en formato Basalt MXFP4, y el repositorio aporta los scripts de arranque, el motor Basalt adaptado y la configuración para Windows x64.

El problema que resuelve es el cuello de botella de memoria: los expertos del modelo no caben íntegramente en la VRAM de una GPU de consumo, por lo que Basalt los mantiene en RAM y los calcula en CPU. Esta versión añade una segunda tarjeta AMD Radeon como 'side card' que retiene parte de esos expertos y realiza el cómputo asociado, lo que eleva el rendimiento medido de 106 a 173 tok/s en el hardware del autor (RTX 5070 de 12 GB más RX 6750 XT de 12 GB, Ryzen 9 7950X y 96 GB de DDR5-5400).

Es relevante porque demuestra una estrategia práctica de aprovechamiento de hardware heterogéneo en un entorno doméstico con Windows: no requiere cambiar de GPU, sino reutilizar una Radeon disponible en una segunda ranura PCIe. El autor advierte de que es un experimento para un único PC y no una versión oficial de Basalt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) según etiquetas del repositorio; detalles de bloques no disponibles |
| Parametros totales | 95.000 millones (según nombre del modelo, 95B) |
| Parametros activos | 7.000 millones (sufijo A7B del modelo base) |
| Longitud de contexto | Hasta 614.400 tokens en la configuración usada por el autor (`max-context` 614400) |
| Tipos de cuantizacion | MXFP4 (formato Basalt); matrices densas reescritas opcionalmente a 6 bits en lugar de 8 bits (`make_6bit.bat`, 2 GB) |
| Idiomas soportados | Inglés (en) y chino (zh) declarados en la model card; el autor mide también japonés |
| Licencia | MIT |
| Formato de pesos | Basalt (`.basalt`, archivo `NemoChonk-Nano-95B-A7B-Heretic-MXFP4.basalt`, 59 GB) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura MoE con 95.000 millones de parámetros totales y aproximadamente 7.000 millones activos por token. La inferencia se realiza con el motor Basalt 0.11.0 (o la versión modificada incluida en este repositorio) sobre Windows x64: los expertos que no caben en la VRAM de la NVIDIA permanecen en memoria del sistema y los calcula la CPU, mientras que la tarjeta AMD Radeon asume una fracción de esos expertos (en las pruebas del autor, 3.452 expertos, 10,75 GiB, en una RX 6750 XT). La comunicación entre tarjetas se limita a vectores pequeños, por lo que una ranura PCIe lenta (unos 3 GB/s en el caso medido, vía chipset) resulta suficiente.

No se dispone de información sobre la composición del dataset de entrenamiento, el número de tokens empleados ni si se aplicaron etapas de RLHF, DPO u otras técnicas de alineamiento: la model card no las detalla, ya que el repositorio distribuye y configura un modelo preexistente (NemoChonk-Nano-95B-A7B-Heretic). La única transformación documentada sobre los pesos es la recuantización opcional de las matrices densas a 6 bits, que libera 640 MB de VRAM en la tarjeta NVIDIA a cambio de una posible pérdida mínima de precisión (de 274/300 a 270/300 aciertos en un conjunto de preguntas de examen, diferencia que el autor considera atribuible al azar, y 0,2 puntos sobre 100 en otro conjunto de 900 preguntas). Existe además un drafter compatible para decodificación especulativa (NemoChonk-Nano-95B-Heretic-MTP-RP-zh-Basalt) que eleva el rendimiento a 185 tok/s.

## Capacidades

- Generación de texto en inglés y chino, con rendimiento medido también en japonés.
- Razonamiento de tipo factual (preguntas de conocimiento), redacción de historias, role play y generación de código, categorías presentes en las pruebas del autor.
- Ejecución de un MoE de 95B en hardware de consumo combinando GPU y CPU con reparto de expertos entre dos fabricantes.
- Extensión de contexto muy larga: configuración con `max-context` de 614.400 tokens en las pruebas.
- Recuantización local de matrices densas a 6 bits para ganar margen de VRAM.
- Tolerancia a memoria compartida: la tarjeta secundaria libera VRAM automáticamente cuando otros programas la necesitan (`NANO_SIDE_KEEP`) y puede desactivarse o bloquearse mediante una variable de entorno (`NANO_SIDE_LOCK`).
- Exposición de una API compatible con el formato OpenAI (`/v1`) limitada al nombre de modelo `nano`.
- Compatibilidad opcional con un drafter MTP para decodificación especulativa.

## Casos de uso

- Ejecución local de un modelo MoE de 95B en un PC de escritorio: permite tener el modelo completo en memoria (59 GB en disco, 48 GB solo de expertos) aprovechando una Radeon infrautilizada como segunda tarjeta, sin necesidad de una GPU profesional.
- Reutilización de hardware AMD existente: si el equipo ya dispone de una Radeon con Vulkan 1.3, esta versión la incorpora como 'side card' para acelerar la inferencia (de 112 a 173 tok/s según la medición del autor), evitando sustituir la GPU principal.
- Pruebas de agentes y pipelines de generación con contexto muy largo: la configuración admite hasta 614.400 tokens de ventana, lo que facilita tareas sobre documentos extensos o historiales conversacionales largos en pruebas locales.
- Redacción y role play en chino e inglés: el autor mide escenarios de historias, role play y preguntas factuales en estos idiomas con rendimiento de 163 a 197 tok/s, adecuado para aplicaciones interactivas de escritura asistida.
- Generación de código asistida en local mediante la API compatible con OpenAI en `http://127.0.0.1:8080/v1`, invocable desde IDEs o scripts que exijan un endpoint local.
- Evaluación experimental de decodificación especulativa: el repositorio contempla un drafter MTP específico que permite medir el beneficio de esta técnica sobre un MoE cuantizado (185 tok/s frente a 173 tok/s).
- Investigación sobre inferencia heterogénea NVIDIA+AMD: el código deja al descubierto la asignación de expertos a cada tarjeta y el registro de diagnóstico (`second_card.bat`), útil para estudiar reparto de cargas entre fabricantes.
- Recuantización y benchmarking de precisión: `make_6bit.bat` permite evaluar cuánto coste de precisión introduce pasar las matrices densas de 8 a 6 bits en tareas concretas antes de adoptarlo en producción.

## Benchmarks y rendimiento

El repositorio no publica resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.). Sólo se miden velocidades de generación en tok/s y aciertos en cuestionarios de examen internos.

Rendimiento medido por el autor (RTX 5070 12 GB, RX 6750 XT 12 GB, Ryzen 9 7950X, 96 GB DDR5-5400, Windows 11; 24 preguntas, temperatura 1, hasta 1.600 tokens):

| Categoria | Basalt 0.11.0 oficial (solo RTX 5070) | Esta version, ambas tarjetas | Ambas tarjetas + drafter |
|---|---|---|---|
| Todas las preguntas | 106 | 173 | 185 |
| Hechos, chino | 104 | 163 | 176 |
| Historias, chino | 101 | 163 | 188 |
| Role play, chino | 109 | 169 | 197 |
| Código | 106 | 186 | 190 |
| Inglés | 108 | 176 | 173 |
| Japonés | 122 | 190 | 202 |

Notas de medición: sin la tarjeta AMD, esta misma versión logró 112 tok/s (frente a 100 del motor oficial medido esa tarde). Las primeras respuestas tras el arranque son más lentas (120 a 140 tok/s) hasta que el motor aprende qué expertos requiere el texto.

Precisión de la recuantización a 6 bits: 274/300 aciertos sin recuantizar frente a 270/300 con ella en un conjunto de preguntas de examen público; 0,2 puntos de diferencia sobre 100 en otras 900 preguntas respondidas sin modo de pensamiento.

## Requisitos de hardware

- VRAM: el modelo se distribuye en un único archivo de 59 GB; los expertos ocupan 48 GB y el resto corresponde a matrices densas y otros tensores. Con las matrices densas en 8 bits la NVIDIA carga lo que quepa (12 GB en la configuración probada) y el resto se aloja en la Radeon (10,75 GiB de expertos en el caso medido) y en RAM.
- RAM del sistema: mínimo 64 GB, probado con 96 GB DDR5-5400.
- GPU NVIDIA: RTX 50 (probado en RTX 5070 de 12 GB) con controlador 580 o superior; Basalt no funciona en tarjetas anteriores a la serie 50.
- GPU AMD: Radeon con soporte de Vulkan 1.3 en el controlador; probada únicamente la RX 6750 XT de 12 GB. No se usan gráficos integrados.
- Requisitos adicionales: fuente de alimentación y cables capaces con ambas tarjetas; Windows 11 x64 (Linux no probado); CUDA 13 con `cublas64_13.dll` y `cublasLt64_13.dll`; Python gestionado con `uv`.
- Opciones de despliegue: empaquetado específico Basalt para Windows (`basalt-nvidia-amd-windows-x64.zip`), con servidor local en `http://127.0.0.1:8080` y API compatible OpenAI en `/v1`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 173 tok/s con ambas tarjetas y 185 tok/s con drafter; arranque en frío más lento (120-140 tok/s) y carga del modelo de aproximadamente medio minuto. La RX 6750 XT llenó sus expertos en 9,0 s sobre una ranura de chipset a unos 3 GB/s.
- Ajuste fino: el autor indica explícitamente que no probó varios usuarios o peticiones simultáneas, ni imágenes, ni otras tarjetas AMD, ni dos Radeones.

## Comparativa con modelos similares

No se proporcionan datos de modelos comparables en la información disponible; la model card sólo referencia el modelo original `jesdga/Mistral-5-Nano-Basalt`, que no fue probado con este build pero que por forma debería funcionar cambiando el nombre de archivo en `basalt_config.json`.

| Aspecto | Esta version | `jesdga/Mistral-5-Nano-Basalt` | Otros modelos MoE |
|---|---|---|---|
| Parametros totales/activos | 95B/7B | 95B/7B (misma forma) | no disponible |
| Contexto | Hasta 614.400 en pruebas | no disponible | no disponible |
| Numero de GPU usadas | 2 (NVIDIA + AMD) | 1 (no probado con este build) | no disponible |
| Rendimiento | 173-185 tok/s en el equipo del autor con el drafter | no disponible | no disponible |
| Licencia | MIT | no disponible | no disponible |
| Disponibilidad | HF (este repo), construido para un PC | HF | no disponible |

## Limitaciones y advertencias

- Es un experimento casero para un único PC: el autor pide no reportar problemas en el proyecto Basalt oficial, sino en la pestaña Community de este repositorio.
- Sólo se probó Windows 11 x64 con RTX 5070 y RX 6750 XT; no se probaron otras tarjetas AMD, Linux ni más de una Radeon (sólo se usa la primera).
- Requiere controlador NVIDIA 580 o superior y RTX 50; tarjetas NVIDIA anteriores no están soportadas.
- Sólo funciona con este modelo: la model card afirma que otros modelos no se ejecutan en este build.
- Riesgo de alucinación y sesgos no evaluados: no se han medido, y la model card no reporta benchmarks estandarizados.
- Idioma: los idiomas declarados son inglés y chino; el rendimiento en otros (japonés) procede de mediciones del autor, no de cobertura oficial.
- Licencia MIT del repositorio; la licencia del modelo base NemoChonk-95B subyacente no consta en la información disponible y debe verificarse antes de uso comercial.
- La recuantización a 6 bits altera ligeramente los pesos; el autor pide borrar el archivo generado para volver a 8 bits si se quiere mantener el modelo tal cual.
- Requiere una RAM de al menos 64 GB y 59 GB de disco; además, la procedencia de los binarios (`cublas` de NVIDIA, ejecutables sin firmar) puede provocar avisos de seguridad de Windows.
- No se han probado ni peticiones concurrentes ni capacidades multimodales (imágenes).
- Rendimiento degradado al arrancar en frío (120-140 tok/s) hasta que el motor aprende el perfil de expertos; puede resultar problemático en despliegues con reinicios frecuentes.

## Enlaces

- Hugging Face: https://huggingface.co/STPWB/Mistral-5-Nano-Dual-GPU-NVIDIA-AMD-Basalt
- Repositorio de Basalt: https://github.com/jesdga95/basalt
- Modelo NemoChonk-95B-A7B-Heretic-Basalt: https://huggingface.co/L3Digital/NemoChonk-Nano-95B-A7B-Heretic-Basalt
- Drafter NemoChonk-Nano-95B-Heretic-MTP-RP-zh-Basalt: https://huggingface.co/STPWB/NemoChonk-Nano-95B-Heretic-MTP-RP-zh-Basalt
- Modelo original Mistral-5-Nano-Basalt: https://huggingface.co/jesdga/Mistral-5-Nano-Basalt
- Instalación de uv: https://docs.astral.sh/uv/getting-started/installation/
- CuBLAS para CUDA 13 (Windows): https://developer.download.nvidia.com/compute/cuda/redist/libcublas/windows-x86_64/
