# ryugyosoft/Qwen3.5-9B-onw

## Resumen

Qwen3.5-9B-onw es una conversión del modelo Qwen/Qwen3.5-9B de Alibaba Qwen al formato del motor onw, un runtime de código abierto desarrollado por ryugyosoft que permite ejecutar modelos de lenguaje exclusivamente sobre la NPU de Intel, sin necesidad de GPU. El modelo mantiene la arquitectura híbrida Gated DeltaNet más atención con compuertas del original (32 capas: 24 de Gated DeltaNet y 8 de atención con compuertas) y conserva la capacidad multimodal de texto e imagen del modelo base, con un codificador visual ViT de 27 capas.

El interés de esta conversión radica en que, según el autor, es la primera implementación pública conocida que ejecuta un modelo híbrido con Gated DeltaNet, incluyendo entrada de imagen, sobre una NPU de Intel; OpenVINO oficial solo soporta Qwen3.5 en CPU y GPU. El repositorio pesa 19,3 GB, pero la descarga para onw se reduce a 5,3 GB gracias a la cuantización INT4 de los bloques del transformer, INT8 del codificador visual y compartición de pesos entre los modos de decodificación de 1 y 16 tokens. Está pensado para equipos con Intel Core Ultra (Meteor Lake, Arrow Lake, Lunar Lake y Panther Lake) en Windows 11 o Ubuntu 22.04 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 32 capas (24 Gated DeltaNet + 8 atención con compuertas), más codificador visual ViT de 27 capas |
| Parametros totales | 9B (según nombre del modelo y modelo base Qwen/Qwen3.5-9B; desglose exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (bloques del transformer, GPTQ; embeddings INT4), INT8 (codificador visual y capa de salida) |
| Idiomas soportados | Inglés (en), japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR en XML + bin (segmentos `seg*_S1.xml`, `seg*_S16.xml`, `seg*_S64.xml`, `vision.xml`, `shared.bin`) |

Otros datos relevantes: grupo de cuantización de tamaño 128 en los bloques; entrada de imagen fija de 512×512 que se convierte en 256 tokens; descarga efectiva de 5,3 GB en onw v2; memoria de trabajo tras la carga de aproximadamente 11 GB.

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura híbrida que combina 24 capas de Gated DeltaNet (mecanismo de estado recurrente con actualizaciones delta) con 8 capas de atención con compuertas. Esta conversión reorganiza las 32 capas en cuatro segmentos de 8 capas más un segmento independiente para la capa de salida, que se omite durante el procesamiento de prompts cuando no se necesitan logits. La DeltaNet usa en generación una forma matricial para 1 token y, en el procesamiento de prompts, una forma de paralelismo por bloques (chunks de 16 y de 64 tokens) mediante inversión exacta de matrices con duplicación de bloques. Para evitar desbordamientos numéricos en FP16, las salidas pequeñas se escalan por 1024 y la RMSNorm con compuerta posterior se preprocesa. El codificador de imagen es un ViT de 27 capas convertido en un único grafo estático para entrada de 512×512; las posiciones MRoPE de los tokens de imagen se calculan en el host.

Los pesos INT4 se regeneraron el 26 de diciembre de 2026 con GPTQ usando textos de calibración, lo que mejora la fidelidad respecto al modelo base bf16: la coincidencia del token más probable sube del 89,3 % al 91,3 % y la divergencia KL media baja de 0,094 a 0,050 (mediana de 0,0444 a 0,0163) sobre 400 posiciones en 10 textos (8 conversacionales y 2 documentos), medido en una NPU 3720 de Arrow Lake. No se dispone de información sobre los datos de entrenamiento del modelo base ni sobre etapas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multilingüe en inglés y japonés.
- Comprensión de imágenes combinada con texto (pipeline image-text-to-text): la imagen se codifica en 256 tokens visuales con entrada fija de 512×512.
- Razonamiento, código y matemáticas heredados del modelo base Qwen3.5-9B (capacidades concretas no detalladas en la información disponible).
- Servicio mediante API compatible con OpenAI en `http://localhost:8000/v1`, lo que permite integración directa con el SDK de OpenAI y aplicaciones cliente existentes.
- Ejecución íntegra en NPU de Intel, sin GPU, con prellenado acelerado por chunks (16 y 64 tokens, este último desde onw 2.0).
- Modo de chat interactivo desde la interfaz de onw y uso desde PowerShell o Ubuntu.
- Soporte de tool calling, agentes y reasoning multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistente local en portátiles con Intel Core Ultra: el modelo corre solo en NPU con unos 11 GB de memoria de trabajo, lo que permite asistentes conversacionales en inglés o japonés sin GPU dedicada ni conexión a la nube.
- Descripción y preguntas sobre imágenes en escritorio: la entrada de texto e imagen con codificador ViT de 512×512 sirve para consultas sobre capturas, diagramas o fotos; el autor reporta 0,5 s para codificar la imagen y 8,0 s de procesamiento para un prompt imagen más pregunta de 281 tokens.
- Sustitución de API en aplicaciones existentes: al exponer un endpoint compatible con OpenAI, se puede apuntar cualquier cliente basado en el SDK de OpenAI al servidor local y ejecutar prototipos o herramientas internas sin costes de API.
- Procesamiento de documentos en japonés e inglés: el prellenado de prompts largos (1024 tokens a unos 80–87 tok/s en NPU 3720; unos 105 tok/s en Panther Lake) permite resumir o extraer información de textos largos, aunque la generación es lenta a 4,1 tok/s.
- Entornos de desarrollo en Windows y Ubuntu sin GPU: útil para demostraciones, docencia o prototipado offline en equipos corporativos donde no se pueden instalar GPU ni conectar servicios externos.
- Evaluación e investigación de ejecución de híbridos DeltaNet en NPU: el repositorio incluye grafos segmentados (`seg*_S1.xml`, `seg*_S16.xml`, `seg*_S64.xml`) y documentación técnica de onw, lo que lo hace útil para medir latencias, calidad de cuantización y consumo de memoria en NPU de Intel.
- Chat local de baja concurrencia con API para agentes simples: el servidor local compatible con OpenAI permite conectar scripts de automatización que consulten el modelo de forma puntual; a 4,1 tok/s es adecuado para cargas interactivas, no para alta concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica medidas de fidelidad frente al modelo base en bf16 y velocidades medidas en hardware Intel NPU:

| Métrica | Valor |
|---|---|
| Coincidencia de token más probable vs. bf16 (400 posiciones, 10 textos) | 91,3 % (91,3 % con GPTQ; 89,3 % antes de la actualización) |
| Divergencia KL media vs. bf16 | 0,050 (antes: 0,094) |
| Divergencia KL mediana vs. bf16 | 0,0163 (antes: 0,0444) |
| Velocidad de generación (NPU 3720, Core Ultra 9 285HX) | 4,1 tok/s con verificación especulativa |
| Procesamiento de prompt imagen + pregunta (281 tokens) | 0,5 s imagen + 8,0 s procesado |
| Prellenado de prompt largo (1024 tokens) | 80–87 tok/s en NPU 3720; ~105 tok/s en Panther Lake |
| Prellenado momentáneo por chunks de 16 tokens | 31–43 tok/s (~44 tok/s en Panther Lake) |

## Requisitos de hardware

- Hardware de cómputo: NPU de Intel Core Ultra serie 1 y 2 (Meteor Lake, Arrow Lake, Lunar Lake) o serie 3 (Panther Lake), con Windows 11 o Ubuntu 22.04 o superior; no requiere GPU.
- Memoria: aproximadamente 11 GB de memoria de trabajo tras la carga (el autor indica 19,9 GB totales en el proceso tras la cuantización v2, de los que unos 11 GB son el conjunto de trabajo tras cargar).
- Almacenamiento y descarga: descarga de 5,3 GB en onw v2; el repositorio completo de Hugging Face ocupa 19,3 GB.
- Tiempos de carga: primera carga con compilación para la NPU de aproximadamente 13 minutos; cargas posteriores en torno a 20 segundos.
- Rendimiento medido: 4,1 tok/s de generación en NPU 3720 (Core Ultra 9 285HX); varía según la NPU y la cantidad de memoria.
- Opciones de despliegue: engine onw (interfaz gráfica y comando `onw serve`), servidor compatible con OpenAI en `http://localhost:8000/v1`. No se informa de soporte para vLLM, llama.cpp, Ollama ni TGI en esta conversión.
- Máquina de referencia del autor: Core Ultra 9 285HX con NPU 3720.

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | Contexto | Licencia | Soporte NPU Intel | Notas |
|---|---|---|---|---|---|---|
| Qwen3.5-9B-onw (este) | 9B | Híbrido Gated DeltaNet + atención con compuertas, multimodal | No disponible | Apache 2.0 | Sí, exclusivo (onw, solo NPU) | Cuantizado INT4 GPTQ, 5,3 GB de descarga, api OpenAI local |
| Qwen/Qwen3.5-9B (base) | 9B | Igual que el anterior | No disponible | Apache 2.0 | No (solo CPU y GPU según OpenVINO oficial) | Pesos en bf16; referencia de calidad frente a la que se mide la conversión |
| ryugyosoft/Qwen3.5-9B-npu | 9B | Igual que el anterior | No disponible | Apache 2.0 (según modelo base) | Sí | Versión "standalone" del mismo autor, generada con `onw convert`; detalles no disponibles |

Otros modelos comparables de 9B con soporte para hardware de bajo consumo o aceleradores integrados: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: solo inglés y japonés; no hay soporte declarado para castellano.
- Velocidad: 4,1 tok/s de generación en NPU 3720 condiciona su uso a interacción de baja concurrencia y poca extensión de respuesta; la primera carga tarda unos 13 minutos por la compilación para NPU.
- Divergencia respecto al bf16: la cuantización INT4 y el formato INT8 del codificador visual introducen diferencias; la coincidencia del token más probable es del 91,3 % y el autor señala que la formulación puede separarse del modelo original a partir de unos pocos tokens.
- Restricciones de plataforma: requiere hardware con NPU de Intel Core Ultra y Windows 11 o Ubuntu 22.04 o superior; el motor onw es necesario y está separado del repositorio de pesos.
- Resolución de imagen fija: la entrada visual es un grafo estático de 512×512 que produce 256 tokens; imágenes de otras proporciones deben adaptarse y no hay detalle disponible sobre recorte o redimensionado.
- Longitud de contexto no publicada: no se informa de la ventana de contexto máxima del modelo base ni de esta conversión, lo que impide garantizar usos con contexto largo.
- Licencia: Apache 2.0 permite uso comercial, pero cualquier redistribución debe mantener las obligaciones de atribución; los pesos derivados proceden de Qwen/Qwen3.5-9B.
- Confiabilidad en benchmarks: no existenen resultados de benchmarks estándar; la única evaluación de calidad es la comparación de distribuciones frente al bf16 en 10 textos y 400 posiciones.
- Riesgo de alucinación: no evaluado de forma explícita en la información disponible; debe asumirse el comportamiento típico de modelos de 9B cuantizados a 4 bits.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ryugyosoft/Qwen3.5-9B-onw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Motor onw: https://huggingface.co/ryugyosoft/onw
- Documentación técnica de onw: https://huggingface.co/ryugyosoft/onw/blob/main/TECHNICAL.md
- Versión standalone para NPU: https://huggingface.co/ryugyosoft/Qwen3.5-9B-npu
- README en inglés: https://huggingface.co/ryugyosoft/Qwen3.5-9B-onw/blob/main/README_en.md
