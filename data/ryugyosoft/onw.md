# ryugyosoft/onw

## Resumen

onw (acrónimo de la frase japonesa «俺のNPUがこんなに動くわけない», que podría traducirse como «no puede ser que mi NPU funcione tan bien») es un motor de inferencia ligero desarrollado por ryugyosoft que permite ejecutar modelos de lenguaje grandes exclusivamente sobre la NPU integrada de los procesadores Intel Core Ultra, sin necesidad de GPU dedicada. El repositorio `ryugyosoft/onw` actúa como distribuidor del motor y del conjunto de utilidades (instaladores para Windows y Ubuntu, servidor con API compatible con OpenAI, interfaz web de chat y guía de conversión de modelos).

El proyecto destaca por su enfoque en eficiencia energética: según las mediciones del autor en Lunar Lake, el consumo por token en la NPU es entre un 30 % y un 40 % inferior al de la iGPU con llama.cpp y frente a la CPU. La versión 3.0 reescribe el plugin y el compilador NPU de OpenVINO para reducir el tamaño de la caché compilada a menos de una décima parte del modelo y fusionar grafos en llamadas únicas a la NPU, con mejoras de 1,4 a 1,6 veces en generación y de 2,5 a 3,1 veces en procesamiento de prompt en Panther Lake.

El modelo distribuido ocupa 0,9 GB en el repositorio y soporta arquitecturas MoE, híbridas Gated DeltaNet y modelos multimodales con entrada de imagen y vídeo (Qwen), además de ofrecer modo de razonamiento conmutables por las etiquetas think. Su licencia Apache 2.0 y su enfoque en hardware de consumo lo convierten en una alternativa relevante para despliegues locales en portátiles y equipos de sobremesa con NPU Intel.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Motor de inferencia para OpenVINO sobre NPU Intel; soporta arquitecturas MoE (`qwen3_5_moe`, `qwen4_moe`), híbridas Gated DeltaNet con atención condicionada (`qwen3_5`), `gemma4` y modelos LFM2 |
| Parámetros totales | No disponible (el repositorio es el motor; los modelos se descargan por separado: desde Gemma 4 E4B hasta Qwen3.6-35B-A3B y Qwen4-35B-A3B) |
| Parámetros activos | No disponible (los modelos MoE referenciados usan 256 expertos con 8 activos más expertos compartidos, según la tabla de modelos del autor) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NF4 por canal (variantes `-nf4-onw`, exclusivas para Lunar Lake o posterior); cuantización INT4/INT8 gestionada por OpenVINO en el resto de modelos |
| Idiomas soportados | Japonés (`ja`) e inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos OpenVINO compilados para la NPU (caché compilada); instalador en PowerShell y bash; biblioteca `openvino` |

## Arquitectura y entrenamiento

onw no es un modelo entrenado, sino un motor de inferencia que reescribe el plugin y el compilador del backend NPU de OpenVINO para optimizar la ejecución de modelos transformadores y MoE sobre esta unidad. Entre sus innovaciones destacan la fusión de subgrafos en una única llamada a la NPU, la reducción de la caché compilada (el autor reporta que la caché queda en menos de 1/10 del tamaño del modelo) y la decodificación especulativa mediante MTP (Multi-Token Prediction) en las variantes `-nf4-onw`. También integra soporte para modelos híbridos Gated DeltaNet con atención condicionada, expertos MoE podados mediante REAP (de 256 expertos se conservan 128 en la variante 18B-A3B) y codificadores de imagen y vídeo para modelos Qwen con capacidad multimodal.

No hay información disponible sobre datasets de entrenamiento, número de tokens o procesos de RLHF/DPO, ya que el proyecto no entrena modelos propios: convierte y compila modelos existentes (Gemma 4, Qwen 3.5/3.6, Qwen 4, LFM2) para ejecutarlos en la NPU. Los datos sobre rendimiento que proporciona el autor se refieren a velocidad de generación y consumo energético medidos en Lunar Lake y Panther Lake, no a benchmarks estándar de calidad.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento conmutable (activado mediante las etiquetas think en modelos compatibles).
- Capacidad multimodal en los modelos Qwen y Gemma: entrada de imagen y, en el caso de Qwen, de vídeo.
- Soporte de arquitecturas MoE con enrutamiento a expertos y expertos compartidos.
- Ejecución de modelos híbridos Gated DeltaNet con atención condicionada (Qwen 3.5, 3.6 y 4).
- API compatible con OpenAI (`http://localhost:8000/v1`) para integración con clientes existentes de chat o herramientas de desarrollo.
- Interfaz web de chat integrada con historial de conversaciones.
- Decodificación especulativa mediante MTP para acelerar la generación en las variantes NF4.
- Instalación simplificada mediante un único comando en Windows y Ubuntu, con notificaciones de actualización desde la bandeja del sistema.
- Gestión de modelos desde la propia aplicación: descarga, selección y carga independiente del motor.

## Casos de uso

- Atención al cliente local en equipos corporativos: el motor expone una API compatible con OpenAI, de modo que una empresa puede desplegar un asistente conversacional en portátiles con Core Ultra sin depender de servicios en la nube ni de GPU dedicadas, aprovechando el bajo consumo para mantener la batería y reducir el ruido de ventiladores.
- Privacidad de datos en sectores regulados: al ejecutarse íntegramente en la NPU del equipo, los textos no salen de la máquina, lo que permite usos como asistencia en la redacción de documentos internos o atención a pacientes en entornos sanitarios donde la residencia de datos es obligatoria.
- Motores de redacción y resumen en oficina portátil: los modelos Gemma 4 E4B o Qwen 3.5 9B permiten resumir correos, generar respuestas o estructurar notas en sistemas con 6 a 11 GB de memoria ocupada, dentro de un portátil convencional con 16 o 32 GB de RAM.
- Asistencia multimodal en escritorio: los modelos Qwen con soporte de imagen y vídeo permiten describir capturas, analizar gráficos o procesar clips breves desde una aplicación de escritorio sin necesidad de tarjeta gráfica dedicada.
- Integración en pipelines de CI/CD mediante la API OpenAI-compatible: un equipo puede levantar el servidor en un nodo con Core Ultra, lanzar peticiones desde scripts y automatizar tareas como revisión de código, generación de changelogs o transformación de documentación técnica con llamadas a `http://localhost:8000/v1`.
- Investigación sobre eficiencia energética en inferencia: la comparativa que aporta el autor (NPU frente a iGPU y CPU con y sin MTP) sirve de base para estudios sobre coste energético por token en portátiles de bajo consumo y para experimentar con arquitecturas MoE e híbridas en hardware heterogéneo.
- Prototipado de aplicaciones conversacionales con modelos de razonamiento: el modo de pensamiento conmutable permite probar agentes de varios pasos en entornos locales sin apenas latencia, útil para validar flujos antes de escalarlos a infraestructura más pesada.

## Benchmarks y rendimiento

| Métrica | Valor (según el autor) | Contexto |
|---|---|---|
| Generación con Gemma 4 E4B | 7,2 tok/s | NPU 3720 |
| Generación con Qwen 3.5-9B | 4,1 tok/s | NPU 3720 |
| Generación con Qwen 3.5-9B NF4 con MTP | ~15 tok/s | Lunar Lake o posterior |
| Generación con Qwen 3.6-REAP-18B-A3B | 6,8 tok/s | NPU 3720 |
| Generación con Qwen 3.6-35B-A3B | 7,5 tok/s | NPU 3720 |
| Generación con Qwen 3.6-35B-A3B NF4 | ~25 tok/s | Panther Lake |
| Generación con Qwen 4-35B-A3B | 5,4 tok/s | Panther Lake |
| Mejora de generación en onw 3.0 frente a 2.1.0 | 1,4 a 1,6 veces | Granada y llm-jp en Panther Lake NF4 |
| Mejora de prompt en onw 3.0 frente a 2.1.0 | 2,5 a 3,1 veces | Panther Lake |
| Reducción de segmentos largos | 2 a 3 veces más rápido | Generación tras conversación larga, Panther Lake |
| Caché compilada | menos de 1/10 del tamaño del modelo en 3.0; en Panther Lake NF4, 1/6 respecto a 2.1.0 | — |
| Reducción de memoria pico | ~20 % respecto a 2.1.0 | Panther Lake NF4 |
| Consumo energético por token | 30 a 40 % menos que iGPU con llama.cpp y que CPU | Lunar Lake |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas aportadas se centran en velocidad de generación, consumo energético y memoria.

## Requisitos de hardware

- NPU: obligatoria, con Intel Core Ultra de series 1 y 2 (Meteor Lake, Arrow Lake, Lunar Lake) o series 3 (Panther Lake). Sin NPU no es posible la ejecución.
- Sistema operativo: Windows 11 o Ubuntu 22.04 o posterior. En Ubuntu se requiere el driver `linux-npu-driver` 1.38 o superior (versiones anteriores provocan resultados erróneos en las capas iniciales de LFM2).
- Espacio en disco: aproximadamente 1 GB para el motor y entre 2 y 21 GB para los modelos; el repositorio del motor ocupa 0,9 GB.
- Memoria del sistema: desde unos 6 GB para Gemma 4 E4B (8,5 GB durante el procesamiento de imágenes) hasta 20 GB para Qwen 3.6-35B-A3B; las variantes NF4 reducen el uso a aproximadamente el 85 % del modelo normal y los modelos Qwen 3.6-35B-A3B pueden leer parte de los pesos desde SSD para trabajar con 8 a 13 GB.
- GPU dedicadas: no son necesarias; el objetivo es ejecutar sobre la NPU integrada.
- Despliegue: instalador de un solo comando en Windows y Ubuntu, interfaz gráfica con bandeja del sistema, servidor con API compatible con OpenAI y modo de chat en el navegador. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y rendimiento: la primera compilación del modelo para la NPU tarda entre 10 y 30 minutos; las cargas posteriores rondan los 20 segundos. Las velocidades de generación están detalladas en la tabla de benchmarks (entre 4,1 y 7,5 tok/s en NPU 3720 y hasta 25 tok/s con MTP en NF4 sobre Panther Lake).

## Comparativa con modelos similares

| Aspecto | onw (NPU Intel) | llama.cpp (iGPU) | llama.cpp (CPU) |
|---|---|---|---|
| Hardware objetivo | NPU Intel Core Ultra | GPU integrada Intel | CPU Intel |
| Consumo por token | 30 a 40 % inferior a iGPU y CPU (Lunar Lake) | Referencia | Referencia |
| Velocidad de generación | 4,1 a 7,5 tok/s en NPU 3720; 25 tok/s con MTP y NF4 en Panther Lake | No disponible | No disponible |
| Soporte de MoE | Sí (`qwen3_5_moe`, `qwen4_moe`) | Sí | Sí |
| Soporte multimodal | Imagen y vídeo (modelos Qwen) | No detallado | No detallado |
| API OpenAI-compatible | Sí, integrada en el motor | No integrada en el motor | No integrada en el motor |
| Licencia | Apache 2.0 | MIT (llama.cpp) | MIT (llama.cpp) |
| Facilidad de instalación | Un comando con instalador gráfico | Requiere compilación o binarios | Requiere compilación o binarios |

No se dispone de datos de comparación con otros motores de inferencia para NPU distintos de OpenVINO u otros motores de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Dependencia estricta del hardware Intel Con NPU; no se ejecuta en equipos sin NPU ni en GPU o CPU de otros fabricantes.
- Idiomas limitados a japonés e inglés según los metadatos; no se ofrece garantía de rendimiento en castellano u otros idiomas, aunque los modelos base subyacentes puedan soportarlos con calidad variable.
- La primera compilación del modelo en la NPU requiere entre 10 y 30 minutos, lo que puede resultar inadecuado para entornos de producción con arranques frecuentes.
- El driver de NPU en Ubuntu debe ser 1.38 o posterior; versiones anteriores producen salidas corruptas en determinadas arquitecturas (LFM2 comprobado en Lunar Lake).
- Las variantes NF4 (con MTP) requieren Lunar Lake o posterior; en equipos más antiguos no están disponibles.
- No hay datos de benchmarks estándar de calidad (MMLU, HumanEval); el autor publica únicamente velocidad, memoria y consumo, por lo que no se puede valorar comparativamente el rendimiento del modelo subyacente.
- La licencia Apache 2.0 cubre el motor, pero cada modelo descargado tiene su propia licencia; conviene verificar la del modelo elegido antes de usarlo comercialmente.
- Los modelos Qwen 3.6-35B-A3B pueden requerir más de 20 GB de RAM en el peor caso; con equipos de 16 GB conviene recurrir a la lectura parcial desde SSD o a variantes reducidas.
- No se documenta el riesgo de alucinación ni los sesgos conocidos del motor o de los modelos subyacentes; al ser un motor de inferencia, estas consideraciones dependen del modelo cargado.
- La información del proyecto es escasa en lo relativo a benchmarks y pruebas independientes; el número de descargas del repositorio es cero en el momento de redactar esta ficha, lo que refleja su estado incipiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ryugyosoft/onw
- Instalador Windows (PowerShell): https://huggingface.co/ryugyosoft/onw/resolve/main/install.ps1
- Instalador Ubuntu (bash): https://huggingface.co/ryugyosoft/onw/resolve/main/install.sh
- Manual de uso (MANUAL.md): https://huggingface.co/ryugyosoft/onw/blob/main/MANUAL.md
- Historial de cambios (CHANGELOG.md): https://huggingface.co/ryugyosoft/onw/blob/main/CHANGELOG.md
- Explicación técnica (TECHNICAL.md): https://huggingface.co/ryugyosoft/onw/blob/main/TECHNICAL.md
- Guía de conversión LFM (CONVERT_LFM.md): https://huggingface.co/ryugyosoft/onw/blob/main/CONVERT_LFM.md
- README en inglés: https://huggingface.co/ryugyosoft/onw/blob/main/README_en.md
- Driver de NPU para Linux: https://github.com/intel/linux-npu-driver
- Modelo Gemma 4 E4B para onw: https://huggingface.co/ryugyosoft/gemma-4-E4B-it-onw
- Modelo Qwen 3.5-9B para onw: https://huggingface.co/ryugyosoft/Qwen3.5-9B-onw
- Modelo Qwen 3.5-9B NF4 para onw: https://huggingface.co/ryugyosoft/Qwen3.5-9B-nf4-onw
- Modelo Qwen 3.6-REAP-18B-A3B para onw: https://huggingface.co/ryugyosoft/Qwen3.6-REAP-18B-A3B-onw
- Modelo Qwen 3.6-35B-A3B para onw: https://huggingface.co/ryugyosoft/Qwen3.6-35B-A3B-onw
- Modelo Qwen 3.6-35B-A3B NF4 para onw: https://huggingface.co/ryugyosoft/Qwen3.6-35B-A3B-nf4-onw
- Modelo Qwen 4-35B-A3B para onw: https://huggingface.co/ryugyosoft/Qwen4-35B-A3B-onw
