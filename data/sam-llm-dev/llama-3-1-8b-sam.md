# sam-llm-dev/Llama-3.1-8B-SAM

## Resumen

Llama-3.1-8B-SAM (Small Assistant Model) es un ajuste fino mediante QLoRA de Llama-3.1-8B-Instruct, publicado por el usuario sam-llm-dev en Hugging Face. El objetivo declarado es ofrecer explicaciones educativas densas en hechos, rapidas y con bajo consumo de VRAM, de modo que pueda ejecutarse en hardware de consumo modesto sin la sobrecarga de una cache KV de servidor. El modelo se distribuye como adaptador PEFT (formato safetensors) sobre la base cuantizada en 4 bits `unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit`, con un tamano de repositorio de 0,2 GB.

Es relevante porque ejemplifica el patron de adaptadores ligeros para especializacion vertical: un adaptador de bajo rango sobre un modelo de 8B permite reorientar el comportamiento hacia un dominio concreto (docencia) sin necesidad de reentrenar los pesos completos ni de disponer de GPUs de datacenter. El proyecto se presenta como educativo, con una hoja de ruta hacia una version 2.0 que incorporaria un pipeline RAG y una herramienta de calculo en Python.

La informacion publicada es escasa: no se detallan hiperparametros del ajuste, composicion del dataset ni resultados de benchmarks salvo una cifra de precision matematica del 74%. Esta ficha recoge unicamente lo disponible y marca explicitamente los datos ausentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), adaptador PEFT/QLoRA sobre base cuantizada en 4 bits |
| Parametros totales | 8B (heredados de Llama-3.1-8B-Instruct; el repositorio contiene solo el adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la base Llama 3.1 soporta hasta 128K tokens, pero el autor no lo especifica) |
| Tipos de cuantizacion | Base entrenada en 4 bits (bnb-4bit); existe variante GGUF publicada aparte |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.1 Community License Agreement |
| Formato de pesos | Safetensors (adaptador PEFT); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un adaptador QLoRA de bajo rango aplicado sobre `unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit`, una version de Llama-3.1-8B-Instruct cuantizada en 4 bits y optimizada para entrenamiento con Unsloth. La arquitectura subyacente es un transformer decoder-only con atencion por grupos (GQA) y RoPE, la propia de la familia Llama 3.1. El repositorio de 0,2 GB contiene exclusivamente los pesos del adaptador y el `config.json`; el autor indica que este ultimo se incluye solo para contabilizar descargas y que no es necesario al fusionar el adaptador con el modelo base.

El ajuste se realizo sobre el dataset `sam-llm-dev/SAM-Family-Dataset`, cuyo contenido, numero de ejemplos y composicion no se detallan en la model card. No se documenta el numero de tokens de entrenamiento, la tasa de aprendizaje, el rango del adaptador ni si hubo fases de RLHF o DPO adicionales. Tampoco se describe ninguna innovacion tecnica especifica mas alla de la combinacion QLoRA + Unsloth para reducir el uso de VRAM durante el entrenamiento y la inferencia.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a explicaciones educativas claras y concisas.
- Desglose de conceptos y definiciones para estudiantes y docentes (foco declarado del ajuste).
- Razonamiento basico y matematicas de varios pasos, con una precision reportada del 74% en evaluaciones sin herramientas externas.
- Soporte de conversaciones multiturno heredado de Llama-3.1-8B-Instruct.
- Capacidad de ejecucion con bajo consumo de VRAM, pensada para hardware de consumo.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.

## Casos de uso

- Tutoria educativa automatizada: el modelo puede generar explicaciones paso a paso de conceptos academicos en ingles, aprovechando el ajuste especifico sobre material docente para producir respuestas concisas y centradas en hechos.
- Asistente de estudio en portatil con GPU modesta: al distribuirse como adaptador sobre una base en 4 bits, puede desplegarse en equipos con 8-12 GB de VRAM, lo que lo hace adecuado para estudiantes que quieran un asistente local sin conexion.
- Generacion de material de repaso: el modelo puede redactar resumenes, definiciones y preguntas de comprension a partir de apuntes, si bien requerira revision humana por el riesgo de alucinacion.
- Prototipado de pipelines RAG en educacion: el autor planifica una version 2.0 con RAG y calculadora en Python; la version actual sirve como base para experimentar con recuperacion de documentos antes de integrar herramientas.
- Clasificacion y etiquetado de texto en ingles: la ventana de contexto heredada de Llama 3.1 permite procesar documentos largos para tareas de extraccion y resumen, aunque la especializacion docente puede sesgar el estilo de salida.
- Base para ajustes adicionales: al ser un adaptador PEFT ligero, puede combinarse o continuarse con nuevos datos de dominio sin reentrenar los 8B parametros completos, lo que reduce costes de experimentacion.
- Evaluacion comparativa de tecnicas QLoRA: util como caso de estudio reproducible para investigadores interesados en medir el impacto de adaptadores de bajo rango sobre modelos de 8B.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Precision matematica multistep (sin herramientas) | 74% | Cifra reportada por el autor en la model card; no se especifica el conjunto de evaluacion |
| Resto de benchmarks (MMLU, HumanEval, GSM8K, etc.) | No disponible | No se han publicado resultados en la informacion disponible |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. La unica cifra objetiva es el 74% de precision matematica declarado por el autor, sin detalle del protocolo de evaluacion ni comparacion con la base.

## Requisitos de hardware

- VRAM estimada para inferencia: al cargar la base en 4 bits mas el adaptador, el peso ocupa aproximadamente 5-6 GB; con cache KV y overhead de runtime, se recomienda un minimo de 8 GB de VRAM para contexto corto y 12 GB para contextos medios.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A10G, L4, A100 y H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando cuantizacion 4 bits; la variante GGUF permite ademas ejecucion en CPU con llama.cpp u Ollama.
- Opciones de despliegue: llama.cpp y Ollama mediante la variante GGUF publicada en `sam-llm-dev/Llama-3.1-8B-SAM-GGUF`; vLLM y TGI tras fusionar el adaptador con la base y, opcionalmente, recuantizar; tambien es posible cargar el adaptador con la libreria PEFT sobre la base en 4 bits.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El autor afirma que el ajuste esta optimizado para bajo consumo de VRAM, pero no publica mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-SAM | 8B (adaptador sobre base 4 bits) | No disponible (base: hasta 128K) | 74% en matematica multistep segun autor; sin benchmarks publicos adicionales | Llama 3.1 Community License | Hugging Face (adaptador PEFT + GGUF) |
| Llama-3.1-8B-Instruct | 8B | Hasta 128K tokens | Benchmark publico de Meta (no replicado aqui) | Llama 3.1 Community License | Hugging Face, ampliamente soportado |
| Mistral-7B-Instruct | 7B | 32K tokens | Benchmarks publicos de Mistral AI | Apache 2.0 | Hugging Face, GGUF, vLLM |
| Qwen2.5-7B-Instruct | 7B | 128K tokens | Benchmarks publicos de Alibaba | Apache 2.0 (mayoria de variantes) | Hugging Face, GGUF, vLLM |

La comparativa se limita a modelos de tamano similar; no se dispone de resultados de benchmarks del modelo SAM frente a estas alternativas, por lo que la comparacion de rendimiento no puede establecerse con datos.

## Limitaciones y advertencias

- Precision matematica limitada: el 74% reportado en calculos multistep sin herramientas implica un riesgo alto de errores numericos; no debe usarse para calculos no verificados.
- Riesgo de alucinacion: como todo modelo de 8B ajustado con datos educativos, puede inventar definiciones, citas o datos; la model card no documenta mitigaciones.
- Sesgos conocidos: no se documentan evaluaciones de sesgo ni de toxicidad; al heredar de Llama 3.1, arrastra los sesgos de la base y del dataset de ajuste, cuya composicion no se detalla.
- Cobertura idiomatica: solo ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Contexto: el autor no especifica la longitud de contexto efectiva tras el ajuste; no debe asumirse que las 128K de la base se mantengan sin evaluacion.
- Restricciones de licencia: la Llama 3.1 Community License impone condiciones de uso comercial, umbrales de usuarios mensuales y obligaciones de atribucion; debe revisarse antes de desplegar en produccion.
- Madurez del proyecto: 206 descargas y 0 likes; es un proyecto educativo sin senales de mantenimiento a largo plazo, y la version 2.0 con RAG y herramientas esta solo anunciada.
- Dependencia del modelo base: el repositorio contiene unicamente el adaptador; es imprescindible descargar `unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit` o fusionar con Llama-3.1-8B-Instruct, lo que anade complejidad operativa.
- Sin soporte documentado de tool calling ni agentes: no es adecuado para flujos que requieran invocacion de funciones sin trabajo adicional de ingenieria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sam-llm-dev/Llama-3.1-8B-SAM
- Variante GGUF: https://huggingface.co/sam-llm-dev/Llama-3.1-8B-SAM-GGUF
- Dataset de ajuste: https://huggingface.co/datasets/sam-llm-dev/SAM-Family-Dataset
- Modelo base: https://huggingface.co/unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit
- Llama 3.1 Acceptable Use Policy: https://llama.meta.com/llama3_1/use-policy
- Contacto del autor: samllmdev@gmail.com
