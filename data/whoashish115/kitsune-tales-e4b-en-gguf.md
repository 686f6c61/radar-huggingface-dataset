# whoashish115/Kitsune-Tales-E4B-EN-GGUF

## Resumen

Kitsune-Tales-E4B-EN-GGUF es la version cuantizada en formato GGUF del modelo Kitsune-Tales-E4B-EN, un ajuste fino orientado a escritura creativa, light novel y fantasia desarrollado por el usuario whoashish115. El modelo parte de una base Gemma 4 (segun la etiqueta `gemma4` de la model card) con 7.463.013.674 parametros totales, y ha sido especializado mediante SFT sobre un dataset propio de fantasia en ingles. Esta publicacion concreta no contiene los pesos originales, sino dos cuantizaciones generadas con llama.cpp (commit `7fe450e`) y probadas en CPU.

La relevancia de esta ficha radica en que permite ejecutar un modelo de unos 7.500 millones de parametros especializado en narrativa en hardware de consumo, sin necesidad de GPU de datacenter. El repositorio ocupa 13,3 GB e incluye dos ficheros: Q4_K_M (5,30 GB) y Q8_0 (7,97 GB). La cuantizacion Q4_K_M es la que se emplea en la demo publica del autor, mientras que Q8_0 se aproxima mas al modelo en bf16.

Se trata de un modelo unicamente en ingles (`language: en`), con licencia Apache 2.0, pensado para generacion de texto conversacional de ficcion. No hay informacion publica sobre la longitud de contexto, la composicion exacta del dataset de entrenamiento ni resultados de benchmarks medidos sobre los ficheros GGUF; las metricas que el autor menciona corresponden al modelo fusionado en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Gemma 4, segun etiqueta `gemma4`); detalles internos no disponibles |
| Parametros totales | 7.463.013.674 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (GGUF) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del modelo base whoashish115/Kitsune-Tales-E4B-EN, que a su vez se apoya en una arquitectura Gemma 4 de aproximadamente 7.500 millones de parametros. La model card no detalla la configuracion interna (numero de capas, dimension oculta, cabezas de atencion, tipo de atencion o uso de embeddings compartidos), por lo que esos datos deben considerarse no disponibles. Tampoco se especifica si el entrenamiento incluyo RLHF, DPO u otras fases de alineacion posteriores al SFT.

El dataset de entrenamiento es publico (whoashish115/Kitsune-Tales-EN-Fantasy-SFT) y esta orientado a fantasia y light novel en ingles, pero la model card no indica el numero de tokens, la composicion exacta ni el proceso de filtrado. La innovacion practica de esta publicacion es la conversion a GGUF con llama.cpp para permitir inferencia en CPU y GPU de consumo, con dos niveles de cuantizacion que cubren el equilibrio calidad/tamano (Q4_K_M) y la fidelidad al bf16 (Q8_0). El autor advierte que las cifras de evaluacion del modelo fusionado se midieron en bf16, no sobre estos ficheros.

## Capacidades

- Generacion de texto narrativo en ingles: ficcion, fantasia, light novel y escritura creativa en general.
- Conversacion multi-turno mediante el formato de chat de Gemma 4 (`<|turn>system`, `<|turn>user`, `<|turn>model`).
- Generacion de texto largo: el ejemplo de la model card usa `-n 900` tokens, lo que sugiere uso para escenas y capitulos extensos.
- Estilismo y continuidad narrativa derivados del SFT sobre un corpus de fantasia.
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles; no se documentan otros idiomas.

## Casos de uso

- Generacion de capitulos de light novel: el modelo puede producir escenas de 900 tokens o mas con un estilo consistente, adecuado para autores que necesitan borradores rapidos en ingles.
- Asistencia a escritores de fantasia: generacion de descripciones de worldbuilding, dialogos y arcos de personaje a partir de un system prompt que fije tono y ambientacion.
- Prototipado de narrativa interactiva: integracion en motores de ficcion interactiva o videojuegos narrativos donde el modelo genera respuestas de personajes en tiempo real sobre CPU.
- Creacion de contenido para comunidades de rol: generacion de respuestas de personaje con continuidad conversacional multi-turno usando el formato de chat de Gemma 4.
- Experimentacion academica con SFT: al publicarse el dataset y el adaptador LoRA, sirve como caso de estudio reproducible de ajuste fino de un modelo de ~7,5B para un dominio creativo concreto.
- Despliegue local en estaciones de trabajo sin GPU: la cuantizacion Q4_K_M (5,30 GB) permite ejecutar el modelo con llama.cpp en CPU, util para entornos sin acelerador o para pruebas offline.
- Generacion de material de marketing narrativo: sinopsis, textos de ambientacion y ficcion promocional para productos de fantasia, siempre en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks sobre los ficheros GGUF en la informacion disponible. La model card indica que las cifras de evaluacion del modelo fusionado se midieron en bf16 y no sobre estas cuantizaciones, pero no reproduce dichos numeros en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: en torno a 5,5-6,5 GB considerando pesos (5,30 GB) mas cache KV y overhead; cabe en GPUs de consumo con 8 GB o mas.
- VRAM estimada para Q8_0: en torno a 8,5-10 GB; requiere GPUs de 12 GB o mas para contexto moderado.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090 para Q8_0 con contexto amplio; A100/H100 no son necesarias para este tamano.
- Inferencia en CPU: viable con llama.cpp, que es el runtime con el que se generaron y probaron los ficheros; el autor indica smoke-test en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama y otros frontends compatibles con GGUF; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia tipo Hugging Face.
- Latencia y throughput: no disponibles; dependen del hardware y de la longitud de contexto, que tampoco se documenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Kitsune-Tales-E4B-EN-GGUF | 7,46B | No disponible | Ficcion/fantasia en ingles | Apache 2.0 | GGUF |
| Modelo base Gemma 4 (referencia) | ~7,5B (segun etiqueta) | No disponible | Proposito general | No disponible en esta ficha | safetensors |
| Mistral 7B Instruct (referencia de categoria) | 7,24B | 32K (version v0.2) | Proposito general, instrucciones | Apache 2.0 | safetensors, GGUF |
| Llama 3.1 8B Instruct (referencia de categoria) | 8,03B | 128K | Proposito general, instrucciones | Llama 3.1 Community License | safetensors, GGUF |

La comparativa con Mistral 7B y Llama 3.1 8B se ofrece como referencia de categoria por tamano y disponibilidad en GGUF; no se dispone de datos de rendimiento comparativo de Kitsune-Tales en la informacion proporcionada, por lo que no se puede afirmar superioridad o inferioridad en benchmarks.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; su uso en castellano no esta validado y probablemente degrade la calidad.
- Especializacion estrecha: el SFT sobre fantasia y light novel puede reducir el rendimiento en tareas generales, codigo o matematicas frente al modelo base.
- Alucinacion: como todo modelo generativo de ~7,5B, puede inventar hechos, nombres y continuidad narrativa; requiere revision humana en produccion.
- Sesgos: no se documenta ninguna evaluacion de sesgos; el corpus de fantasia puede arrastrar estereotipos de genero, cultura o raza presentes en el material de entrenamiento.
- Contexto: se desconoce la longitud de contexto soportada, lo que impide garantizar continuidad en novelas largas o conversaciones extensas.
- Metricas no trasladables: las evaluaciones del autor corresponden al modelo bf16, no a las cuantizaciones Q4_K_M ni Q8_0; el rendimiento real de estos ficheros puede diferir.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Gemma 4 subyacente, que no se detallan en esta ficha.
- Madurez: el repositorio tiene 0 likes y 532 descargas en la fecha de consulta, sin validacion independiente conocida.

## Enlaces

- Modelo GGUF: https://huggingface.co/whoashish115/Kitsune-Tales-E4B-EN-GGUF
- Modelo base fusionado: https://huggingface.co/whoashish115/Kitsune-Tales-E4B-EN
- Adaptador LoRA: https://huggingface.co/whoashish115/Kitsune-Tales-E4B-EN-LoRA
- Dataset de SFT: https://huggingface.co/datasets/whoashish115/Kitsune-Tales-EN-Fantasy-SFT
- Demo (Space): https://huggingface.co/spaces/whoashish115/Kitsune-Tales
- Sitio del proyecto: https://kitsune-tales-qwen.vercel.app
- Repositorio GitHub: https://github.com/whoashish115/kitsune-tales-qwen
- Informe tecnico: https://github.com/whoashish115/kitsune-tales-qwen/blob/main/REPORT.md
- Registro en Weights & Biases: https://wandb.ai/whoashish115-base/Kitsune-Tales-E4B
