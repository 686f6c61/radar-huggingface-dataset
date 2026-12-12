# ryugyosoft/npue

## Resumen

onw es un motor de inferencia ligero, desarrollado por ryugyosoft, diseñado para ejecutar modelos de lenguaje exclusivamente sobre la NPU integrada de Intel, sin recurrir a la CPU ni a la GPU. Se distribuye con licencia Apache 2.0 y se apoya en OpenVINO, incluyendo una versión rediseñada del plugin y del compilador de NPU para adaptarlo a sus necesidades. Su propuesta es análoga a la relación entre llama.cpp y GGUF: el motor y los modelos se descargan por separado, y un único motor ejecuta cualquier modelo ya convertido con un solo comando.

El repositorio `ryugyosoft/npue` actúa como punto de distribución del proyecto (instaladores, manuales, documentación técnica y listado de modelos convertidos). Soporta arquitecturas MoE, híbridas del tipo Gated DeltaNet, entradas de imagen y vídeo, y expone un servidor con API compatible con OpenAI además de una interfaz de chat en el navegador. La versión 3.0 reescribe el plugin de NPU de OpenVINO para eliminar los pesos de los grafos compilados y usar grafos fusionados en una sola llamada a la NPU.

Su relevancia actual reside en la eficiencia energética: en mediciones sobre Lunar Lake, el consumo por token es entre un 30 % y un 40 % inferior al de la iGPU con llama.cpp y también entre un 30 % y un 40 % inferior al de la CPU, lo que permite usar LLM de forma silenciosa en portátiles con ventilación pasiva o de bajas revoluciones. El tamaño del repositorio es de 0,3 GB, correspondiente a los artefactos del motor y la documentación, no a los pesos de los modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia sobre OpenVINO para NPU de Intel; soporta modelos transformer, MoE e híbridos Gated DeltaNet |
| Parametros totales | No aplica (es un motor, no un modelo); los modelos soportados van de aproximadamente 3B a 35B-A3B |
| Parametros activos | No aplica al motor; en los modelos MoE soportados, 3B activos sobre 18B o 35B totales |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NF4 por canal (variantes `-nf4-onw`), pesos en el formato nativo de OpenVINO; cuantizaciones adicionales no disponibles |
| Idiomas soportados | Japones e ingles (según los tags del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (grafos compilados para NPU); no usa safetensors ni GGUF |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado, sino un motor de inferencia. Su arquitectura interna se basa en el plugin de NPU de OpenVINO, reescrito para onw 3.0: los grafos compilados dejan de incorporar los pesos (la caché resultante es inferior a una décima parte del tamaño del modelo) y se emplean por defecto grafos fusionados que calculan cada segmento en una única llamada a la NPU. Sobre Panther Lake, con las variantes NF4 de Granite y llm-jp, esto supone entre 1,4 y 1,6 veces más velocidad de generación, entre 2,5 y 3,1 veces más velocidad de prompt, entre 2 y 3 veces más velocidad en conversaciones largas, una caché seis veces menor y aproximadamente un 20 % menos de memoria pico respecto a la versión 2.1.0.

El motor incorpora decodificación especulativa mediante MTP (multi-token prediction) en las variantes NF4 y en algunos modelos MoE, lo que en Lunar Lake duplica aproximadamente la velocidad del Qwen3.5-9B-nf4 frente a la versión estándar (unos 15 tok/s frente a 4,1 tok/s). También admite modelos con mezcla de expertos con enrutamiento disperso (256 expertos, 8 activos más expertos compartidos), variantes podadas con REAP (128 de 256 expertos) y arquitecturas híbridas con Gated DeltaNet y atención con puertas. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO, ya que el repositorio no entrena modelos propios.

## Capacidades

- Ejecución de LLM exclusivamente sobre la NPU de Intel, sin uso de CPU ni GPU para el cálculo principal.
- Soporte de modelos MoE con enrutamiento disperso y de arquitecturas híbridas Gated DeltaNet más atención con puertas.
- Entrada multimodal: texto, imagen y vídeo (el vídeo a través de modelos de la familia Qwen con soporte de imagen).
- Modo de razonamiento conmutables (thinking) en los modelos que lo ofrecen.
- Servidor con API compatible con OpenAI en `http://localhost:8000/v1`, consumible desde aplicaciones externas.
- Interfaz de chat en el navegador integrada en la aplicación de escritorio.
- Decodificación especulativa MTP para acelerar la generación en hardware Lunar Lake y posterior.
- Gestión de modelos desde la propia aplicación: descarga, selección y carga con compilación para NPU en la primera ejecución.
- Actualizaciones automáticas del motor desde la bandeja del sistema.
- Soporte de Windows 11 y Ubuntu 22.04 o superior.

## Casos de uso

- Asistentes locales en portátiles con Intel Core Ultra: el motor permite mantener un LLM en funcionamiento continuo con consumo energético reducido y temperaturas bajas, adecuado para equipos con ventilación limitada o uso en entornos silenciosos.
- Procesamiento por lotes de documentos con privacidad estricta: al ejecutarse íntegramente en local sobre la NPU, los datos no salen del equipo, lo que encaja en sectores con requisitos de confidencialidad como legal, sanidad o administración pública.
- Integración en aplicaciones de escritorio mediante la API compatible con OpenAI: cualquier cliente que hable el protocolo de OpenAI puede apuntar a `http://localhost:8000/v1` y obtener respuestas sin depender de la nube.
- Análisis de imágenes y vídeo en local: los modelos Qwen3.5 y Qwen3.6 con entrada de imagen y vídeo permiten describir o resumir contenido visual sin subir archivos a servidores externos.
- Desarrollo y pruebas sin coste de API: investigadores y desarrolladores pueden validar prompts, flujos de agente y plantillas de conversación contra un modelo local antes de desplegar en producción.
- Escenarios de razonamiento con modo thinking conmutable: tareas que requieren cadena de razonamiento (análisis, resolución de problemas) pueden activar el modo de pensamiento y desactivarlo para respuestas rápidas de baja latencia.
- Despliegue en equipos sin GPU dedicada: la NPU de los Core Ultra permite ejecutar modelos de hasta 35B-A3B (con 3B activos) en equipos de oficina estándar, ampliando el acceso a modelos grandes sin infraestructura de servidores.

## Benchmarks y rendimiento

La información proporcionada incluye mediciones de velocidad y consumo del motor, no resultados de benchmarks de calidad de modelos (MMLU, HumanEval, GSM8K). Se recogen a continuación los datos de rendimiento disponibles:

| Metrica | Valor |
|---|---|
| Generacion Gemma 4 E4B (NPU 3720) | 7,2 tok/s |
| Generacion Qwen3.5-9B (NPU 3720) | 4,1 tok/s |
| Generacion Qwen3.5-9B-nf4 (Lunar Lake, MTP) | Aproximadamente 15 tok/s (unas 2 veces la version estandar) |
| Generacion Qwen3.6-REAP-18B-A3B (NPU 3720) | 6,8 tok/s |
| Generacion Qwen3.6-35B-A3B (NPU 3720) | 6,8 tok/s |
| Generacion Qwen3.6-35B-A3B-nf4 (Panther Lake) | Aproximadamente 15,6 tok/s |
| Generacion Qwen4-35B-A3B (Panther Lake) | 5,4 tok/s |
| Consumo por token (Lunar Lake) | 30-40 % menor que iGPU con llama.cpp y que CPU |
| Mejora onw 3.0 frente a 2.1.0 (NF4, Panther Lake) | Generacion 1,4-1,6x; prompt 2,5-3,1x; conversaciones largas 2-3x; cache 1/6; memoria pico -20 % |

No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- CPU Intel Core Ultra con NPU integrada: series 1 y 2 (Meteor Lake, Arrow Lake, Lunar Lake) y serie 3 (Panther Lake).
- Sistema operativo: Windows 11 o Ubuntu 22.04 o superior.
- En Ubuntu, driver de NPU `linux-npu-driver` versión 1.38 o superior; versiones anteriores producen respuestas vacías a partir de la mitad en modelos LFM2 convertidos por el usuario.
- Espacio en disco: aproximadamente 1 GB para el motor más entre 2 y 21 GB para los modelos, según la variante elegida.
- Memoria de sistema: aproximadamente 6 GB para Gemma 4 E4B, 11 GB para Qwen3.5-9B, 12 GB para Qwen3.6-REAP-18B-A3B y 20 GB para Qwen3.6-35B-A3B (8-13 GB si se lee desde SSD). Las variantes NF4 reducen el uso a aproximadamente el 85 % del modelo estándar.
- No requiere GPU dedicada ni VRAM; el cálculo se realiza en la NPU.
- Despliegue mediante instalador de una línea (PowerShell en Windows, curl en Ubuntu), con interfaz de escritorio y servidor API integrado.
- Tiempo de compilación inicial para NPU: entre 10 y 30 minutos en la primera carga; aproximadamente 20 segundos en cargas posteriores.
- No se dispone de datos de latencia de red ni de throughput agregado más allá de los tok/s indicados.

## Comparativa con modelos similares

| Criterio | onw (ryugyosoft) | llama.cpp + GGUF | Ollama |
|---|---|---|---|
| Tipo | Motor de inferencia para NPU Intel | Motor de inferencia para CPU/GPU con GGUF | Gestor y motor de modelos locales |
| Acelerador principal | NPU de Intel (Core Ultra) | CPU, GPU (CUDA, Metal, Vulkan) | CPU y GPU |
| Formatos de pesos | OpenVINO IR | GGUF | GGUF |
| Consumo por token | 30-40 % menor que iGPU y CPU (Lunar Lake) | Referencia comparativa | Depende del backend |
| Soporte de MoE e híbridos | Si (Qwen3.6 MoE, Gated DeltaNet) | Si, segun modelo | Si, segun modelo |
| API compatible con OpenAI | Si | Si (servidor propio) | Si |
| Licencia | Apache 2.0 | MIT | MIT |
| Plataformas | Windows 11, Ubuntu 22.04+ | Multiplataforma | Multiplataforma |

La comparación con motores de propósito general es la más pertinente, ya que onw no compite con un modelo concreto sino con la capa de ejecución. Frente a llama.cpp, la ventaja es el aprovechamiento de la NPU y el menor consumo energético; la desventaja es la dependencia exclusiva de hardware Intel Core Ultra y de OpenVINO. No se dispone de comparativas publicadas frente a otros motores específicos de NPU en la información proporcionada.

## Limitaciones y advertencias

- Dependencia exclusiva de hardware Intel Core Ultra con NPU; no funciona en equipos AMD, Apple Silicon ni GPUs NVIDIA.
- Requiere OpenVINO y, en Linux, el driver de NPU de Intel en versión 1.38 o superior; versiones anteriores provocan fallos silenciosos en modelos LFM2.
- La primera compilación para NPU tarda entre 10 y 30 minutos, lo que penaliza los despliegues efímeros o los entornos con contenedores recreados con frecuencia.
- El repositorio no incluye pesos de modelos; el usuario debe descargar modelos convertidos por separado, lo que añade entre 2 y 21 GB adicionales.
- El soporte de idiomas declarado se limita a japonés e inglés; el rendimiento en castellano no está documentado y dependerá del modelo concreto utilizado.
- No se han publicado evaluaciones de calidad (benchmarks académicos) ni análisis de sesgos o tasas de alucinación en la información disponible.
- Las variantes NF4 están restringidas a Lunar Lake y hardware posterior; en equipos más antiguos no son utilizables.
- El proyecto se distribuye mediante scripts de instalación remotos (`irm ... | iex` y `curl ... | bash`), lo que exige confiar en el origen o auditar previamente los scripts.
- La licencia Apache 2.0 permite uso comercial, pero las licencias de los modelos descargados por separado pueden imponer restricciones adicionales que el usuario debe verificar.
- El número de descargas del repositorio es cero en el momento de la consulta, lo que indica una adopción todavía muy limitada y un ecosistema de soporte reducido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ryugyosoft/npue
- Repositorio principal del proyecto (referenciado en la model card): https://huggingface.co/ryugyosoft/onw
- Driver de NPU para Linux: https://github.com/intel/linux-npu-driver
- Modelo Gemma 4 E4B para onw: https://huggingface.co/ryugyosoft/gemma-4-E4B-it-onw
- Modelo Qwen3.5-9B para onw: https://huggingface.co/ryugyosoft/Qwen3.5-9B-onw
- Modelo Qwen3.5-9B NF4 para onw: https://huggingface.co/ryugyosoft/Qwen3.5-9B-nf4-onw
- Modelo Qwen3.6-REAP-18B-A3B para onw: https://huggingface.co/ryugyosoft/Qwen3.6-REAP-18B-A3B-onw
- Modelo Qwen3.6-35B-A3B para onw: https://huggingface.co/ryugyosoft/Qwen3.6-35B-A3B-onw
- Modelo Qwen3.6-35B-A3B NF4 para onw: https://huggingface.co/ryugyosoft/Qwen3.6-35B-A3B-nf4-onw
- Modelo Qwen4-35B-A3B para onw: https://huggingface.co/ryugyosoft/Qwen4-35B-A3B-onw
- Manual de uso: https://huggingface.co/ryugyosoft/onw/blob/main/MANUAL.md
- Historial de cambios: https://huggingface.co/ryugyosoft/onw/blob/main/CHANGELOG.md
- Documentación técnica: https://huggingface.co/ryugyosoft/onw/blob/main/TECHNICAL.md
- Guía de conversión de LFM: https://huggingface.co/ryugyosoft/onw/blob/main/CONVERT_LFM.md
