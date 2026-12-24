# Tridorae/gemma-2-2B-it-thinking-function_calling-V0

## Resumen

`Tridorae/gemma-2-2B-it-thinking-function_calling-V0` es un checkpoint publicado en Hugging Face por el usuario Tridorae el 17 de diciembre de 2026. A pesar del nombre, la model card indica de forma explicita que el modelo base real es `meta-llama/Llama-3.2-1B-Instruct`, un modelo de 1.000 millones de parametros de Meta, y que el ajuste se ha realizado mediante SFT (supervised fine-tuning) con la libreria TRL. No hay ninguna traza de que el checkpoint parta de Gemma 2 2B de Google.

El objetivo declarado en el nombre del repositorio es el ajuste del modelo para dos capacidades concretas: razonamiento extendido ("thinking", presumiblemente con etiquetas think) y function calling. Sin embargo, la model card no incluye descripcion del dataset de entrenamiento, hiperparametros, resultados de evaluacion ni ejemplos de uso de herramientas, por lo que esas capacidades no estan verificadas en la documentacion disponible.

El checkpoint tiene un tamano de repositorio de 6,5 GB y estado practicamente nulo de adopcion (0 descargas y 0 likes en el momento de la consulta). Se trata por tanto de un experimento comunitario de ajuste fino, relevante mas como ejemplo del flujo TRL/SFT sobre modelos pequenos que como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 1B Instruct) |
| Parametros totales | 1.000 millones (modelo base); no se indica recuento propio del checkpoint |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el base Llama 3.2 1B soporta hasta 128k tokens) |
| Tipos de cuantizacion | no disponible; pesos en safetensors (existen cuantizaciones GGUF/4-bit mediante herramientas externas, no publicadas por el autor) |
| Idiomas soportados | no disponibles (heredados del base, oficialmente 8 en Llama 3.2) |
| Licencia | no disponible (el campo aparece como "licence: license" sin especificar; el base Llama 3.2 usa Llama 3.2 Community License) |
| Formato de pesos | safetensors (repo de 6,5 GB, compatible con transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `meta-llama/Llama-3.2-1B-Instruct`: un transformer decoder-only con normalizacion RMSNorm, activaciones SwiGLU, atencion agrupada (GQA) y embeddings compartidos de entrada/salida. El entrenamiento adicional se declara como SFT (aprendizaje supervisado) ejecutado con TRL 1.20.0 sobre Transformers 5.27.1 y PyTorch 2.16.0. La model card no especifica el dataset, el numero de tokens, la composicion, ni si se aplico RLHF, DPO o rejection sampling.

La unica innovacion tecnica que sugiere el nombre es la combinacion de un modo de razonamiento (etiquetas think) con function calling en el mismo checkpoint. No obstante, no se documentan las plantillas de chat, los esquemas de herramientas utilizados, ni como se serializan las llamadas a funciones, por lo que dichas capacidades deben considerarse no verificadas.

## Capacidades

- Generacion de texto en conversaciones de un solo turno o varios, segun la model card y el ejemplo de `pipeline`.
- Razonamiento extendido declarado en el nombre ("thinking"), supuestamente mediante etiquetas think; sin ejemplos verificables.
- Function calling declarado en el nombre; sin especificacion del formato, de las herramientas admitidas ni pruebas publicadas.
- Capacidades generales heredadas de Llama 3.2 1B Instruct: generacion de texto, cierta resolucion basica de matematicas, resumen y preguntas-respuestas.
- Soporte multilingue limitado (el base oficial cubre ingles, aleman, frances, hindi, italiano, portugues, espanol y tailandes), aunque no esta documentado que el ajuste haya preservado esos idiomas.
- No se declaran capacidades de vision, audio ni de agentes complejos.

## Casos de uso

- Prototipado de asistentes conversacionales ligeros: al ser un modelo de 1B parametros, puede ejecutarse en GPU consumer para experimentar con plantillas de chat y flujos de razonamiento en entornos de bajo presupuesto.
- Investigacion sobre function calling en modelos pequenos: el checkpoint sirve como punto de partida para comparar como se degrada o mejora la capacidad de invocar herramientas tras SFT con TRL.
- Estudio de modos de razonamiento (etiquetas think) en modelos de menos de 2B, midiendo la mejora frente al modelo base en tareas de aritmetica o planificacion sencilla.
- Ajuste adicional por la comunidad: al ser un checkpoint pequeno, es adecuado para seguir entrenando con LoRA o DPO y observar el efecto en tareas especificas.
- Integracion como componente en pipelines ligeros de extraccion estructurada (JSON/llamadas a funciones) sobre dominios acotados, siempre que se valide empiricamente el comportamiento.
- Demostraciones educativas de SFT con TRL sobre modelos Llama 3.2, mostrando el flujo completo de la model card y el despliegue con `transformers.pipeline`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni la model card ni los metadatos de Hugging Face incluyen metricas (MMLU, HumanEval, GSM8K, BeyondI C Eval, BFCL para function calling, etc.).

## Requisitos de hardware

- VRAM estimada: en fp16/bf16, aproximadamente 2-2,5 GB para los pesos mas overhead de activaciones (Ventana de contexto moderada). El repositorio de 6,5 GB sugiere que podria contener tambien checkpoints intermedios de entrenamiento.
- Con cuantizacion 4-bit (GGUF/GPTQ/AWQ generados externamente): aproximadamente 0,8-1,2 GB, apta para GPU consumer.
- GPU recomendadas: cualquier GPU con 4 GB o mas en fp16 (RTX 3060, RTX 4060, Apple Silicon); A100/H100 no son necesarias por el tamano.
- Si cabe en GPU consumer: si, en la mayoria de GPUs modernas de 8 GB o superiores; tambien en CPU con cuantizacion Q4/Q5.
- Opciones de despliegue: `transformers` (es lo documentado), `llama.cpp`, `Ollama`, `vLLM` (si se convierte a formatos soportados), `TGI`.
- Latencia y throughput: no disponibles en la informacion proporcionada; a 1B parametros cabe esperar decenas a cientos de tokens por segundo en RTX 4090 y valores inferiores en CPU, pero no hay mediciones publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento/FC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tridorae/gemma-2-2B-it-thinking-function_calling-V0 | 1B (base Llama 3.2 1B) | no disponible | declarado en nombre, no verificado | no disponible | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-1B-Instruct | 1B | 128k | no tiene modo thinking; function calling basico segun Llama | Llama 3.2 Community License | Hugging Face, oficial |
| Qwen2.5-1.5B-Instruct | 1,5B | 32k (128k con productos derivados) | buen function calling nativo | Apache 2.0 | Hugging Face, oficial |
| SmolLM2-1.7B-Instruct | 1,7B | 2k | mejorado en razonamiento y tool use | Apache 2.0 | Hugging Face, oficial |

La ventaja del checkpoint es ser pequeno y estar especificamente ajustado, aunque su falta de licencia explicita y de metricas lo sitúa por debajo de alternativas como Qwen2.5-1.5B-Instruct o SmolLM2-1.7B-Instruct en trazabilidad y soporte.

## Limitaciones y advertencias

- Nombre enganoso: el checkpoint se anuncia como "gemma-2-2B", pero su base real es Llama-3.2-1B-Instruct; no debe asumirse equivalencia con Gemma 2.
- Licencia no explicitada ("licence: license"): cualquier uso comercial está condicionado a la licencia del modelo base de Meta (Llama 3.2 Community License) y a la ausencia de una licencia propia declarada por Tridorae.
- Sin documentacion de datos de entrenamiento: no se puede evaluar la calidad, el sesgo, ni si el SFT ha introducido regresiones respecto al base.
- Riesgo de alucinacion tipico de modelos de 1B parametros; el SFT sobre function calling puede ademas generar llamadas a herramientas inexistentes si los esquemas no estan documentados.
- Capacidades de "thinking" y function calling no verificadas en el repositorio (no hay ejemplos, ni tests, ni benchmarks).
- Ventana de contexto no documentada; cualquier uso con contexto largo debe validarse contra el limite efectivo del base y de la tokenizer.
- Repositorio sin traccion (0 descargas, 0 likes): no existe evidencia comunitaria de estabilidad ni de comportamiento en produccion.
- Rendimiento multilingue no documentado tras el ajuste; no se puede asumir que el espanol se mantenga en el nivel del base.

## Enlaces

- Hugging Face: https://huggingface.co/Tridorae/gemma-2-2B-it-thinking-function_calling-V0
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- TRL (framework de entrenamiento): https://github.com/huggingface/trl
- Paper de Llama 3 (referencia del base): https://arxiv.org/abs/2407.21783
- Repositorio y documentacion de Llama 3.2: https://www.llama.com/models/llama-3/
