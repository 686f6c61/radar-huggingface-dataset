# thepiratelab/Qwen4-35B-A3B-EXL3-5.75-d7

## Resumen

Qwen4-35B-A3B-EXL3-5.75-d7 es un paquete de despliegue (serving pack) publicado por thepiratelab que contiene una cuantizacion EXL3 del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35 000 millones de parametros totales y 3000 millones de parametros activos por token. El artefacto no es un modelo nuevo entrenado desde cero, sino una distribucion optimizada para inferencia en GPUs NVIDIA Blackwell (arquitectura sm_120), empaquetada junto con el stack vLLM-Moet y una imagen Docker precompilada.

La relevancia del paquete es practica: segun la model card, permite ejecutar un modelo de 35B con ventana de contexto de hasta 1M tokens sobre una unica tarjeta de 32 GB (RTX 5090), combinando cuantizacion EXL3 de los tensores de expertos con un esquema de KV cache denominado trellis-kv. El autor reporta 392 tokens/s en concurrencia 1 (pico de 404) y 1308 tokens/s en concurrencia 8 en ese hardware.

El repositorio ocupa 71,6 GB y se organiza en dos directorios: `base/` (tensores no expertos, tokenizer y config.json) y `exl3/` (shards cuantizados EXL3 MUL1 e indice de safetensors). La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos); cuantizacion EXL3 MUL1 para tensores de expertos |
| Parametros totales | 35 000 millones (35B) |
| Parametros activos | 3000 millones (3B) por token |
| Longitud de contexto | Hasta 1M tokens con preset Cold-RAM; 262K con preset VRAM (segun model card) |
| Tipos de cuantizacion | EXL3 5.75-d7 (shards MUL1); KV cache 4-bit trellis-kv |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (base + shards EXL3 con index.json) |
| Tamano del repo | 71,6 GB |
| Hardware objetivo | NVIDIA Blackwell sm_120 (RTX 5090, 32 GB) |
| Stack de serving | vLLM-Moet (kacper-daftcode/vLLM-Moet) |
| Imagen Docker | ghcr.io/kacper-daftcode/vllm-moet:qwen4-exl3-tkv-r1 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas de mezcla de expertos: 35B parametros totales de los que solo 3B se activan por token, lo que reduce el coste computacional por paso de decodificacion manteniendo la capacidad representacional de un modelo grande. Esta distribucion es la que hace viable servir el modelo en una GPU consumer de gama alta.

Sobre el entrenamiento del modelo base no hay informacion en la model card proporcionada: no se detalla el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. El paquete de thepiratelab tampoco entrena: aplica cuantizacion EXL3 (formato de cuantizacion de pesos orientado a inferencia de bajo bit-width) a los tensores de expertos y conserva los tensores no expertos en `base/`. La innovacion tecnica destacable es la integracion con vLLM-Moet y el esquema trellis-kv de 4 bits, que permite sostener contextos de 1M tokens en 32 GB de VRAM mediante un preset que descarga parte del estado a RAM del host (Cold-RAM).

## Capacidades

- Generacion de texto y razonamiento en el modelo base; las capacidades concretas del Qwen4-35B-A3B no se detallan en la informacion disponible.
- Procesamiento de contextos muy largos: hasta 1M tokens con el preset Cold-RAM y 262K con el preset VRAM.
- Inferencia de alta concurrencia: el autor reporta 1308 tokens/s con concurrencia 8.
- Compatibilidad con el stack vLLM-Moet, que habilita serving tipo OpenAI sobre el paquete cuantizado.
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.
- Idiomas: no disponible.

## Casos de uso

- Analisis de documentos extensos: con 1M tokens de contexto se pueden procesar libros completos, expedientes o bases de codigo en una sola pasada sin troceado, usando el preset Cold-RAM sobre una RTX 5090.
- Serving de bajo coste en una sola GPU: el paquete permite montar un endpoint compatible con la API de OpenAI en una unica tarjeta de 32 GB, adecuado para prototipos y equipos pequenos que no tienen acceso a clusters.
- Agentes de codigo con contexto de repositorio: la ventana larga permite inyectar varios ficheros y el historial de conversacion; la cuantizacion EXL3 mantiene el coste de memoria dentro de los 32 GB.
- Procesamiento por lotes de alta concurrencia: con 1308 tokens/s a concurrencia 8, es viable clasificar o resumir grandes volumenes de texto en pipelines internos.
- Investigacion sobre cuantizacion: el paquete sirve como referencia reproducible para estudiar el impacto de EXL3 y trellis-kv en calidad y throughput frente al modelo en bf16.
- Despliegue en estaciones de trabajo con Blackwell: equipos con RTX 5090 pueden ejecutar un MoE de 35B de forma local sin depender de servicios en la nube, util para entornos con requisitos de privacidad.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son metricas de throughput del stack de serving sobre una tarjeta de 32 GB (RTX 5090):

| Metrica | Valor |
|---|---|
| Throughput C=1 | 392 tokens/s (pico 404) |
| Throughput C=8 | 1308 tokens/s |
| Contexto maximo | 1M tokens (preset Cold-RAM) |
| Hardware | 1x GPU 32 GB, sm_120 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: 32 GB para el preset VRAM con contexto de 262K; el preset Cold-RAM de 1M tokens requiere ademas RAM del host (cantidad no especificada en la model card).
- GPU recomendada: NVIDIA RTX 5090 (sm_120, Blackwell). El paquete esta compilado especificamente para sm_120, por lo que no funciona en arquitecturas anteriores sin recompilar el stack.
- GPU consumer: si, cabe en una RTX 5090 de 32 GB. En tarjetas de 24 GB (RTX 4090) no hay soporte declarado y ademas la arquitectura no es sm_120.
- Despliegue: stack vLLM-Moet con la imagen Docker `ghcr.io/kacper-daftcode/vllm-moet:qwen4-exl3-tkv-r1` y el script `run-qwen4-5090.sh`. No se mencionan opciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: 392 tokens/s a concurrencia 1 y 1308 tokens/s a concurrencia 8, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-5.75-d7 | 35B | 3B | 1M (Cold-RAM) | Apache 2.0 | Hugging Face, imagen Docker |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento del paquete cuantizado frente al modelo base u otros MoE de tamano similar.

## Limitaciones y advertencias

- Paquete de serving, no modelo nuevo: la calidad final depende del modelo base Qwen4-35B-A3B y de la perdida introducida por la cuantizacion EXL3, que no se cuantifica en la model card.
- Dependencia de hardware: compilado para sm_120 (Blackwell); no es portable a GPUs Ampere, Ada ni a aceleradores no NVIDIA sin recompilar el stack.
- Dependencia de un stack de terceros: vLLM-Moet es un fork mantenido por un tercero (kacper-daftcode); su soporte y mantenimiento a largo plazo no estan garantizados.
- El preset de 1M tokens requiere RAM del host adicional, cuyo consumo no se especifica; en produccion conviene validar el comportamiento antes de asumir esa ventana.
- Sin datos de benchmarks de calidad ni de evaluacion de sesgos o alucinacion en la informacion disponible.
- Idiomas soportados no declarados: no se puede asumir cobertura multilingue sin verificar contra el modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de las dependencias del stack de serving.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en produccion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/thepiratelab/Qwen4-35B-A3B-EXL3-5.75-d7
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta y prompt de agente: https://thepiratelab.com/recipes/qwen4-35b-exl3-1x5090
- Stack de serving (vLLM-Moet): https://github.com/kacper-daftcode/vLLM-Moet
- Receta del stack: https://github.com/kacper-daftcode/vLLM-Moet (recipes/qwen4-35b-exl3-1x5090.md)
- Imagen Docker: ghcr.io/kacper-daftcode/vllm-moet:qwen4-exl3-tkv-r1
