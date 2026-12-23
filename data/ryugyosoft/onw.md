# ryugyosoft/onw

## Resumen

onw (de "ore no NPU ga konna ni ugoku wake nai", "mi NPU no puede funcionar tan bien") es un motor de inferencia de LLM desarrollado por ryugyosoft que ejecuta modelos de lenguaje exclusivamente sobre la NPU de los procesadores Intel Core Ultra (Meteor Lake, Arrow Lake, Lunar Lake y Panther Lake), sin depender de la GPU integrada ni de la CPU. El repositorio `ryugyosoft/onw` actúa como paquete de distribución del motor (scripts de instalación para Windows y Ubuntu, binarios, interfaz gráfica y servidor compatible con la API de OpenAI), no como un modelo de pesos único: los modelos se descargan por separado, con el mismo esquema que llama.cpp y GGUF.

La versión 3.0 incluye un kit de NPU propio que reescribe el plugin y el compilador de OpenVINO para onw, con grafos fusionados que se ejecutan en una sola llamada a la NPU, cachés de compilación reducidas y soporte de modelos MoE, híbridos Gated DeltaNet y entradas de imagen y vídeo. El motor expone un servidor OpenAI-compatible en `http://localhost:8000/v1`, una interfaz web de chat y un conjunto de modelos convertidos (Gemma 4, Qwen3.5, Qwen3.6, Qwen4) con formatos de cuantización propietarios (NF4 por canal, MTP especulativo).

Su relevancia actual es que demuestra inferencia real de LLM en NPU de consumo con una eficiencia energética superior a iGPU y CPU: en Lunar Lake, el consumo por token es entre un 30 y un 40 % inferior al de llama.cpp sobre iGPU y también entre un 30 y un 40 % inferior al de la CPU, con temperaturas más bajas y ventiladores a bajas revoluciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia para NPU Intel (OpenVINO modificado); soporta grafos `gemma4`, `qwen3_5`, `qwen3_5_moe`, `qwen4_moe`, híbridos Gated DeltaNet y MoE |
| Parametros totales | No disponible (el repositorio es el motor; los modelos van de 4,3 GB a 17 GB de descarga) |
| Parametros activos | No disponible (los modelos MoE del catálogo, como Qwen3.6-35B-A3B, activan 3B por token según el nombre) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NF4 por canal (variantes `-nf4-onw`), pesos convertidos a formato OpenVINO para NPU; el resto de cuantizaciones no disponible |
| Idiomas soportados | Japonés (`ja`) e inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (grafo compilado para NPU); modelos distribuidos como repositorios separados en Hugging Face |

## Arquitectura y entrenamiento

onw no es un modelo entrenado, sino un motor de inferencia. Su arquitectura interna se basa en OpenVINO, con un plugin de NPU y un compilador reescritos específicamente para onw 3.0. En placas Lunar Lake y posteriores (Windows y Ubuntu), el compilador genera grafos fusionados que se ejecutan en una única llamada a la NPU, y la caché compilada deja de almacenar los pesos, reduciendo su tamaño a menos de una décima parte del modelo. Según el autor, en la versión NF4 de Panther Lake (Granite y llm-jp) esto supone entre 1,4 y 1,6 veces más velocidad de generación, entre 2,5 y 3,1 veces más velocidad de preprocesado de prompt, entre 2 y 3 veces más velocidad en conversaciones largas, una caché seis veces menor y aproximadamente un 20 % menos de memoria pico respecto a la versión 2.1.0.

El motor soporta arquitecturas densas, MoE (con expertos compartidos y enrutado de 8 entre 256 en Qwen3.6-35B-A3B), híbridos Gated DeltaNet con atención con puerta, hiperconexiones con cuatro flujos residuales y embeddings n-gram en Qwen4, y codificadores de imagen y vídeo para los modelos Qwen con soporte multimodal. Incluye decodificación especulativa MTP (multi-token prediction) en las variantes NF4, y una técnica REAP que recorta los expertos de 256 a 128 en Qwen3.6-REAP-18B-A3B. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF o DPO, porque el repositorio no entrena modelos propios.

## Capacidades

- Generación de texto en japonés e inglés con modelos del catálogo (Gemma 4, Qwen3.5, Qwen3.6, Qwen4).
- Razonamiento con modo de pensamiento conmutable (etiquetas think) en todos los modelos del catálogo.
- Entrada multimodal de imagen en Gemma 4 E4B, Qwen3.5, Qwen3.6 y Qwen4; entrada de vídeo en los modelos Qwen.
- Ejecución de modelos MoE con enrutado de expertos y expertos compartidos.
- Decodificación especulativa MTP en variantes NF4 para acelerar la generación.
- Servidor compatible con la API de OpenAI en `http://localhost:8000/v1`, lo que permite usar clientes y frameworks estándar.
- Interfaz gráfica de escritorio con pestañas de modelos, servidor, chat, benchmarks y ajustes, además de icono en la bandeja del sistema.
- Actualización integrada con notificación y botón único, y script de instalación de una línea para Windows (PowerShell) y Ubuntu (bash).
- Gestión de modelos desde la propia aplicación: descarga, selección y carga con compilación para NPU en la primera ejecución (10 a 30 minutos; posteriores, unos 20 segundos).
- Ejecución con memoria reducida mediante lectura de pesos desde SSD en los modelos grandes (Qwen3.6-35B-A3B y Qwen4-35B-A3B).

## Casos de uso

- Asistentes locales de bajo consumo en portátiles Intel Core Ultra: el motor ejecuta el modelo íntegramente en la NPU, con un consumo por token entre un 30 y un 40 % inferior al de la iGPU y la CPU, lo que permite mantener conversaciones largas con el ventilador a bajas revoluciones y temperaturas moderadas.
- Chat multimodal con imágenes en equipos sin GPU dedicada: Gemma 4 E4B (unos 6 GB de memoria, 8,5 GB durante el procesamiento de imagen) permite describir, resumir o extraer información de capturas y fotos desde la interfaz web integrada.
- Análisis de vídeo en local con Qwen3.5 o Qwen3.6: estos modelos aceptan entrada de vídeo además de imagen, lo que habilita resúmenes y preguntas sobre clips sin enviar datos a la nube.
- Integración en pipelines existentes mediante la API OpenAI-compatible: cualquier cliente que apunte a `http://localhost:8000/v1` puede usar el modelo como backend, por ejemplo para generación de texto en herramientas internas o scripts de automatización.
- Procesamiento de documentos en japonés e inglés: el soporte nativo de ambos idiomas y el modo de pensamiento conmutable permiten tareas de resumen, extracción y clasificación en entornos empresariales japoneses.
- Despliegue de modelos MoE de gran tamaño en memoria limitada: Qwen3.6-35B-A3B y Qwen4-35B-A3B leen los pesos desde SSD, reduciendo el uso de memoria a entre 8 y 13 GB, lo que hace viables modelos de 35B en portátiles con 16 GB de RAM.
- Evaluación comparativa de rendimiento energético: la aplicación incluye una pestaña de benchmarks y el autor publica mediciones de potencia (julios por token), velocidad (tokens por segundo) y temperatura para NPU, iGPU y CPU, útil para decidir la plataforma de despliegue.
- Prototipado de agentes con razonamiento multi-paso: el modo de pensamiento y la API compatible con OpenAI permiten conectar el motor a frameworks de agentes que esperan un endpoint estándar.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad y eficiencia energética del motor, no benchmarks de calidad de modelos (MMLU, HumanEval, GSM8K no están disponibles).

| Medición | Valor |
|---|---|
| Gemma 4 E4B en NPU 3720 | 7,2 tok/s; descarga 4,3 GB; memoria ~6 GB (8,5 GB con imagen) |
| Qwen3.5-9B en NPU 3720 | 4,1 tok/s; descarga 5,3 GB; memoria ~11 GB |
| Qwen3.5-9B NF4 en Lunar Lake | ~15 tok/s (aproximadamente el doble que la versión normal) |
| Qwen3.6-REAP-18B-A3B en NPU 3720 | 6,8 tok/s; descarga 9,6 GB; memoria ~12 GB |
| Qwen3.6-35B-A3B en NPU 3720 | 7,5 tok/s; descarga 17 GB; memoria ~20 GB (8-13 GB desde SSD) |
| Qwen3.6-35B-A3B NF4 en Panther Lake | ~25 tok/s; descarga 17 GB; memoria ~18 GB (8-13 GB desde SSD) |
| Qwen4-35B-A3B en NPU 3720 | 5,4 tok/s (dato parcial en la información disponible) |
| onw 3.0 frente a 2.1.0 en Panther Lake NF4 (Granite, llm-jp) | Generación 1,4-1,6x; prompt 2,5-3,1x; conversación larga 2-3x; caché 1/6; memoria pico ~20 % menos |
| Consumo por token en Lunar Lake | 30-40 % menor que iGPU (llama.cpp) y 30-40 % menor que CPU, con y sin prelectura |

## Requisitos de hardware

- NPU Intel integrada en procesadores Core Ultra: series 1 y 2 (Meteor Lake, Arrow Lake, Lunar Lake) y serie 3 (Panther Lake).
- Sistema operativo: Windows 11 o Ubuntu 22.04 o posterior.
- En Ubuntu, driver de NPU `linux-npu-driver` 1.38 o superior; versiones anteriores producen respuestas vacías en modelos LFM2 convertidos manualmente.
- Espacio en disco: aproximadamente 1 GB para el motor más entre 2 y 21 GB para los modelos.
- Memoria: entre ~6 GB (Gemma 4 E4B) y ~20 GB (Qwen3.6-35B-A3B); las variantes con lectura desde SSD bajan a 8-13 GB.
- Las variantes NF4 requieren Lunar Lake o posterior; no funcionan en Meteor Lake ni Arrow Lake.
- No requiere GPU dedicada ni conocimientos de Python o git; el instalador de Windows ofrece instalar Python 3.12 si no está presente.
- Opciones de despliegue: aplicación de escritorio propia con servidor OpenAI-compatible integrado; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primera compilación para NPU de 10 a 30 minutos; cargas posteriores de unos 20 segundos; velocidades de generación de 4,1 a 25 tok/s según modelo y plataforma (ver tabla de benchmarks).

## Comparativa con modelos similares

| Aspecto | onw | llama.cpp (GGUF) | Ollama |
|---|---|---|---|
| Tipo | Motor de inferencia para NPU Intel | Motor de inferencia CPU/GPU | Gestor y servidor de modelos sobre llama.cpp |
| Hardware objetivo | NPU de Core Ultra | CPU, GPU NVIDIA/AMD/Intel | CPU y GPU |
| Modelos soportados | Catálogo convertido propio (Gemma 4, Qwen3.5, Qwen3.6, Qwen4) | Amplio catálogo GGUF | Amplio catálogo GGUF |
| API OpenAI-compatible | Sí, en `localhost:8000/v1` | Sí, mediante `llama-server` | Sí |
| Eficiencia energética | 30-40 % menos consumo por token que iGPU y CPU en Lunar Lake | Referencia en iGPU | Depende del backend |
| Licencia | Apache 2.0 | MIT | MIT |
| Disponibilidad | Windows 11 y Ubuntu 22.04+ | Multiplataforma | Multiplataforma |

Frente a llama.cpp y Ollama, onw se diferencia por ejecutar exclusivamente en NPU y por su catálogo cerrado de modelos preconvertidos; a cambio, pierde la portabilidad y la amplitud de modelos GGUF. No se dispone de comparativas de calidad de modelo con otras alternativas porque el repositorio no publica benchmarks de precisión.

## Limitaciones y advertencias

- Solo funciona en procesadores Intel Core Ultra con NPU; no hay soporte para CPU, GPU dedicada ni plataformas AMD o Apple.
- El catálogo de modelos está limitado a los repositorios convertidos por el autor; no se pueden cargar pesos GGUF o safetensors arbitrarios sin conversión.
- La primera compilación para NPU tarda entre 10 y 30 minutos, lo que penaliza el arranque inicial y los cambios de modelo.
- Las variantes NF4 requieren Lunar Lake o posterior y no son compatibles con Meteor Lake ni Arrow Lake.
- En Ubuntu, versiones del driver de NPU anteriores a la 1.38 provocan respuestas vacías en modelos LFM2 convertidos manualmente.
- El proyecto tiene 0 descargas y 4 likes en el momento de la consulta, con fecha de creación en 2026; la madurez y el soporte comunitario son limitados.
- No hay información sobre sesgos, tasas de alucinación, longitud de contexto ni evaluación de calidad de los modelos del catálogo.
- Los idiomas soportados se limitan a japonés e inglés; el rendimiento en castellano no está documentado.
- La licencia Apache 2.0 permite uso comercial del motor, pero cada modelo del catálogo puede tener su propia licencia que debe verificarse por separado.
- El instalador se distribuye mediante ejecución directa de scripts remotos (`irm ... | iex` en Windows, `curl ... | bash` en Ubuntu), lo que exige revisar el contenido antes de ejecutarlo en entornos de producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ryugyosoft/onw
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
- Script de instalación para Windows: https://huggingface.co/ryugyosoft/onw/blob/main/install.ps1
- Script de instalación para Ubuntu: https://huggingface.co/ryugyosoft/onw/blob/main/install.sh
- Driver de NPU para Linux: https://github.com/intel/linux-npu-driver
