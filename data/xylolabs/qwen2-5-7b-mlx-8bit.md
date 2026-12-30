# Xylolabs/Qwen2.5-7B-MLX-8bit

## Resumen

Qwen2.5-7B-MLX-8bit es una version cuantizada a 8 bits del modelo Qwen/Qwen2.5-7B, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion en Apple Silicon (libreria mlx-lm). El modelo base, desarrollado por Alibaba Qwen, es un transformer decoder-only de 7 000 millones de parametros orientado a generacion de texto, conversacion y tareas de razonamiento y codigo.

La aportacion de esta ficha concreta es la cuantizacion affine de 8 bits con grupo de 64 (g=64) y normas, escalas y sesgos mantenidos en BF16, lo que reduce el peso a 8,09 GB con una fidelidad muy alta respecto a la referencia BF16: divergencia KL media de 0,00120 y 97,73 % de coincidencia top-1 en WikiText-2, y 0,00087 con 97,99 % en prosa fuera de conjunto. Frente a la variante MLX 4-bit del mismo autor (4,39 GB, KL 0,03293, top-1 91,15 %), la 8-bit es la opcion conservadora cuando se prioriza la fidelidad sobre el ahorro de memoria.

Es relevante ahora para desarrolladores en macOS que quieren ejecutar un modelo conversacional local de 7B con calidad casi indistinguible del BF16 original en equipos de 16 a 256 GB de memoria unificada, sin GPU dedicada, usando mlx-lm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), cuantizada con MLX |
| Parametros totales | 7B segun el nombre del modelo base; recuento no verificado en el repo |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 32K segun la tabla de hardware del autor (8K en equipos de 16 GB) |
| Tipos de cuantizacion | 8-bit affine con grupo de 64 (g=64), normas/escalas/sesgos en BF16 |
| Idiomas soportados | No disponible en la informacion del repo |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 8,09 GB; repo total de 8,1 GB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento de Qwen/Qwen2.5-7B (revision `d1497293`). La arquitectura subyacente es la de Qwen2.5: transformer decoder-only con atencion de tipo grouped-query y contexto nativo que el autor declara utilizable hasta 32K tokens en la mayoria de configuraciones de memoria. No se ha realizado un nuevo entrenamiento, solo recodificacion de pesos: cuantizacion affine de 8 bits por grupos de 64 parametros, con parametros de normalizacion, escalas y sesgos conservados en BF16 para minimizar la perdida de precision.

Los datos de entrenamiento del modelo base (tokens, composicion del dataset, fases de RLHF o DPO) no se detallan en la informacion proporcionada; corresponden al informe tecnicamente publicado por el equipo de Qwen y no a esta cuantizacion. El autor aporta unicamente metricas de fidelidad de la cuantizacion: KL media de 0,00120 y top-1 del 97,73 % en WikiText-2, y 0,00087 con 97,99 % en prosa held-out, comparadas contra la referencia BF16. El repositorio incluye un BENCHMARKS.md con comparativas frente a otras cuantizaciones ("rivals"), no disponible en detalle aqui.

## Capacidades

- Generacion de texto y conversacion en formato ChatML propio de Qwen2.5 (pipeline text-generation, tag conversational).
- Razonamiento, matemematicas y generacion de codigo heredados del modelo base Qwen2.5-7B.
- Soporte de contexto largo de hasta 32K tokens segun la memoria disponible, lo que habilita conversaciones multi-turno extensas y documentos largos.
- Capacidad multilingue heredada de Qwen2.5, aunque la cuantizacion no declara de forma explicita la lista de idiomas en el repo.
- No se documentan en el repo capacidades de vision, audio, tool calling ni modo de pensamiento; dependen del modelo base y deben verificarse contra su ficha.
- Ejecucion nativa en Apple Silicon mediante MLX y mlx-lm, con pesos 8-bit que mantienen casi exactamente el comportamiento BF16.

## Casos de uso

- Asistente local en portatil macOS: un MacBook Air o Mac mini con 16 GB puede ejecutar la 8-bit con contexto de 8K, util para un asistente de redaccion y resumen sin servicios en la nube.
- Analisis de documentos largos: con 24 GB o mas (MacBook Pro, Mac mini) el modelo opera con 32K de contexto, permitiendo resumir contratos, informes o transcripciones completas en una sola pasada.
- Generacion de codigo en entornos de desarrollo locales: hereda la competencia de Qwen2.5-7B en codigo y puede integrarse via mlx-lm en scripts de refactorizacion o generacion de pruebas sin salir de la maquina.
- Prototipado de aplicaciones conversacionales: el quickstart `mlx_lm.generate --model Xylolabs/Qwen2.5-7B-MLX-8bit` permite validar prompts y flujos sin infraestructura GPU, con fidelidad practicamente BF16 (top-1 97,73 %).
- Chat de soporte offline o en entornos con requisitos de privacidad: al ejecutarse integramente en local, evita el envio de datos a APIs externas, relevante en sanidad, legal o desarrollo con datos confidenciales.
- Fine-tuning y evaluacion de cuantizaciones: la 8-bit sirve como referencia cercana al BF16 para comparar derivados 4-bit del mismo autor, con metricas KL y top-1 ya publicadas para WikiText-2 y prosa held-out.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas de fidelidad de la cuantizacion frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,09 GB | 0,00120 | 97,73 % | 0,00087 | 97,99 % |
| Xylolabs MLX 4-bit (OBS) | 4,39 GB | 0,03293 | 91,15 % | 0,01531 | 93,55 % |

## Requisitos de hardware

- Peso del modelo: 8,09 GB en pesos 8-bit; el repo ocupa 8,1 GB en total.
- MacBook Air o Mac mini con 16 GB de memoria unificada: cabe con contexto limitado a 8K segun la tabla del autor.
- MacBook Pro o Mac mini con 24, 36, 48 o 64 GB, y Mac Studio con 64, 128 o 256 GB: cabe con contexto de 32K.
- No esta pensado para GPUs CUDA (A100, H100, RTX 4090); el formato MLX es especifico de Apple Silicon. Para CUDA habria que usar el modelo base o cuantizaciones GGUF de terceros.
- Despliegue con `pip install -U mlx-lm` y `mlx_lm.generate --model Xylolabs/Qwen2.5-7B-MLX-8bit --prompt "Hello"`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-7B-MLX-8bit | 7B | Hasta 32K (8K en 16 GB) | 8-bit affine g=64, 8,09 GB | apache-2.0 | MLX (Apple Silicon) |
| Xylolabs Qwen2.5-7B-MLX-4bit | 7B | No disponible | 4-bit OBS, 4,39 GB | apache-2.0 | MLX (Apple Silicon) |
| Qwen/Qwen2.5-7B (base BF16) | 7B | No disponible en esta ficha | BF16, ~15 GB | apache-2.0 | Multiplataforma |
| Qwen2.5-7B-Instruct | 7B | No disponible en esta ficha | No disponible | apache-2.0 | Multiplataforma |

La 8-bit duplica aproximadamente el tamano de la 4-bit a cambio de reducir la KL media de 0,03293 a 0,00120 y elevar el top-1 del 91,15 % al 97,73 % en WikiText-2. Para alternativas CUDA o GGUF de otros autores, la informacion proporcionada no incluye comparativas.

## Limitaciones y advertencias

- El recuento de parametros del repo no esta verificado; el tamano exacto de pesos debe validarse antes de planificar memoria.
- La lista de idiomas soportados no se documenta en el repo, aunque se hereda del modelo base Qwen2.5.
- Al ser una cuantizacion 8-bit, existe una pequena deriva respecto al BF16 (KL 0,00120 en WikiText-2); en tareas muy sensibles conviene contrastar con el modelo original.
- Riesgo de alucinacion propio de cualquier LLM de 7B; el modelo base carece de datos verificados sobre tasas de alucinacion en esta ficha.
- No hay datos publicados de benchmarks de tareas (MMLU, HumanEval, GSM8K) ni de latencia/throughput para esta cuantizacion concreta.
- El formato MLX limita su uso a Apple Silicon; no es desplegable directamente en vLLM, TGI ni llama.cpp.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero conviene revisar las condiciones de Qwen2.5 y las de la cuantizacion de tercero antes de produccion.
- Solo se publico una ficha con 352 descargas y 0 likes en el momento de la consulta; el ecosistema de validacion comunitaria es minimo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen2.5-7B-MLX-4bit
- Guia en Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-7b-mlx-8bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Benchmark completo (BENCHMARKS.md): https://huggingface.co/Xylolabs/Qwen2.5-7B-MLX-8bit/blob/main/BENCHMARKS.md
