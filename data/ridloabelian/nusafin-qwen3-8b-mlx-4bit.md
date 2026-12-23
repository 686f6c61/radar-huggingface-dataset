# ridloabelian/nusafin-qwen3-8b-mlx-4bit

## Resumen

NusaFin-8B v1.0 (MLX 4-bit) es una cuantizacion en formato MLX de 4 bits del modelo NusaFin-8B v1.0, un LLM especializado en contabilidad para pymes indonesias (normativa SAK EMKM), fiscalidad segun el reglamento PP 55/2022 y generacion de SQL a partir de texto (Text-to-SQL). Lo publica el autor ridloabelian como parte del ecosistema NusaStack, una suite de IA soberana para Indonesia.

El modelo se obtiene fusionando el modelo base Qwen/Qwen3-8B (licencia Apache-2.0) con el adaptador PEFT LoRA ridloabelian/nusafin-qwen3-8b-lora mediante `merge_and_unload`, y convirtiendo el resultado a MLX 4-bit con `mlx_lm.convert` (q-bits=4, q-group-size=64). El resultado es un checkpoint de safetensors afin de 4 bits orientado a Apple Silicon, con un requisito minimo de unos 6 GB de memoria unificada.

Su relevancia radica en que ofrece un modelo de 8.000 millones de parametros ajustado al dominio financiero-contable indonesio y empaquetado para inferencia local en Mac, con soporte bilingue indonesio-ingles y una licencia permisiva (Apache-2.0) que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3-8B) |
| Parametros totales | 8.000 millones (modelo base Qwen3-8B; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | MLX 4-bit afin (q-bits=4, q-group-size=64); existe version GGUF Q4_K_M en otro repositorio |
| Idiomas soportados | indonesio (id), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX 4-bit) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen/Qwen3-8B, un modelo de 8.000 millones de parametros. Sobre esa base se aplico un ajuste fino mediante un adaptador PEFT LoRA (ridloabelian/nusafin-qwen3-8b-lora) especializado en dominio contable y fiscal indonesio, que posteriormente se fusiono con los pesos base mediante `merge_and_unload`. El checkpoint final se cuantizo a 4 bits con `mlx_lm.convert`, usando cuantizacion afin con grupos de 64 y 4 bits por peso.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor referencia un informe tecnico en arXiv (2612.31735) titulado "NusaStack: An Open Zero-PyTorch Sovereign Indonesian AI Suite and NusaBench 1.0 Zero-Leakage Benchmarks", que describe el ecosistema y los benchmarks asociados, pero los detalles concretos del entrenamiento no aparecen en la informacion disponible.

## Capacidades

- Generacion de texto en indonesio e ingles, con especializacion en dominio contable y fiscal indonesio.
- Razonamiento sobre normativa contable SAK EMKM para pymes (UMKM).
- Calculo y explicacion de impuestos segun el reglamento PP 55/2022 (por ejemplo, el PPh Final del 0,5 % para facturacion inferior a 500 millones de rupias).
- Generacion de SQL a partir de lenguaje natural (Text-to-SQL).
- Conversacion multi-turno (pipeline text-generation, etiqueta conversational).
- Capacidad de razonamiento del modelo base Qwen3; la model card no detalla si se mantiene el modo de pensamiento ni si se usan etiquetas think en la salida.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistencia contable para pymes indonesias: el modelo responde consultas sobre SAK EMKM y tratamientos contables, aprovechando el ajuste LoRA especifico de dominio para reducir errores frente a un modelo generalista.
- Calculo de obligaciones fiscales: explicacion y calculo del PPh Final UMKM del 0,5 % bajo PP 55/2022, util para asesores y gestores que necesitan respuestas rapidas y localizadas.
- Generacion de consultas SQL: traduccion de preguntas en lenguaje natural a SQL para consultar bases de datos financieras o de facturacion, integrable en herramientas internas de analisis.
- Chatbot de atencion al contribuyente: conversaciones multi-turno en indonesio sobre dudas fiscales y contables, desplegable localmente en un Mac sin depender de la nube.
- Prototipado en Apple Silicon: desarrollo y pruebas de aplicaciones financieras locales gracias al formato MLX 4-bit y al requisito de unos 6 GB de memoria unificada.
- Educacion y soporte interno: generacion de explicaciones didacticas sobre normativa contable para equipos no especializados, en indonesio o ingles.
- Evaluacion comparativa de modelos de dominio: uso junto al dataset ridloabelian/nusafin-bench para medir el rendimiento en tareas financieras indonesias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor referencia el dataset ridloabelian/nusafin-bench y el informe tecnico arXiv:2612.31735, pero las cifras concretas no aparecen en la model card proporcionada.

## Requisitos de hardware

- Memoria unificada minima: aproximadamente 6 GB, segun la model card.
- Recomendacion del autor: Mac con 16 GB o mas para contextos largos.
- Orientado a Apple Silicon (chips M-series) mediante el framework MLX.
- Tamano del repositorio: 4,6 GB.
- Despliegue: `mlx-lm` (`mlx_lm.generate` y `mlx_lm.chat`). Para otras plataformas existe la version GGUF Q4_K_M (ridloabelian/nusafin-qwen3-8b-gguf), compatible con Ollama y llama.cpp.
- GPU dedicadas (A100, H100, RTX 4090): no aplica al formato MLX; no disponible para esta cuantizacion concreta.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| NusaFin-8B MLX 4-bit | 8.000 M | no disponible | MLX 4-bit safetensors | Apache-2.0 | Especializado en contabilidad y fiscalidad indonesia; solo Apple Silicon |
| NusaFin-8B GGUF Q4_K_M | 8.000 M | no disponible | GGUF | Apache-2.0 | Misma base, orientado a Ollama y llama.cpp |
| Qwen/Qwen3-8B | 8.000 M | no disponible | safetensors | Apache-2.0 | Modelo base generalista, sin ajuste de dominio indonesio |
| ridloabelian/nusafin-qwen3-8b-lora | adaptador LoRA | no disponible | PEFT LoRA | Apache-2.0 | Adaptador sin fusionar, requiere el modelo base |

## Limitaciones y advertencias

- El ajuste esta orientado a un dominio muy concreto (contabilidad SAK EMKM y fiscalidad indonesia); fuera de ese ambito el rendimiento sera el del modelo base Qwen3-8B.
- Riesgo de alucinacion en calculos fiscales y normativos: conviene verificar las respuestas contra la normativa vigente antes de usarlas en produccion.
- Idiomas limitados a indonesio e ingles; no se declara soporte de castellano.
- La cuantizacion a 4 bits puede degradar la precision respecto al modelo en precision completa, especialmente en tareas de razonamiento numerico.
- El formato MLX solo es utilizable en Apple Silicon; para otros entornos hay que recurrir a la version GGUF.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre la exactitud de las respuestas fiscales.
- El modelo tiene un uso muy bajo (33 descargas, 0 likes) y la model card no documenta evaluaciones independientes; el informe tecnico arXiv:2612.31735 no ha podido verificarse en la informacion proporcionada.
- No se dispone de datos sobre la longitud de contexto efectiva ni sobre el comportamiento con prompts largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusafin-qwen3-8b-mlx-4bit
- Adaptador PEFT LoRA: https://huggingface.co/ridloabelian/nusafin-qwen3-8b-lora
- Version GGUF + Ollama: https://huggingface.co/ridloabelian/nusafin-qwen3-8b-gguf
- Dataset de benchmarks: https://huggingface.co/datasets/ridloabelian/nusafin-bench
- Space de demostracion: https://huggingface.co/spaces/ridloabelian/nusafin-playground
- Coleccion NusaStack: https://huggingface.co/collections/ridloabelian/nusastack-sovereign-indonesian-ai-ecosystem-6b1a3696a86cd3f073295032
- Coleccion Local LLM & Edge Quantization: https://huggingface.co/collections/ridloabelian/local-llm-and-edge-quantization-6b122280f52a0da39242f84c
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.31735
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
