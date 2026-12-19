# Wa1k3r/MedGemma-2-26B-A4B-it-LexiSuite-AIO-Image

## Resumen

MedGemma-2-26B-A4B-it-LexiSuite-AIO-Image es una imagen de arranque para USB publicada por Wa1k3r que integra el modelo médico MedGemma 2 26B-A4B de Google, cuantizado a Q4_K_M (16,9 GB) junto con su torre de visión (1,1 GB, BF16), dentro de un entorno LexiSuite Developer completo basado en Rust. El objetivo no es distribuir pesos sueltos, sino ofrecer un sistema operativo arrancable que pone en marcha un modelo multimodal de imagen y texto en la GPU local sin descargas adicionales ni dependencias en la nube.

El modelo subyacente es un mixture-of-experts de 26.000 millones de parámetros totales con aproximadamente 4.000 millones activos por token (de ahí el sufijo A4B), especializado en tareas médicas y de imagen-texto. La imagen se distribuye como archivo comprimido de 19,1 GB que se expande a 26,8 GB, requiere un USB de 32 GB o más y está pensada para tarjetas Vulkan con memoria suficiente, con la Radeon RX 7900 XTX (24 GB) como referencia probada.

Su relevancia radica en la combinación de tres factores poco habituales: un modelo médico multimodal de código abierto bajo licencia de Google, una cuantización propia generada directamente desde el checkpoint BF16, y un stack de inferencia (LexiEngine) y agentes (LexiAgent) escrito en Rust que funciona íntegramente en local. Es material de desarrollo e investigación, no un producto clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (familia Gemma 4), con torre de visión independiente |
| Parametros totales | 26B |
| Parametros activos | A4B (aproximadamente 4B activos por token) |
| Longitud de contexto | 65.536 tokens (configuración servida y probada en la imagen) |
| Tipos de cuantizacion | Q4_K_M (GGUF); visión en BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | health-ai-developer-foundations (modelo); licencia propia de LexiSuite para el resto de la imagen |
| Formato de pesos | GGUF (modelo y torre de visión), distribuidos dentro de una imagen de disco `.img.xz` |
| Tamaño del repositorio | 56,5 GB |
| Pipeline | image-text-to-text |
| Modelo base | google/medgemma-2-26B-A4B-it |
| Versión de LexiSuite | d85535a (14 de diciembre de 2026, Testing Image 30) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts de la familia Gemma 4, con 26B de parámetros totales y aproximadamente 4B activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamaño. Incorpora una torre de visión separada que procesa imágenes y las proyecta al espacio de representación del modelo de lenguaje, habilitando el pipeline image-text-to-text. La cuantización Q4_K_M fue generada por el cuantizador propio de LexiSuite directamente desde el checkpoint BF16 de Google, no desde una conversión intermedia.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. El autor indica que la torre de visión corresponde a la "versión 2" de su conversión y que se activa mediante la variable de entorno `LEXI_GEMMA4_VISION=1` junto con el parámetro `--mmproj`, gestión que LexiPanel realiza automáticamente.

El stack de inferencia, LexiEngine, está escrito en Rust y soporta backends Vulkan. La imagen incluye además LexiAgent con capacidades de enjambre de agentes (un agente líder reparte tareas entre trabajadores sobre el mismo motor), búsqueda documental y cálculo exacto sobre tablas de datos, y herramientas de ajuste y abliteración para modelos de cualquier precisión.

## Capacidades

- Generación de texto y razonamiento en dominio médico y general.
- Comprensión de imágenes (image-text-to-text) mediante la torre de visión incluida.
- Soporte de tool calling y function calling: el autor reporta 6 de 6 llamadas estructuradas correctas en las rutas de chat, responses y messages.
- Capacidades de agente y razonamiento multi-paso a través de LexiAgent, incluyendo enjambre de agentes con reparto de tareas.
- Búsqueda sobre documentos propios y cálculo exacto a partir de tablas de datos (funciones Knowledge y Tables).
- Contexto largo de hasta 65.536 tokens, con prompts de hasta 48.372 tokens respondidos en las pruebas del autor.
- Capacidades multilingües limitadas al inglés según la model card.
- Modo de visión activable por configuración (`LEXI_GEMMA4_VISION=1` y `--mmproj`).

## Casos de uso

- Asistencia en investigación médica: el modelo puede analizar literatura, resúmenes clínicos o informes en inglés con un contexto de 65.536 tokens, lo que permite cargar documentos extensos completos y hacer preguntas sobre ellos sin fragmentación agresiva.
- Análisis de imágenes médicas en laboratorio: con la torre de visión activada, el modelo responde preguntas sobre imágenes (el autor verificó 4 de 4 preguntas sobre colores y formas), útil para prototipos de clasificación o descripción de imágenes en entornos de investigación.
- Desarrollo de agentes clínicos experimentales: LexiAgent permite construir flujos multi-paso donde un agente líder reparte subtareas entre trabajadores sobre el mismo motor, adecuado para pipelines de extracción y verificación de datos médicos.
- Procesamiento de tablas y registros: las funciones Tables y Knowledge permiten calcular respuestas exactas sobre tablas de datos y buscar en documentos locales, útil para consultas sobre registros estructurados sin salida a la nube.
- Entorno de desarrollo offline: la imagen incluye el toolchain Rust 1.100.1, un almacén de crates y las herramientas `lexi-dev`, de modo que un equipo puede compilar y probar integraciones contra el modelo sin conexión a internet.
- Evaluación de cuantizaciones: al incluir el modelo Q4_K_M y la torre de visión BF16 con sumas SHA-256 verificables, sirve como banco de pruebas reproducible para medir el impacto de la cuantización en tareas médicas multimodales.
- Despliegue en hardware de consumo: con una RX 7900 XTX (24 GB) el modelo completo cabe en una sola tarjeta, lo que permite montar un servidor de inferencia local para demostraciones o formación sin infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta pruebas funcionales sobre una RX 7900 XTX (24 GB) con contexto de 65.536 tokens:

| Prueba | Resultado |
|---|---|
| Solicitudes de prueba respondidas | 62 de 62 |
| Prompt más largo respondido | 48.372 tokens |
| Tool calls estructuradas (chat, responses, messages) | 6 de 6 |
| Preguntas sobre imágenes (colores y forma) | 4 de 4 |
| Comprobaciones de arranque Secure Boot en máquina virtual | 9 de 9 |

## Requisitos de hardware

- VRAM estimada: el modelo Q4_K_M ocupa 16,9 GB y la torre de visión BF16 1,1 GB; con overhead de contexto y KV cache a 65.536 tokens se requiere una GPU de 24 GB para holgura.
- GPU recomendada: Radeon RX 7900 XTX (24 GB, RDNA3), tarjeta de referencia sobre la que el autor validó el funcionamiento completo.
- Otras GPU Vulkan con memoria suficiente también son compatibles según la documentación de LexiSuite.
- No cabe en GPU de consumo de 8, 12 o 16 GB con la configuración completa; para tarjetas menores el autor remite a la imagen de MedGemma 2 E4B.
- Almacenamiento: USB de 32 GB o más (la imagen escrita ocupa 26,8 GB).
- Opciones de despliegue: arranque directo desde USB con LexiSuite Developer (LexiOS sobre Linux 7.4-rc6 y LexiKernel, LexiEngine, LexiPanel y LexiAgent); no se documentan despliegues con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. El autor indica que son builds de desarrollo, no releases cualificados para producción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma 2 26B-A4B (esta imagen, Q4_K_M) | 26B totales, ~4B activos | 65.536 | Sí (visión) | health-ai-developer-foundations | Imagen USB en Hugging Face |
| MedGemma 2 E4B (imagen LexiSuite AIO) | No disponible | No disponible | No disponible | health-ai-developer-foundations | Imagen USB en Hugging Face, para tarjetas menores |
| google/medgemma-2-26B-A4B-it | 26B totales, ~4B activos | No disponible en la información | Sí | health-ai-developer-foundations | Pesos originales BF16 en Hugging Face |

La comparativa se limita a las variantes del propio modelo base y su versión reducida, ya que la información proporcionada no incluye datos de otros modelos médicos de referencia.

## Limitaciones y advertencias

- No apto para uso clínico: el autor advierte explícitamente de que MedGemma es un modelo de investigación y desarrollo, no un dispositivo médico, y que sus respuestas no deben usarse para diagnosticar ni tratar.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente a los modelos de lenguaje; en dominio médico las consecuencias de una respuesta incorrecta son graves, por lo que cualquier salida requiere validación humana.
- Idioma: solo inglés según la model card, lo que limita su uso en entornos hispanohablantes sin traducción intermedia.
- Licencia: el modelo se rige por los términos Health AI Developer Foundations de Google, con restricciones que deben revisarse antes de cualquier uso comercial; el resto de la imagen se rige por la licencia propia de LexiSuite.
- Builds de desarrollo: tanto la imagen como el motor de inferencia se identifican como builds de desarrollo, no cualificados para producción.
- Requisitos de hardware elevados: la configuración completa necesita una GPU de 24 GB y un USB de 32 GB.
- Secure Boot: la imagen está firmada con un certificado de desarrollo, por lo que puede requerir pasos adicionales de configuración en equipos con arranque seguro activado.
- Repositorio con 0 descargas y 2 likes en el momento de la consulta: ecosistema de validación muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Wa1k3r/MedGemma-2-26B-A4B-it-LexiSuite-AIO-Image
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- LexiSuite sin modelo: https://huggingface.co/Wa1k3r/LexiSuite
- Imagen MedGemma 2 E4B: https://huggingface.co/Wa1k3r/medgemma-2-E4B-it-LexiSuite-AIO-Image
- Licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Guía de LexiSuite: https://lexipanel.com/docs/Getting-Started.html
- Documentación de hardware: https://lexipanel.com/docs/Hardware.html
- Notas de versión: https://github.com/W61k3r/LexiSuite-Releases/wiki/Release-Notes
