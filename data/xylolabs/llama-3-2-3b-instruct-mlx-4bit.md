# Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit

## Resumen

Llama-3.2-3B-Instruct-MLX-4bit es una cuantizacion a 4 bits del modelo meta-llama/Llama-3.2-3B-Instruct, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion nativa en Apple Silicon. El modelo base es un transformer decoder-only de 3.212.749.824 parametros desarrollado por Meta, ajustado con instrucciones y disenado para generacion de texto conversacional. Esta version cuantizada reduce el peso del repositorio a 1,9 GB, lo que permite ejecutarlo en equipos con memoria unificada desde 16 GB.

La relevancia de esta ficha es practica: se trata de una de las vias mas directas para desplegar un modelo instructivo de 3B en un MacBook o Mac mini sin GPU dedicada, usando el framework MLX de Apple. La cuantizacion emplea una mezcla de precisiones (4, 6 y 8 bits) con calibracion Hessian OBS y normas, escalas y sesgos en BF16, lo que segun el autor mantiene una divergencia KL de 0,0347 frente al modelo de referencia en BF16 sobre WikiText-2.

El modelo conserva la licencia Llama 3.2 y la ventana de contexto de 32K tokens del modelo original. No se han publicado datos de idiomas soportados en la informacion disponible, aunque el modelo base de Meta esta entrenado principalmente en ingles y otros idiomas oficiales de la UE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware del autor) |
| Tipos de cuantizacion | 4-bit mixto (4/6/8-bit affine g=64, calibracion Hessian OBS), normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es Llama 3.2 3B Instruct, un transformer decoder-only con atencion por grupos (GQA), activacion SwiGLU y normalizacion RMSNorm, ajustado con instrucciones por Meta. Esta version no reentrena el modelo: aplica cuantizacion post-entrenamiento sobre los pesos originales (commit 0cb88a4f) usando MLX. La cuantizacion es de tipo mixto: asigna 4, 6 u 8 bits por grupo con tamano de grupo 64, empleando calibracion Hessian OBS (Optimal Brain Surgeon) para minimizar la perdida de precision, y mantiene normas, escalas y sesgos en BF16.

El autor publica una evaluacion de fidelidad frente al modelo de referencia en BF16: divergencia KL media de 0,034749 y acuerdo top-1 del 90,04% en WikiText-2; 0,042642 y 89,80% en prosa reservada. Existe una version hermana de 8 bits (Xylolabs/Llama-3.2-3B-Instruct-MLX-8bit) con KL de 0,000925 y 98,02% top-1, orientada a maxima fidelidad. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO), mas alla de lo publicado por Meta en su model card original.

## Capacidades

- Generacion de texto conversacional multi-turno en formato instruct.
- Razonamiento basico y respuesta a preguntas.
- Generacion de codigo y matematicas a nivel de modelo de 3B (sin datos especificos de benchmark en esta ficha).
- Soporte de tool calling y function calling heredado del modelo base Llama 3.2 Instruct.
- Capacidad de agentes y razonamiento multi-paso limitada por el tamano del modelo.
- Capacidades multilingues heredadas del modelo base (idiomas no detallados en la informacion disponible).
- Ejecucion nativa en Apple Silicon via MLX, con integracion en `mlx_lm`.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con hasta 32K tokens de contexto en equipos con 16 GB de memoria unificada, sin conexion a red ni GPU dedicada.
- Prototipado rapido de aplicaciones de IA en macOS: permite validar prompts, flujos de instrucciones y formatos de salida con `mlx_lm.generate` antes de migrar a un modelo mayor o a otro backend.
- Generacion de codigo asistida en el editor: con tool calling heredado del modelo base, puede integrarse en asistentes de codigo locales que no envian datos a la nube.
- Clasificacion y extraccion de informacion en documentos: la ventana de 32K permite procesar contratos, articulos o transcripciones largas en una sola pasada.
- Chatbots de atencion al cliente en entornos con requisitos de privacidad: al ejecutarse localmente en Apple Silicon, los datos no salen del dispositivo.
- Generacion de texto en pipelines de contenido: redaccion de borradores, resumenes y reescritura en lotes pequenos donde el coste de inferencia en GPU cloud no esta justificado.
- Educacion e investigacion: banco de pruebas para estudiar el impacto de la cuantizacion 4-bit mixta frente a 8-bit y BF16 en tareas concretas.

## Benchmarks y rendimiento

El autor no publica benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. Si publica metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Metrica | MLX 8-bit | MLX 4-bit OBS |
|---|---:|---:|
| Tamano | 3,41 GB | 1,85 GB |
| WikiText-2 KL | 0,000925 | 0,034749 |
| WikiText-2 top-1 | 98,02% | 90,04% |
| Held-out KL | 0,001348 | 0,042642 |
| Held-out top-1 | 97,90% | 89,80% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 16 GB (MacBook Air / Mac mini) para contexto de 32K con la version 4-bit.
- Equipos validados por el autor: MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra con 16, 24, 36, 48, 64, 128 y 256 GB de memoria unificada.
- GPU dedicadas: no aplica; el formato MLX esta pensado para Apple Silicon. Para CUDA/ROCm habria que usar otra cuantizacion (GGUF, AWQ, etc.) del modelo base.
- Cabe en consumer hardware: si, en cualquier Mac con chip Apple Silicon y al menos 16 GB de memoria unificada.
- Opciones de despliegue: `mlx_lm` (libreria oficial de MLX), con `mlx_lm.generate` como comando de referencia. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en esta version.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit | 3,21B | 32K | MLX safetensors 4-bit mixto | llama3.2 | Hugging Face |
| Xylolabs/Llama-3.2-3B-Instruct-MLX-8bit | 3,21B | 32K | MLX safetensors 8-bit | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (BF16) | 3,21B | 128K (modelo base) | safetensors BF16 | llama3.2 | Hugging Face |
| Otras cuantizaciones GGUF del mismo modelo base | 3,21B | variable | GGUF | llama3.2 | Hugging Face / Ollama |

La comparativa directa con modelos de otro tamano o familia no esta disponible en la informacion proporcionada. La diferencia clave frente al modelo base es el tamano (1,9 GB frente a ~6,4 GB en BF16) y la perdida de fidelidad medida en KL y top-1.

## Limitaciones y advertencias

- Perdida de fidelidad medible: 90,04% de acuerdo top-1 en WikiText-2 frente a BF16; el 10% restante puede traducirse en respuestas distintas al modelo original, especialmente en tareas sensibles a tokens exactos.
- Sesgos conocidos del modelo base Llama 3.2: no se detallan en la informacion disponible, pero el modelo base de Meta presenta sesgos sociales y culturales documentados en su model card original.
- Riesgo de alucinacion: inherente a modelos de 3B; el modelo puede inventar hechos, citas o APIs, especialmente en dominios especializados.
- Limitaciones de contexto: aunque el autor indica 32K tokens, el modelo base de Meta soporta 128K; no se especifica si la cuantizacion o MLX limitan la ventana efectiva.
- Idioma: no se detallan los idiomas soportados; el rendimiento fuera del ingles puede degradarse respecto al modelo base.
- Licencia Llama 3.2: uso comercial permitido bajo los terminos de la licencia de Meta, con obligaciones de atribucion y restricciones de uso (por ejemplo, no usar para entrenar modelos competidores sin permiso).
- Dependencia de Apple Silicon: el formato MLX no se ejecuta en GPU NVIDIA/AMD ni en CPU x86 sin conversion.
- Modelo con muy pocas descargas (3) y sin likes: no hay validacion comunitaria amplia de su calidad o estabilidad.
- Fecha de creacion futura (2026-12-03) en los metadatos: conviene verificar la procedencia y el commit del modelo base antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit
- Version 8-bit hermana: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Libreria MLX: https://github.com/ml-explore/mlx
