# NotoriousH2/Qwen3-0.6B-JSON-SFT-GRPO

## Resumen

NotoriousH2/Qwen3-0.6B-JSON-SFT-GRPO es un ajuste fino (fine-tuning) del modelo Qwen3-0.6B, desarrollado por el usuario NotoriousH2 y publicado en Hugging Face. Se trata de un modelo de generacion de texto de 596 millones de parametros, derivado de una cadena de ajustes: parte del modelo base Qwen3-0.6B, pasa por un primer ajuste supervisado orientado a JSON (Qwen3-0.6B-JSON-SFT) y culmina en un ajuste con GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo.

El modelo esta orientado a la generacion de salidas estructuradas en formato JSON, un caso de uso muy demandado en pipelines de extraccion de datos, function calling y automatizacion de agentes. Su tamano reducido (0.6B) lo hace apto para entornos con recursos limitados, inferencia en CPU o GPUs de consumo, y despliegue en produccion con baja latencia.

La relevancia actual radica en la combinacion de un modelo pequeno con tecnicas de RL (GRPO) para mejorar la adherencia al formato JSON, un enfoque cada vez mas comun para obtener modelos especializados y ligeros sin necesidad de infraestructura de gran escala. El modelo se publica bajo licencia Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3), no disponible el detalle exacto de capas y dimensiones |
| Parametros totales | 596.049.920 (~0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (los pesos se distribuyen en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3, una familia de transformers densos desarrollada por Alibaba. Con 596 millones de parametros, es un modelo denso (no MoE) disenado para generacion de texto autoregresiva. La informacion disponible no detalla el numero de capas, dimensiones de atencion ni la longitud de contexto nativa de esta variante concreta.

El entrenamiento se realizo en dos fases segun la cadena de modelos base: primero un ajuste supervisado (SFT) orientado a JSON sobre Qwen3-0.6B, y posteriormente un ajuste con GRPO (Group Relative Policy Optimization), una tecnica de RL que optimiza la politica del modelo mediante recompensas relativas dentro de grupos de respuestas generadas. El entrenamiento se llevo a cabo con Unsloth y la libreria TRL de Hugging Face, lo que permitio acelerar el proceso aproximadamente 2x. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni los detalles de la funcion de recompensa utilizada en GRPO.

## Capacidades

- Generacion de texto en ingles con salidas estructuradas en formato JSON.
- Ajuste especifico para tareas de extraccion de datos y respuesta en JSON valido.
- Razonamiento y generacion de texto general heredados del modelo base Qwen3-0.6B.
- Soporte de conversacion multi-turno (tag `conversational` en los metadatos).
- Compatible con text-generation-inference y endpoints de Hugging Face.
- Capacidad de function calling y tool calling: no confirmada explicitamente en la informacion disponible, aunque el enfoque en JSON sugiere compatibilidad con esquemas de herramientas.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente.
- Capacidades multilingues: limitadas al ingles segun los metadatos (`language: en`).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de datos estructurados: el modelo puede convertir texto no estructurado (correos, articulos, transcripciones) en objetos JSON con un esquema predefinido, aprovechando su ajuste especifico en JSON y su bajo coste de inferencia.
- Function calling en pipelines de automatizacion: al generar argumentos en JSON, puede integrarse como componente de seleccion de herramientas en sistemas de agentes ligeros que no requieren un modelo de gran tamano.
- Validacion y generacion de respuestas de API: util para generar payloads JSON conformes a esquemas en prototipos o servicios internos donde se prioriza la latencia y el coste sobre la maxima calidad.
- Clasificacion y etiquetado automatico: la salida JSON permite devolver categorias, puntuaciones o etiquetas de forma parseable, facilitando su consumo por sistemas downstream.
- Despliegue en entornos con recursos limitados: con 0.6B de parametros, puede ejecutarse en CPU o en GPUs de consumo (por ejemplo, una RTX 3060 o superior) para tareas de extraccion en tiempo real en dispositivos perifericos.
- Generacion de configuraciones y respuestas de formularios: util para producir JSON de configuracion o rellenar formularios estructurados a partir de instrucciones en lenguaje natural.
- Prototipado rapido de asistentes conversacionales: su soporte conversacional y su tamano permiten iterar rapidamente en entornos de desarrollo sin grandes inversiones en infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision completa (fp32, ~2.4 GB de pesos) se requiere aproximadamente 3-4 GB de VRAM; en fp16/bf16 (~1.2 GB de pesos) alrededor de 2-3 GB; en cuantizacion de 8 bits (~0.6 GB) aproximadamente 1-2 GB; en 4 bits (~0.3 GB) menos de 1 GB, aunque las cuantizaciones no estan confirmadas en la informacion disponible.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16, como RTX 3050, RTX 3060, RTX 4060; tambien cabe en A100, H100 y T4 sin problemas, aunque estan sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM; tambien es viable en CPU.
- Opciones de despliegue: transformers (confirmado), text-generation-inference (confirmado por tags), Unsloth para ajuste; vLLM, llama.cpp y Ollama son compatibles en teoria con modelos Qwen3, pero no estan confirmados explicitamente para esta variante.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NotoriousH2/Qwen3-0.6B-JSON-SFT-GRPO | 596M | No disponible | Apache 2.0 | Ajuste GRPO orientado a JSON |
| Qwen/Qwen3-0.6B (base) | 596M | No disponible en esta ficha | Apache 2.0 | Modelo base original de Alibaba |
| NotoriousH2/Qwen3-0.6B-JSON-SFT | 596M | No disponible | Apache 2.0 | Fase previa de SFT en JSON |
| Qwen2.5-0.5B | ~494M | 32K (segun documentacion publica de Qwen2.5) | Apache 2.0 | Alternativa de tamano similar de la generacion anterior |

La comparativa se limita a variantes de la misma familia y tamano, ya que no se dispone de datos de benchmarks para establecer comparaciones de rendimiento con otras alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de Qwen3, hereda los sesgos del modelo base y de los datos de ajuste.
- Riesgo de alucinacion: presente como en cualquier modelo de 0.6B; su capacidad reducida aumenta el riesgo de generar JSON sintacticamente valido pero factualmente incorrecto.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles; la longitud de contexto no esta documentada en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales.
- Caveats para produccion: el modelo tiene solo 329 descargas y 0 likes, lo que indica un uso muy limitado y poca validacion comunitaria; no hay benchmarks publicados que respalden su calidad; el repo ocupa 14.3 GB, lo que sugiere la presencia de multiples checkpoints o artefactos de entrenamiento, no solo los pesos finales; se recomienda validar la validez del JSON generado en produccion con un parser y esquema estricto.
- El ajuste GRPO puede haber optimizado para una funcion de recompensa especifica no documentada, lo que podria introducir comportamientos no deseados fuera de la distribucion de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NotoriousH2/Qwen3-0.6B-JSON-SFT-GRPO
- Modelo base intermedio: https://huggingface.co/NotoriousH2/Qwen3-0.6B-JSON-SFT
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
