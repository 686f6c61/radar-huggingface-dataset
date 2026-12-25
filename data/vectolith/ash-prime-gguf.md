# vectolith/ash-prime-GGUF

## Resumen

ASH PRIME GGUF es la distribucion cuantizada en formato GGUF del modelo ASH PRIME, publicado por vectolith el 11 de diciembre de 2026. Se trata de un fine-tuning de Qwen3-8B (revision b968826, licencia Apache 2.0) mediante un adaptador LoRA de rango 16 fusionado en los pesos, orientado a generacion de texto conversacional en ingles con una voz directa y basada en evidencia. La identidad declarada del asistente es "Ash Prime".

El modelo esta pensado para ejecucion local con llama.cpp y Ollama, e incluye quants desde f16 hasta Q4_K_M, lo que permite desde aproximadamente 5,6 GB de RAM hasta unos 17 GB. Con 8.190.735.360 parametros totales, es una opcion accesible para GPUs de consumo y despliegues en CPU, con la plantilla de chat integrada en los metadatos del GGUF y la arquitectura `qwen3`.

Su relevancia actual radica en que democratiza un ajuste conversacional especifico sobre una base solida Qwen3-8B, con licencia permisiva (Apache 2.0) y una evaluacion interna documentada (20/30) publicada en el repositorio padre. No obstante, la informacion disponible es limitada: no se detallan composicion del dataset, procesos de RLHF o resultados de benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `qwen3` (base Qwen3-8B con LoRA de rango 16 fusionada) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (segun metadatos del Hub y model card) |
| Licencia | Apache 2.0 (Copyright 2026 vectolith; derivado de Qwen/Qwen3-8B, Apache 2.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

ASH PRIME parte de Qwen3-8B (revision b968826) y aplica un adaptador LoRA de rango 16 que se fusiona en los pesos base. La arquitectura subyacente es la de Qwen3, un transformer denso de aproximadamente 8.000 millones de parametros. Los archivos GGUF se generan con llama.cpp, con la plantilla de chat embebida en los metadatos y la recomendacion de pasar `--jinja` al servidor para que el template se aplique correctamente.

No se publican detalles sobre el corpus de entrenamiento en la model card del repositorio GGUF; se enlaza un dataset denominado `vectolith/distillation-lab` (carpeta `ash-prime/corpus`), pero no se especifica su tamano, composicion, numero de tokens ni si hubo fases de RLHF, DPO o etapas de destilacion adicionales. Tampoco se documentan innovaciones tecnicas propias mas alla del ajuste LoRA, ni si la ventana de contexto se ha ampliado respecto al modelo base. La evaluacion se limita a una puntuacion interna de 20/30 recogida en `eval/v2-grades.json` del repositorio padre.

## Capacidades

- Generacion de texto en ingles con un estilo directo y orientado a evidencia.
- Conversacion multi-turno con identidad de asistente definida ("Ash Prime").
- Razonamiento y respuesta conversacional generica propia de Qwen3-8B.
- Ejecucion local mediante llama.cpp, llama-server y Ollama.
- Integracion en entornos compatibles con la API de endpoints (tag `endpoints_compatible`).
- Plantilla de chat embebida en los metadatos del GGUF, con soporte de `--jinja`.
- No se documenta soporte explicito de tool calling, agentes, vision, audio ni modo de razonamiento en la informacion disponible.
- No se documentan capacidades multilingues mas alla del ingles.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede desplegarse con Ollama o llama-server para gestionar conversaciones con una voz directa y consistente, sin depender de APIs externas.
- Prototipado de chatbots en entornos con GPU de consumo: con el quant Q4_K_M (~5,6 GB de RAM) se puede ejecutar en una RTX 4090 o incluso en portatiles con GPU de gama media para iterar rapidamente.
- Evaluacion academica de fine-tuning con LoRA: el repositorio padre documenta adaptador, corpus y evaluacion interna, lo que lo convierte en un caso practico para estudiar el flujo completo de ajuste y cuantizacion GGUF.
- Inferencia en CPU para servidores sin GPU: los quants Q4_K_M y Q5_K_M permiten ejecucion en maquinas con 6-8 GB de RAM usando llama.cpp, adecuado para demos o entornos de desarrollo.
- Integracion en pipelines con API compatible: gracias al tag `endpoints_compatible`, puede montarse tras un servidor llama-server con interfaz HTTP para pruebas de integracion en aplicaciones.
- Base para ajustes adicionales: al ser un GGUF derivado de Qwen3-8B con licencia Apache 2.0, puede servir como punto de partida para experimentos de cuantizacion o evaluacion comparativa frente al Qwen3-8B original.
- Comparativa de cuantizaciones: los cinco niveles publicados (f16 a Q4_K_M) permiten medir degradacion de calidad frente a huella de memoria en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica referencia cuantitativa es una evaluacion interna de 20/30 en `eval/v2-grades.json` del repositorio padre, sin detalle sobre las tareas, el protocolo ni la comparacion contra el modelo base.

## Requisitos de hardware

- RAM/VRAM estimada segun la model card: ~17 GB (f16), ~10 GB (Q8_0), ~7,5 GB (Q6_K), ~6,5 GB (Q5_K_M) y ~5,6 GB (Q4_K_M).
- GPU recomendadas: no se especifican; por tamano, el quant Q4_K_M cabe en GPUs de consumo con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 3080, RTX 4090) y los quants mayores encajan en GPUs de 12-24 GB (RTX 4080, RTX 4090, A10, L4, A100).
- Cabe en GPU de consumo: si, con Q4_K_M y Q5_K_M en tarjetas de 8-12 GB de VRAM; Q8_0 y f16 requieren 12-24 GB o ejecucion parcial en CPU.
- Opciones de despliegue: llama.cpp (`llama-server -hf vectolith/ash-prime-GGUF:Q4_K_M --host 127.0.0.1 --port 8080 --jinja`) y Ollama (`ollama run hf.co/vectolith/ash-prime-GGUF:Q4_K_M`). No se documentan vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad local |
|---|---|---|---|---|---|
| vectolith/ash-prime-GGUF | 8,19 B (Qwen3-8B + LoRA r16) | No disponible | GGUF | Apache 2.0 | Si (Ollama, llama.cpp) |
| Qwen/Qwen3-8B (base) | ~8 B | No disponible en la informacion proporcionada | safetensors / GGUF oficiales | Apache 2.0 | Si |
| Qwen3-4B (variante menor) | ~4 B | No disponible en la informacion proporcionada | safetensors / GGUF | Apache 2.0 | Si |
| Llama-3.1-8B (referencia de tamano similar) | ~8 B | 128K (segun datos publicos del modelo, no verificado en esta ficha) | safetensors / GGUF | Llama 3.1 Community License | Si |

Esta comparativa se limita a modelos de tamano equivalente; no se han encontrado en la informacion proporcionada benchmarks que permitan comparar rendimiento de ASH PRIME frente a sus alternativas. Las cifras de contexto de los modelos comparados no se han verificado en las fuentes de esta ficha y se indican solo como referencia estructural.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; no se documenta comportamiento multilingue.
- No se ha publicado evaluacion de sesgos, toxicidad ni robustez frente a alucinaciones.
- Riesgo de alucinacion inherente a un modelo de 8 B ajustado con LoRA, sin datos de veracidad publicados.
- La evaluacion publicada (20/30) es interna y carece de protocolo detallado, por lo que no debe tomarse como garantia de calidad en produccion.
- La longitud de contexto no esta documentada en la ficha; conviene verificar la configuracion real de la arquitectura Qwen3 antes de desplegar casos con ventanas largas.
- No se documenta soporte de tool calling ni de agentes; no asumirlo en produccion sin pruebas.
- Aunque la licencia es Apache 2.0, los archivos derivan de Qwen/Qwen3-8B y del trabajo de vectolith; conservar las atribuciones y el aviso de copyright original.
- El tamano del repositorio (42,7 GB) incluye varias cuantizaciones; descargar solo el archivo GGUF necesario.
- Las cuantizaciones Q4_K_M y Q5_K_M introducen degradacion de calidad frente a f16; no se han publicado metricas de la perdida.
- La model card recomienda `temperature 0` y `--jinja`; no usarlos puede alterar el formato de la conversacion.

## Enlaces

- Hugging Face del repo GGUF: https://huggingface.co/vectolith/ash-prime-GGUF
- Modelo y adaptador base: https://huggingface.co/vectolith/ash-prime
- Dataset del corpus: https://huggingface.co/datasets/vectolith/distillation-lab
- Codigo: https://github.com/vectolith/ash-prime
- Evaluacion (en el repositorio padre): `eval/v2-grades.json`
