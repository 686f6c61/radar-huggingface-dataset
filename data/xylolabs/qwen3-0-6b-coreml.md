# Xylolabs/Qwen3-0.6B-CoreML

## Resumen

Qwen3-0.6B-CoreML es una conversión del modelo Qwen3-0.6B de Alibaba (0,6 mil millones de parámetros, transformer denso con modo razonamiento en origen) a formato Core ML, empaquetada específicamente para ejecutarse sobre la Apple Neural Engine (ANE) mediante el runtime xyloNPU de Xylolabs. El repositorio lo publica Xylolabs y su peso ronda 1,0 GB en el repositorio Hugging Face, con pesos cuantizados a 8 bits (947 MB en disco) y una ventana de contexto efectiva de 2.048 tokens compartidos entre prompt y respuesta.

Su relevancia ahora es práctica: demuestra inferencia local de un LLM de 0,6B sobre el silicio neural de Apple sin GPU discreta, con cifras medidas en un Mac mini con M4 de 27 ms hasta el primer token y 56 tokens por segundo en los primeros 512 tokens de contexto (45 tokens por segundo en el tramo final de la ventana). Para desarrolladores que quieren un asistente conversacional embebido en aplicaciones macOS o en un servidor local ligero con API compatible con OpenAI, este paquete elimina la dependencia de llama.cpp o de CUDA.

La licencia es Apache-2.0, la misma del modelo base, y la fecha de creación del repositorio es diciembre de 2026, con una actualización el 28 de diciembre de 2026 que divide la caché KV en cuatro bloques de 512 tokens y mejora la velocidad entre 1,5 y 1,9 veces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso del modelo base Qwen3-0.6B, compilado a Core ML para Apple Neural Engine |
| Parametros totales | 0,6 mil millones (Qwen3-0.6B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens (prompt y respuesta combinados); caché dividida en 4 bloques de 512 tokens |
| Tipos de cuantizacion | 8 bits (pesos); 947 MB en disco |
| Idiomas soportados | no disponible en la informacion del modelo; se reportan mediciones sobre Wikipedia en coreano y WikiText-2 en inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (`model.mlmodel` con particiones `part-00` y `part-01`, más `ane.json`); el repositorio ocupa 1,0 GB |
| Libreria / runtime | coreml; requiere xyloNPU v0.4.0 o superior |
| Modelo base | Qwen/Qwen3-0.6B (relación: cuantizado) |
| Region / pipeline | region:us; pipeline: text-generation |

## Arquitectura y entrenamiento

La ficha no documenta entrenamiento específico de esta conversión: es una cuantización y empaquetado del checkpoint Qwen3-0.6B original, publicado por Alibaba. La arquitectura subyacente es un transformer denso de 0,6B parámetros, y el paquete Core ML lo descompone para ejecución en la Neural Engine con pesos en 8 bits. La caché de clave-valor se distribuye en cuatro bloques de 512 tokens, de modo que cada paso de decodificación solo lee los bloques en uso, lo que reduce el coste de memoria a medida que crece el contexto.

La precisión se evalúa por divergencia KL frente al original en FP32 sobre la Neural Engine: 0,0008 en WikiText-2 (98,2 % de coincidencia en el token más probable) y 0,0011 en Wikipedia en coreano (98,5 % de coincidencia). El autor indica que esta build es más fiel al original que otras cuantizaciones de 8 bits o menos que aparecen en `BENCHMARKS.md`. No se documentan datos de entrenamiento, RLHF, DPO ni innovaciones de decodificación especulativa más allá del particionado de la caché y la ejecución nativa en ANE.

## Capacidades

- Generación de texto conversacional multi-turno dentro de una ventana de 2.048 tokens.
- Razonamiento y resolución de preguntas generales de conocimiento (el ejemplo de la model card es geográfica).
- Capacidad multilingüe heredada del base Qwen3-0.6B, aunque la ficha del paquete no enumera idiomas oficialmente; sí hay medición sobre Wikipedia en coreano.
- Compatibilidad con el modo razonamiento del modelo base, aunque xyloNPU lo desactiva: responde sin el paso de "thinking" y siempre elige el token más probable (decodificación greedy).
- Servidor local con `xylo-npu serve`, que expone una API estilo OpenAI en `http://127.0.0.1:8000/v1` para chat.
- Integración mediante un flujo "Slowstart for humans" y un prompt preparado para agentes de programación que invocan la model card y el runtime xyloNPU.

No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni otras modalidades adicionales. Los tags incluyen `conversational` y `text-generation`, no `tool-calling`.

## Casos de uso

- Asistente conversacional embebido en aplicación macOS: el modelo puede integrarse con `xylo-npu serve` y consumirse vía API estilo OpenAI desde la propia app, adecuado porque el coste es bajo y la ventana de 2.048 tokens cubre preguntas-respuestas cortas.
- Preguntas y respuestas de baja latencia en local: con 27 ms hasta el primer token y 56 tokens/s, es razonable para autocompletado o respuestas inmediatas sin salir del dispositivo.
- Prototipado de aplicaciones con LLM sobre Apple Silicon sin GPU discreta: sirve para validar flujos conversacionales en un Mac mini M4 antes de migrar a un modelo mayor.
- Automatización de tareas de texto cortas en equipos de escritorio, como resúmenes de mensajes, reescrituras o respuestas de correo, aprovechando el servidor local en 127.0.0.1:8000.
- Evaluación de cuantizaciones: los datos de KL y coincidencia de token más probable permiten comparar el efecto de la cuantización a 8 bits frente a otras builds antes de decidir el despliegue.
- Escenarios de privacidad estricta: al ejecutarse completamente en Apple Neural Engine sin red, encaja en flujos donde el texto no debe salir del dispositivo, como el procesado de notas personales o logs internos.
- Aplicaciones de agentes de código que quieran autoconfigurar la ejecución: la model card incluye un prompt de "Quickstart with agents" que hace que un agente instale xyloNPU, descargue el paquete y lo ejecute.

## Benchmarks y rendimiento

Velocidad medida en Mac mini con M4 (Neural Engine):

| Tramo de contexto | Generación | Lectura de prompt |
|---|---:|---:|
| Hasta 512 tokens | 56 tokens/s | 2.849 tokens/s |
| 513 a 1.024 | 52 tokens/s | 2.146 tokens/s |
| 1.025 a 1.536 | 49 tokens/s | 1.792 tokens/s |
| 1.537 a 2.048 | 45 tokens/s | 1.557 tokens/s |

Primer token en una pregunta corta: 27 ms.

Precisión respecto al modelo original en FP32:

| Texto | Divergencia KL | Coincidencia en token más probable |
|---|---:|---:|
| WikiText-2 | 0,0008 | 98,2 % |
| Wikipedia en coreano | 0,0011 | 98,5 % |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible; el autor remite a `BENCHMARKS.md` del repositorio de Hugging Face para más datos de cuantizaciones comparadas.

## Requisitos de hardware

- Apple Silicon (iPhone, iPad, Mac con M1 o superior) con macOS 15 o posterior. El paquete está dirigido a la Apple Neural Engine.
- Espacio en disco: unos 8,5 GB libres, la mayor parte para las copias compiladas que genera macOS a partir del `.mlmodel`; los pesos en sí ocupan 947 MB.
- Memoria: no se da cifra explícita de VRAM/RAM en la model card, aunque 947 MB de pesos más caché KV de 2.048 tokens es consistente con despliegue en dispositivos de 8 GB o más.
- GPU discreta (A100, H100, RTX 4090) no aplica: no hay soporte documentado para CUDA; el plan es ANE vía Core ML.
- Opciones de despliegue: xyloNPU v0.4.0 o superior (requiere Rust 1.100 o posterior y `uv` con Python 3.14 para la instalación según la guía), además de los propios artefactos Core ML para integración directa en aplicaciones.
- Latencia y throughput: hasta 56 tokens/s en los primeros 512 tokens de contexto, 45 tokens/s en el tramo final; 27 ms hasta el primer token; tiempo de arranque inicial de unos 30 segundos (compilación para la ANE) y alrededor de 1 segundo en arranques posteriores. La preparación de `serve` se completa en segundo plano en unos 90 segundos; respuestas que pasen 512 tokens durante esa ventana pueden pausar unos segundos.

## Comparativa con modelos similares

No se han publicado en la información disponible comparaciones directas con otros modelos del mismo tamaño o empaquetados para Apple Neural Engine. La referencia natural es el modelo original Qwen/Qwen3-0.6B en safetensors/FP16: mismo número de parámetros (0,6B), contexto mayor en su configuración nativa, licencia Apache-2.0, pero sin ejecución nativa en ANE. Este paquete Core ML mantiene la licencia Apache-2.0, restringe el contexto efectivo a 2.048 tokens y ofrece 56 tokens/s medidos en M4.

## Limitaciones y advertencias

- Alucinación: es un modelo de 0,6B, con riesgo alto de inventar datos en preguntas factuales complejas; su uso exige validación en dominios sensibles.
- Sin modo razonamiento efectivo: xyloNPU responde sin el paso de thinking y con decodificación greedy, lo que reduce la calidad frente al modelo original cuando este razona.
- Contexto limitado a 2.048 tokens (prompt y respuesta juntos): no sirve para documentos largos ni conversaciones muy extensas.
- Idiomas no listados oficialmente en la ficha del paquete: no hay garantía documentada de cobertura multilingüe fuera de las pruebas en inglés y coreano.
- Dependencia fuerte del ecosistema: requiere macOS 15+, Apple Silicon, xyloNPU v0.4.0+, Rust 1.100+ y aproximadamente 8,5 GB de disco libre. Si el disco se llena, macOS borra las copias compiladas y la primera carga vuelve a tardar más.
- No documenta tool calling ni function calling: integrarlo en agentes con herramientas requiere capas adicionales.
- Arranque inicial lento (unos 30 segundos la primera vez) y posibles pausas en respuestas largas durante la primera ventana de `serve`.
- Licencia Apache-2.0 sin restricciones para uso comercial; hay que revisar `NOTICE` por atribuciones habituales del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-0.6B-CoreML
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-0.6b-coreml/
- Runtime xyloNPU (repositorio): https://github.com/XylolabsInc/xyloNPU
- Repositorio tensix-bfp-gptq (assets de la marca): https://github.com/XylolabsInc/tensix-bfp-gptq
