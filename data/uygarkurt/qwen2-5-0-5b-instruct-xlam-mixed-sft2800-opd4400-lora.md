# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-opd4400-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-opd4400-lora es un adaptador LoRA desarrollado por Uygar Kurt que especializa el modelo base Qwen2.5-0.5B-Instruct en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes para la consulta. El adaptador se entrena en dos fases: primero un ajuste supervisado (SFT) de 2.800 actualizaciones y después una destilación on-policy (OPD) de 4.400 actualizaciones, usando como profesor congelado Qwen2.5-3B-Instruct. El resultado es un adaptador que se carga sobre el modelo base original sin necesidad de conservar el adaptador SFT intermedio.

El modelo resuelve un problema concreto: que un modelo pequeño de 0,5B parámetros genere llamadas a funciones con formato correcto y, además, sepa cuándo no debe invocar ninguna herramienta. Es relevante porque demuestra que es posible especializar un modelo muy pequeño en una tarea estructurada con un coste de entrenamiento de apenas 2 horas en una GPU de consumo, según declara el autor. La arquitectura subyacente es un transformer decoder-only de Qwen2.5 con 0,5B parámetros y una ventana de contexto de 32.768 tokens en el modelo base.

El adaptador se distribuye como pesos PEFT en formato safetensors y está pensado para integrarse en pipelines de transformers. Su ámbito es el inglés y su licencia no está declarada en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), adaptador LoRA sobre modelo base |
| Parámetros totales | 0,5B en el modelo base; el adaptador LoRA añade un número no disponible de parámetros |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base Qwen2.5-0.5B-Instruct (no verificado en el adaptador) |
| Tipos de cuantización | No disponible (los pesos del adaptador son safetensors; el modelo base admite cuantizaciones estándar de Qwen2.5) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only con atención causal estándar del linaje Qwen2.5. El entrenamiento se realizó con la herramienta Post-Training Lab del propio autor sobre el dataset uygarkurt/xlam-tool-calling-mixed. La primera fase consistió en 2.800 actualizaciones de SFT (0,4 horas); la segunda continuó el adaptador SFT con 4.400 actualizaciones de destilación on-policy (1,6 horas), en la que el estudiante aprende de las probabilidades por token que genera el profesor Qwen2.5-3B-Instruct sobre sus propias respuestas generadas. El tiempo total de entrenamiento declarado es de 2,0 horas, excluyendo carga de modelo, preparación de datos y evaluación externa.

La innovación principal es la combinación de SFT y OPD para enseñar dos comportamientos simultáneos: generar llamadas a herramientas con estructura correcta y abstenerse cuando las herramientas ofrecidas son irrelevantes. El dataset mezcla ejemplos de tool calling con ejemplos de abstención, lo que permite entrenar la relevancia y la irrelevancia de forma explícita. No se detalla la composición exacta del dataset ni el número de tokens de entrenamiento.

## Capacidades

- Generación de texto conversacional en inglés sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: genera llamadas a funciones con nombre y argumentos en formato parseable.
- Abstención ante herramientas irrelevantes: el adaptador aprende a no invocar ninguna función cuando las herramientas ofrecidas no encajan con la consulta.
- Razonamiento básico y matemáticas heredados del modelo base, aunque con rendimiento limitado por el tamaño (0,5B).
- Seguimiento de instrucciones a nivel básico, medido con IFEval.
- Capacidades multilingües limitadas al inglés según la model card.
- No se declaran capacidades de visión, audio, modo thinking ni agentes multi-paso más allá del tool calling de un solo turno.

## Casos de uso

- Enrutamiento de consultas en asistentes: el adaptador puede decidir si una consulta requiere invocar una herramienta disponible o responder directamente, gracias a su entrenamiento explícito en relevancia e irrelevancia de herramientas.
- Prototipado de agentes con tool calling en entornos con recursos limitados: al ser un adaptador sobre un modelo de 0,5B, se puede desplegar en GPUs de consumo para validar flujos de function calling antes de escalar a modelos mayores.
- Filtrado de llamadas en pipelines de automatización: integrado como primer eslabón que decide si una petición debe pasar a un sistema de herramientas o resolverse con texto, reduciendo llamadas innecesarias a APIs.
- Investigación en post-entrenamiento: sirve como referencia reproducible de la combinación SFT + OPD con profesor congelado, útil para estudiar destilación on-policy en modelos pequeños.
- Clasificación de intención con salida estructurada: el modelo puede emitir una llamada a función con parámetros que codifiquen la intención detectada, aprovechando su precisión en nombres de función (86,92% en xLAM FNA).
- Docencia y experimentación con PEFT: al ser un adaptador LoRA ligero, es adecuado para demostrar carga de adaptadores, evaluación con BFCL y comparación de checkpoints en cursos o laboratorios.
- Asistentes de dominio acotado en inglés: con un conjunto de herramientas fijo y bien definido, el modelo puede gestionar consultas simples de soporte o consulta de datos sin necesidad de un modelo mayor.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card. Todos los valores son porcentajes.

| Checkpoint | Paso | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance | Tiempo (h) |
|---|---|---|---|---|---|---|---|---|---|---|
| Adaptador SFT inicial | SFT 2.800 | 39,80 | 18,40 | 29,57 | 75,88 | 95,76 | 51,76 | 83,33 | 58,83 | 0,4 |
| SFT + OPD (este adaptador) | OPD 4.400 | 39,80 | 18,60 | 28,84 | 66,81 | 86,92 | 57,04 | 100,00 | 10,96 | 2,0 |

xLAM ETC es la precisión exacta de llamada a herramienta; xLAM FNA es la precisión del nombre de función. Las puntuaciones xLAM usan el split de test del dataset mixto con 2.546 ejemplos evaluados y 743 omitidos por el límite de 640 tokens de prompt. BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3 de un solo turno; Relevance e Irrelevance corresponden a los subconjuntos de relevancia seleccionados. IFEval usa precisión estricta a nivel de prompt. Las evaluaciones xLAM se realizaron con scripts propios de Post-Training Lab.

La comparación entre checkpoints muestra una mejora en BFCL Single-turn FC (de 51,76 a 57,04) y en Relevance (de 83,33 a 100,00), pero un deterioro notable en Irrelevance (de 58,83 a 10,96) y en xLAM ETC y FNA. Es decir, el adaptador final invoca herramientas con más frecuencia y acierta más cuando son relevantes, pero pierde capacidad de abstenerse ante herramientas irrelevantes.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en fp16 ocupa aproximadamente 1 GB; en cuantización de 4 bits, por debajo de 1 GB. El adaptador LoRA añade una cantidad marginal no cuantificada en la información disponible.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para fp16; una RTX 3060, RTX 4060 o superior es suficiente. Para entrenamiento, el autor declara haber usado una GPU de consumo, sin especificar el modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1660, RTX 3050 en adelante) y en CPU con llama.cpp u Ollama si se convierte el modelo fusionado.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; vLLM y TGI si se fusiona el adaptador con el modelo base; llama.cpp u Ollama tras conversión a GGUF del modelo fusionado. El repositorio no incluye pesos GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B-Instruct + LoRA) | 0,5B | 32.768 (base) | Tool calling y abstención vía SFT + OPD | No disponible | Hugging Face, 49 descargas |
| Adaptador SFT inicial (uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-lora) | 0,5B | 32.768 (base) | Tool calling vía SFT | No disponible | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.768 | Instrucción general | Apache 2.0 (según Qwen) | Hugging Face, ampliamente disponible |
| Qwen2.5-3B-Instruct (profesor) | 3B | 32.768 | Instrucción general | Apache 2.0 (según Qwen) | Hugging Face |

La comparación con el adaptador SFT inicial es la más directa: el adaptador SFT + OPD mejora BFCL Single-turn FC y Relevance, pero empeora Irrelevance, xLAM ETC y xLAM FNA. Frente al modelo base sin adaptar, no se aportan métricas de tool calling en la información disponible. No se dispone de comparación con otros adaptadores de tool calling de la misma categoría.

## Limitaciones y advertencias

- El adaptador final degrada la capacidad de abstención: Irrelevance cae de 58,83% a 10,96% respecto al checkpoint SFT, lo que implica que tiende a invocar herramientas incluso cuando no son relevantes.
- xLAM ETC y FNA empeoran tras OPD (de 75,88 a 66,81 y de 95,76 a 86,92 respectivamente), por lo que la precisión exacta de llamada y de nombre de función es inferior a la del adaptador SFT.
- El rendimiento en razonamiento y matemáticas es bajo (MMLU 39,80%, MATH-500 18,60%), coherente con un modelo de 0,5B parámetros.
- IFEval desciende ligeramente (de 29,57% a 28,84%), lo que sugiere un seguimiento de instrucciones limitado.
- El modelo está entrenado y evaluado solo en inglés; no se declaran capacidades multilingües.
- La licencia no está declarada, lo que impide confirmar si el uso comercial está permitido. El modelo base Qwen2.5-0.5B-Instruct se distribuye bajo Apache 2.0, pero el adaptador no especifica términos propios.
- Las evaluaciones xLAM usan scripts propios del autor y el split de test del dataset mixto, con 743 ejemplos omitidos por el límite de 640 tokens de prompt; no son directamente comparables con evaluaciones estándar de terceros.
- Riesgo de alucinación inherente a un modelo de 0,5B, especialmente en consultas fuera del dominio de tool calling.
- El repositorio tiene 49 descargas y 0 likes, por lo que no hay validación comunitaria significativa.
- El adaptador requiere cargarse sobre Qwen2.5-0.5B-Instruct; no es un modelo autónomo y no incluye pesos fusionados ni GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-opd4400-lora
- Adaptador SFT inicial: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Profesor congelado: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Citación (Research Square): https://doi.org/10.21203/rs.3.rs-11540864/v1
