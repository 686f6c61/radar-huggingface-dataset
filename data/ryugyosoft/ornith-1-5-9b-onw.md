# ryugyosoft/Ornith-1.5-9B-onw

## Resumen

Ornith-1.5-9B-onw es la conversión para NPU de Intel del modelo Ornith-1.5-9B de ornith-ai, distribuida por ryugyosoft bajo formato propietario `onw` (engine que ejecuta LLM únicamente sobre unidades NPU de Intel). Se trata de un modelo denso de 9.000 millones de parámetros, derivado de la familia Qwen3.5, con arquitectura híbrida de 32 capas que combina 24 capas Gated DeltaNet con 8 capas de atención con compuertas, y que acepta entradas texto e imagen (pipeline image-text-to-text).

El modelo original ha sido reentrenado por ornith-ai con preentrenamiento continuado, entrenamiento intermedio y postentrenamiento orientado a agentes de programación y uso de herramientas, con bucles de auto-mejora. Esta variante onw no añade entrenamiento: reempaqueta los pesos del modelo base en grafos estáticos listos para la NPU, con cuantización INT4 mediante GPTQ para 31 capas y una capa de salida INT8. Su relevancia radica en que permite ejecutar localmente un modelo agéntico de 9B multimodal sobre hardware Intel Core Ultra sin GPU dedicada.

Las etiquetas declaran licencia MIT, soporte de japonés e inglés, y modo de razonamiento con etiquetas think (devuelto en `reasoning_content` en la API compatible con OpenAI).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Qwen3.5: 32 capas (24 Gated DeltaNet + 8 atención con compuertas), encoder de visión ViT de 27 capas |
| Parámetros totales | 9B (denso) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (grupo 128, GPTQ en capas de la torre), INT8 (capa de salida y encoder de visión), INT4 en embeddings (referenciados desde host) |
| Idiomas soportados | japonés, inglés |
| Licencia | MIT |
| Formato de pesos | Formato `onw`: grafos XML estáticos (`seg*_S1.xml`, `seg*_S16.xml`, `seg*_S64.xml`, `vision.xml`) con blobs `.bin`; no es safetensors ni GGUF |

## Arquitectura y entrenamiento

La torre del modelo consta de 32 capas divididas en cuatro segmentos de 8 capas, con una capa de salida separada. 24 de las capas son Gated DeltaNet —una arquitectura de atención lineal recurrente— y 8 son capas de atención con compuertas. En la variante onw la generación usa forma matricial por token, mientras que el procesamiento de prompts en bloques de 16 y 64 tokens emplea una forma paralela por bloques con inversa exacta. El encoder de visión es un ViT de 27 capas que convierte una imagen de 512×512 en 256 tokens; las posiciones MRoPE de esos tokens se calculan en el host.

El modelo base Ornith-1.5-9B fue producido por ornith-ai mediante preentrenamiento continuado sobre Qwen3.5, seguido de entrenamiento intermedio y postentrenamiento orientado a agentes de código, tool calling y tareas de larga duración; la model card del original cita mejoras sobre los Qwen de referencia en SWE-bench Verified, Terminal-Bench y MCP-Atlas. Esta conversión no reentrena: los pesos INT4 se generaron con GPTQ (calibración con textos que compensan el error de redondeo en columnas posteriores), con un 86,5 % de coincidencia de token más probable frente a los pesos bf16 del original y una KL media de 0,115 sobre 400 puntos de 10 textos de prueba.

## Capacidades

- Generación de texto y respuesta conversacional multi-turno.
- Razonamiento con modo de pensamiento explícito: la cadena de razonamiento se devuelve en `reasoning_content` y la plantilla de Ornith conserva el pensamiento de turnos anteriores en el historial.
- Comprensión de imágenes: el pipeline image-text-to-text acepta texto e imagen (entrada de 512×512 procesada como 256 tokens).
- Tool calling y function calling mediante API compatible con OpenAI (campo `tools`), con soporte de llamadas en paralelo.
- Flujos agénticos y razonamiento multi-paso, apoyado en el entrenamiento del modelo base para agentes de programación.
- Generación de código y tareas de terminal según el postentrenamiento del modelo original (la card no aporta cifras en esta conversión).
- Multilingüe limitado a japonés e inglés.
- Modo de razonamiento con etiquetas think separadas del contenido de respuesta.

## Casos de uso

- Asistentes de escritorio locales en portátiles Intel Core Ultra: el modelo corre íntegramente en la NPU con un consumo de 11 GB de memoria residente y 4,9 tok/s de generación, lo que permite chat offline sin GPU dedicada.
- Agentes de codificación en estación de trabajo: con soporte de tool calling en paralelo y modo de pensamiento persistente entre turnos, puede ejecutar flujos multi-paso sobre repositorios y comandos, un caso para el que el modelo base fue entrenado.
- Análisis de imágenes locales en privacidad: el encoder ViT integrado permite hacer preguntas sobre capturas o diagramas sin enviar datos a la nube.
- Automatización de documentación en japonés e inglés: con 87 tok/s de preprocesamiento de prompts (onw 2.0, 1024 tokens) puede procesar lotes de documentos para resumen o extracción estructurada.
- Integración como backend OpenAI-compatible: el servidor local expone `http://localhost:8000/v1`, lo que permite conectar clientes existentes (IDE, frameworks de agentes) sin adaptar código.
- Prototipado de agentes con control de privacidad: el cuantizado ISO está pensado para equipos de desarrollo que necesitan evaluar modelos agénticos sin infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible de esta conversión. La model card solo aporta métricas de fidelidad frente al modelo original bf16 (coincidencia de token más probable y divergencia KL) y medidas de ejecución en NPU 3720 (Core Ultra 9 285HX):

| Medida | Valor |
|---|---|
| Generación (NPU 3720) | 4,9 tok/s (9–15 tok/s con verificación especulativa) |
| Procesamiento de prompt largo (onw 2.0+, 1024 tokens) | ~87 tok/s |
| Imagen + pregunta (281 tokens) | 0,5 s imagen + 8,0 s procesamiento |
| Descarga del repo | 5,3 GB |
| Memoria residente | ~11 GB |
| Primera carga (compilación NPU) / posteriores | ~10 min / ~20 s |

## Requisitos de hardware

- Hardware objetivo: NPU de Intel Core Ultra series 1, 2 o 3 (Meteor Lake, Arrow Lake, Lunar Lake, Panther Lake); Windows 11 o Ubuntu 22.04+.
- No requiere GPU dedicada; el modelo corre sobre la NPU y la memoria del sistema. Memoria residente medida: ~11 GB.
- Descarga de 5,3 GB (frente a 19,3 GB del repo completo en Hugging Face).
- Motor de ejecución: `onw` (descarga independiente), con servidor compatible con OpenAI y CLI `onw serve`.
- No se soporta vLLM, llama.cpp, Ollama ni TGI: el formato de pesos no es GGUF ni safetensors.
- Latencia y throughput medidos en NPU 3720: 4,9 tok/s de generación y ~87 tok/s de preprocesamiento; el rendimiento varía según NPU y cantidad de memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Ejecución |
|---|---|---|---|---|---|
| Ornith-1.5-9B-onw (este) | 9B denso | no disponible | INT4 GPTQ / INT8 (onw) | MIT | NPU Intel vía motor `onw` |
| ornith-ai/Ornith-1.5-9B (base) | 9B denso | no disponible | bf16/fp16 (original) | MIT | GPU/CPU con formatos estándar |
| Qwen3.5 9B de referencia | no disponible en la card | no disponible | safetensors/GGUF según distribución | no disponible en la card | GPU/CPU, vLLM, llama.cpp |

No hay datos de benchmarks comparativos en la información disponible para cuantificar la diferencia de calidad entre esta conversión y los modelos de referencia.

## Limitaciones y advertencias

- Dependencia total del hardware: solo funciona en NPU Intel Core Ultra con el motor `onw`; no es portable a GPU CUDA ni a Apple Silicon.
- Cuantización agresiva: las capas se ejecutan en INT4 (grupo 128) y el encoder de visión en INT8; la fidelidad frente al original es del 86,5 % de coincidencia en el token más probable, lo que implica degradación respecto a bf16.
- Cobertura lingüística limitada a japonés e inglés; no se declara soporte de español ni de otros idiomas.
- Riesgo de alucinación no documentado específicamente en la card; como todo modelo generativo, puede producir contenido incorrecto, y la cuantización puede ampliar desviaciones.
- El modo de pensamiento modifica la longitud de las respuestas y la latencia; la card recomienda configuraciones específicas de muestreo (temperature 1,0 para uso general; 0,6 para código) que `onw` no aplica por defecto (usar greedy).
- Primera carga con unos 10 minutos de compilación para NPU; la actualización de pesos requirió redescargar ~3,6 GB.
- La conversión no ha sido entrenada; cualquier limitación del modelo base Ornith-1.5-9B se hereda.
- Licencia MIT declarada para los pesos derivados; se debe verificar la licencia del modelo base para usos comerciales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryugyosoft/Ornith-1.5-9B-onw
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Organización ornith-ai: https://huggingface.co/ornith-ai
- Motor onw: https://huggingface.co/ryugyosoft/onw
- Documentación técnica de onw: https://huggingface.co/ryugyosoft/onw/blob/main/TECHNICAL.md
