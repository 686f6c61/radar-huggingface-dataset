# ryugyosoft/npue

## Resumen

`ryugyosoft/npue` es un repositorio de Hugging Face asociado al proyecto **onw** ("俺のNPUがこんなに動くわけない", *Mi NPU no debería moverse tanto*), un motor de inferencia desarrollado por ryugyosoft para ejecutar modelos de lenguaje **exclusivamente sobre la NPU de Intel** (Intel Core Ultra: Meteor Lake, Arrow Lake, Lunar Lake y Panther Lake). El repositorio se etiqueta con `openvino`, `npu`, `intel-npu`, `moe` e `inference-engine`, y usa la librería OpenVINO, con un tamaño de repositorio de 0,9 GB.

El proyecto sigue el mismo modelo de separación que llama.cpp y GGUF: el motor se descarga por un lado y los modelos convertidos por otro, de modo que un único binario ejecuta cualquier modelo ya convertido. onw 3.0 incluye además un plugin y compilador de NPU de OpenVINO reescritos para el proyecto, con grafos fusionados que reducen el peso de la caché compilada y mejoran la velocidad de generación y de preprocesado del prompt.

La relevancia del proyecto es de eficiencia energética: al ejecutar la inferencia en la NPU en lugar de la iGPU o la CPU, el consumo por token medido en Lunar Lake se reduce entre un 30 y un 40 % respecto a llama.cpp sobre iGPU y CPU, con temperaturas más bajas y ventiladores a bajas revoluciones. El repositorio incluye servidor compatible con la API de OpenAI y una interfaz de chat en navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia (no un modelo único); soporta grafos `gemma4`, `qwen3_5`, `qwen3_5_moe`, `qwen4_moe` y modelos Gated DeltaNet híbridos |
| Parametros totales | No disponible (depende del modelo cargado en el motor) |
| Parametros activos | No disponible (los modelos MoE del catálogo son 18B-A3B y 35B-A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos NF4 por canal (variantes `-nf4-onw`, solo Lunar Lake en adelante); cuantización nativa del plugin NPU de OpenVINO |
| Idiomas soportados | Japonés (`ja`), inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (grafo compilado para NPU); no GGUF ni safetensors |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado, sino el **motor onw** y su cadena de conversión a grafos OpenVINO para NPU. La versión 3.0 reescribe el plugin y el compilador de NPU de OpenVINO para el proyecto: los grafos compilados dejan de almacenar los pesos (la caché pasa a ser inferior a una décima parte del tamaño del modelo) y se usa por defecto un grafo fusionado que calcula cada segmento en una sola llamada a la NPU. Según el autor, en Panther Lake con las variantes NF4 de Granite y llm-jp esto supone 1,4–1,6× más velocidad de generación, 2,5–3,1× en prompt, 2–3× en generación con conversaciones largas, caché 6× menor y aproximadamente un 20 % menos de memoria pico frente a la versión 2.1.0.

El motor soporta arquitecturas heterogéneas: modelos densos, MoE con expertos compartidos (Qwen3.5/3.6/4), híbridos Gated DeltaNet con atención con puerta, y modelos con codificador de imagen y vídeo. Para las variantes NF4 se emplea además decodificación especulativa con MTP (multi-token prediction) como método de prelectura. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni etapas de RLHF/DPO, ya que el repositorio no entrena modelos propios.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (thinking) conmutable en los modelos del catálogo.
- Entrada multimodal: texto e imagen en todos los modelos listados; imagen y vídeo en los modelos de la familia Qwen.
- Ejecución de modelos MoE con expertos dispersos (8 de 256 expertos activos en Qwen3.6-35B-A3B) y modelos con REAP (128 de 256 expertos).
- Servidor HTTP compatible con la API de OpenAI en `http://localhost:8000/v1`, consumible desde aplicaciones externas.
- Interfaz de chat en navegador con historial de conversaciones.
- Gestión de modelos desde la aplicación de escritorio (descarga, carga, selección) con notificación de actualizaciones.
- Decodificación especulativa MTP en las variantes NF4 (Lunar Lake y posteriores).
- Soporte de japonés e inglés.
- No se menciona soporte de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- **Asistente local en portátil con Intel Core Ultra**: el motor ejecuta modelos de 4 a 35 mil millones de parámetros íntegramente en la NPU, con consumo por token un 30–40 % inferior a la iGPU y la CPU, lo que permite sesiones largas sin que el ventilador suba de revoluciones.
- **Servidor de inferencia local compatible con OpenAI**: cualquier cliente que hable con la API de OpenAI puede apuntar a `http://localhost:8000/v1` y usar el modelo cargado, lo que facilita integrar el motor en herramientas existentes sin cambiar código.
- **Análisis de imágenes y vídeo en el dispositivo**: los modelos Qwen3.5/3.6/4 con codificador de imagen y vídeo permiten describir o resumir contenido visual sin enviar datos a la nube, con un consumo de memoria de unos 11–20 GB según el modelo.
- **Despliegue de modelos MoE grandes en hardware de consumo**: Qwen3.6-35B-A3B-onw (17 GB de descarga, unos 20 GB de memoria, o 8–13 GB leyendo desde SSD) ofrece un modelo de 35B con 3B activos a 7,5 tok/s en NPU 3720, algo inviable en CPU o iGPU de un portátil.
- **Procesamiento de documentos en japonés e inglés**: el soporte de `ja` y `en` y el modo de pensamiento conmutable permiten tareas de resumen, extracción y traducción con control del coste de razonamiento.
- **Entornos con restricciones de privacidad**: al ejecutarse todo en la NPU local, sin conexión a internet tras la descarga inicial, es adecuado para datos sensibles que no pueden salir del equipo.
- **Evaluación comparativa de eficiencia energética**: el proyecto publica mediciones de potencia por token, velocidad y temperatura entre NPU, iGPU y CPU, útiles para estudios de eficiencia en inferencia en el borde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de rendimiento del motor:

| Metrica | Valor |
|---|---|
| Generación, Gemma 4 E4B en NPU 3720 | 7,2 tok/s |
| Generación, Qwen3.5-9B en NPU 3720 | 4,1 tok/s |
| Generación, Qwen3.5-9B NF4 en Lunar Lake | aprox. 15 tok/s (2× la versión normal) |
| Generación, Qwen3.6-REAP-18B-A3B en NPU 3720 | 6,8 tok/s |
| Generación, Qwen3.6-35B-A3B en NPU 3720 | 7,5 tok/s |
| Generación, Qwen3.6-35B-A3B NF4 en Panther Lake | aprox. 25 tok/s |
| Generación, Qwen4-35B-A3B en Panther Lake | 5,4 tok/s |
| Mejora onw 3.0 frente a 2.1.0 (NF4, Panther Lake) | 1,4–1,6× generación; 2,5–3,1× prompt; 2–3× conversación larga |
| Reducción de caché compilada (onw 3.0) | 6× menor (menos de 1/10 del modelo) |
| Reducción de memoria pico (onw 3.0) | aprox. 20 % |
| Consumo por token en Lunar Lake | 30–40 % menos que iGPU (llama.cpp) y que CPU |

## Requisitos de hardware

- **Hardware obligatorio**: PC con Intel Core Ultra y NPU (Meteor Lake, Arrow Lake, Lunar Lake o Panther Lake). No funciona en GPU NVIDIA, AMD ni CPU sin NPU.
- **Sistema operativo**: Windows 11 o Ubuntu 22.04 o posterior; en Ubuntu se requiere el driver `linux-npu-driver` 1.38 o superior (versiones anteriores producen respuestas vacías en modelos LFM2).
- **Almacenamiento**: unos 1 GB para el motor más entre 2 y 21 GB para los modelos del catálogo.
- **Memoria**: desde unos 6 GB (Gemma 4 E4B, 8,5 GB durante el procesamiento de imagen) hasta unos 20 GB (Qwen3.6-35B-A3B), reducible a 8–13 GB si se lee desde SSD.
- **Compilación inicial**: entre 10 y 30 minutos la primera vez que se carga un modelo; las cargas posteriores tardan unos 20 segundos.
- **Variantes NF4**: requieren Lunar Lake o posterior; las variantes MTP de prelectura también.
- **Opciones de despliegue**: instalador de una línea para Windows (PowerShell) y Ubuntu (bash); aplicación de escritorio con bandeja del sistema; servidor OpenAI-compatible; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: según la tabla de benchmarks anterior; el motor no publica cifras de latencia de primera token.

## Comparativa con modelos similares

| Proyecto | Plataforma objetivo | Formatos | Licencia | Modelos soportados |
|---|---|---|---|---|
| onw (ryugyosoft/npue) | NPU de Intel Core Ultra | OpenVINO IR + plugin NPU propio | Apache 2.0 | Gemma 4, Qwen3.5/3.6/4, MoE, híbridos Gated DeltaNet, multimodal |
| llama.cpp | CPU, GPU (CUDA, Metal, Vulkan), iGPU | GGUF | MIT | Amplio catálogo de arquitecturas |
| OpenVINO GenAI (Intel) | CPU, iGPU, NPU | OpenVINO IR | Apache 2.0 | Catálogo oficial de modelos convertidos |
| Ollama | CPU y GPU | GGUF | MIT | Catálogo amplio |

La diferencia principal de onw frente a OpenVINO GenAI es el plugin y compilador de NPU reescritos, con grafos fusionados y caché sin pesos, además del soporte de MoE disperso y de decodificación especulativa MTP en NPU. Frente a llama.cpp, onw no compite en cobertura de hardware (solo NPU de Intel) sino en consumo energético y temperatura en ese hardware concreto.

## Limitaciones y advertencias

- **Dependencia total de hardware Intel**: requiere un Core Ultra con NPU; no hay soporte para GPU NVIDIA, AMD, Apple Silicon ni CPU genérica.
- **Licencia Apache 2.0 del motor**, pero los modelos descargados tienen sus propias licencias (Gemma, Qwen), que deben revisarse por separado antes de uso comercial.
- **Idiomas limitados**: la model card declara japonés e inglés; el rendimiento en castellano no está documentado.
- **Compilación inicial lenta**: 10–30 minutos en la primera carga de cada modelo.
- **Driver de NPU en Linux**: versiones anteriores a 1.38 producen fallos silenciosos en modelos LFM2 (respuestas que se cortan y emiten tokens especiales).
- **Repositorio con 0 descargas y 4 likes**: proyecto muy reciente (creado en septiembre de 2026), sin validación comunitaria amplia ni benchmarks de calidad publicados.
- **Riesgo de alucinación**: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación para los modelos del catálogo.
- **Variantes NF4 y MTP restringidas**: solo funcionan en Lunar Lake y posteriores; en hardware anterior no son utilizables.
- **Memoria en modelos grandes**: Qwen3.6-35B-A3B requiere unos 20 GB de memoria, lo que puede superar la RAM disponible en equipos con 16 GB.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ryugyosoft/npue
- Proyecto onw: https://huggingface.co/ryugyosoft/onw
- Modelo Gemma 4 E4B para onw: https://huggingface.co/ryugyosoft/gemma-4-E4B-it-onw
- Modelo Qwen3.5-9B para onw: https://huggingface.co/ryugyosoft/Qwen3.5-9B-onw
- Modelo Qwen3.5-9B NF4 para onw: https://huggingface.co/ryugyosoft/Qwen3.5-9B-nf4-onw
- Modelo Qwen3.6-REAP-18B-A3B para onw: https://huggingface.co/ryugyosoft/Qwen3.6-REAP-18B-A3B-onw
- Modelo Qwen3.6-35B-A3B para onw: https://huggingface.co/ryugyosoft/Qwen3.6-35B-A3B-onw
- Modelo Qwen3.6-35B-A3B NF4 para onw: https://huggingface.co/ryugyosoft/Qwen3.6-35B-A3B-nf4-onw
- Modelo Qwen4-35B-A3B para onw: https://huggingface.co/ryugyosoft/Qwen4-35B-A3B-onw
- Driver de NPU para Linux: https://github.com/intel/linux-npu-driver
