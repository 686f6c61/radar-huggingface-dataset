# Zyphra/ZAYA1.5-8B-Diffusion-GGUF

## Resumen

ZAYA1.5-8B-Diffusion es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Zyphra, distribuido en formato GGUF para su uso con llama.cpp. El modelo cuenta con 8.840 millones de parametros totales, pero solo activa 1.290 millones por token (0.750 millones excluyendo el embedding y el LM head), lo que lo situa en la categoria de modelos de alta eficiencia computacional. Su nombre hace referencia a un modo de difusion o decodificacion multi-token, aunque la conversion GGUF actual solo soporta el modo autorregresivo (AR) convencional.

La arquitectura consta de 40 capas, cada una con 16 expertos y enrutamiento top-1: cada token pasa exactamente por un experto por capa. El embedding de entrada y el LM head estan atados en una unica matriz de 262.000 x 2.048 (0.540 millones de parametros). El contexto maximo es de 131.072 tokens, con un KV cache de 40 KiB por token por secuencia (40 capas x 2 cabezas KV x 128 de dimension de cabeza, bf16), lo que supone 5,0 GiB a maxima longitud.

Este repositorio es relevante porque ofrece el modelo en cuantizaciones listas para consumir en hardware de consumo (desde Q4_K_M de 5,61 GB hasta BF16 de 17,78 GB), con soporte de tool calling en formato OpenAI, modo de razonamiento configurable y servidor compatible con la API de OpenAI a traves de llama-server. Es una opcion practica para desarrolladores que quieran desplegar un MoE de 8,84 B en local sin infraestructura de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer, 40 capas, 16 expertos por capa, top-1 routing |
| Parametros totales | 8.840.069.624 (8,84 B) |
| Parametros activos | 1,29 B por token (0,75 B excluyendo embedding/LM head) |
| Longitud de contexto | 131.072 tokens (maximo) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 46,8 GB |
| KV cache | 40 KiB por token por secuencia (f16); 5,0 GiB a 131.072 tokens |
| Estado de convolucion | 0,4 MiB por secuencia |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 40 capas, 16 expertos por capa y enrutamiento top-1, de modo que cada token se procesa por un unico experto en cada capa. Esta configuracion reduce drasticamente el coste computacional por token: aunque el modelo almacena 8,84 B de parametros, solo activa 1,29 B por token (0,75 B sin contar el embedding y el LM head). El embedding de entrada y el LM head comparten una matriz de 262.000 x 2.048 con 0,54 B de parametros. El KV cache es de 40 KiB por token por secuencia, calculado a partir de 40 capas, 2 cabezas KV y 128 de dimension de cabeza en bf16.

El modelo base se denomina ZAYA1.5-8B-Diffusion y su nombre sugiere capacidades de difusion o decodificacion multi-token, pero la model card de esta conversion GGUF indica explicitamente que la decodificacion por difusion o multi-token aun no esta soportada en su version de llama.cpp, por lo que estos ficheros ejecutan el modelo en modo autorregresivo (AR). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineacion (RLHF/DPO) empleadas.

## Capacidades

- Generacion de texto conversacional y de proposito general en modo autorregresivo.
- Razonamiento con etiquetas think: el modo de pensamiento esta activado por defecto en llama.cpp; el prompt abre un bloque `think` y el modelo razona siempre, salvo que se desactive por peticion (`enable_thinking: false`) o en todo el servidor (`--reasoning off`).
- Tool calling / function calling en formato OpenAI: el modelo emite las llamadas como XML `<zyphra_tool_call>` y llama-server las parsea y devuelve en el campo `tool_calls`.
- Soporte de agentes y razonamiento multi-paso: la model card detalla el flujo para uso multi-turno con herramientas, reenviando cada turno del asistente con su `reasoning_content` y `tool_calls` intactos seguidos del mensaje de resultado `tool`.
- Servidor compatible con la API de OpenAI mediante llama-server (`/v1/chat/completions`).
- Plantilla de chat embebida en el GGUF, aplicada automaticamente sin necesidad de `--chat-template`.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local: con cuantizacion Q4_K_M (5,61 GB) el modelo cabe en GPUs de consumo y puede gestionar dialogos multi-turno con contexto de hasta 131.072 tokens, adecuado para prototipos y uso personal sin depender de la nube.
- Agentes con tool calling: el modelo emite llamadas a funciones en formato OpenAI y llama-server las parsea automaticamente, lo que permite integrarlo en frameworks de agentes que consuman la API de OpenAI sin adaptadores adicionales. El flujo multi-turno con `reasoning_content` y `tool_calls` esta documentado para uso con herramientas encadenadas.
- Razonamiento asistido en local: el modo think activado por defecto permite obtener cadenas de razonamiento separadas de la respuesta final (campo `reasoning_content`), util para tareas de matematicas o logica donde se quiera inspeccionar el proceso. La model card incluye un ejemplo de suma de los primeros 100 enteros positivos.
- Despliegue en servidor compatible con OpenAI: llama-server expone `/v1/chat/completions`, de modo que aplicaciones existentes que apunten a la API de OpenAI pueden redirigirse al modelo local cambiando la URL base, con control de temperatura y top-p por peticion.
- Inferencia en hardware limitado con offload parcial: la opcion `--n-cpu-moe N` mantiene los expertos de las primeras N capas en RAM del sistema mientras el resto permanece en GPU, lo que permite ejecutar el modelo en equipos donde no cabe entero en VRAM.
- Evaluacion e investigacion de MoE de alta eficiencia: con solo 1,29 B de parametros activos por token, es un banco de pruebas asequible para estudiar enrutamiento top-1, comportamiento del KV cache y tecnicas de cuantizacion en modelos MoE.
- Integracion en pipelines de generacion de texto por lotes: la cuantizacion Q8_0 (9,53 GB) o Q6_K (7,40 GB) ofrece un equilibrio entre calidad y memoria para tareas de generacion masiva en una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): Q4_K_M 5,62 GiB; Q5_K_M 6,43 GiB; Q6_K 7,28 GiB; Q8_0 9,39 GiB; BF16 17,54 GiB. Hay que sumar el KV cache y los buffers de trabajo.
- KV cache (f16): 160 MiB a 4.096 tokens; 1,25 GiB a 32.768 tokens; 5,0 GiB a 131.072 tokens. Ademas, 0,4 MiB por secuencia para el estado de convolucion.
- Memoria activa por token: 0,96 GiB (Q4_K_M), 1,03 GiB (Q5_K_M), 1,11 GiB (Q6_K), 1,39 GiB (Q8_0), 2,48 GiB (BF16).
- GPU de consumo: Q4_K_M y Q5_K_M caben en GPUs de 8 GB si se limita el contexto; Q6_K requiere alrededor de 8-10 GB; Q8_0 requiere 12 GB o mas; BF16 requiere 24 GB o mas (por ejemplo, RTX 3090/4090) para contexto moderado.
- GPU de datacenter: A100 (40/80 GB) y H100 permiten contexto completo de 131.072 tokens con cualquier cuantizacion, incluida BF16.
- Offload parcial: `--n-cpu-moe N` permite mantener los expertos de las primeras N capas en RAM del sistema, util cuando el modelo no cabe entero en VRAM.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), con descarga directa desde Hugging Face mediante `llama-server -hf Zyphra/ZAYA1.5-8B-Diffusion-GGUF:Q6_K`. No se mencionan otras herramientas (vLLM, TGI, Ollama) en la informacion disponible.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Parametros de muestreo recomendados: temperatura 0,6 y top-p 0,95 para todos los usos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, se puede contrastar con otros MoE de rango similar, pero sin cifras verificadas no es posible establecer una comparacion rigurosa.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| ZAYA1.5-8B-Diffusion (GGUF) | 8,84 B | 1,29 B | 131.072 | no disponible | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La decodificacion por difusion o multi-token no esta soportada en la version de llama.cpp utilizada para estas conversiones; el modelo se ejecuta solo en modo autorregresivo, por lo que las capacidades asociadas al nombre "Diffusion" no estan disponibles en estos ficheros.
- El modo "hybrid" de la plantilla de chat no esta disponible en llama.cpp, que solo acepta verdadero o falso para `enable_thinking`.
- El razonamiento esta activado por defecto y consume tokens adicionales en cada respuesta; para reducir coste hay que desactivarlo por peticion o en el servidor.
- En uso multi-turno con herramientas, es obligatorio reenviar cada turno del asistente con su `reasoning_content` y `tool_calls` sin modificar, seguido del mensaje `tool`; omitir este formato puede romper el flujo.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Es imprescindible verificar la licencia del modelo base antes de desplegarlo en produccion.
- Idiomas soportados no disponibles: no se puede garantizar calidad en castellano ni en otros idiomas distintos del ingles sin evaluacion previa.
- No se han publicado resultados de benchmarks, por lo que no hay evidencia cuantitativa de rendimiento en MMLU, HumanEval, GSM8K u otras tareas.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible; como en cualquier modelo de lenguaje, se recomienda validacion humana en aplicaciones criticas.
- El KV cache a contexto maximo (5,0 GiB) puede exceder la VRAM disponible en GPUs de consumo, obligando a reducir la ventana de contexto.
- El repositorio ocupa 46,8 GB, lo que requiere espacio en disco considerable si se descargan todas las cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- llama.cpp: https://github.com/ggml-org/llama.cpp
