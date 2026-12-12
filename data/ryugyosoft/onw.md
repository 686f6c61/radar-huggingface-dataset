# ryugyosoft/onw

## Resumen

onw es un motor de inferencia de LLM diseñado para ejecutarse exclusivamente sobre la NPU integrada de los procesadores Intel Core Ultra, sin recurrir a la CPU ni a la iGPU. Lo desarrolla ryugyosoft y se distribuye bajo licencia Apache 2.0. No es un modelo de lenguaje en sentido estricto, sino una engine acompañada de un catálogo de modelos ya convertidos (Gemma 4, Qwen 3.5, Qwen 3.6, Qwen 4) en formato OpenVINO, con un instalador de una sola línea para Windows 11 y Ubuntu 22.04 o superior.

El proyecto sigue la filosofía de llama.cpp con GGUF: el motor y los pesos se descargan por separado, de modo que un único ejecutable sirve para cualquier modelo del catálogo. Incluye un servidor con API compatible con OpenAI en `http://localhost:8000/v1`, una interfaz de chat en el navegador y soporte para modelos MoE, arquitecturas híbridas con Gated DeltaNet, entrada de imagen y vídeo, y decodificación especulativa MTP. La versión 3.0 incorpora un plugin y compilador de OpenVINO reescritos específicamente para NPU, con grafos fusionados y cachés de compilación reducidas.

Su relevancia actual radica en la eficiencia energética: según mediciones del autor en Lunar Lake, el consumo por token en NPU es entre un 30 % y un 40 % inferior al de la iGPU con llama.cpp y también frente a la CPU, con temperaturas medias más bajas. El repositorio ocupa 0,3 GB (solo el motor y utilidades; los modelos se alojan en repositorios independientes) y declara soporte de japonés e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia sobre OpenVINO; soporta modelos transformer dense, MoE e híbridos con Gated DeltaNet (arquitecturas `gemma4`, `qwen3_5`, `qwen3_5_moe`, `qwen4_moe`) |
| Parametros totales | No aplica al motor; los modelos del catálogo van de 4B efectivos (Gemma 4 E4B) a 35B totales / 3B activos (Qwen 3.6 y Qwen 4) |
| Parametros activos | No aplica al motor; en los MoE del catálogo, 8 de 256 expertos más expertos compartidos (3B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos en precisión original y variantes NF4 con cuantización por canal (solo Lunar Lake en adelante) |
| Idiomas soportados | Japonés e inglés (según los tags del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (grafos compilados para NPU); modelos distribuidos en repositorios separados |

## Arquitectura y entrenamiento

onw no entrena modelos propios: es una engine de inferencia. Su arquitectura interna se basa en el plugin de NPU de OpenVINO, reescrito en la versión 3.0 para generar grafos fusionados que se ejecutan en una sola llamada a la NPU y que, una vez compilados, no retienen los pesos en memoria (la caché resultante es inferior a una décima parte del tamaño del modelo). Soporta tres familias de arquitecturas: transformer dense clásico, MoE con enrutamiento disperso y modelos híbridos que combinan Gated DeltaNet con atención con compuertas.

Entre las innovaciones técnicas destacan la decodificación especulativa MTP (multi-token prediction) en las variantes NF4, el uso de cuantización NF4 por canal para los pesos no pertenecientes a expertos, la carga de tablas de n-gram desde disco en Qwen 4 (11,5 GB que no se cargan en memoria) y la lectura de pesos MoE directamente desde SSD para reducir el pico de memoria de 20 GB a 8-13 GB. No se dispone de información sobre datasets de entrenamiento ni sobre procesos de RLHF o DPO, ya que corresponden a los modelos subyacentes y no al motor.

## Capacidades

- Ejecución de LLM íntegramente en la NPU de Intel Core Ultra, sin uso de CPU ni iGPU para el cómputo principal.
- Soporte de modelos MoE con enrutamiento disperso y arquitecturas híbridas con Gated DeltaNet.
- Entrada multimodal de texto, imagen y vídeo (vídeo en los modelos Qwen con soporte de imagen).
- Modo de razonamiento conmutables (thinking) en los modelos del catálogo que lo exponen.
- Servidor con API compatible con OpenAI (`/v1`), lo que permite integrarlo con clientes y SDK existentes.
- Interfaz de chat web integrada, con gestión de historial de conversaciones.
- Decodificación especulativa MTP en las variantes NF4, con incrementos de velocidad de hasta el doble.
- Instalación automatizada mediante un único comando en PowerShell y Bash, con actualizaciones desde la bandeja del sistema.
- Gestión de modelos desde la propia aplicación: descarga, selección, carga y benchmark.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Asistentes locales de escritorio: un desarrollador puede integrar el endpoint compatible con OpenAI en una aplicación de escritorio y ofrecer chat con contexto multi-turno sin enviar datos a la nube, aprovechando que todo el cómputo ocurre en la NPU local.
- Procesamiento de documentos con imagen: con Gemma 4 E4B o los modelos Qwen con entrada de imagen, se pueden transcribir capturas, analizar diagramas o extraer información de fotografías en un portátil, con un consumo de memoria de unos 6 GB.
- Automatización de flujos internos con privacidad estricta: en entornos donde no se permite salida a Internet, el motor y los modelos se descargan una vez y luego operan en local, sirviendo como backend de resúmenes, clasificación o extracción de entidades.
- Prototipado rápido de aplicaciones LLM: al exponer una API compatible con OpenAI, cualquier código que ya funcione contra la API de OpenAI puede apuntar a `http://localhost:8000/v1` sin cambios, lo que acelera la validación de ideas en hardware de consumo.
- Evaluación de modelos MoE en hardware de bajo consumo: investigadores pueden comparar el rendimiento de Qwen 3.6 35B-A3B o Qwen 4 35B-A3B en una NPU de portátil, con lectura de pesos desde SSD, para estudiar el equilibrio entre latencia y memoria.
- Despliegue en equipos sin GPU dedicada: portátiles con Core Ultra y NPU pueden ejecutar modelos de 4B a 35B sin ventilador a plena carga, lo que resulta adecuado para aulas, oficinas o entornos silenciosos.
- Análisis de vídeo en local: los modelos Qwen con soporte de vídeo permiten resumir o describir clips cortos sin subirlos a servicios externos, útil en periodismo de investigación o auditoría interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos cuantitativos son de velocidad y eficiencia medidos por el autor:

| Modelo | Hardware | Generación | Memoria usada |
|---|---|---|---|
| Gemma 4 E4B IT | NPU 3720 | 7,2 tok/s | ~6 GB (8,5 GB con imagen) |
| Qwen 3.5 9B | NPU 3720 | 4,1 tok/s | ~11 GB |
| Qwen 3.5 9B NF4 | Lunar Lake | ~15 tok/s | ~85 % del dense |
| Qwen 3.6 REAP 18B-A3B | NPU 3720 | 6,8 tok/s | ~12 GB |
| Qwen 3.6 35B-A3B | NPU 3720 | 6,8 tok/s | ~20 GB (8-13 GB desde SSD) |
| Qwen 3.6 35B-A3B NF4 | Panther Lake | ~15,6 tok/s | ~18 GB |
| Qwen 4 35B-A3B | Panther Lake | 5,4 tok/s | No disponible |

En eficiencia energética, el autor reporta que el consumo por token en NPU es un 30-40 % inferior al de la iGPU con llama.cpp y también frente a la CPU en Lunar Lake, con temperaturas medias más bajas durante la generación. La versión 3.0 del motor mejora entre 1,4 y 1,6 veces la generación y entre 2,5 y 3,1 veces el procesamiento de prompt respecto a la 2.1.0 en Panther Lake con modelos NF4.

## Requisitos de hardware

- CPU Intel Core Ultra con NPU integrada: series 1 y 2 (Meteor Lake, Arrow Lake, Lunar Lake) y serie 3 (Panther Lake).
- Sistema operativo Windows 11 o Ubuntu 22.04 o superior.
- En Ubuntu, driver NPU `linux-npu-driver` versión 1.38 o superior; versiones anteriores provocan fallos en las capas iniciales de los modelos LFM2.
- Espacio en disco: aproximadamente 1 GB para el motor más entre 2 y 21 GB para los modelos, según la elección.
- Memoria: desde unos 6 GB para Gemma 4 E4B hasta unos 20 GB para Qwen 3.6 35B-A3B, reducible a 8-13 GB si los pesos MoE se leen desde SSD.
- Las variantes NF4 requieren Lunar Lake o posterior.
- No se especifican GPU dedicadas compatibles; el motor está diseñado para NPU, no para CUDA ni ROCm.
- Opciones de despliegue: instalador propio para Windows y Ubuntu, servidor integrado con API OpenAI, interfaz web y aplicación de bandeja del sistema. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primera compilación del grafo en NPU de 10 a 30 minutos; cargas posteriores de unos 20 segundos. Throughput de generación entre 4,1 y 15,6 tok/s según modelo y hardware.

## Comparativa con modelos similares

| Característica | onw | llama.cpp | Ollama |
|---|---|---|---|
| Tipo | Motor de inferencia para NPU Intel | Motor de inferencia multiplataforma | Gestor y servidor de modelos |
| Hardware objetivo | NPU de Intel Core Ultra | CPU, GPU (CUDA, Metal, Vulkan) | CPU y GPU |
| Formatos de pesos | OpenVINO IR | GGUF | GGUF |
| Soporte MoE | Sí | Sí | Sí |
| API compatible con OpenAI | Sí | Sí (servidor integrado) | Sí |
| Licencia | Apache 2.0 | MIT | MIT |
| Instalación | Comando único con instalador gráfico | Compilación o binarios | Instalador con CLI |
| Eficiencia energética | Optimizada para NPU de bajo consumo | Depende del backend | Depende del backend |

No se dispone de información sobre modelos comparables directos en el nicho de motores para NPU Intel, por lo que la comparación se limita a herramientas de propósito general.

## Limitaciones y advertencias

- El motor solo funciona en hardware Intel Core Ultra con NPU; no es portable a otras plataformas.
- La primera compilación del grafo para NPU tarda entre 10 y 30 minutos, lo que penaliza la experimentación rápida con modelos nuevos.
- Las variantes NF4 requieren Lunar Lake o posterior y no funcionan en Meteor Lake ni Arrow Lake.
- En Ubuntu, versiones del driver NPU anteriores a la 1.38 provocan respuestas vacías en modelos LFM2.
- El catálogo de modelos es reducido y depende de conversiones propias del autor; no se documenta compatibilidad con pesos de terceros en otros formatos.
- No se dispone de información sobre sesgos, tasas de alucinación ni evaluación de calidad de los modelos subyacentes en esta ficha.
- La longitud de contexto soportada no está documentada.
- El soporte de idiomas declarado se limita a japonés e inglés; el rendimiento en castellano no está verificado.
- Aunque la licencia del motor es Apache 2.0, cada modelo del catálogo puede tener su propia licencia, que debe verificarse antes de un uso comercial.
- El proyecto tiene 0 descargas y 4 likes en el momento de la consulta, lo que indica una adopción todavía muy limitada y un riesgo de mantenimiento a largo plazo.
- No se documenta soporte de tool calling ni de razonamiento agéntico multi-paso, lo que limita su uso en pipelines complejos.

## Enlaces

- Repositorio principal: https://huggingface.co/ryugyosoft/onw
- Modelo Gemma 4 E4B: https://huggingface.co/ryugyosoft/gemma-4-E4B-it-onw
- Modelo Qwen 3.5 9B: https://huggingface.co/ryugyosoft/Qwen3.5-9B-onw
- Modelo Qwen 3.5 9B NF4: https://huggingface.co/ryugyosoft/Qwen3.5-9B-nf4-onw
- Modelo Qwen 3.6 REAP 18B-A3B: https://huggingface.co/ryugyosoft/Qwen3.6-REAP-18B-A3B-onw
- Modelo Qwen 3.6 35B-A3B: https://huggingface.co/ryugyosoft/Qwen3.6-35B-A3B-onw
- Modelo Qwen 3.6 35B-A3B NF4: https://huggingface.co/ryugyosoft/Qwen3.6-35B-A3B-nf4-onw
- Modelo Qwen 4 35B-A3B: https://huggingface.co/ryugyosoft/Qwen4-35B-A3B-onw
- Driver NPU para Linux: https://github.com/intel/linux-npu-driver
