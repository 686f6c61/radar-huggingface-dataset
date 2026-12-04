# shambhuraje/Llama-3.2-1B-no-robots-GGUF

## Resumen

Llama-3.2-1B-no-robots es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-1B-Instruct, desarrollado por el usuario independiente shambhuraje. El objetivo declarado es producir un tono conversacional mas natural y menos "de asistente corporativo", entrenando sobre el dataset HuggingFaceH4/no_robots, compuesto por conversaciones escritas por humanos. El modelo se distribuye unicamente en formato GGUF cuantizado Q4_K_M, lo que lo hace ejecutable en hardware muy modesto.

Se trata de un modelo transformer denso de 1.235.814.432 parametros (aproximadamente 1,2 mil millones), derivado de la familia Llama 3.2 de Meta. El ajuste se realizo con QLoRA de 4 bits sobre una unica GPU RTX 2050 con 4 GB de VRAM, en 500 pasos, con rango LoRA 16 y longitud de contexto de entrenamiento de 1024 tokens. No se trata de un modelo nuevo desde cero, sino de una especializacion estilistica sobre una base ya existente.

Su relevancia practica es limitada pero concreta: ofrece un modelo de chat en ingles de ~808 MB que cabe en cualquier portatil, se ejecuta en CPU y permite experimentar con despliegue local de LLM conversacionales sin infraestructura GPU. Ahora bien, la licencia del dataset de entrenamiento (CC BY-NC 4.0) restringe el uso a fines no comerciales, lo que condiciona seriamente su aplicabilidad en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.2 1B Instruct) |
| Parametros totales | 1.235.814.432 (~1,2 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens en entrenamiento; contexto nativo de la base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.2 Community License, con restriccion adicional por dataset CC BY-NC 4.0 (uso no comercial) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 1B Instruct de Meta: un transformer denso decoder-only con atencion por cabezas agrupadas (GQA) y tokenizador BPE de Llama 3. El ajuste fino se aplico mediante QLoRA de 4 bits usando las herramientas de Unsloth, partiendo de la copia cuantizada de Unsloth del modelo base. La configuracion de LoRA emplea rango 16, alpha 16, dropout 0 y se aplica a todas las capas lineales. El entrenamiento consistio en 500 pasos con learning rate 2e-4 y scheduler coseno, batch efectivo de 8 (batch 1 con 8 pasos de acumulacion de gradiente) y longitud de contexto de 1024 tokens, todo ello en una sola RTX 2050 de 4 GB.

El dataset de entrenamiento es HuggingFaceH4/no_robots, una coleccion de conversaciones multi-turno escritas por anotadores humanos con el objetivo de evitar respuestas excesivamente formateadas o "roboticas". No se documenta el numero exacto de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO posteriores; la informacion disponible solo indica el ajuste supervisado con QLoRA. No se declaran innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, modos de razonamiento) mas alla del propio ajuste estilistico.

## Capacidades

- Generacion de texto conversacional en ingles con un registro mas natural y coloquial que el modelo base.
- Dialogo multi-turno dentro de la ventana de contexto de 1024 tokens.
- Respuestas de caracter general: explicaciones, resumenes breves, redaccion informal.
- No se documenta soporte explicito de tool calling o function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso estructurado.
- No dispone de capacidades multimodales (vision, audio) ni de modo de razonamiento extendido.
- Multilingue limitado: el modelo solo declara ingles, aunque hereda parte del multilingueismo residual de Llama 3.2 sin garantias.
- No se documenta ninguna capacidad especial adicional (etiquetas think, thinking mode, etc.).

## Casos de uso

- Chat local en portatil o CPU: con ~808 MB en Q4_K_M, el modelo se ejecuta en llama.cpp u Ollama en equipos sin GPU dedicada, adecuado para prototipos de interfaz conversacional y demos offline.
- Experimentacion con ajuste fino: sirve como ejemplo reproducible de pipeline QLoRA con Unsloth sobre una GPU de 4 GB, util para aprender el flujo completo desde el dataset hasta el GGUF.
- Generacion de respuestas informales en ingles: para asistentes de chat donde se busca un tono humano y no corporativo (por ejemplo, bots de comunidad o foros), dentro de los limites de calidad de un modelo de 1,2 B.
- Pruebas de integracion en LM Studio o Jan: permite validar flujos de trabajo de aplicaciones de escritorio con modelos GGUF antes de migrar a modelos mayores.
- Educacion e investigacion sobre alineacion estilistica: util para estudiar como un dataset de conversaciones humanas modifica el tono del modelo base, comparando salidas frente a Llama-3.2-1B-Instruct.
- Filtrado o generacion de texto corto en pipelines por lotes: tareas de clasificacion informal, reescritura breve o generacion de respuestas de menos de 1024 tokens donde el coste computacional es critico.
- Evaluacion de la viabilidad de modelos de 1B en entornos con restricciones de memoria (dispositivos moviles, Raspberry Pi, contenedores ligeros).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el modelo "no fue evaluado en benchmarks formales" y advierte de un razonamiento, calculo y recall factual mas debiles que modelos mayores.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB o menos con Q4_K_M (~808 MB de pesos mas overhead de contexto); ejecutable en CPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el propio autor lo entreno en una RTX 2050 de 4 GB. En GPUs de gama alta (A100, H100, RTX 4090) funciona sin problema pero no aprovecha su capacidad.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU.
- Opciones de despliegue: llama.cpp (con flag --jinja), Ollama (ollama run hf.co/shambhuraje/Llama-3.2-1B-no-robots-GGUF:Q4_K_M), LM Studio, Jan. No se documenta soporte de vLLM o TGI para este repositorio GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Llama-3.2-1B-no-robots (este) | ~1,2 B | 1024 (entrenamiento) | GGUF Q4_K_M | Llama 3.2 + no comercial (dataset CC BY-NC) | Ajuste estilistico sobre no_robots |
| meta-llama/Llama-3.2-1B-Instruct | ~1,2 B | 128k (nativo, segun Meta) | safetensors, GGUF | Llama 3.2 Community License | Modelo base oficial, uso comercial permitido bajo licencia Llama |
| HuggingFaceH4/zephyr-7b-beta | ~7 B | 32k | safetensors, GGUF | MIT | Mayor calidad conversacional, requiere mas VRAM |
| TinyLlama-1.1B-Chat | ~1,1 B | 2048 | safetensors, GGUF | Apache 2.0 | Alternativa de 1B con licencia permisiva para uso comercial |

La comparativa con el modelo base es la mas directa: este fine-tune gana en naturalidad conversacional pero pierde en contexto util (1024 frente a la ventana nativa de Llama 3.2) y anade una restriccion de uso no comercial. Frente a TinyLlama, la licencia de este modelo es menos permisiva. No se dispone de datos de rendimiento comparativo medido.

## Limitaciones y advertencias

- Modelo de 1,2 B: razonamiento, matematicas y recall factual notablemente inferiores a modelos de mayor tamano; propenso a errores en tareas que requieran conocimiento preciso.
- Entrenado exclusivamente en ingles sobre un dataset pequeno; puede alucinar y no ofrece garantias en otros idiomas.
- Ventana de contexto de entrenamiento de solo 1024 tokens; las conversaciones largas degradan la coherencia.
- Restriccion de licencia critica: aunque el modelo base usa la Llama 3.2 Community License, el dataset no_robots es CC BY-NC 4.0, por lo que el autor declara el modelo para uso no comercial. Verificar antes de cualquier despliegue en produccion.
- Sin evaluacion en benchmarks formales: no hay metricas objetivas de calidad.
- Entrenamiento muy corto (500 pasos) y sobre hardware modesto: posible sobreajuste al estilo del dataset y perdida de capacidades generales del modelo base.
- No soporta tool calling ni agentes de forma documentada; no apto para pipelines que requieran function calling fiable.
- Sesgos: no documentados por el autor; hereda los sesgos de Llama 3.2 y del corpus no_robots, sin analisis publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shambhuraje/Llama-3.2-1B-no-robots-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceH4/no_robots
- Unsloth (herramienta de entrenamiento): https://github.com/unslothai/unsloth
- Perfil LinkedIn del autor: https://www.linkedin.com/in/shambhuraje-jagadale-939410244/
- GitHub del autor: https://github.com/Shambhuraje1919
- Kaggle del autor: https://www.kaggle.com/shambhurajejagadale
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
