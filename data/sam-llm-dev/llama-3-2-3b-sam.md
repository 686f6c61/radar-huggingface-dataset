# sam-llm-dev/Llama-3.2-3B-SAM

## Resumen

Llama-3.2-3B-SAM (Small Assistant Model) es un ajuste fino mediante LoRA del modelo base `meta-llama/Llama-3.2-3B` (y, segun la model card, derivado de la variante Instruct), desarrollado por el usuario sam-llm-dev. Su proposito es ofrecer explicaciones educativas densas en hechos y concisas, con un enfoque explicito en reducir el consumo de VRAM para que pueda ejecutarse en hardware de consumo modesto y dispositivos edge.

El modelo se distribuye como adaptador LoRA en formato safetensors a traves de la libreria transformers, con un tamano de repositorio de 0,2 GB, lo que confirma que se trata unicamente de los pesos del adaptador y no del modelo fusionado. Los pesos cuantizados en GGUF se publican en un repositorio separado. El modelo esta orientado a conversacion en ingles y su licencia es la Llama 3.2 Community License.

Su relevancia actual radica en el nicho de asistentes educativos ligeros: demuestra un caso de uso de fine-tuning de bajo coste sobre un modelo de 3B parametros, con cuantizaciones Q4_K_M que caben en GPUs de gama media-baja, aunque los resultados de evaluacion publicados por el autor son modestos y el propio autor advierte de que no debe confiarse en el para matematicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino LoRA sobre `meta-llama/Llama-3.2-3B` |
| Parametros totales | 3B (modelo base); parametros del adaptador LoRA no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama 3.2 3B) |
| Tipos de cuantizacion | FP16, Q8_0, Q4_K_M (variantes GGUF publicadas en repositorio aparte) |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.2 Community License Agreement |
| Formato de pesos | safetensors (adaptador LoRA); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.2 de 3B parametros, un transformer decoder-only con atencion por grupos (GQA) y tokenizador BPE, y aplica un ajuste fino mediante LoRA (Low-Rank Adaptation) sobre el modelo base. Al distribuirse como adaptador, el repositorio contiene unicamente los pesos de bajo rango (0,2 GB), que deben fusionarse con el modelo base para su uso en produccion. El dataset de entrenamiento es `sam-llm-dev/SAM-Family-Dataset`, propiedad del mismo autor; no se especifican en la informacion disponible el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable es el enfoque en eficiencia de memoria: el autor optimiza explicitamente el modelo para ejecutarse en hardware de consumo y dispositivos edge, publicando variantes cuantizadas en GGUF (FP16, Q8_0 y Q4_K_M) que reducen el requisito de VRAM hasta aproximadamente 2,5-3,0 GB en Q4_K_M. La model card menciona una hoja de ruta para la version 2.0 que incluiria un pipeline de RAG y una herramienta de calculo/ejecucion de codigo en Python para verificar hechos.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a explicaciones educativas claras y concisas.
- Explicaciones densas en hechos para estudiantes y educadores (foco declarado del fine-tuning).
- Capacidad de razonamiento y matematicas limitada: el autor advierte explicitamente que no debe confiarse en el modelo para matematicas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Ejecucion en modo conversacional con plantilla de chat heredada de Llama 3.2 Instruct.

## Casos de uso

- Asistente educativo en el aula: el modelo puede generar explicaciones breves y densas en hechos sobre conceptos academicos, aprovechando su ajuste especifico para desglosar ideas de forma clara para estudiantes; su bajo consumo de VRAM permite desplegarlo en equipos de aula o portatiles.
- Tutoria en dispositivos edge: gracias a la cuantizacion Q4_K_M (2,5-3,0 GB), puede ejecutarse en mini-PC, Raspberry Pi con acelerador o portatiles sin GPU dedicada, sirviendo como tutor offline en entornos con conectividad limitada.
- Prototipado rapido de asistentes conversacionales: al ser un adaptador LoRA pequeno (0,2 GB) sobre un modelo base conocido, es adecuado para experimentar con fine-tuning y despliegue en pipelines de transformers sin gran infraestructura.
- Generacion de material didactico de apoyo: puede redactar resumenes y explicaciones de conceptos para fichas de estudio, con la salvedad de que los hechos deben verificarse por el riesgo de alucinacion.
- Integracion en aplicaciones de bajo presupuesto: para startups o proyectos educativos con recursos limitados que necesiten un chatbot en ingles con requisitos de memoria minimos, desplegable via llama.cpp u Ollama con los GGUF publicados.
- Base para experimentos de investigacion sobre LoRA: su naturaleza de adaptador y su dataset propio lo convierten en un caso de estudio para analizar el impacto de fine-tuning de bajo rango en modelos de 3B, comparando variantes cuantizadas.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son una evaluacion propia de 20 preguntas (posiblemente matematicas, dado el contexto de la advertencia) en variantes GGUF:

| Variante | Sin Python (estandar) | Con Python (interprete de codigo) |
|---|---|---|
| `Llama-3.2-3B-SAM-v1.0-Q4_K_M.gguf` | 50,0% (10/20) | 45,0% (9/20) |
| `Llama-3.2-3B-SAM-v1.0-F16.gguf` | 55,0% (11/20) | 40,0% (8/20) |
| `Llama-3.2-3B-SAM-v1.0-Q8_0.gguf` | 25,0% (5/20) | 35,0% (7/20) |

El autor reconoce que los resultados no son optimos y advierte de que el modelo no debe usarse para matematicas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun la model card: FP16 aproximadamente 7,0-7,5 GB; Q8_0 aproximadamente 4,0-4,5 GB; Q4_K_M aproximadamente 2,5-3,0 GB (incluye overhead de la ventana de contexto).
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por el perfil de memoria, cabe en GPUs de consumo como RTX 3060 12 GB o superiores en FP16, y en GPUs de 4-8 GB con cuantizacion Q4_K_M o Q8_0.
- Cabe en GPU de consumo: si, en configuraciones de 4 GB o mas con cuantizacion; en Q4_K_M incluso en equipos con 3 GB de VRAM dedicada o mediante offload a RAM del sistema.
- Opciones de despliegue: transformers (adaptador LoRA sobre el modelo base), llama.cpp y Ollama con los GGUF del repositorio `sam-llm-dev/Llama-3.2-3B-SAM-GGUF`, text-generation-inference (etiqueta `text-generation-inference` en el repo) y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-SAM | 3B (LoRA) | no disponible | 50-55% en evaluacion propia de 20 preguntas (F16/Q4_K_M) | Llama 3.2 Community License | Hugging Face (adaptador + GGUF) |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128K tokens (segun documentacion de Meta) | No comparable en la informacion disponible | Llama 3.2 Community License | Hugging Face oficial |
| Qwen2.5-3B-Instruct | 3B | 32K tokens (segun documentacion de Qwen) | No comparable en la informacion disponible | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128K tokens (segun documentacion de Microsoft) | No comparable en la informacion disponible | MIT | Hugging Face |

La comparativa se limita a caracteristicas estructurales, ya que no hay datos de benchmarks estandar del modelo SAM que permitan una comparacion de rendimiento rigurosa con las alternativas.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el modelo no debe usarse para matematicas; los resultados de su propia evaluacion (25-55% en 20 preguntas) son bajos.
- Riesgo de alucinacion relevante en un modelo orientado a explicaciones factuales sin pipeline de verificacion (el RAG y el interprete de codigo estan en la hoja de ruta de v2.0, no implementados).
- Solo soporta ingles; no hay capacidades multilingues.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial y obligaciones de atribucion; debe revisarse el acuerdo completo antes de uso en produccion.
- El repositorio contiene unicamente el adaptador LoRA; es necesario descargar el modelo base y fusionarlo, y la model card indica que el `config.json` incluido solo sirve para contar descargas y no es necesario al fusionar.
- No hay informacion sobre sesgos conocidos, composicion del dataset de entrenamiento ni evaluaciones de seguridad.
- El modelo tiene muy pocas descargas (278) y 0 likes, sin validacion externa de la comunidad; su madurez para produccion es baja.
- La evaluacion publicada se basa en solo 20 preguntas, lo que no constituye una medicion estadisticamente significativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sam-llm-dev/Llama-3.2-3B-SAM
- Repositorio GGUF: https://huggingface.co/sam-llm-dev/Llama-3.2-3B-SAM-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Dataset: https://huggingface.co/datasets/sam-llm-dev/SAM-Family-Dataset
- Contacto del autor: samllmdev@gmail.com
