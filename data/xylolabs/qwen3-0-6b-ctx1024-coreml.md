# Xylolabs/Qwen3-0.6B-ctx1024-CoreML

## Resumen
Qwen3-0.6B-ctx1024-CoreML es una conversión a Core ML del modelo Qwen3-0.6B de Qwen (Alibaba), publicada por Xylolabs y optimizada para ejecutarse en el Apple Neural Engine mediante la librería xyloNPU. El paquete usa pesos cuantizados a 8 bits (946 MB) y limita la ventana conjunta de prompt y respuesta a 1.024 tokens, lo que lo orienta a inferencia de baja latencia en dispositivos Apple silicon.

El modelo resuelve el problema de desplegar un modelo de lenguaje pequeño (0,6B parámetros) localmente en Mac, con un arranque inicial de unos 25 segundos (posteriormente alrededor de 1 segundo) y un rendimiento declarado de 46 ms hasta el primer token y 43 tokens por segundo en un Mac mini con M4. Su relevancia radica en que permite disponer de generación de texto conversacional en local sin GPU dedicada ni servicios en la nube, manteniendo una divergencia KL de 0,0008 frente al original en FP32 sobre WikiText-2.

Al ser una conversión cuantizada del Qwen3-0.6B original, hereda las capacidades del modelo base, aunque la card advierte de que xyloNPU responde sin el paso de razonamiento del modelo y selecciona siempre el token más probable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-0.6B), convertida a Core ML para Apple Neural Engine |
| Parametros totales | 0,6B (modelo base Qwen3-0.6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (prompt y respuesta combinados) |
| Tipos de cuantizacion | Pesos a 8 bits (946 MB) |
| Idiomas soportados | no disponible en la informacion proporcionada (la evaluacion incluye WikiText-2 y Wikipedia en coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (.mlpackage / .mlmodelc compilado por macOS) |

## Arquitectura y entrenamiento
El modelo es una conversión del Qwen3-0.6B original, un transformer decoder-only de 0,6B parámetros, a formato Core ML para ejecutarse en el Apple Neural Engine a través de xyloNPU. Los pesos se cuantizan a 8 bits, resultando en un paquete de 946 MB y un repositorio de 0,9 GB. No se detalla en la información disponible la composición del dataset de entrenamiento, el número de tokens ni si se aplicaron técnicas de RLHF o DPO; esos datos corresponden al modelo base Qwen/Qwen3-0.6B y no se reproducen en la card de esta conversión.

La innovación destacable es la optimización para el Neural Engine: el primer arranque tarda aproximadamente 25 segundos porque macOS prepara el modelo, y los arranques posteriores alrededor de 1 segundo. La fidelidad respecto al original en FP32 se mide con divergencia KL (0,0008 en WikiText-2 y 0,0011 en Wikipedia en coreano) y porcentaje de coincidencia en el token más probable (98,2% y 98,5% respectivamente). Existe un paquete alternativo, Qwen3-0.6B-CoreML, con los mismos pesos pero más rápido y con ventana de 2.048 tokens.

## Capacidades
- Generación de texto conversacional en local sobre Apple silicon.
- Inferencia en el Apple Neural Engine con latencia baja (46 ms hasta el primer token en Mac mini M4).
- Servidor compatible con la API de chat de OpenAI en `http://127.0.0.1:8000/v1` mediante `xylo-npu serve`.
- Integración con agentes de programación mediante instrucciones de arranque rápido.
- Decodificación greedy: xyloNPU selecciona siempre el token más probable y responde sin el paso de razonamiento del modelo.
- Capacidades heredadas del Qwen3-0.6B base (razonamiento, código, matemáticas, multilingüismo) sujetas a las limitaciones de la conversión; no se detallan en la información proporcionada.
- No se documenta soporte de tool calling, function calling, visión ni audio en la información disponible.

## Casos de uso
- Asistente conversacional local en Mac: el modelo responde preguntas cortas con 46 ms hasta el primer token y 43 tokens por segundo, adecuado para consultas puntuales sin conexión a la nube.
- Servidor de chat compatible con OpenAI: mediante `xylo-npu serve` se expone un endpoint `/v1` que permite conectar clientes y herramientas existentes que hablan el protocolo de OpenAI sin modificar el código.
- Automatización de agentes de programación: la card incluye un prompt de arranque rápido para que un agente de código instale y ejecute el modelo con xyloNPU en el Mac del desarrollador.
- Clasificación y generación de texto breve en aplicaciones de escritorio: el límite de 1.024 tokens y los 946 MB de pesos lo hacen apto para tareas de resumen, reescritura o respuesta a preguntas con contexto corto embebidas en apps macOS 15 o superiores.
- Prototipado de pipelines de inferencia en Apple silicon: sirve para validar flujos de generación de texto en el Neural Engine antes de migrar a modelos mayores, con métricas de fidelidad medidas frente al original en FP32.
- Evaluación de cuantización a 8 bits: con divergencia KL de 0,0008 en WikiText-2 y 98,2% de coincidencia en el token más probable, es útil como referencia para comparar estrategias de cuantización en el Neural Engine.
- Despliegue en entornos con restricciones de red: al ejecutarse completamente en local tras la descarga, permite generar texto en equipos aislados con macOS 15 o posterior y unos 4 GB de disco libre.

## Benchmarks y rendimiento
La card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Los únicos datos cuantitativos disponibles son métricas de fidelidad frente al original en FP32 y de rendimiento en hardware:

| Metrica | Valor |
|---|---|
| Divergencia KL en WikiText-2 (frente a FP32) | 0,0008 |
| Coincidencia en token mas probable en WikiText-2 | 98,2% |
| Divergencia KL en Wikipedia en coreano (frente a FP32) | 0,0011 |
| Coincidencia en token mas probable en Wikipedia en coreano | 98,5% |
| Tiempo hasta el primer token (Mac mini M4) | 46 ms |
| Throughput (Mac mini M4) | 43 tokens/s |
| Tiempo de primer arranque | ~25 s |
| Tiempo de arranques posteriores | ~1 s |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- Apple silicon con macOS 15 o posterior (requisito explícito de la card).
- Espacio en disco: aproximadamente 4 GB libres, la mayor parte para las copias que macOS compila; el paquete de pesos ocupa 946 MB.
- Dependencias de software: uv, Rust 1.100 o posterior, xyloNPU v0.4.0 o posterior, Python 3.14 en el entorno virtual.
- Rendimiento medido en Mac mini con M4: 46 ms hasta el primer token y 43 tokens por segundo.
- No cabe en GPU consumer NVIDIA ni se documenta despliegue en vLLM, llama.cpp, Ollama o TGI; el único runtime documentado es xyloNPU con backend `ane`.
- El modelo se ejecuta en el Apple Neural Engine, no en GPU dedicada; no se proporcionan estimaciones de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-0.6B-ctx1024-CoreML | 0,6B | 1.024 tokens | Core ML / xyloNPU (ANE) | Apache-2.0 | 8 bits, 946 MB, 43 tok/s en M4 |
| Xylolabs/Qwen3-0.6B-CoreML | 0,6B | 2.048 tokens | Core ML / xyloNPU (ANE) | Apache-2.0 | Mismos pesos, más rápido según la card |
| Qwen/Qwen3-0.6B | 0,6B | no disponible en la informacion proporcionada | Safetensors (formato original) | Apache-2.0 | Modelo base en FP32/BF16 de referencia |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento cualitativo con alternativas de otros fabricantes.

## Limitaciones y advertencias
- Ventana de contexto reducida a 1.024 tokens compartidos entre prompt y respuesta, insuficiente para conversaciones largas o documentos extensos.
- xyloNPU responde sin el paso de razonamiento del modelo y selecciona siempre el token más probable, por lo que no se aprovechan capacidades de razonamiento extendido del Qwen3 base.
- Riesgo de alucinación inherente a un modelo de 0,6B parámetros; no se han publicado evaluaciones de veracidad.
- Sesgos conocidos del modelo base Qwen3-0.6B no documentados en la card; los idiomas soportados no están listados.
- Requiere hardware Apple silicon con macOS 15 o posterior; no es ejecutable en Linux, Windows ni GPU NVIDIA con los runtimes documentados.
- El primer arranque tarda unos 25 segundos y consume espacio adicional en disco por las compilaciones de macOS.
- Licencia Apache-2.0 con aviso adicional en el archivo NOTICE; conviene revisarlo antes de uso comercial.
- La card advierte de que este paquete es más lento que Qwen3-0.6B-CoreML a cualquier longitud y soporta menos contexto (1.024 frente a 2.048 tokens).

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-0.6B-ctx1024-CoreML
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Paquete alternativo más rápido: https://huggingface.co/Xylolabs/Qwen3-0.6B-CoreML
- Guía de ejecución en el Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-0.6b-ctx1024-coreml/
- Repositorio xyloNPU: https://github.com/XylolabsInc/xyloNPU
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
