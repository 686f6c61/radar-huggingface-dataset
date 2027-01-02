# Xylolabs/Qwen3-0.6B-EXL3-4.0bpw

## Resumen

Qwen3-0.6B-EXL3-4.0bpw es una cuantizacion en formato EXL3 de 4,0 bits por peso (bpw) del modelo Qwen/Qwen3-0.6B, publicada por Xylolabs el 1 de enero de 2027. Se trata de una conversión a un formato de pesos pensado para ExLlamaV3 y compatible con servidores como TabbyAPI, no de un modelo entrenado desde cero. El checkpoint ocupa 0,649849 GB en disco (repositorio de 0,7 GB) y conserva el tokenizer y la plantilla de chat originales de Qwen.

El objetivo de esta ficha es ofrecer una version de muy bajo consumo del modelo Qwen3-0.6B (arquitectura transformer densa, 324.875.648 parametros segun los metadatos del Hub) destinada a inferencia en GPUs modestas o a entornos con VRAM limitada, reduciendo el peso a alrededor de 650 MB. El modelo base Qwen3-0.6B es conocido por sus capacidades de razonamiento ligero y generacion de texto, pero la model card de esta cuantizacion no detalla capacidades adicionales especificas.

La relevancia actual reside en el uso de EXL3, un esquema de cuantizacion de ExLlamaV3 que prioriza compresion agresiva con perdida controlada de precision: los datos publicados por el autor indican una divergencia KL media de 0,083984 frente al modelo en BF16 y un 85,21 % de acuerdo top-1. Esa informacion es la principal evidencia de calidad disponible, medida sobre WikiText-2, conversacion y ventanas held-out en una NVIDIA H200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3, modelo base denso) |
| Parametros totales | 324.875.648 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 4,0 bits por peso (4-bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato EXL3 para ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base Qwen3-0.6B es un transformer denso de 324.875.648 parametros. Esta publicacion no contiene entrenamiento nuevo: se trata de una cuantizacion a 4,0 bpw en formato EXL3 realizada por Xylolabs sobre el commit `c1899de289a04d12100db370d81485cdf75e47ca` de Qwen/Qwen3-0.6B. La model card no documenta numero de tokens de entrenamiento, composicion del dataset ni procesos de RLHF/DPO del modelo base, por lo que esos datos no estan disponibles en esta ficha.

La innovacion tecnica relevante es el propio esquema EXL3 con 4,0 bpw, que reduce el checkpoint a 0,649849 GB. Segun la model card, ExLlamaV3 1.7.5 evaluado en una NVIDIA H200 sobre 80 ventanas de WikiText-2, 40 de conversacion y 40 ventanas held-out proporciona las siguientes metricas frente a BF16: KL de 0,0654 en WikiText-2, 0,0939 en chat y 0,0926 en held-out; KL media de 0,08398 y acuerdo top-1 medio del 85,2148 %. No se especifican detalles internos de calibracion ni de grupos de cuantizacion en la informacion disponible.

## Capacidades

- Generacion de texto en modo conversacional (pipeline `text-generation`, tag `conversational`).
- Conversacion multi-turno mediante la plantilla de chat original de Qwen3, incluida en el repositorio.
- Razonamiento y proceso paso a paso: la model card no documenta de forma explicita un modo de pensamiento, pero el modelo base pertenece a la familia Qwen3; no se ofrecen detalles adicionales en esta publicacion.
- Generacion de codigo y tareas matematicas: capacidad heredada del modelo base, no verificada en la model card de esta cuantizacion.
- Soporte multilingue: no disponible en los metadatos.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma especifica; es una capacidad propia del modelo base Qwen3-0.6B no documentada aqui.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Inferencia en GPUs consumer con poca VRAM: al ocupar 0,65 GB, el checkpoint puede cargarse en tarjetas con 2-4 GB de VRAM para prototipos, demos o servidores locales mediante TabbyAPI/ExLlamaV3, lo cual resulta adecuado para equipos de desarrollo sin acceso a aceleradores de centro de datos.
- Asistente conversacional embebido: con la plantilla de chat incluida, se puede desplegar como chatbot de bajo consumo en un portatil con GPU integrada o dedicada de gama media para pruebas internas y atencion automatizada de baja complejidad.
- Evaluacion y benchmarking de cuantizaciones: investigadores que comparan esquemas de cuantizacion (EXL3 frente a GGUF/AWQ/GPTQ) pueden usar esta version 4,0 bpw como referencia de calidad (KL media 0,084 frente a BF16) dentro de sus propios conjuntos de validacion.
- Servidor API highend con muchos modelos concurrentes: en una GPU H100/H200, la reduccion de peso a 0,65 GB permite cargar decenas de copias del modelo en memoria o combinarlo con otros modelos en TabbyAPI para servir multiples aplicaciones.
- Generacion de texto en entornos con restricciones de almacenamiento y ancho de banda: repositorio de 0,7 GB, idoneo para despliegues en dispositivos edge o contenedores con imagenes muy pequenas.
- Pipeline de generacion y autocompletado de texto: integrable en herramientas internas (resumen de notas, clasificacion de mensajes, sugerencias de texto) donde un modelo pequeno ofrece latencia reducida y coste minimo, siempre que la calidad se valide contra el caso de uso concreto.
- Filtrado previo o enrutamiento: util como modelo auxiliar rapido que clasifique o pre-filtre consultas antes de enviarlas a un modelo mayor, aprovechando su tamano reducido y su coste computacional.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son las metricas de fidelidad frente a BF16 del modelo base, no benchmarks estandar como MMLU o HumanEval. No se han publicado resultados de MMLU, HumanEval, GSM8K ni similares en la informacion disponible. Las cifras disponibles son:

| Metrica | Valor |
|---|---|
| Tamano del fichero `model.safetensors` | 0,649849 GB |
| KL WikiText-2 (80 ventanas) | 0,065439 |
| KL chat (40 ventanas) | 0,093939 |
| KL held-out (40 ventanas) | 0,092576 |
| KL media | 0,083984 |
| Acuerdo top-1 medio | 85,2148 % |
| Entorno de medida | ExLlamaV3 1.7.5, NVIDIA H200 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,65 GB solo para pesos en EXL3 4,0 bpw; con cache KV y overhead del runtime el consumo total depende del contexto configurado (la longitud de contexto de este modelo no esta documentada en la informacion disponible).
- GPU recomendadas: cualquier GPU NVIDIA con soporte de ExLlamaV3 (compute capability moderna). La model card cita pruebas en NVIDIA H200 para la medicion de precision; ejecucion practica es viable en GPUs consumer.
- Compatibilidad con GPU consumer: si, dado el tamano de pesos. Cabe en tarjetas con 2 GB o mas de VRAM, como RTX 3050/3060, RTX 4060 o RTX 4090, siempre que el contexto configurado no exija mucha cache KV.
- Opciones de despliegue: TabbyAPI (instrucciones explicitas en la model card con `hf download` y `./start.sh --model-name`), ExLlamaV3 como libreria. No se mencionan compatibilidades con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible; GGUF u otras cuantizaciones no forman parte de este repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-0.6B-EXL3-4.0bpw | 324.875.648 (pesos completos) | no disponible | KL media 0,084 y top-1 85,21 % frente a BF16 (WikiText-2/chat/held-out) | Apache-2.0 | Hugging Face (EXL3/ExLlamaV3) |
| Qwen/Qwen3-0.6B | 324.875.648 | no disponible en esta ficha | Referencia BF16 base del benchmark | Apache-2.0 | Hugging Face (pesos originales) |
| Otras cuantizaciones de Qwen3-0.6B (GGUF, AWQ, GPTQ) | ~325 M | depende del runtime | no disponible | Apache-2.0 (segun el modelo base) | Hugging Face |

Los datos comparativos de esquemas alternativos no estan disponibles en la informacion proporcionada; solo se dispone de la tabla de precision de la propia cuantizacion EXL3.

## Limitaciones y advertencias

- Sesgos conocidos: la model card no documenta sesgos; al derivar del modelo base Qwen3-0.6B, arrastra los posibles sesgos de ese modelo, no evaluados en esta publicacion.
- Riesgo de alucinacion: inherente a modelos de 0,6 B; con cuantizacion 4,0 bpw existe una perdida adicional de precision frente a BF16, reflejada en un 14,8 % de desacuerdo top-1 medio.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion de este repositorio.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion; deben conservarse los ficheros LICENSE y NOTICE incluidos en el repositorio (copyright 2026 Jiyong Youn (hletrd), Xylolabs Inc.).
- Caveats de produccion: el formato EXL3 requiere ExLlamaV3 y runtimes compatibles (por ejemplo TabbyAPI); no es utilizable directamente en vLLM, llama.cpp, Ollama o TGI segun la informacion disponible. No hay descargas ni likes registrados (0), por lo que no existe evidencia comunitaria publica de uso. Las metricas publicadas han sido obtenidas en una NVIDIA H200 y sobre un numero reducido de ventanas (80/40/40), por lo que pueden no reflejar el comportamiento en otras tareas o distribuciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-0.6B-EXL3-4.0bpw
- Modelo base Qwen/Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B (commit citado: `c1899de289a04d12100db370d81485cdf75e47ca`)
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Detalles de benchmark: `BENCHMARKS.md` y `accuracy-by-size.csv` en el repositorio del modelo
- Repositorio de referencia del autor (citado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Grafico de KL por tamano: `accuracy-kl-dark.png` en el repositorio del modelo
