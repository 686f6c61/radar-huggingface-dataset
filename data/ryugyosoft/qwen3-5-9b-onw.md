# ryugyosoft/Qwen3.5-9B-onw

## Resumen

Qwen3.5-9B-onw es una conversión del modelo Qwen/Qwen3.5-9B de Alibaba Qwen, publicada por el usuario ryugyosoft, pensada para ejecutarse exclusivamente sobre la NPU integrada de los procesadores Intel Core Ultra mediante el motor onw ("ore no NPU ga konna ni ugoku wake nai", un juego de palabras sobre "mi NPU no puede funcionar tan bien"). El repositorio contiene únicamente los pesos convertidos y los grafos OpenVINO; el motor de inferencia se distribuye por separado. El modelo original tiene 9.000 millones de parámetros y una arquitectura híbrida que combina Gated DeltaNet con atención con compuertas.

La relevancia de esta ficha no está en el modelo base, sino en el artefacto de despliegue: según el autor, es la primera implementación pública que ejecuta un modelo híbrido con Gated DeltaNet, incluyendo entrada de imagen, sobre una NPU Intel. OpenVINO oficial solo soporta Qwen3.5 en CPU y GPU, de modo que esta conversión abre un camino de inferencia local de bajo consumo en equipos de sobremesa y portátiles con Meteor Lake, Arrow Lake, Lunar Lake o Panther Lake.

El paquete pesa 5,3 GB tras la versión 2 (frente a 9,4 GB de la v1), con un conjunto de trabajo de unos 11 GB en memoria, y alcanza 4,1 tok/s de generación en una NPU 3720 (Core Ultra 9 285HX). Es, por tanto, un modelo orientado a privacidad y despliegue en el borde, no a máximo rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 32 capas, 24 de Gated DeltaNet y 8 de atención con compuertas |
| Parametros totales | 9 000 millones (modelo base Qwen3.5-9B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (el motor procesa prompts de 1024 y 64 tokens por bloque; la ventana nativa del modelo base no se indica) |
| Tipos de cuantizacion | INT4 por grupos de 128 en los bloques del transformer, INT8 en el codificador visual y en la capa de salida, INT4 en los embeddings |
| Idiomas soportados | inglés y japonés (según etiquetas del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos OpenVINO (`.xml` + `.bin`) para el motor onw; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura híbrida de 32 capas en la que 24 son bloques Gated DeltaNet (un mecanismo de estado lineal con decaimiento por compuerta) y 8 son bloques de atención con compuertas. Esta mezcla reduce el coste de atención en contextos largos manteniendo la calidad de un transformer convencional. El repositorio no documenta el proceso de entrenamiento, el volumen de tokens, la composición del corpus ni si hubo RLHF o DPO; esos datos pertenecen a la model card del modelo original y no se incluyen aquí.

La conversión de ryugyosoft es donde reside la innovación técnica. Las 32 capas se agrupan en 4 segmentos de 8 capas más una capa de salida independiente, cada uno compilado como grafo estático. DeltaNet se ejecuta en dos formas: una matriz de un solo token para decodificación autoregresiva y una forma de chunk paralelo con inversa exacta por duplicación de bloque para el preprocesado de 16 tokens. Para evitar desbordamientos en FP16, las salidas pequeñas se escalan por 1024 y la RMSNorm con compuerta posterior se preprocesa en consecuencia. El codificador de imagen es un ViT de 27 capas convertido a un único grafo estático de 512×512 que produce 256 tokens, con las posiciones MRoPE calculadas en el host. La versión 2 comparte los pesos de segmento entre las variantes de 1 y 16 tokens, cuantiza los embeddings a INT4 y el codificador visual a INT8.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y japonés.
- Comprensión de imagen y texto combinados (pipeline `image-text-to-text`), con entrada de 512×512 y 256 tokens visuales.
- Razonamiento y respuesta a preguntas sobre contenido visual, al heredar las capacidades del Qwen3.5-9B original.
- Servicio mediante API compatible con OpenAI en `http://localhost:8000/v1`, lo que permite integrarlo con clientes y SDK existentes.
- Procesado de prompts largos por bloques: 16 tokens por bloque en el modo base y 64 tokens por bloque con onw 2.0 o superior.
- Ejecución totalmente local sobre NPU, sin acceso a red ni a GPU, lo que aporta aislamiento de datos.
- Soporte de tool calling y de agentes: no disponible en la información proporcionada para esta conversión concreta.

## Casos de uso

- Asistente conversacional local con privacidad estricta: el modelo corre íntegramente en la NPU del portátil, de modo que ninguna consulta sale del equipo. Adecuado para entornos sanitarios, jurídicos o corporativos donde no se permite enviar datos a la nube, a cambio de asumir 4,1 tok/s de generación.
- Descripción y análisis de imágenes en el borde: con el codificador ViT de 512×512 integrado, se puede usar para clasificar, resumir o responder preguntas sobre capturas de pantalla, documentos escaneados o fotografías sin subirlas a un servicio externo.
- Automatización de escritorio en Windows 11: al exponer una API compatible con OpenAI en localhost, herramientas de automatización y scripts existentes pueden invocar el modelo sin cambios de código, siempre que toleren la latencia de la NPU.
- Procesamiento por lotes de documentos en equipos sin GPU dedicada: los portátiles con Core Ultra y NPU pueden ejecutar tareas de extracción y resumen en segundo plano con un consumo energético muy inferior al de una GPU, aprovechando el preprocesado de prompts a 80-87 tok/s con bloques de 1024 tokens.
- Desarrollo y pruebas de aplicaciones de IA en local: sirve como backend de pruebas para validar prompts, flujos de imagen-texto y formatos de mensajes antes de desplegar en infraestructura mayor, evitando costes de API.
- Demostraciones y docencia sobre inferencia en el borde: el paquete de 5,3 GB y la instalación de una línea permiten montar talleres prácticos sobre cuantización INT4, grafos OpenVINO y aceleración por NPU en hardware de consumo.
- Prototipado de asistentes en japonés e inglés: el soporte nativo de ambos idiomas cubre casos de atención al cliente bilingüe en mercados nipones sin necesidad de modelos adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta métricas de ejecución medidas en una NPU 3720 (Core Ultra 9 285HX):

| Metrica | Valor medido |
|---|---|
| Velocidad de generación | 4,1 tok/s (con verificación de lectura anticipada) |
| Procesado de prompt con imagen | 281 tokens: 0,5 s para la imagen + 8,0 s de proceso |
| Prompt largo de 1024 tokens (onw 2.0+) | 80-87 tok/s en NPU 3720; hasta 105 tok/s en Panther Lake |
| Tamaño de descarga | 5,3 GB (v2) |
| Memoria de trabajo tras carga | aproximadamente 11 GB |
| Primer arranque (compilación para NPU) | aproximadamente 13 minutos |
| Arranques posteriores | aproximadamente 20 segundos |

El autor indica que la predicción del primer token coincide con bf16 en las pruebas realizadas, aunque la formulación puede divergir del modelo original a partir de unos pocos tokens.

## Requisitos de hardware

- NPU Intel integrada en Core Ultra de series 1 y 2 (Meteor Lake, Arrow Lake, Lunar Lake) y serie 3 (Panther Lake). No se soportan CPU ni GPU como dispositivo de ejecución en esta conversión.
- Sistema operativo: Windows 11 o Ubuntu 22.04 en adelante.
- Memoria: alrededor de 11 GB de conjunto de trabajo tras la carga, más el espacio para el paquete de 5,3 GB en disco.
- Almacenamiento: 5,3 GB para los pesos de la v2; la v1 requiere 9,4 GB.
- No cabe en GPU de consumo porque no se ejecuta en GPU; la NPU es el único acelerador previsto.
- Despliegue: motor onw (instalación mediante script de PowerShell en Windows o `curl | bash` en Ubuntu), ventana gráfica propia o servidor con API compatible con OpenAI; también `onw serve <carpeta>` sobre una descarga con `hf download`.
- No se soportan vLLM, llama.cpp, Ollama ni TGI con este formato de pesos.
- Latencia: 4,1 tok/s de generación y 80-87 tok/s de preprocesado de prompts largos en NPU 3720; el primer arranque exige unos 13 minutos de compilación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ejecución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-onw | 9 000 M | no disponible | NPU Intel vía onw | Apache 2.0 | Hugging Face, 41 descargas |
| Qwen/Qwen3.5-9B (original) | 9 000 M | no disponible | CPU/GPU con OpenVINO, frameworks habituales | Apache 2.0 | Hugging Face |
| ryugyosoft/Qwen3.5-9B-npu (versión autónoma) | 9 000 M | no disponible | NPU Intel, paquete independiente | Apache 2.0 | Hugging Face |

La comparación relevante es frente al modelo base: misma arquitectura y licencia, pero distinto formato de pesos y distinto motor. Frente a alternativas de otros fabricantes en el rango de 8-9 000 millones de parámetros no se dispone de datos de rendimiento comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona sobre NPU Intel Core Ultra; no hay soporte para CPU, GPU, AMD, Apple Silicon ni Qualcomm.
- La generación a 4,1 tok/s es lenta para uso interactivo exigente; el primer arranque de 13 minutos complica los despliegues efímeros.
- El conjunto de trabajo de 11 GB supera la memoria de muchos equipos ligeros y limita la ejecución concurrente con otras cargas.
- Idiomas limitados a inglés y japonés según las etiquetas del repositorio; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- Riesgo de alucinación inherente al modelo base, agravado por la cuantización INT4 por grupos de 128, que puede alterar la formulación a partir de unos pocos tokens.
- La cuantización INT4 e INT8 no es sin pérdidas; el autor solo verifica la coincidencia del primer token con bf16.
- Sesgos del modelo original no evaluados ni documentados en esta conversión.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad de la conversión ni sobre el cumplimiento de las condiciones del modelo base en producción.
- Dependencia de un motor de terceros (onw) mantenido por un único autor, con riesgo de abandono o cambios incompatibles entre versiones.
- El repositorio tiene 41 descargas y ningún "like", por lo que la validación comunitaria es prácticamente nula.

## Enlaces

- Repositorio del modelo: https://huggingface.co/ryugyosoft/Qwen3.5-9B-onw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Motor onw: https://huggingface.co/ryugyosoft/onw
- Documentación técnica de onw: https://huggingface.co/ryugyosoft/onw/blob/main/TECHNICAL.md
- Versión autónoma para NPU: https://huggingface.co/ryugyosoft/Qwen3.5-9B-npu
- README en inglés: https://huggingface.co/ryugyosoft/Qwen3.5-9B-onw/blob/main/README_en.md
